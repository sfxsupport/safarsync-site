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
