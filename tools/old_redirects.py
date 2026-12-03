#!/usr/bin/env python3
"""Point the old sfxsupport.com/travel-manager/ pages at safarsync.com. Run ONLY after safarsync.com is live and returns 200.
  python3 tools/old_redirects.py ~/sfx-site/travel-manager          (dry run prints the plan)
  python3 tools/old_redirects.py ~/sfx-site/travel-manager --apply
GitHub Pages has no 301, so each old page gets: canonical -> new URL, og:url -> new URL, a 0-second meta refresh and a JS replace
(Google treats an instant meta refresh as a redirect), plus a visible link for people without scripts. Old files stay in place."""
import os, re, sys, urllib.request
DOMAIN = "https://safarsync.com"
def newurl(rel):  # rel like 'index.html', 'features.html', 'help/make-invoice.html'
    if rel in ("index.html",): return DOMAIN + "/"
    if rel == "help/index.html": return DOMAIN + "/help/"
    return DOMAIN + "/" + rel[:-5] + "/"
def main():
    root = sys.argv[1]; apply = "--apply" in sys.argv; todo = []
    for d, _, fs in os.walk(root):
        for f in fs:
            if f.endswith(".html"):
                rel = os.path.relpath(os.path.join(d, f), root); todo.append(rel)
    for rel in sorted(todo):
        url = newurl(rel)
        if apply or "--check" in sys.argv:
            code = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"}), timeout=20).status
            assert code == 200, f"{url} -> {code}: new site not live for this page"
        print(("APPLY " if apply else "plan  ") + rel + " -> " + url)
        if not apply: continue
        p = os.path.join(root, rel); h = open(p, encoding="utf-8").read()
        if "data-moved" in h: continue
        h = re.sub(r'<link rel="canonical" href="[^"]*">', f'<link rel="canonical" href="{url}">', h)
        h = re.sub(r'(<meta property="og:url" content=")[^"]*', rf'\g<1>{url}', h)
        add = (f'<meta http-equiv="refresh" content="0;url={url}" data-moved><script>location.replace("{url}"+location.hash)</script>')
        h = h.replace("</title>", "</title>" + add, 1)
        h = h.replace("<body>", f'<body><p style="padding:1rem;font:16px sans-serif">SafarSync has moved to <a href="{url}">{url}</a>.</p>', 1)
        open(p, "w", encoding="utf-8").write(h)
main()
