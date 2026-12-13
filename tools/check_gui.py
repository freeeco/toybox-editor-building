#!/usr/bin/env python3
"""Checks a custom GUI preset against the rules in toybox-gui.md.

  python3 check_gui.py --plugin thump-one "My Synth.preset"
  python3 check_gui.py --plugin buzz-zone "My Synth.preset"
  python3 check_gui.py --plugin mega-tune "My Effect.preset"

Checks the file's structure, the parts the plugin needs, parameter names and resource names,
then checks the patch with check_mode.py. Exits with 1 if there are errors.
"""
import json
import os
import re
import sys
import tempfile
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import check_mode  # noqa: E402

ASSETS = json.load(open(os.path.join(HERE, "..", "gui-assets.json")))
RESOURCE_ATTRS = ("filmstrip", "image", "background-image", "normal-image", "down-image", "over-image",
                  "image-on", "image-off", "svg-file", "font", "label-font", "normal-image-on",
                  "down-image-on", "over-image-on", "disabled-image", "menu-shown-image",
                  "label-file", "value-file")
EMBEDDABLE = set(RESOURCE_ATTRS) - {"background-image", "font", "label-font"}
TABLE = ".ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+"


def mangle(name):
    m = re.sub(r"[^A-Za-z0-9]", "_", name)
    return "_" + m if m[:1].isdigit() else m


def embedded_files(root, errs, warns):
    """Names of the files in the preset's userResources, checked for a valid JUCE encoding."""
    names = set()
    pool = root.find("userResources")
    if pool is None:
        return names
    for e in pool:
        name, data = e.get("name"), e.get("base64__data")
        if e.tag != "Image" or not name or data is None:
            errs.append("userResources entries must be <Image name=\"...\" base64:data=\"...\"/>")
            continue
        size, dot, body = data.partition(".")
        if not dot or not size.isdigit() or any(c not in TABLE for c in body) or len(body) != (int(size) * 8 + 5) // 6:
            errs.append(f"embedded {name}: base64:data is not in JUCE's encoding (use tools/embed_resource.py)")
            continue
        if name.lower().endswith(".png"):
            n = 0
            for i, c in enumerate(body[:12]):
                n |= TABLE.index(c) << (6 * i)
            if n.to_bytes(9, "little")[:8] != b"\x89PNG\r\n\x1a\n":
                errs.append(f"embedded {name} is not a PNG file")
        if int(size) > 1_500_000:
            warns.append(f"embedded {name} is {int(size) // 1000} KB: reduce it (toybox-gui.md section 9a)")
        names.add(mangle(name))
    return names
BRANDS = ("moog", "minimoog", "roland", "korg", "yamaha", "oberheim", "sequential", "prophet", "arp ",
          "buchla", "nord", "access virus", "elektron", "native instruments", "arturia", "waves", "u-he",
          "fabfilter", "serum", "juno", "jupiter", "tb-303", "tr-808", "tr-909", "dx7", "mellotron")
KEEP = {
    "thump-one": ("Top Bar", "Body", "Keyboard", "Utility Strip"),
    "buzz-zone": ("Top Bar", "Body", "Keyboard", "Utility Strip"),
    "mega-tune": ("Top Bar", "Body", "Strip", "Editor Container", "Utility Strip", "Effect Controls",
                  "Tweak Controls"),
}


def load(raw):
    fixed = re.sub(rb'(\s)([A-Za-z][A-Za-z0-9]*):([A-Za-z0-9_\-]+=")', rb"\1\2__\3", raw.replace(b"\x00", b""))
    return ET.fromstring(fixed)


