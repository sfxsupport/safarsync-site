#!/usr/bin/env python3
"""Build the SafarSync site into site/.
Order: convert.py (old pages -> clean URLs + brand) -> shared pieces (nav, footer, JSON-LD, analytics) -> new pages
(site-src/pages/*.py, each defines PAGE = {...}) -> sitemap.xml, robots.txt, CNAME, 404.html.
Run: python3 tools/build.py"""
import datetime, glob, importlib.util, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
CFG = json.load(open(os.path.join(ROOT, "tools", "site.json")))
DOMAIN = CFG["domain"]
TODAY = "2026-12-04"  # launch date; lastmod only changes when a page really changes (set PAGE["lastmod"])
AUTHOR = "Abhay Nama"
LOGO = DOMAIN + "/img/travel-manager-logo.png"
OG = DOMAIN + "/img/app/dashboard.png"


def org_node():
    return {"@type": "Organization", "@id": DOMAIN + "/#organization", "name": "SafarSync", "url": DOMAIN + "/",
            "logo": {"@type": "ImageObject", "url": LOGO}, "email": CFG["contact_email"],
            "parentOrganization": {"@type": "Organization", "name": "SFX Support", "url": "https://sfxsupport.com/"},
            "founder": {"@type": "Person", "name": AUTHOR, "url": "https://sfxsupport.com/about/"},
            "areaServed": {"@type": "Country", "name": "India"}}


def ga_snippet():
    g = CFG.get("ga4", "").strip()
    if not g:
        return ""
    return ('<script async src="https://www.googletagmanager.com/gtag/js?id=%s"></script>'
            '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments)}gtag("js",new Date());'
            'gtag("config","%s",{anonymize_ip:true});</script>' % (g, g))


def fix_ld(html):
    """Swap the Organization node in every JSON-LD block for the SafarSync one."""
    def repl(m):
        try:
            d = json.loads(m.group(2))
        except Exception:
            return m.group(0)
        g = d.get("@graph", [])
        for i, n in enumerate(g):
            if n.get("@type") == "Organization":
                g[i] = org_node()
            for k in ("publisher", "provider", "author", "manufacturer"):
                if isinstance(n.get(k), dict) and "sfxsupport.com/#organization" in json.dumps(n[k]):
                    n[k] = {"@id": DOMAIN + "/#organization"}
        return m.group(1) + json.dumps(d, ensure_ascii=False, separators=(",", ":")) + "</script>"
    return re.sub(r'(<script type="application/ld\+json"[^>]*>)(.*?)</script>', repl, html, flags=re.S)


MONEY = [("/taxi-booking-software/", "Taxi booking software"), ("/travel-agency-software/", "Travel agency software"), ("/digital-duty-slip-software/", "Digital duty slips"),
         ("/driver-app/", "Driver app"), ("/agent-vendor-driver-khata/", "Agent and vendor khata"), ("/customer-booking-link/", "Customer booking link"), ("/gst-invoicing-taxi-travel/", "GST invoicing")]
NAV_ADD = {
    '<li><a href="/features/#money" class="hover:text-ink">GST, khata & reports</a></li></ul>':
    '<li><a href="/features/#money" class="hover:text-ink">GST, khata & reports</a></li>' + "".join(f'<li><a href="{u}" class="hover:text-ink">{n}</a></li>' for u, n in MONEY) + '</ul>',
    '<a href="/help/" class="rounded-full px-3 py-1.5 transition text-ink-mute hover:text-ink">Help</a></nav>':
    '<a href="/growth/" class="rounded-full px-3 py-1.5 transition text-ink-mute hover:text-ink">Growth</a>'
    '<a href="/guides/" class="rounded-full px-3 py-1.5 transition text-ink-mute hover:text-ink">Guides</a>'
    '<a href="/help/" class="rounded-full px-3 py-1.5 transition text-ink-mute hover:text-ink">Help</a></nav>',
    '<a href="/help/" class="block rounded-xl px-3 py-2.5 text-[15px] font-medium text-ink-2 hover:bg-ink-soft">Help</a>':
    '<a href="/growth/" class="block rounded-xl px-3 py-2.5 text-[15px] font-medium text-ink-2 hover:bg-ink-soft">Growth</a>'
    '<a href="/guides/" class="block rounded-xl px-3 py-2.5 text-[15px] font-medium text-ink-2 hover:bg-ink-soft">Guides</a>'
    '<a href="/help/" class="block rounded-xl px-3 py-2.5 text-[15px] font-medium text-ink-2 hover:bg-ink-soft">Help</a>',
    '<li><a href="/#faq" class="hover:text-ink">Questions</a></li>':
    '<li><a href="/#faq" class="hover:text-ink">Questions</a></li><li><a href="/growth/" class="hover:text-ink">Growth</a></li><li><a href="/guides/" class="hover:text-ink">Guides</a></li>'
    '<li><a href="/tools/travel-quote-generator/" class="hover:text-ink">Free quote tool</a></li>'
    '<li><a href="/about/" class="hover:text-ink">About</a></li><li><a href="/privacy/" class="hover:text-ink">Privacy</a></li>',
    '<span>© 2026 <a href="https://sfxsupport.com/" class="hover:text-ink">SFX Support</a>. All rights reserved.</span>':
    '<span>© 2026 SafarSync, built by <a href="https://sfxsupport.com/about/" class="hover:text-ink" rel="noopener">SFX Support</a>. All rights reserved.</span>',
}


