#!/usr/bin/env python3
"""Checks a Toybox Utility Strip panel (or trigger) file for format and wiring mistakes.

Usage: python3 check_panel.py "My Panel.xml" [more files...]
       python3 check_panel.py --legacy ...   (relax rules the older factory examples break)

Errors are things that stop a panel loading or working. Warnings are things to look at.
Exit status is 1 if any file has errors.
"""
import re
import sys
import xml.etree.ElementTree as ET

ENGINES = {"Calculator", "Generator", "LFO", "Envelope", "Mapper", "Mseg", "Arpeggiator"}
MIDI_ENGINES = {"Generator", "LFO", "Envelope", "Mapper", "Mseg", "Arpeggiator"}
FUNCS = set("""abs and clip clip_max clip_min cos count degrees_to_radians degrees_to_radian equal_to exp2
greater_than greater_than_or_equal less_than less_than_or_equal lin_interp log2 max min mix modulo not
not_equal_to or radians_to_degrees random_drift random_integer random_walk round round_down round_up scale
select sin square_root tan wrap""".split())
SYMBOLS = set("""a b c d random pi previous_a previous_b previous_c previous_d previous_output system_time
transport_bars transport_seconds transport_playing bpm platform width height window_width window_height
dont_output shift_is_down control_is_down note vel channel cc_number cc_value pitchbend at_number
at_pressure""".split())
VALUE_RE = re.compile(r"^[a-z]+:[A-Za-z0-9_\-]+$")
STAMP_RE = re.compile(r"\d{5,}$")
WIDTHS = {200, 340, 480, 620}


def load(path):
    raw = open(path, "rb").read()
    # Attribute names such as system:edit_container_only are not XML namespaces.
    fixed = re.sub(rb'(\s)([A-Za-z][A-Za-z0-9]*):([A-Za-z0-9_\-]+=")', rb"\1\2__\3", raw)
    return raw, ET.fromstring(fixed)


