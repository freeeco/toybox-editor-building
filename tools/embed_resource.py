#!/usr/bin/env python3
"""Embeds files (PNG filmstrips, images, SVGs, text files) in a Toybox preset.

  python3 embed_resource.py "My Synth.preset" knob_walnut.png [more files...]
  python3 embed_resource.py --list "My Synth.preset"

Each file becomes an entry in the preset's <userResources> branch:

  <userResources>
    <Image name="knob_walnut.png" base64:data="<size>.<data>"/>
  </userResources>

GUI items then use it by name, exactly like a built-in resource: filmstrip="knob_walnut.png"
(or the BinaryData-style "knob_walnut_png"). A file with the same name as a built-in resource
replaces it. The data is in JUCE's MemoryBlock text encoding (not standard base64), which is
what the plugin reads. An entry with the same name is replaced. The preset keeps its line
endings.
"""
import os
import re
import sys

TABLE = ".ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+"


def juce_base64(data: bytes) -> str:
    """juce::MemoryBlock::toBase64Encoding: '<size>.' then 6-bit groups, least significant bits first."""
    n = int.from_bytes(data, "little")
    chars = ((len(data) * 8) + 5) // 6
    out = []
    for _ in range(chars):
        out.append(TABLE[n & 63])
        n >>= 6
    return f"{len(data)}." + "".join(out)


def juce_unbase64(text: str) -> bytes:
    size, _, body = text.partition(".")
    n = 0
    for i, c in enumerate(body):
        n |= TABLE.index(c) << (6 * i)
    return (n & ((1 << (8 * int(size))) - 1)).to_bytes(int(size), "little")


def mangle(name):
    m = re.sub(r"[^A-Za-z0-9]", "_", name)
    return "_" + m if m[:1].isdigit() else m


def embed(preset_path, files):
    raw = open(preset_path, "rb").read()
    nl = "\r\n" if b"\r\n" in raw else "\n"
    text = raw.decode("utf-8")
    m = re.search(r"([ \t]*)<userResources>(.*?)</userResources>[ \t]*\r?\n?", text, re.S)
    entries = []
    if m:
        entries = re.findall(r"<Image\b[^>]*/>", m.group(2), re.S)
    for f in files:
        name = os.path.basename(f)
        if not re.fullmatch(r"[A-Za-z0-9_.\-]+", name):
            sys.exit(f"{name}: use only letters, digits, '_', '-' and '.' in resource file names")
        entries = [e for e in entries if mangle(re.search(r'name="([^"]*)"', e).group(1)) != mangle(name)]
        entries.append(f'<Image name="{name}" base64:data="{juce_base64(open(f, "rb").read())}"/>')
    block = "  <userResources>" + nl + "".join(f"    {e}{nl}" for e in entries) + "  </userResources>" + nl
    if m:
        text = text[:m.start()] + block + text[m.end():]
    else:
        i = text.rindex("</Parameters>")
        text = text[:i] + block + text[i:]
    open(preset_path, "w", encoding="utf-8", newline="").write(text)


def listing(preset_path):
    text = open(preset_path, encoding="utf-8").read()
    for name, data in re.findall(r'<Image\s+name="([^"]*)"\s+base64:data="([^"]*)"', text):
        print(f"{name}: {data.partition('.')[0]} bytes")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--list":
        listing(sys.argv[2])
    elif len(sys.argv) >= 3:
        embed(sys.argv[1], sys.argv[2:])
    else:
        print(__doc__)
        sys.exit(2)
