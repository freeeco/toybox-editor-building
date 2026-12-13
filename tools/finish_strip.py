#!/usr/bin/env python3
"""Turns rendered frames into a small, clean filmstrip PNG for embedding.

Usage: finish_strip.py <frames dir> <out.png> [--fade 0.80 0.97] [--floor 14] [--colours 256] [--smooth]

- Shadow-catcher shading leaves a faint alpha over the whole frame, which shows as a square on a
  light panel. Pixels are faded out radially between the two fractions of the half width, and
  very faint alpha (at or below --floor) is cleared.
- The frames are stacked top to bottom and reduced to a 256-colour palette (Pillow, about a third
  of the size of --smooth). --smooth uses libimagequant (pip install imagequant): smoother
  gradients and alpha edges, about three times the file size.
"""
import glob
import math
import os
import sys

import numpy as np
from PIL import Image


def arg(name, n, default):
    if name in sys.argv:
        i = sys.argv.index(name)
        return [float(x) for x in sys.argv[i + 1:i + 1 + n]]
    return default


def main():
    frames_dir, out = sys.argv[1], sys.argv[2]
    fade_in, fade_out = arg("--fade", 2, [0.80, 0.97])
    floor = arg("--floor", 1, [14])[0]
    colours = int(arg("--colours", 1, [256])[0])

    paths = sorted(glob.glob(os.path.join(frames_dir, "f*.png")))
    first = Image.open(paths[0])
    w, h = first.size
    cx, cy, half = (w - 1) / 2, (h - 1) / 2, min(w, h) / 2

    mask = Image.new("L", (w, h))
    px = mask.load()
    for y in range(h):
        for x in range(w):
            r = math.hypot(x - cx, y - cy) / half
            t = 1.0 if r <= fade_in else max(0.0, 1.0 - (r - fade_in) / (fade_out - fade_in))
            px[x, y] = int(255 * t)

    lut = [0 if a <= floor else int(round((a - floor) * 255 / (255 - floor))) for a in range(256)]
    strip = Image.new("RGBA", (w, h * len(paths)))
    for i, p in enumerate(paths):
        im = Image.open(p).convert("RGBA")
        r, g, b, a = im.split()
        a = Image.fromarray(np.minimum(np.array(a.point(lut)), np.array(mask)))
        strip.paste(Image.merge("RGBA", (r, g, b, a)), (0, i * h))

    q = None
    if "--smooth" in sys.argv:
        try:
            import imagequant
            q = imagequant.quantize_pil_image(strip, dithering_level=0.0, max_colors=colours)
        except ImportError:
            print("imagequant not installed: using Pillow's quantiser")
    if q is None:
        q = strip.quantize(colors=colours, method=Image.Quantize.FASTOCTREE, dither=Image.Dither.NONE)
    q.save(out, optimize=True)
    print(f"{out}: {len(paths)} frames of {w}x{h}, {os.path.getsize(out) // 1000} KB")


if __name__ == "__main__":
    main()