def check(path, legacy=False):
    errs, warns = [], []
    try:
        raw, root = load(path)
    except Exception as e:  # noqa: BLE001
        return [f"does not parse as XML: {e}"], []

    if raw.startswith(b"\xef\xbb\xbf"):
        errs.append("starts with a byte order mark")
    if any(b > 127 for b in raw):
        errs.append("contains non-ASCII characters")
    lf_only = raw.count(b"\n") - raw.count(b"\r\n")
    if lf_only and not legacy:
        warns.append(f"{lf_only} line(s) end in LF only (use CRLF)")

    # Top level
    if root.tag == "_multiCopy":
        tops = list(root)
        if len(tops) == 1 and not legacy:
            warns.append("_multiCopy wraps a single node: a bare root is enough")
    else:
        tops = [root]
    views = [t for t in tops if t.tag == "View"]
    if not views:
        if all(t.tag == "MidiTrigger" for t in tops):
            return errs, warns  # a key-only trigger (command) with no panel
        errs.append("no top-level View")
        return errs, warns
    panel_id = views[0].get("id", "")
    if not panel_id:
        errs.append("the panel View has no id")
    for t in tops:
        if t.get("id") != panel_id:
            errs.append(f"top-level <{t.tag}> has id {t.get('id')!r}, expected the panel name {panel_id!r}")
        if t.tag in ENGINES:
            errs.append(f"<{t.tag}> sits outside the panel View")
    if re.search(r" \(\d+\)$", panel_id):
        errs.append("panel id ends in ' (n)', which reads as a duplicate counter")

    pv = views[0]
    for a in ("canvas-viewport", "hide-canvas-header"):
        if pv.get(a) != "1":
            warns.append(f"panel View has no {a}=\"1\"")
    if not pv.get("tooltip"):
        warns.append("panel View has no tooltip")
    try:
        w = int(float(pv.get("max-width", "0")))
        if w not in WIDTHS and not legacy:
            warns.append(f"panel width {w} is not one of 200/340/480/620")
        if pv.get("min-width") != pv.get("max-width") and not legacy:
            warns.append("min-width and max-width differ")
    except ValueError:
        pass

    nodes = [n for t in tops for n in t.iter()]

    # Unique identities
    uid_owner = {}
    for n in nodes:
        for k, v in n.attrib.items():
            if k.endswith("-uid") and k not in ("destination-uid", "input-buffer-uid", "output-buffer-uid"):
                if v in uid_owner:
                    errs.append(f"{k}={v!r} used twice")
                uid_owner[v] = n
                if not STAMP_RE.search(v):
                    warns.append(f"{k}={v!r} does not end in a 5+ digit stamp")
    for n in nodes:
        d = n.get("destination-uid")
        if d and d not in uid_owner:
            errs.append(f"destination-uid={d!r} names no node in this file")

    # Values written and read
    written, read = {}, {}
    write_attrs = re.compile(r"^(target-value|output-value.*|raw-value|destination-max|destination-min|"
                             r"select-value-id|value|phasor-output|bang-value-\d|output-value-inverted)$")
    for n in nodes:
        for k, v in n.attrib.items():
            for part in re.split(r"[ ,]", v):
                if not VALUE_RE.match(part) or not part.startswith("panel:"):
                    continue
                if part == "panel:enable":
                    continue
                bucket = written if (write_attrs.match(k) and n.tag != "OutputPort") else read
                bucket.setdefault(part, []).append(f"{n.tag}.{k}")
                if "-" in part.split(":", 1)[1] and not legacy:
                    warns.append(f"value name {part!r} has a hyphen (use underscores)")
    for v, where in read.items():
        if v not in written:
            warns.append(f"{v} is read ({where[0]}) but nothing in the panel writes it")
    for v in written:
        if v not in read and not v.split(":",1)[1].startswith("Param_state") and "_state" not in v and not any(v == n.get("value") for n in nodes if n.tag == "OutputPort"):
            warns.append(f"{v} is written but never read")

    # Calculators
    for n in nodes:
        if n.tag != "Calculator":
            continue
        for k in ("input-a-value", "input-b-value", "input-c-value", "input-d-value"):
            v = n.get(k)
            if v is not None and re.fullmatch(r"-?[\d.]+", v):
                errs.append(f"Calculator {n.get('id')!r}: {k} is a bare number (put numbers in the expression)")
        if n.get("input-e-value"):
            errs.append(f"Calculator {n.get('id')!r}: there is no input e (only a to d exist)")
        expr = n.get("expression", "")
        for m in re.finditer(r"[A-Za-z_][A-Za-z0-9_]*(:[A-Za-z0-9_]+)?", expr):
            tok = m.group(0)
            if ":" in tok:
                if tok.startswith("panel:"):
                    errs.append(f"Calculator {n.get('id')!r}: panel value {tok} inside the expression (pass it through an input)")
                continue
            if tok not in FUNCS and tok not in SYMBOLS:
                errs.append(f"Calculator {n.get('id')!r}: unknown name {tok!r} in expression (it would read 0)")
        if "pow(" in expr:
            errs.append(f"Calculator {n.get('id')!r}: there is no pow(), use exp2")

    # MIDI engine positions
    pos = []
    for n in nodes:
        is_midi = n.tag in MIDI_ENGINES or (n.tag == "Calculator" and n.get("enable-midi") == "1")
        if is_midi:
            if n.get("position") is None:
                warns.append(f"<{n.tag}> {n.get('id')!r} has no position")
            else:
                pos.append((n.get("process-band", "after_triggers"), n.get("position"), n))
            if not n.get("enabled") and n.tag != "Calculator":
                warns.append(f"<{n.tag}> {n.get('id')!r} has no enabled (gate it with panel:enable)")
    if pos and not legacy:
        bands = {b for b, _, _ in pos}
        if len(bands) > 1:
            warns.append(f"MIDI engines are in more than one band: {sorted(bands)}")
        try:
            nums = sorted(int(p) for _, p, _ in pos)
            if nums != list(range(len(nums))):
                warns.append(f"positions {nums} should run 0,1,2... with no gaps")
        except ValueError:
            pass

    # Controls
    macros = {}
    preset_counts = []
    for n in nodes:
        if n.tag != "PropertyControl":
            continue
        p = n.get("parameter")
        if p:
            if p in macros:
                errs.append(f"{p} is bound to two controls")
            macros[p] = n
        if not n.get("tooltip"):
            warns.append(f"control {n.get('id')!r} has no tooltip")
        if n.get("presets"):
            preset_counts.append((n.get("id"), len(n.get("presets").split(","))))
        if "--" not in (n.get("id") or "") and not legacy:
            warns.append(f"control id {n.get('id')!r} is not in 'Long--Short' form")
    if len({c for _, c in preset_counts}) > 1:
        errs.append("panel preset lists have different lengths: " + ", ".join(f"{i}={c}" for i, c in preset_counts))

    # Triggers
    trig = [n for n in nodes if n.tag == "MidiTrigger"]
    for n in trig:
        lab = n.get("trigger-label", "")
        if len(lab) > 9:
            warns.append(f"trigger label {lab!r} is longer than 9 characters")

    return errs, warns


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    legacy = "--legacy" in sys.argv
    bad = 0
    for path in args:
        errs, warns = check(path, legacy)
        status = "ERRORS" if errs else "OK"
        print(f"{path}: {status}")
        for e in errs:
            print(f"  error: {e}")
        for w in warns:
            print(f"  warning: {w}")
        bad += bool(errs)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
