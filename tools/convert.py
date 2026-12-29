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


JOBS = [("Take a booking", "Read the enquiry, ask what is missing, check cars, note it in Excel", 10, 2),
        ("Give a car and driver", "Check who is free, call the driver, tell the passenger", 6, 1),
        ("Duty slip", "Write the slip, chase km and toll, enter it later", 10, 2),
        ("GST invoice", "Add up km, toll and tax, take off the advance, make the PDF", 15, 2),
        ("Payment and khata", "Find the bills, tick them off, work out the balance", 6, 1)]

def time_section(html):
    """Replace the old '51 minutes -> 5' claim (no basis on file) with our stated estimate and link to the method page."""
    before, after = sum(j[2] for j in JOBS), sum(j[3] for j in JOBS)
    rows = ""
    for i, (n, d, b, a) in enumerate(JOBS):
        bt = " border-t border-ink-line" if i else ""
        rows += (f'<div class="flex items-center gap-4 px-5 py-4{bt}"><div class="min-w-0 flex-1"><p class="font-semibold">{n}</p><p class="truncate text-[13.5px] text-ink-mute">{d}</p></div>'
                 f'<div class="flex flex-none items-center gap-2.5 text-[14px] num"><span class="text-ink-mute line-through decoration-rose-400/70">{b} min</span>'
                 f'<span class="w-[74px] rounded-full bg-emerald-50 py-1 text-center font-semibold text-emerald-700 ring-1 ring-emerald-100">{a} min</span></div></div>')
    pat = re.compile(r'<div class="reveal mt-10 overflow-hidden rounded-2xl ring-1 ring-ink-line">.*?(?=\n\s*<p class="mt-4 text-\[12.5px\] text-ink-mute">Our estimate)', re.S)
    assert pat.search(html), "time table not found"
    html = pat.sub(lambda m: '<div class="reveal mt-10 overflow-hidden rounded-2xl ring-1 ring-ink-line">' + rows + '</div>', html, count=1)
    html = html.replace("51 minutes per trip.<br>Now about 5.", f"About {before} minutes per trip.<br>Now about {after}.")
    html = re.sub(r"The five jobs every office does for every trip, before and after [A-Za-z ]+\.", "The five jobs every office does for every trip: today, and with SafarSync. Office minutes per trip.", html)
    html = html.replace("Our estimate for a small office. We measure your own numbers with you on the demo.",
        'Our estimate for a small office, not a measurement. <a href="/time-saved/" class="underline">How we estimated it</a>. On the demo we time your own trips.')
    html = html.replace("(t*(51-5)+450+d*10)", f"(t*({before}-{after})+450+d*10)")
    return html

def process(html, name):
    html = re.sub(r'(href|src)="([^"]*)"', lambda m: f'{m.group(1)}="{fix_link(m.group(2))}"', html)
    html = re.sub(r'(srcset|data-zoom|data-src)="([^"]*)"', lambda m: f'{m.group(1)}="{fix_link(m.group(2))}"', html)
    if name == 'index':
        html = time_section(html)
        # Give operators a direct path from the audience strip to the relevant workflow.
        start = html.index('Made for every kind of travel business')
        end = html.index('</section>', start)
        links = [
            ('Taxi booking software', '/taxi-booking-software/'),
            ('Travel agency software', '/travel-agency-software/'),
            ('Taxi fleet management', '/fleet-management-software-taxi-operators/'),
            ('Digital duty slips', '/digital-duty-slip-software/'),
            ('Customer booking link', '/customer-booking-link/'),
        ]
        nav = ''.join(f'<a class="py-2 text-brand-600 hover:underline" href="{url}">{label}</a>'
                      for label, url in links)
        html = (html[:start] + 'Explore SafarSync by task</p>\n'
                '<nav aria-label="Office workflows" class="flex flex-wrap justify-center gap-x-8 gap-y-1 text-[15px] font-semibold">'
                + nav + '</nav></div>' + html[end:])
    html = re.sub(r'href="https://travel-manager\.sfxsupport\.com/welcome#demo"( rel="noopener")?', 'href="/book-demo/"', html)
    html = rebrand_text(html)
    page = newpath(name)
    html = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{DOMAIN}{page}">', html)
    html = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{DOMAIN}{page}', html)
    html = html.replace("https://sfxsupport.com/travel-manager/", DOMAIN + "/")
    html = html.replace('"i":"img/', '"i":"/img/')  # demo slides: absolute paths, the page lives at /demo/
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