def check(path, plugin):
    errs, warns = [], []
    raw = open(path, "rb").read()
    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append("starts with a byte order mark")
    if any(b > 127 for b in raw):
        errs.append("contains characters outside plain ASCII")
    if raw.count(b"\n") != raw.count(b"\r\n"):
        warns.append("some lines end in LF only (use CRLF)")
    try:
        root = load(raw)
    except ET.ParseError as e:
        return [f"not valid XML: {e}"], warns
    if root.tag != "Parameters":
        return errs + ["the root element must be <Parameters> (start from templates/gui/)"], warns
    if root.get("presetPath", None) != "":
        warns.append('set presetPath=""')

    ps = root.find("Settings/preset-settings")
    if ps is None or ps.get("system__edit_container_only") != "0.0" or ps.get("system__global_gui_modified") != "1.0":
        errs.append('needs <Settings><preset-settings system:edit_container_only="0.0" '
                    'system:global_gui_modified="1.0"/></Settings>')

    gn = root.find("guiNodes")
    if gn is None or not list(gn):
        return errs + ["no <guiNodes>"], warns
    nodes = [g for g in gn if g.tag == "guiNode"]
    if nodes[0].get("nodeID") != "Root":
        errs.append('the first guiNode must be nodeID="Root"')
    rootnodes = [g for g in nodes if g.get("nodeID") == "Root"]
    if len(rootnodes) != 1:
        return errs + ["needs exactly one Root guiNode"], warns
    rv = rootnodes[0].find("nodeXML/View")
    if rv is None or rv.get("id") != "Root" or len(rootnodes[0].find("nodeXML")) != 1:
        return errs + ['the Root guiNode must hold one <View id="Root" ...>'], warns

    ids = {}
    for e in rv.iter():
        if e.get("id"):
            ids.setdefault(e.get("id"), []).append(e)
    for k in KEEP[plugin]:
        n = len(ids.get(k, []))
        if n == 0:
            errs.append(f'the Root has no item with id="{k}" (section 3)')
        elif n > 1 and k not in ("Top Bar",):
            errs.append(f'id="{k}" appears {n} times in the Root')
    if plugin == "mega-tune" and ids.get("Body"):
        body = ids["Body"][0]
        for k in ("Effect Controls", "Tweak Controls"):
            if not any(e.get("id") == k for e in body.iter()):
                errs.append(f'"{k}" must be inside the Body (the Mode loads its controls into it)')
    if not any(e.tag == "PresetMenu" for e in rv.iter()):
        errs.append("no PresetMenu in the Root: the player could not load another preset")
    if plugin != "mega-tune" and not any(e.tag == "DragToReorder" and e.get("container-id") == "Utility Strip"
                                         for e in rv.iter()):
        errs.append('the DragToReorder for the Utility Strip is missing (keep the Keyboard block)')

    embedded = embedded_files(root, errs, warns)
    a = ASSETS[plugin]
    known_params = set(a["parameters"])
    resources = set(a["images"]) | set(a["svgs"]) | set(a["fonts"]) | set(a.get("texts", []))
    patch_ids = {"Utility Strip", "Editor Container", "Utility Strip Container"}
    in_patch = set()
    for c in rv.iter():
        if c.get("id") in patch_ids:
            in_patch |= {id(x) for x in c.iter()}
    rv_ids = {id(x) for x in rv.iter()}
    extra = [x for g in nodes if g.get("nodeID") != "Root" for x in g.iter()]
    for e in list(rv.iter()) + extra:
        p = e.get("parameter")
        if p and p not in ("None", "") and p not in known_params:
            warns.append(f"<{e.tag}> parameter {p!r} is not in toybox-parameters.md or the macros")
        for k in RESOURCE_ATTRS:
            v = e.get(k)
            if not v or v in ("0", "") or not re.search(r"[_.](png|jpg|svg|ttf|otf|TTF|txt)$", v):
                continue
            if mangle(v) in embedded:
                if k not in EMBEDDABLE:
                    errs.append(f"<{e.tag}> {k}={v!r}: {k} can't use embedded files (section 9a)")
            elif v not in resources:
                errs.append(f"<{e.tag}> {k}={v!r} is neither built into {plugin} (section 9) nor embedded (section 9a)")
        f = e.get("filmstrip")
        if f and mangle(f) not in embedded and f in a["filmstrips"] and e.get("num-filmstrip-images") not in a["filmstrips"][f]:
            warns.append(f"{f} has {'/'.join(a['filmstrips'][f])} frames, not {e.get('num-filmstrip-images')}")
        if e.tag in ("Slider", "ComboBox", "ImageButton", "ToggleButton", "TextButton", "PropertyControl") \
                and e.get("parameter") and not e.get("tooltip") and id(e) not in in_patch and id(e) in rv_ids:
            warns.append(f"<{e.tag}> for {e.get('parameter')} has no tooltip")
        for k, v in e.attrib.items():
            if k in ("text", "tooltip", "caption", "label", "id"):
                low = " " + v.lower() + " "
                for b in BRANDS:
                    if re.search(r"(?<![a-z])" + re.escape(b.strip()) + r"(?![a-z])", low):
                        errs.append(f"<{e.tag}> {k} mentions {b.strip()!r}: no other company's names (section 'For AI assistants')")

    # The patch
    if plugin == "mega-tune":
        mode_nodes = {g.get("nodeID"): g for g in nodes}
        if not all(k in mode_nodes for k in ("Editor Container", "Effect Controls", "Tweak Controls")):
            warns.append("no Mode guiNodes after the Root: the GUI shows whatever Mode is loaded")
        else:
            body = b'<?xml version="1.0" encoding="UTF-8"?>\n<template selective-load="1">\n'
            for p in root.findall("PARAM"):
                if not (p.get("id") or "").startswith("macro_"):  # macro starting values belong to the preset
                    body += ET.tostring(p) + b"\n"
            body += b"<guiNodes>\n"
            for k in ("Editor Container", "Effect Controls", "Tweak Controls"):
                body += ET.tostring(mode_nodes[k]) + b"\n"
            body += b"</guiNodes>\n</template>\n"
            with tempfile.NamedTemporaryFile("wb", suffix=".mode", delete=False) as t:
                t.write(body)
            e2, w2 = check_mode.check(t.name)
            os.unlink(t.name)
            errs += ["patch: " + x for x in e2]
            warns += ["patch: " + x for x in w2]
    else:
        e2, w2 = check_mode.check_snippet(path, plugin)
        errs += ["patch: " + x for x in e2]
        warns += ["patch: " + x for x in w2]
    return errs, warns


def main():
    args = sys.argv[1:]
    if args[:1] != ["--plugin"] or len(args) < 3 or args[1] not in KEEP:
        print(__doc__)
        sys.exit(2)
    plugin, files = args[1], args[2:]
    bad = 0
    for path in files:
        errs, warns = check(path, plugin)
        print(f"{path}: " + ("OK" if not errs else f"{len(errs)} problem(s)") + (f", {len(warns)} note(s)" if warns else ""))
        for e in errs:
            print("  - " + e)
        for w in warns:
            print("  note: " + w)
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
