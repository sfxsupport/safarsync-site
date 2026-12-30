# SafarSync marketing site (safarsync.com)

Static site for SafarSync, cloud software for Indian taxi operators and travel agencies. Served by GitHub Pages from `docs/`.

- `orig/`   : the original SFX Travel Manager pages this site was converted from (kept so the build is reproducible)
- `site-src/`: new pages (`pages/p*.py`), `extra.css`, `robots.txt`, `404.html`, `CNAME`
- `tools/build.py`: builds `docs/` (clean URLs, brand, schema, sitemap, analytics hook). `tools/check.py`: links, JSON-LD, titles, canonicals
- `tools/site.json`: domain, GA4 measurement id (empty until set), app and demo URLs

```
python3 tools/build.py && python3 tools/check.py
```

Rules: no invented numbers or customers, no near-duplicate city pages (Google doorway policy), tax rates are never stated, only linked to the official source.

## Invoice landing page

The focused ₹499 product page has its own route at `/invoice/`. Edit `site-src/invoice` and run `python3 tools/invoice.py --app` to refresh both the static site and the separate app preview. Run `python3 tools/check.py` after changes. The standard site build also generates this page and its sitemap entry.

While `invoice_app_url` in `tools/site.json` is empty, the static site links to a prefilled WhatsApp trial request using the existing SafarSync sales contact. Once the dedicated Invoice service is publicly available, set the value to its verified HTTPS origin and rebuild. The in-app copy always links to its own registration and respects the current onboarding mode. The full service retains its existing login.
