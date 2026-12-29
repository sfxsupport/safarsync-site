#!/usr/bin/env python3
"""Build the SafarSync site into site/.
Order: convert.py (old pages -> clean URLs + brand) -> shared pieces (nav, footer, JSON-LD, analytics) -> new pages
(site-src/pages/*.py, each defines PAGE = {...}) -> sitemap.xml, robots.txt, CNAME, 404.html.
Run: python3 tools/build.py"""
import invoice
from demo_topics import tailor_demo
import datetime, glob, importlib.util, json, os, re, shutil, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "docs")
CFG = json.load(open(os.path.join(ROOT, "tools", "site.json")))
DOMAIN = CFG["domain"]
TODAY = "2026-12-04"  # launch date; lastmod only changes when a page really changes (set PAGE["lastmod"])
AUTHOR = "Abhay Nama"
LOGO = DOMAIN + "/img/travel-manager-logo.png"
OG = DOMAIN + "/img/app/dashboard.png"
WA_NUM, CALL_NUM = "919414849173", "917611896026"
WA_SHOW, CALL_SHOW = "+91-9414849173", "+91-7611896026"
WA = "https://wa.me/%s?text=Hi%%20SafarSync%%2C%%20I%%20would%%20like%%20to%%20know%%20more." % WA_NUM
TEL = "tel:+" + CALL_NUM
ICON_WA = '<svg viewBox="0 0 24 24" width="18" height="18" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.2 14.2c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .2-3.3-.7-2.8-1.1-4.6-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 1.9c.1.2.1.4 0 .5l-.4.6c-.1.2-.3.3-.1.6.2.3.8 1.3 1.7 2.1 1.1 1 2 1.3 2.3 1.4.3.1.4.1.6-.1l.8-1c.2-.2.4-.2.6-.1l1.8.9c.3.1.4.2.5.3.1.2.1.8-.1 1.4z"/></svg>'
ICON_CALL = '<svg viewBox="0 0 24 24" width="18" height="18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8.1 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>'
HEAD_CTA = ('<a href="%s" class="hc wa" data-ct="whatsapp" aria-label="Chat on WhatsApp %s" rel="noopener">%s<span class="t">WhatsApp</span></a>'
            '<a href="%s" class="hc call" data-ct="call" aria-label="Call %s">%s<span class="t">Call</span></a>') % (WA, WA_SHOW, ICON_WA, TEL, CALL_SHOW, ICON_CALL)
MBAR_CTA = ('<div class="mb"><a href="%s" class="mb-wa" data-ct="whatsapp" rel="noopener">%s WhatsApp</a><a href="%s" class="mb-call" data-ct="call">%s Call</a>'
            '<a href="/book-demo/" class="mb-demo">Book demo</a></div>') % (WA, ICON_WA, TEL, ICON_CALL)
CTA_LINE = ('<p class="cta-contact">Prefer to talk? <a href="%s" data-ct="whatsapp" rel="noopener">WhatsApp %s</a> or <a href="%s" data-ct="call">call %s</a>.</p>') % (WA, WA_SHOW, TEL, CALL_SHOW)
TRACK_JS = ('<script>document.addEventListener("click",function(e){var a=e.target.closest&&e.target.closest("a[data-ct]");if(!a||typeof gtag!=="function")return;'
            'gtag("event","contact_click",{method:a.getAttribute("data-ct"),page_path:location.pathname});});'
            # keep campaign ids for the session, so they survive the click from a landing page to /book-demo/
            '(function(){try{var p=new URLSearchParams(location.search),o=JSON.parse(sessionStorage.getItem("ss_attr")||"{}"),c=0;'
            '["utm_source","utm_medium","utm_campaign","utm_term","utm_content","gclid"].forEach(function(n){var v=p.get(n);if(v){o[n]=v.slice(0,150);c=1}});'
            'if(c)sessionStorage.setItem("ss_attr",JSON.stringify(o))}catch(e){}})();</script>')


def org_node():
    return {"@type": "Organization", "@id": DOMAIN + "/#organization", "name": "SafarSync", "url": DOMAIN + "/",
            "logo": {"@type": "ImageObject", "url": LOGO}, "email": CFG["contact_email"], "contactPoint": [{"@type": "ContactPoint", "telephone": "+" + CALL_NUM[:2] + "-" + CALL_NUM[2:], "contactType": "sales", "areaServed": "IN", "availableLanguage": ["en", "hi"]}],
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


MONEY = [("/taxi-booking-software/", "Taxi booking software"), ("/travel-agency-software/", "Travel agency software"), ("/fleet-management-software-taxi-operators/", "Taxi fleet management"), ("/vehicle-document-expiry-reminders/", "Vehicle document reminders"), ("/digital-duty-slip-software/", "Digital duty slips"),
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
    if "hc wa" not in html:
        html = html.replace('<a href="/book-demo/" class="btn-dark hidden h-10 px-4 text-[14.5px] md:inline-flex">Book a free demo</a>', HEAD_CTA + '<a href="/book-demo/" class="btn-dark hidden h-10 px-4 text-[14.5px] md:inline-flex">Book a free demo</a>', 1)
        html = html.replace('<a href="/book-demo/" class="btn-dark w-full">Book a free demo</a></div>', MBAR_CTA + '</div>', 1)
        html = html.replace('<li><a href="/about/" class="hover:text-ink">About</a></li>', '<li><a href="%s" class="hover:text-ink" data-ct="whatsapp" rel="noopener">WhatsApp %s</a></li><li><a href="%s" class="hover:text-ink" data-ct="call">Call %s</a></li><li><a href="/about/" class="hover:text-ink">About</a></li>' % (WA, WA_SHOW, TEL, CALL_SHOW), 1)
    if "cta-contact" not in html:
        html = re.sub(r'(<div class="cta">(?:(?!</div>).)*?)(</div>)', lambda m: m.group(1) + CTA_LINE + m.group(2), html, flags=re.S)
    if "/extra.css" not in html:
        html = html.replace('<link rel="stylesheet" href="/site.css">', '<link rel="stylesheet" href="/site.css"><link rel="stylesheet" href="/extra.css">')
    add = ga_snippet() + TRACK_JS + extra_head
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
{ga_snippet()}{TRACK_JS}</head>
'''
    crumb_html = ""
    if crumbs:
        crumb_html = '<p class="crumbs">' + " / ".join(f'<a href="{u}">{n}</a>' for n, u in crumbs) + f" / {p.get('crumb_name', title)}</p>"
    main = f'<main id="main" class="pb-20 md:pb-0"><article class="art">{crumb_html}{p["body"]}</article></main>\n'
    html = head + body_open + main + foot + (p.get("script", "")) + "</body></html>\n"
    html = re.sub(r'(<div class="cta">(?:(?!</div>).)*?)(</div>)', lambda m: m.group(1) + CTA_LINE + m.group(2), html, flags=re.S) if "cta-contact" not in html else html
    return tailor_demo(html, path)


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
        urls.append((rel, "2026-12-29" if rel == "/" else TODAY, "1.0" if rel == "/" else "0.8"))
    body_open, foot = parts()
    for p in load_pages():
        write(p["path"], page_html(p, body_open, foot))
        urls.append((p["path"], p["lastmod"], p.get("priority", "0.7")))
    invoice.render(invoice.ROOT / "docs" / "invoice", app_url=CFG.get("invoice_app_url", ""))
    urls.extend((url, invoice.UPDATED, "0.9") for url in invoice.urls())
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
