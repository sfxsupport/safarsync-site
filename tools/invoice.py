"""Build the focused Invoice page for the marketing site and the private app."""
import argparse
import html
import shutil
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'site-src' / 'invoice'
SLUG = '/invoice/'
UPDATED = '2026-12-23'

def render(target, app=False, app_url=''):
    target.mkdir(parents=True, exist_ok=True)
    for name in ('road.svg','invoice.js','invoice.css','dm-sans.woff2','FONT-LICENSE'):
        shutil.copyfile(SOURCE / name, target / name)
    # Until a public Invoice app has launched, keep trial requests manual.
    # Never use the full Travel Manager login for a ₹49 account.
    account = app or bool(app_url)
    base = '' if app else app_url.rstrip('/')
    if base and base not in ('https://app.safarsync.com', 'https://invoice.safarsync.com'):
        raise ValueError('Expected the dedicated SafarSync Invoice app origin.')
    message = quote('Hi SafarSync, I would like a 7-day trial of SafarSync Invoice (₹49/month).')
    trial = base+'/register' if account else 'https://wa.me/919414849173?text='+message
    data = {
        'mode': 'workspace' if app else 'marketing',
        'trial':html.escape(trial,quote=True),
        'account': '<a href="'+base+'/sign-in">Sign in</a>' if account else '<a href="#price">₹49/mo</a>',
        'trial_label': 'Request free trial' if account else 'Trial via WhatsApp',
        'button':'Free trial' if account else 'Request trial',
        'logo':'/assets/travel-192.png' if app else '/img/travel-manager-logo.png',
        'site_style':'' if app else '<link rel="stylesheet" media="screen" href="/extra.css">',
    }
    page = (SOURCE / 'index.html').read_text(encoding='utf-8')
    for key,value in data.items():
        page = page.replace('{{'+key+'}}', value)
    if '{{' in page:
        raise ValueError('Unfilled invoice page field')
    (target / 'index.html').write_text(page, encoding='utf-8')

if __name__=='__main__':
    import json
    parser=argparse.ArgumentParser()
    parser.add_argument('--app', action='store_true', help='Also update the app preview')
    args=parser.parse_args()
    cfg=json.loads((ROOT/'tools/site.json').read_text())
    render(ROOT/'docs/invoice',app_url=cfg.get('invoice_app_url',''))
    if args.app:
        render(ROOT/'app/public/invoice',app=True)
