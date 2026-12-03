#!/usr/bin/env python3
"""One-time conversion: SFX Travel Manager marketing pages (orig/) -> SafarSync clean-URL site (site/).
Clean URLs (/features/), root-absolute assets, new brand, new canonical/og/JSON-LD. Run: python3 tools/convert.py"""
import json, os, re, shutil, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC, OUT = os.path.join(ROOT, "orig"), os.path.join(ROOT, "docs")
DOMAIN = "https://safarsync.com"
PAGES = ["index", "features", "demo", "ai"]
HELP = [f[:-5] for f in os.listdir(os.path.join(SRC, "help")) if f.endswith(".html")]

def newpath(name):  # 'features' -> 'features/', 'help/make-invoice' -> 'help/make-invoice/'
    if name == "index": return "/"
    if name == "help/index": return "/help/"
    return "/" + name + "/"

def fix_link(v):
    if v.startswith(("http", "mailto:", "tel:", "#", "data:", "//")): return v
    v2 = re.sub(r"^(\.\./)+", "", v)
    frag = ""
    if "#" in v2: v2, frag = v2.split("#", 1); frag = "#" + frag
    if v2.endswith(".html"):
        return newpath(v2[:-5]) + frag
    if v2 == "": return v
    return "/" + v2 + frag

def rebrand_text(s):
    s = s.replace("SFX Travel Manager", "SafarSync")
    s = s.replace("SFX Help", "SafarSync Help").replace("| SFX", "| SafarSync")
    return s

def process(html, name):
    html = re.sub(r'(href|src)="([^"]*)"', lambda m: f'{m.group(1)}="{fix_link(m.group(2))}"', html)
    html = re.sub(r'(srcset|data-zoom|data-src)="([^"]*)"', lambda m: f'{m.group(1)}="{fix_link(m.group(2))}"', html)
    html = rebrand_text(html)
    page = newpath(name)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{DOMAIN}{page}">', html)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{DOMAIN}{page}', html)
    html = html.replace("https://sfxsupport.com/travel-manager/", DOMAIN + "/")
    html = re.sub(r'https://sfxsupport.com/assets/images/FinalLogo.png', DOMAIN + "/img/travel-manager-logo.png", html)
    html = re.sub(r'<span class="whitespace-nowrap">SFX<span class="hidden text-ink-mute sm:inline"> Travel Manager</span></span>', '<span class="whitespace-nowrap">Safar<span class="text-brand-600">Sync</span></span>', html)
    html = re.sub(r'\bSFX\b(?! Support)', 'SafarSync', html)
    html = html.replace('content="SFX Support"', 'content="SafarSync"').replace("@id\":\"https://sfxsupport.com/#organization", "@id\":\"" + DOMAIN + "/#organization")
    return html

def main():
    if os.path.exists(OUT): shutil.rmtree(OUT)
    shutil.copytree(os.path.join(SRC, "img"), os.path.join(OUT, "img"))
    shutil.copy(os.path.join(SRC, "site.css"), os.path.join(OUT, "site.css"))
    names = PAGES + ["help/" + h for h in HELP]
    for n in names:
        h = open(os.path.join(SRC, n + ".html"), encoding="utf-8").read()
        h = process(h, n)
        dest = os.path.join(OUT, "index.html" if n == "index" else ("help/index.html" if n == "help/index" else n + "/index.html"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w", encoding="utf-8").write(h)
    print("converted", len(names), "pages")
main()
