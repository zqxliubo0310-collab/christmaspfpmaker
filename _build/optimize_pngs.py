# -*- coding: utf-8 -*-
"""Shrink the example PNGs: flat illustrations quantise to a 256-colour palette
without visible loss, which cuts the gallery weight by roughly 70%."""
import glob
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
EXAMPLES = os.path.join(ROOT, "assets", "examples")

before = after = 0
for path in sorted(glob.glob(os.path.join(EXAMPLES, "*.png"))):
    before += os.path.getsize(path)
    im = Image.open(path).convert("RGB")
    q = im.quantize(colors=256, method=Image.FASTOCTREE, dither=Image.NONE)
    q.save(path, "PNG", optimize=True)
    after += os.path.getsize(path)
print("examples: %.0f KB -> %.0f KB (%d files)" % (before / 1024, after / 1024, len(glob.glob(os.path.join(EXAMPLES, "*.png")))))

before = after = 0
for path in sorted(glob.glob(os.path.join(ROOT, "assets", "png", "*.png"))):
    before += os.path.getsize(path)
    im = Image.open(path).convert("RGBA")
    im.save(path, "PNG", optimize=True)
    after += os.path.getsize(path)
print("transparent assets: %.0f KB -> %.0f KB" % (before / 1024, after / 1024))
