"""Build the focused Invoice page for the marketing site and the private app."""
import argparse
import html
import shutil
import invoice_library as library
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'site-src' / 'invoice'
SLUG = '/invoice/'
UPDATED = '2026-12-23'

def render(target, app=False, app_url=''):
    target.mkdir(parents=True, exist_ok=True)
    for name in ('road.svg','invoice.js','invoice.css','library.js','library.css','dm-sans.woff2','FONT-LICENSE'):
        shutil.copyfile(SOURCE / name, target / name)
    # Until a public Invoice app has launched, keep trial requests manual.
    # Never use the full Travel Manager login for a ₹499 account.
    account = app or bool(app_url)
    base = '' if app else app_url.rstrip('/')
    if base and base not in ('https://app.safarsync.com', 'https://invoice.safarsync.com'):
        raise ValueError('Expected the dedicated SafarSync Invoice app origin.')
    message = quote('Hi SafarSync, I would like a 7-day trial of SafarSync Invoice (₹499/month).')
    trial = base+'/register' if account else 'https://wa.me/919414849173?text='+message
    data = {
        'discover':library.cards(['templates','tools','help']),
        'mode': 'workspace' if app else 'marketing',
        'trial':html.escape(trial,quote=True),
        'account': '<a href="'+base+'/sign-in">Sign in</a>' if account else '<a href="/invoice/pricing/">₹499/mo</a>',
        'trial_label': 'Request free trial' if account else 'Trial via WhatsApp',
        'button':'Free trial' if account else 'Request trial',
        'logo':'/assets/travel-192.png' if app else '/img/travel-manager-logo.png',
        'site_style':'' if app else '<link rel="stylesheet" media="screen" href="/extra.css">',
    }
    template = (SOURCE / 'index.html').read_text(encoding='utf-8')
    write_page(template, data, target)
    for slug in library.PAGES:
        directory = target / slug
        directory.mkdir(exist_ok=True)
        write_page(library.render_page(template,slug),data,directory)

def write_page(page,data,target):
    for key,value in data.items():
        page = page.replace('{{'+key+'}}', value)
    if '{{' in page:
        raise ValueError('Unfilled invoice page field')
    (target / 'index.html').write_text(page, encoding='utf-8')

def urls():
    return [SLUG] + [library.link(slug) for slug in sorted(library.PAGES)]

def update_sitemap(path):
    import xml.etree.ElementTree as ET
    ns = 'http://www.sitemaps.org/schemas/sitemap/0.9'
    existing = {entry.findtext('{%s}loc'%ns):entry.findtext('{%s}lastmod'%ns) for entry in ET.parse(path).getroot()}
    existing.update({'https://safarsync.com'+url:UPDATED for url in urls()})
    xml = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="'+ns+'">\n'
    for url,day in sorted(existing.items()):
        xml += f"  <url><loc>{html.escape(url)}</loc><lastmod>{day}</lastmod></url>\n"
    path.write_text(xml+'</urlset>\n',encoding='utf-8')

if __name__=='__main__':
    import json
    parser=argparse.ArgumentParser()
    parser.add_argument('--app', action='store_true', help='Also update the app preview')
    args=parser.parse_args()
    cfg=json.loads((ROOT/'tools/site.json').read_text())
    render(ROOT/'docs/invoice',app_url=cfg.get('invoice_app_url',''))
    update_sitemap(ROOT/'docs/sitemap.xml')
    if args.app:
        render(ROOT/'app/public/invoice',app=True)
