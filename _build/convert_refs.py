# -*- coding: utf-8 -*-
"""One-off: point every content image at a raster PNG instead of an SVG.

- /assets/examples/asset-<id>.svg  ->  /assets/png/<id>.png
- /assets/examples/<name>.svg      ->  /assets/examples/<name>.png
"""
import glob
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

ASSET = re.compile(r"/assets/examples/asset-([a-z0-9-]+)\.svg")
EXAMPLE = re.compile(r"/assets/examples/([a-z0-9-]+)\.svg")

changed = 0
for path in glob.glob(os.path.join(HERE, "content_*.py")):
    src = open(path, encoding="utf-8").read()
    new = ASSET.sub(r"/assets/png/\1.png", src)
    new = EXAMPLE.sub(r"/assets/examples/\1.png", new)
    if new != src:
        with open(path, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(new)
        changed += 1
        print("rewritten:", os.path.basename(path))
print("files changed:", changed)
