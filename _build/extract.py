# -*- coding: utf-8 -*-
"""Extract the prototype's inline CSS and SVG symbol defs into shared assets."""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
css = re.search(r"<style>(.*?)</style>", src, re.S).group(1)
defs = re.search(r"<defs>(.*?)</defs>", src, re.S).group(1)

os.makedirs(os.path.join(ROOT, "assets", "svg"), exist_ok=True)
with open(os.path.join(ROOT, "assets", "style.css"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(css.strip() + "\n")

svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" '
       'style="position:absolute" aria-hidden="true"><defs>' + defs + "</defs></svg>\n")
with open(os.path.join(ROOT, "assets", "svg", "symbols.svg"), "w", encoding="utf-8", newline="\n") as fh:
    fh.write(svg)

print("css bytes:", os.path.getsize(os.path.join(ROOT, "assets", "style.css")))
print("symbols bytes:", os.path.getsize(os.path.join(ROOT, "assets", "svg", "symbols.svg")))
last = css.strip().splitlines()[-1]
print("css last line:", last[:90])