def shared(html, extra_head=""):
    for a, b in NAV_ADD.items():
        html = html.replace(a, b)
    html = fix_ld(html)
    if "/extra.css" not in html:
        html = html.replace('<link rel="stylesheet" href="/site.css">', '<link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/extra.css">')
    add = ga_snippet() + extra_head
    if add and "googletagmanager" not in html:
        html = html.replace("</head>", add + "</head>", 1)
    return html


def parts():
    home = open(os.path.join(OUT, "index.html"), encoding="utf-8").read()
    head = re.search(r"^(.*?<title>)", home, re.S).group(1)
    body_open = home[home.index("<body"):home.index("<main")]
    foot = home[home.index("<footer"):]
    foot = foot[:foot.index("</body>")] if "</body>" in foot else foot
    # the footer block ends with the zoom dialog + scripts of the home page: keep only footer + mobile bar
    cut = foot.index('<div id="zoom"') if '<div id="zoom"' in foot else len(foot)
    return body_open, foot[:cut]


def page_html(p, body_open, foot):
    path = p["path"]
    url = DOMAIN + path
    title, desc = p["title"], p["description"]
    og_img = p.get("image", OG)
    e = lambda s: s.replace("&", "&amp;").replace('"', "&quot;").replace("<", "&lt;")
    ld = list(p.get("ld", []))
    ld.insert(0, org_node())
    ld.append({"@type": "WebSite", "@id": DOMAIN + "/#website", "url": DOMAIN + "/", "name": "SafarSync", "publisher": {"@id": DOMAIN + "/#organization"}, "inLanguage": "en-IN"})
    crumbs = p.get("crumbs") or []
    if crumbs:
        ld.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": DOMAIN + u} for i, (n, u) in enumerate(crumbs + [(p.get("crumb_name", title), path)])]})
    graph = json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, separators=(",", ":"))
    head = f'''<!doctype html><html lang="en-IN"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#ffffff">
<link rel="icon" href="/img/travel-manager-logo.png" type="image/png"><link rel="apple-touch-icon" href="/img/travel-manager-logo.png"><link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/extra.css">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="author" content="{e(p.get("author", "SafarSync"))}">
<meta name="robots" content="{p.get("robots", "index,follow,max-snippet:-1,max-image-preview:large,max-video-preview:-1")}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{p.get("og_type", "website")}"><meta property="og:site_name" content="SafarSync"><meta property="og:locale" content="en_IN">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}"><meta property="og:image:alt" content="SafarSync dashboard for bookings, vehicles, invoices and payments">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og_img}">
<script type="application/ld+json" data-sfx-seo>{graph}</script>
{ga_snippet()}</head>
'''
    crumb_html = ""
    if crumbs:
        crumb_html = '<p class="crumbs">' + " / ".join(f'<a href="{u}">{n}</a>' for n, u in crumbs) + f" / {p.get('crumb_name', title)}</p>"
    main = f'<main id="main" class="pb-20 md:pb-0"><article class="art">{crumb_html}{p["body"]}</article></main>\n'
    html = head + body_open + main + foot + (p.get("script", "")) + "</body></html>\n"
    return html


def load_pages():
    pages = []
    for f in sorted(glob.glob(os.path.join(ROOT, "site-src", "pages", "p*.py"))):
        spec = importlib.util.spec_from_file_location(os.path.basename(f)[:-3], f)
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        for p in (m.PAGES if hasattr(m, "PAGES") else [m.PAGE]):
            p.setdefault("lastmod", TODAY)
            pages.append(p)
    return pages


def write(path, text):
    dest = os.path.join(OUT, path.strip("/"), "index.html") if path != "/" else os.path.join(OUT, "index.html")
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    open(dest, "w", encoding="utf-8").write(text)


def main():
    subprocess.run([sys.executable, os.path.join(ROOT, "tools", "convert.py")], check=True)
    shutil.copy(os.path.join(ROOT, "site-src", "extra.css"), os.path.join(OUT, "extra.css"))
    # shared pieces on converted pages
    urls = []
    for f in glob.glob(os.path.join(OUT, "**", "index.html"), recursive=True):
        h = shared(open(f, encoding="utf-8").read())
        open(f, "w", encoding="utf-8").write(h)
        rel = "/" + os.path.relpath(os.path.dirname(f), OUT).replace(".", "") + "/"
        rel = "/" if rel == "//" else rel.replace("//", "/")
        urls.append((rel, TODAY, "1.0" if rel == "/" else "0.8"))
    body_open, foot = parts()
    for p in load_pages():
        write(p["path"], page_html(p, body_open, foot))
        urls.append((p["path"], p["lastmod"], p.get("priority", "0.7")))
    # static files
    for name in ("robots.txt", "404.html", "CNAME"):
        src = os.path.join(ROOT, "site-src", name)
        if os.path.exists(src):
            shutil.copy(src, os.path.join(OUT, name))
    for name in os.listdir(os.path.join(ROOT, "site-src")):
        if name.startswith("google") and name.endswith(".html") or name == "indexnow.txt":
            shutil.copy(os.path.join(ROOT, "site-src", name), os.path.join(OUT, name))
    urls = sorted(set(urls))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    for u, lm, pr in urls:
        sm += f"  <url><loc>{DOMAIN}{u}</loc><lastmod>{lm}</lastmod></url>\n"
    open(os.path.join(OUT, "sitemap.xml"), "w").write(sm + "</urlset>\n")
    print("built", len(urls), "URLs ->", OUT)


if __name__ == "__main__":
    main()
