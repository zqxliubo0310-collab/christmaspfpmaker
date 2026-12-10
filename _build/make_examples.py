# -*- coding: utf-8 -*-
"""Generate every static example SVG used by the gallery pages.

Run:  python _build/make_examples.py
"""
import os

import examples as E

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(HERE, "examples-src")   # build-only sources; the site uses rendered PNGs

# style galleries: 4 each, same catalogue the maker exposes
STYLES = {
    "cute": [
        dict(p=0, hat="hat-santa", frame="", sub="human", label="Santa hat and snow"),
        dict(p=1, hat="hat-elf", frame="", sub="human", label="Elf hat"),
        dict(p=2, hat="antlers", frame="sparkle", sub="human", label="Antlers and sparkle"),
        dict(p=3, hat="hat-santa", frame="frame-wreath", sub="human", label="Santa hat in a wreath"),
    ],
    "cats": [
        dict(p=7, hat="hat-santa", frame="", sub="cat", label="Black cat with a Santa hat"),
        dict(p=6, hat="antlers", frame="", sub="cat", label="White cat with antlers"),
        dict(p=0, hat="hat-elf", frame="frame-wreath", sub="cat", label="Tabby cat with an elf hat"),
        dict(p=2, hat="hat-santa", frame="frame-candy", sub="cat", label="Grey cat with a Santa hat"),
    ],
    "anime": [
        dict(p=2, hat="hat-elf", frame="frame-lights", sub="human", label="Elf hat under Christmas lights"),
        dict(p=6, hat="hat-santa", frame="", sub="human", label="Santa hat, pastel"),
        dict(p=1, hat="antlers", frame="frame-lights", sub="human", label="Antlers under lights"),
        dict(p=3, hat="hat-santa", frame="frame-wreath", sub="human", label="Santa hat in a wreath"),
    ],
    "discord": [
        dict(p=4, hat="hat-santa", frame="frame-candy", sub="human", label="Santa hat in a candy cane frame"),
        dict(p=5, hat="antlers", frame="frame-candy", sub="cat", label="Antlers in a candy cane frame"),
        dict(p=2, hat="hat-elf", frame="frame-wreath", sub="human", label="Elf hat in a wreath"),
        dict(p=7, hat="hat-santa", frame="", sub="human", label="Plain Santa hat, high contrast"),
    ],
    "aesthetic": [
        dict(p=8, hat="", frame="frame-wreath", sub="human", label="Wreath only, no hat"),
        dict(p=6, hat="hat-santa", frame="", sub="human", label="Soft Santa hat, no frame"),
        dict(p=8, hat="sparkle", frame="", sub="human", label="Sparkles only"),
        dict(p=3, hat="hat-santa", frame="frame-lights", sub="human", label="Santa hat with lights"),
    ],
    "funny": [
        dict(p=0, hat="antlers", frame="", sub="cat", label="Antlers on a cat"),
        dict(p=5, hat="beard", frame="", sub="human", label="Santa beard"),
        dict(p=2, hat="hat-elf", frame="frame-candy", sub="cat", label="Elf hat on a cat"),
        dict(p=7, hat="hat-santa", frame="frame-lights", sub="human", label="Big Santa hat"),
    ],
}

# aesthetic needs a muted palette: use a custom one at index 100
MUTED = dict(bg="#EFE9DC", glow="#FFFFFF", skin="#E3BC9C", hair="#4A3A30", top="#8C7A63", fur="#D8C6AE", fur2="#BFA98C")
E.PALETTES.append(MUTED)

MATCH_GROUPS = {
    "couples": dict(p1=0, p2=1, hat="hat-santa", frame="", sub="human", label1="Couple, photo 1", label2="Couple, photo 2"),
    "friends": dict(p1=2, p2=6, hat="antlers", frame="frame-candy", sub="human", label1="Best friends, photo 1", label2="Best friends, photo 2"),
    "girls": dict(p1=1, p2=6, hat="hat-elf", frame="frame-lights", sub="human", label1="Two girls, photo 1", label2="Two girls, photo 2"),
    "guys": dict(p1=2, p2=5, hat="antlers", frame="frame-lights", sub="human", label1="Two guys, photo 1", label2="Two guys, photo 2"),
    "pets": dict(p1=7, p2=6, hat="hat-santa", frame="frame-candy", sub="cat", label1="Two cats, photo 1", label2="Two cats, photo 2"),
    "anime": dict(p1=3, p2=2, hat="hat-santa", frame="frame-wreath", sub="human", label1="Anime pair, photo 1", label2="Anime pair, photo 2"),
}

ASSETS = [
    ("hat-santa", "Santa hat", "hat"),
    ("hat-elf", "Elf hat", "hat"),
    ("antlers", "Reindeer antlers", "hat"),
    ("frame-wreath", "Christmas wreath frame", "frame"),
    ("frame-candy", "Candy cane frame", "frame"),
    ("frame-lights", "Christmas lights frame", "frame"),
]


def write(name, content):
    with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(content)


def asset_svg(sid):
    sym = E.symbol(sid)
    if sid.startswith("frame"):
        vb, w, h = "0 0 800 800", 800, 800
    else:
        vb, w, h = "-40 -30 480 360", 480, 360
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="%s" width="%d" height="%d">%s'
            '<use href="#%s" width="%s" height="%s"/></svg>\n'
            % (vb, w, h, sym, sid, "800" if sid.startswith("frame") else "400",
               "800" if sid.startswith("frame") else "300"))


def main():
    os.makedirs(OUT, exist_ok=True)
    n = 0
    for style, items in STYLES.items():
        for i, cfg in enumerate(items, start=1):
            svg = E.compose(style, E.PALETTES[cfg["p"]], subject=cfg["sub"], hat=cfg["hat"],
                            frame=cfg["frame"], label=cfg["label"])
            write("%s-%d.svg" % (style, i), svg)
            n += 1
    for group, cfg in MATCH_GROUPS.items():
        svg1 = E.compose("match-" + group, E.PALETTES[cfg["p1"]], subject=cfg["sub"],
                         hat=cfg["hat"], frame=cfg["frame"], label=cfg["label1"])
        svg2 = E.compose("match-" + group, E.PALETTES[cfg["p2"]], subject=cfg["sub"],
                         hat=cfg["hat"], frame=cfg["frame"], mirror=True, label=cfg["label2"])
        write("match-%s-1.svg" % group, svg1)
        write("match-%s-2.svg" % group, svg2)
        n += 2
    for sid, label, kind in ASSETS:
        write("asset-%s.svg" % sid, asset_svg(sid))
        n += 1
    for i, (text, pal, hat, frame) in enumerate([
        ("Merry Xmas", 0, "hat-santa", ""),
        ("Ho Ho Ho", 1, "hat-elf", "frame-candy"),
        ("Team Santa", 2, "antlers", ""),
        ("Sam", 6, "hat-santa", "frame-wreath"),
    ], start=1):
        write("name-%d.svg" % i, E.compose("name", E.PALETTES[pal], hat=hat, frame=frame, name=text,
                                           label="Christmas PFP with the name " + text))
        n += 1
    print("examples written:", n)


if __name__ == "__main__":
    main()
