# -*- coding: utf-8 -*-
"""Render the build-only example SVGs to PNGs used by the site.

The site never ships SVG images: this script turns every SVG in _build/examples-src
into a PNG (rendered by a local Chrome, then downscaled and optimised with Pillow).

Run from the project root, with the local static server on port 8790:

    python -m http.server 8790 --bind 127.0.0.1
    python _build/render_pngs.py

Chrome is used only on the build machine; the deployment only needs the PNGs.
"""
import os
import subprocess
import sys

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SRC = os.path.join(HERE, "examples-src")
OUT_EXAMPLES = os.path.join(ROOT, "assets", "examples")
OUT_PNG = os.path.join(ROOT, "assets", "png")
TMP = os.path.join(HERE, ".render-tmp")

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
PORT = 8790
SIZE = 640
PROFILE = os.path.join(HERE, ".chrome-render")

# transparent assets are rendered as-is (no background), the rest are opaque illustrations
TRANSPARENT = {"asset-hat-santa", "asset-hat-elf", "asset-antlers",
               "asset-frame-wreath", "asset-frame-candy", "asset-frame-lights"}


def render(name):
    raw = os.path.join(TMP, name + ".png")
    url = f"http://127.0.0.1:{PORT}/_build/examples-src/{name}.svg"
    cmd = [CHROME, "--headless=new", "--no-sandbox", "--disable-gpu", "--hide-scrollbars",
           "--disable-crash-reporter", "--no-first-run", "--no-default-browser-check",
           "--force-device-scale-factor=1", "--virtual-time-budget=3000",
           "--user-data-dir=" + PROFILE, "--disable-http-cache",
           "--window-size=800,800", "--screenshot=" + raw]
    if name in TRANSPARENT:
        cmd.insert(-1, "--default-background-color=00000000")
    cmd.append(url)
    subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False)
    return raw


def save(name, raw):
    im = Image.open(raw)
    if name in TRANSPARENT:
        im = im.convert("RGBA")
        out = os.path.join(OUT_PNG, name.replace("asset-", "") + ".png")
        im.save(out, "PNG", optimize=True)
    else:
        im = im.convert("RGB").resize((SIZE, SIZE), Image.LANCZOS)
        out = os.path.join(OUT_EXAMPLES, name + ".png")
        im.save(out, "PNG", optimize=True)
    return out


def main():
    os.makedirs(TMP, exist_ok=True)
    os.makedirs(OUT_EXAMPLES, exist_ok=True)
    os.makedirs(OUT_PNG, exist_ok=True)
    names = sorted(f[:-4] for f in os.listdir(SRC) if f.endswith(".svg"))
    if not names:
        raise SystemExit("no source SVGs in " + SRC)
    total = 0
    for name in names:
        raw = render(name)
        if not os.path.exists(raw):
            print("  FAILED", name)
            continue
        out = save(name, raw)
        total += os.path.getsize(out)
        print("  %-24s -> %s" % (name, os.path.relpath(out, ROOT)))
    print("rendered %d images, %.1f KB" % (len(names), total / 1024))


if __name__ == "__main__":
    main()
