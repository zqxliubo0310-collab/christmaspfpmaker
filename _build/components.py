# -*- coding: utf-8 -*-
"""Shared shell + building blocks for christmaspfpmaker.com.

Pages are small Python modules in _build/content_*.py exposing PAGES = [dict, ...].
"""
import html
import json
import os

DOMAIN = "https://christmaspfpmaker.vercel.app"   # swap to https://christmaspfpmaker.com once the domain is bound
TODAY = "10 December 2026"
LASTMOD = "2026-12-10"

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

NAV = [
    ("/christmas-pfp/", "Ideas"),
    ("/matching-christmas-pfp/", "Matching"),
    ("/santa-hat-png/", "Free PNGs"),
    ("/ai-christmas-photo-generator/", "AI photos"),
    ("/faq/", "FAQ"),
]

_R = {}


def esc(t):
    return html.escape(str(t), quote=True)


def _read(rel):
    if rel not in _R:
        with open(os.path.join(ROOT, rel), encoding="utf-8") as fh:
            _R[rel] = fh.read()
    return _R[rel]


def symbols():
    svg = _read("_build/symbols.svg")
    return svg.replace("<svg ", '<svg id="symbols" ', 1)


def head(title, desc, canon, extra="", og="/assets/img/og.png"):
    og_url = og if og.startswith("http") else DOMAIN + og
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#FBF6EC">
<meta property="og:type" content="website">
<meta property="og:site_name" content="christmaspfpmaker">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{og_url}">
<link rel="icon" href="/assets/favicon.png" type="image/png">
<link rel="apple-touch-icon" href="/assets/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,900;1,9..144,600&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/style.css">
{extra}
</head>
<body>
{header()}
{_body_open()}"""


def _body_open():
    return ""


def header(active="/"):
    links = []
    for href, label in NAV:
        on = ' class="on"' if href == active else ""
        links.append(f'<li><a href="{href}"{on}>{esc(label)}</a></li>')
    return f"""<header class="head">
  <div class="wrap nav">
    <a class="brand" href="/">christmas<span>pfp</span><i></i></a>
    <ul>{''.join(links)}</ul>
    <a class="pill" href="/#maker" style="text-decoration:none">Open maker</a>
  </div>
</header>"""


def footer():
    return f"""<footer>
  <div class="wrap foot">
    <div>
      <a class="brand" href="/" style="font-size:19px">christmas<span>pfp</span></a>
      <p style="margin-top:8px;max-width:34ch">A free Christmas profile picture maker. No sign-up, no watermark,
      and your photo never leaves your device.</p>
    </div>
    <div>
      <a href="/christmas-pfp/">Ideas</a><a href="/matching-christmas-pfp/">Matching</a><a href="/santa-hat-png/">Free PNGs</a><a href="/faq/">FAQ</a>
      <p style="margin-top:8px"><a href="/christmas-pfp-for-discord/">Discord</a><a href="/christmas-pfp-with-name/">With a name</a><a href="/ai-christmas-photo-generator/">AI photos</a><a href="/privacy/">Privacy</a></p>
      <p style="margin-top:8px">&copy; {TODAY[:4]} christmaspfpmaker &middot; Independent, not affiliated with Google,
      Discord, TikTok or Instagram.</p>
    </div>
  </div>
</footer>
<script src="/assets/maker.js" defer></script>
</body>
</html>"""


def page(path, title, desc, body, *, active=None, schema=None, extra_head="", images=None):
    canon = DOMAIN + path
    schemas = []
    if schema:
        schemas = schema if isinstance(schema, list) else [schema]
    for s in schemas:
        extra_head += ('\n<script type="application/ld+json">' +
                       json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "</script>")
    active = active or path
    doc = head(title, desc, canon, extra_head)
    # header is generated with the active page
    doc = doc.replace(header(), header(active), 1)
    return doc + "\n<main>\n" + symbols() + body + "\n</main>\n" + footer()


# ---------------------------------------------------------------- maker
def _canvas(cid):
    return f"""<svg id="{cid}" class="compose" viewBox="0 0 800 800" xmlns="http://www.w3.org/2000/svg">
  <g class="photo-layer">
    <image class="photo" x="0" y="0" width="800" height="800" preserveAspectRatio="xMidYMid slice" style="display:none"/>
    <g class="fake"><use href="#avatar" width="800" height="800"/></g>
  </g>
  <g class="frame-layer"></g>
  <g class="sticker-layer" style="cursor:grab">
    <g class="sticker-inner"><use class="sticker-use" href="#hat-santa" width="400" height="300"/></g>
  </g>
  <g class="ribbon-layer" style="display:none">
    <rect x="0" y="676" width="800" height="92" fill="#14503C"/>
    <rect x="0" y="676" width="800" height="6" fill="#D9A441"/>
    <text class="ribbon-text" x="400" y="742" text-anchor="middle" font-family="Fraunces, Georgia, serif" font-size="42" font-weight="600" fill="#FFFDF8">Merry Christmas</text>
  </g>
