# -*- coding: utf-8 -*-
"""Static site builder for christmaspfpmaker.com.

Run from the project root:  python _build/build.py
"""
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import components as C  # noqa: E402


def load_modules():
    mods = []
    for path in sorted(glob.glob(os.path.join(HERE, "content_*.py"))):
        name = os.path.basename(path)[:-3]
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if not hasattr(mod, "PAGES"):
            print("  ! %s has no PAGES" % name)
            continue
        mods.append((name, mod))
    return mods


def out_path(path):
    if path == "/":
        return os.path.join(ROOT, "index.html")
    if path.endswith("/"):
        return os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")
    return os.path.join(ROOT, path.lstrip("/").replace("/", os.sep))


def write_page(p):
    out = out_path(p["path"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = C.page(p["path"], p["title"], p["desc"], p["body"],
                 active=p.get("active", p["path"]), schema=p.get("schema"),
                 extra_head=p.get("extra_head", ""))
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)
    return out


def build_sitemap(pages):
    chunks = []
    for p in pages:
        imgs = list(p.get("images", []))
        imgs += re.findall(r'<img[^>]+src="(/assets/[^"]+\.(?:png|jpg|jpeg|webp))"', p["body"])
        seen = []
        for img in imgs:
            if img not in seen:
                seen.append(img)
        imgs = seen
        img_xml = ""
        for img in imgs:
            loc = img if img.startswith("http") else C.DOMAIN + img
            img_xml += "\n    <image:image><image:loc>%s</image:loc></image:image>" % loc
        chunks.append(
            "  <url>\n    <loc>%s</loc>%s\n    <lastmod>%s</lastmod>\n"
            "    <changefreq>%s</changefreq>\n    <priority>%s</priority>\n  </url>"
            % (C.DOMAIN + p["path"], img_xml, p.get("lastmod", C.LASTMOD),
               p.get("changefreq", "weekly"), p.get("priority", "0.7")))
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
           '        xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n'
           + "\n".join(chunks) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(xml)
    return len(pages)


def build_robots():
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % C.DOMAIN)


def build_404():
    body = """<section class="err">
  <div>
    <p class="code">404</p>
    <h1>Melted.</h1>
    <p style="color:var(--muted);max-width:40ch;margin:0 auto 22px">This page doesn't exist. Head back to the
    maker and give your photo a hat instead.</p>
    <p><a class="btn btn-primary" href="/#maker">Open the maker</a></p>
  </div>
</section>"""
    doc = C.page("/404.html", "Page not found — christmaspfpmaker",
                 "Page not found.", body, extra_head='<meta name="robots" content="noindex">')
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(doc)


def html_files():
    out = []
    for dirpath, _dirs, files in os.walk(ROOT):
        if any(x in dirpath for x in ("_build", "_dev", ".chrome")):
            continue
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.join(dirpath, f))
    return out


def resolve(hf, href):
    target = href.split("?")[0].split("#")[0]
    if target.startswith("/"):
        full = os.path.join(ROOT, target.lstrip("/").replace("/", os.sep))
    else:
        full = os.path.join(os.path.dirname(hf), target.replace("/", os.sep))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


def check_links():
    problems = []
    for hf in html_files():
        doc = open(hf, encoding="utf-8").read()
        for href in re.findall(r'href="([^"]+)"', doc):
            if href.startswith(("http://", "https://", "mailto:", "#", "data:")):
                continue
            full = resolve(hf, href)
            if not os.path.exists(full) and not os.path.exists(full + ".html"):
                problems.append("%s -> %s" % (os.path.relpath(hf, ROOT), href))
        for src in re.findall(r'src="([^"]+)"', doc):
            if src.startswith(("http://", "https://", "data:")):
                continue
            full = resolve(hf, src)
            if not os.path.exists(full):
                problems.append("%s img -> %s" % (os.path.relpath(hf, ROOT), src))
    return problems


def check_anchors():
    problems = []
    for hf in html_files():
        doc = open(hf, encoding="utf-8").read()
        for href in re.findall(r'href="([^"#]+#[^"]+)"', doc):
            if href.startswith(("http://", "https://")):
                continue
            target = resolve(hf, href)
            frag = href.split("#", 1)[1]
            if not os.path.exists(target):
                continue
            if frag and ('id="%s"' % frag) not in open(target, encoding="utf-8").read():
                problems.append("%s -> %s (no id)" % (os.path.relpath(hf, ROOT), href))
    return problems


def meta_warnings(pages):
    issues = []
    for p in pages:
        if len(p["title"]) > 68:
            issues.append("title %d chars: %s" % (len(p["title"]), p["path"]))
        if not (50 <= len(p["desc"]) <= 165):
            issues.append("desc %d chars: %s" % (len(p["desc"]), p["path"]))
    return issues


def main():
    print("building christmaspfpmaker")
    pages = []
    for name, mod in load_modules():
        pages.extend(mod.PAGES)
        print("  + %s: %d" % (name, len(mod.PAGES)))
    seen = set()
    for p in pages:
        assert p["path"] not in seen, "duplicate path " + p["path"]
        seen.add(p["path"])
    pages.sort(key=lambda p: (p["path"].count("/"), p["path"]))
    for p in pages:
        write_page(p)
    print("  pages: %d" % len(pages))
    print("  sitemap: %d urls" % build_sitemap(pages))
    build_robots()
    build_404()

    problems = check_links()
    if problems:
        print("\n  BROKEN LINKS/IMAGES:")
        for pr in problems:
            print("   -", pr)
    else:
        print("  links: ok")
    anchors = check_anchors()
    if anchors:
        print("\n  BROKEN ANCHORS:")
        for pr in anchors:
            print("   -", pr)
    else:
        print("  anchors: ok")
    warns = meta_warnings(pages)
    if warns:
        print("\n  META WARNINGS:")
        for w in warns:
            print("   -", w)
    print("done.")


if __name__ == "__main__":
    main()
