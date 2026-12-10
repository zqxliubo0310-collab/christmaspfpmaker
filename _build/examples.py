# -*- coding: utf-8 -*-
"""Generate the static example artwork for the gallery pages.

Every example is a standalone SVG composed from the same symbols the maker uses,
so the galleries look exactly like what visitors can produce.
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SYM_PATH = os.path.join(ROOT, "assets", "svg", "symbols.svg")
OUT_DIR = os.path.join(ROOT, "assets", "examples")

SYMBOLS = open(SYM_PATH, encoding="utf-8").read()


def symbol(sid):
    m = re.search(r'<symbol id="%s"[\s\S]*?</symbol>' % sid, SYMBOLS)
    if not m:
        raise KeyError(sid)
    return m.group(0)


DEFAULT_POS = {
    "hat-santa": (200, 40), "hat-elf": (200, 36), "antlers": (200, 20), "beard": (200, 250),
    "snow": (200, 60), "sparkle": (200, 80),
}

PALETTES = [
    dict(bg="#E7EFE4", glow="#FFF7E3", skin="#E8B892", hair="#2C2320", top="#14503C", fur="#C98A5E", fur2="#B07048"),
    dict(bg="#F5DDD5", glow="#FFF7E3", skin="#D9A47C", hair="#4A2E20", top="#C0272D", fur="#E0A87E", fur2="#C68B5F"),
    dict(bg="#E4E7F2", glow="#FFFFFF", skin="#F0C9A8", hair="#1F1A17", top="#2C3A5C", fur="#B9BEC9", fur2="#9AA0AD"),
    dict(bg="#F6E7C4", glow="#FFFFFF", skin="#C98A5E", hair="#241C19", top="#8F0B20", fur="#D9A576", fur2="#BF8556"),
    dict(bg="#EDE3D6", glow="#FFFDF8", skin="#EFC3A0", hair="#3A2B24", top="#1F6B35", fur="#8E6B4F", fur2="#75573F"),
    dict(bg="#DCE8E4", glow="#FFFFFF", skin="#B97F5F", hair="#14121A", top="#7A1F3D", fur="#6E6E78", fur2="#585862"),
    dict(bg="#F3E9F5", glow="#FFFFFF", skin="#E4B49A", hair="#5B3A66", top="#3E2C52", fur="#F0E2D2", fur2="#D6C4AE"),
    dict(bg="#FFF3D6", glow="#FFFFFF", skin="#B46B45", hair="#1B1410", top="#1F4B3A", fur="#3A3430", fur2="#2A2522"),
]


def vs(v):
    return ";".join("%s:%s" % (k, v) for k, v in v.items())


def compose(style, palette, subject="human", hat="", frame="", mirror=False, label="", name=""):
    pal = dict(palette)
    defs = symbol("avatar") if subject == "human" else symbol("cat")
    if hat:
        defs += symbol(hat)
    if frame:
        defs += symbol(frame)
    style_vars = ";".join([
        "--av-bg:" + pal["bg"],
        "--av-glow:" + pal["glow"],
        "--av-skin:" + pal["skin"],
        "--av-hair:" + pal["hair"],
        "--av-top:" + pal["top"],
        "--av-fur:" + pal["fur"],
        "--av-fur2:" + pal["fur2"],
    ])
    body = '<g style="%s"><use href="#%s" width="800" height="800"/></g>' % (
        style_vars, "avatar" if subject == "human" else "cat")
    if frame:
        body += '<use href="#%s" width="800" height="800"/>' % frame
    if hat:
        tx, ty = DEFAULT_POS.get(hat, (200, 40))
        rot = "-6" if not mirror else "6"
        inner = '<g transform="rotate(%s 200 150)"><use href="#%s" width="400" height="300"/></g>' % (rot, hat)
        if mirror:
            body += ('<g transform="translate(800 0) scale(-1 1) translate(%d %d)">%s</g>' % (tx, ty, inner))
        else:
            body += '<g transform="translate(%d %d)">%s</g>' % (tx, ty, inner)
    if name:
        body += ('<g><rect x="0" y="676" width="800" height="92" fill="#14503C"/>'
                 '<rect x="0" y="676" width="800" height="6" fill="#D9A441"/>'
                 '<text x="400" y="742" text-anchor="middle" font-family="Georgia, serif" font-size="40" '
                 'font-weight="600" fill="#FFFDF8">%s</text></g>' % name)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800" width="800" height="800" '
            'role="img" aria-label="%s"><defs>%s</defs>%s</svg>\n' % (label or style, defs, body))