</svg>"""


def maker(compact=False):
    cls = "maker compact" if compact else "maker"
    return f"""<div class="maker-wrap" id="maker">
  <div class="{cls}" id="makerCard">
    <div class="stagewrap show-ring" id="stagewrap">
      <div class="stage">
        <div class="safe-ring"></div>
        <span class="sample-tag">sample illustration</span>
        {_canvas("canvas")}
        <span class="drag-hint">drag the hat to fit</span>
      </div>
      <div class="pair-side">
        <div class="stage">
          <div class="safe-ring"></div>
          <span class="sample-tag">sample illustration</span>
          {_canvas("canvas2")}
        </div>
      </div>
      <div class="stage-tools">
        <button type="button" id="tRing" title="Toggle the circle safe area">&#9678;</button>
        <button type="button" id="tReset" title="Reset the sticker">&#8634;</button>
      </div>
    </div>
    <div class="panel">
      <h2>Make it yours</h2>
      <label class="upload" for="file">
        <svg width="18" height="18"><use href="#icon-upload"/></svg>
        <span id="upload-label">Upload a photo</span>
        <input type="file" id="file" accept="image/*">
      </label>
      <div class="photo-tabs" id="photoTabs">
        <button type="button" class="on" data-photo="1">Photo 1</button>
        <button type="button" data-photo="2">Photo 2</button>
      </div>
      <label class="pair-toggle"><input type="checkbox" id="pairMode"> Matching pair mode</label>
      <div class="tabs" role="tablist" aria-label="Sticker categories">
        <button class="tab on" data-tab="hats" role="tab" aria-selected="true">Hats</button>
        <button class="tab" data-tab="frames" role="tab" aria-selected="false">Frames</button>
        <button class="tab" data-tab="extras" role="tab" aria-selected="false">Extras</button>
      </div>
      <div class="opts" id="opts"></div>
      <div class="slider"><label for="scale">Size</label><output id="scaleOut">100%</output>
        <input type="range" id="scale" min="50" max="180" value="100"></div>
      <div class="slider"><label for="rot">Tilt</label><output id="rotOut">0&deg;</output>
        <input type="range" id="rot" min="-30" max="30" value="0"></div>
      <div class="field">
        <label for="name">Name or message (optional)</label>
        <div class="row">
          <input type="text" id="name" maxlength="24" placeholder="Merry Christmas">
          <label class="check"><input type="checkbox" id="useName"> Show</label>
        </div>
      </div>
      <div class="plat">
        <div class="circle" id="circlePreview" aria-hidden="true"></div>
        <div class="txt"><b>Circle preview</b>This is what the platform crops to.
          <div class="presets">
            <button type="button" class="on">Discord</button>
            <button type="button">Instagram</button>
            <button type="button">TikTok</button>
          </div>
        </div>
      </div>
      <div class="dl">
        <button class="btn btn-primary" id="dlPfp" type="button">
          <svg width="16" height="16"><use href="#icon-download"/></svg> Download PFP &middot; 1024px</button>
        <div class="btn-row" style="grid-template-columns:1fr">
          <button class="btn btn-ghost" id="dlHat" type="button">Download the hat as a transparent PNG</button>
        </div>
        <p class="note">Free, no account, no watermark. Photos are processed in your browser and never uploaded.</p>
      </div>
    </div>
  </div>
</div>"""


# ---------------------------------------------------------------- blocks
def faq(items):
    inner = "".join(f'<details><summary>{esc(q)}</summary><div class="a">{a}</div></details>' for q, a in items)
    schema = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q,
                              "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in items]}
    return f'<div class="faq">{inner}</div>', schema


def _strip(text):
    import re
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def examples(items):
    """items: list of (src, title, alt)"""
    out = []
    for src, title, alt in items:
        out.append(f'<figure class="example"><img src="{src}" alt="{esc(alt)}" width="800" height="800" loading="lazy">'
                   f'<figcaption><b>{esc(title)}</b><span>free</span></figcaption></figure>')
    return '<div class="examples">' + "".join(out) + "</div>"


def deep(style, label="Use this look", cls="btn btn-primary"):
    return f'<a class="{cls}" href="/?style={style}#maker">{esc(label)}</a>'


def table(headers, rows, num_cols=()):
    head = "".join(f'<th class="num">{h}</th>' if i in num_cols else f"<th>{h}</th>" for i, h in enumerate(headers))
    body = ""
    for row in rows:
        cells = "".join(f'<td class="num">{c}</td>' if i in num_cols else f"<td>{c}</td>" for i, c in enumerate(row))
        body += f"<tr>{cells}</tr>"
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


def band(title, text, label, href):
    return f"""<div class="band">
  <div><h2>{title}</h2><p>{text}</p></div>
  <a class="btn" href="{href}">{esc(label)}</a>
</div>"""


def page_hero(kicker, h1, lede, meta=()):
    tags = "".join(f'<span class="tag">{esc(m)}</span>' for m in meta)
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="kicker">{esc(kicker)}</p>
    <h1>{h1}</h1>
    <p class="lede">{lede}</p>
    {"<div class=meta>" + tags + "</div>" if meta else ""}
  </div>
</section>"""


def crumb(trail):
    parts = []
    for i, (label, href) in enumerate(trail):
        if i:
            parts.append("<span>/</span>")
        parts.append(f'<a href="{href}">{esc(label)}</a>' if href else f"<b>{esc(label)}</b>")
    return f'<nav class="crumb"><div class="wrap">{"".join(parts)}</div></nav>'


def article_schema(headline, desc, path):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline,
            "description": desc, "datePublished": LASTMOD, "dateModified": LASTMOD,
            "author": {"@type": "Organization", "name": "christmaspfpmaker"},
            "publisher": {"@type": "Organization", "name": "christmaspfpmaker"},
            "mainEntityOfPage": DOMAIN + path}


def app_schema(path):
    return {"@context": "https://schema.org", "@type": "SoftwareApplication",
            "name": "Christmas PFP Maker", "applicationCategory": "DesignApplication",
            "operatingSystem": "Any (browser)", "url": DOMAIN + path,
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "description": "Free browser tool that adds Santa hats, antlers, wreaths and snow to your photo "
                           "and exports a 1024px Christmas profile picture."}
