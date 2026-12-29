#!/usr/bin/env python3
"""Site checks: internal links and assets exist, JSON-LD parses, one <h1>, title/description length, canonical, no old-brand leftovers."""
import glob, json, os, re, sys
from pathlib import Path
import xml.etree.ElementTree as ET
from demo_topics import FOCUS, TOPICS
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(ROOT, "docs")
bad = []; n = 0
def exists(p):
    p = p.split("#")[0].split("?")[0]
    if not p.startswith("/"): return True
    f = os.path.join(OUT, p.lstrip("/"))
    return os.path.isfile(f) or os.path.isfile(os.path.join(f, "index.html"))
for f in glob.glob(OUT + "/**/*.html", recursive=True):
    rel = os.path.relpath(f, OUT); h = open(f, encoding="utf-8").read(); n += 1
    if rel == "404.html": continue
    for v in re.findall(r'(?:href|src)="([^"]+)"', h):
        if v.startswith(("http", "mailto:", "tel:", "#", "data:")) or "'" in v: continue
        if not exists(v): bad.append(f"{rel}: broken {v}")
    for m in re.findall(r'<script type="application/ld\+json"[^>]*>(.*?)</script>', h, re.S):
        try: json.loads(m)
        except Exception as e: bad.append(f"{rel}: bad JSON-LD {e}")
    if len(re.findall(r"<h1[ >]", h)) != 1: bad.append(f"{rel}: {len(re.findall('<h1[ >]', h))} h1")
    t = re.search(r"<title>(.*?)</title>", h, re.S); d = re.search(r'name="description" content="([^"]*)"', h)
    if not t or len(t.group(1)) > 70: bad.append(f"{rel}: title length {len(t.group(1)) if t else 0}")
    if not d or not 70 <= len(d.group(1)) <= 170: bad.append(f"{rel}: description length {len(d.group(1)) if d else 0}")
    c = re.search(r'rel="canonical" href="([^"]*)"', h)
    if not c or not c.group(1).startswith("https://safarsync.com/"): bad.append(f"{rel}: canonical {c.group(1) if c else None}")
    if re.search(r"SFX Travel Manager|sfxsupport\.com/travel-manager/", h): bad.append(f"{rel}: old brand/url left")
    if "/extra.css" not in h: bad.append(f"{rel}: no extra.css")
# asset paths inside inline JS/JSON ("i":"/img/x.png"): must be absolute and exist (a relative one 404s on nested pages like /demo/)
for f in glob.glob(OUT + "/**/*.html", recursive=True):
    rel = os.path.relpath(f, OUT); h = open(f, encoding="utf-8").read()
    for v in set(re.findall(r'["\']((?:/)?(?:img|assets|js)/[A-Za-z0-9_./%-]+\.(?:png|jpg|jpeg|webp|svg|gif|ico))["\']', h)):
        if not v.startswith("/"): bad.append(f"{rel}: relative asset path {v} (use /{v})")
        elif not os.path.isfile(os.path.join(OUT, v.lstrip("/"))): bad.append(f"{rel}: asset missing {v}")
# Every generated landing page needs its own canonical and one sitemap entry.
domain = "https://safarsync.com"
output = Path(OUT)
locations = [node.text for node in ET.parse(output / "sitemap.xml").iterfind(".//{*}loc")]
if len(locations) != len(set(locations)):
    bad.append("sitemap.xml: duplicate entries")
expected = set()
for page in output.rglob("index.html"):
    route = "/" + page.parent.relative_to(output).as_posix().strip(".")
    if route != "/":
        route += "/"
    url = domain + route
    expected.add(url)
    html = page.read_text(encoding="utf-8")
    if re.findall(r'rel="canonical" href="([^"]+)"', html) != [url]:
        bad.append(f"{route}: expected exactly one canonical for {url}")
    if route in FOCUS:
        links = re.findall(r'href="(/book-demo/[^"]*)"', html)
        if not links or set(links) != {"/book-demo/?focus=" + FOCUS[route]}:
            bad.append(f"{route}: demo links must carry the page topic")
for url in sorted(expected.symmetric_difference(locations)):
    bad.append(f"sitemap.xml: page and sitemap disagree for {url}")
demo = (output / "book-demo/index.html").read_text(encoding="utf-8")
for key, (label, route) in TOPICS.items():
    if not exists(route) or f'<option value="{key}">{label}</option>' not in demo:
        bad.append(f"Missing demo option or landing page for {key}")

print(f"{n} pages checked, {len(bad)} problems")
for b in bad[:60]: print(" ", b)
sys.exit(1 if bad else 0)
