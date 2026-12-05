#!/usr/bin/env python3
"""Markdown posts -> SafarSync page dicts (used by site-src/pages/p10_posts.py).

A post is posts/<slug>.md:

    ---
    title: SEO title (<= 60 chars, " | SafarSync" is added)
    description: 70-160 chars
    headline: H1
    path: /growth/<slug>/
    date: 2026-12-06
    status: draft | live          (draft posts are never built)
    section: Growth | Money | Operations
    answer: 40-70 word direct answer shown in a box under the H1
    ---
    body in a small Markdown subset (## ### - 1. **bold** [text](url) | tables | > callout)

    ## FAQ
    Q: question?
    A: answer.

    ## Sources
    - Title | https://official.url

Raw HTML is not allowed (the checker rejects it), so a draft can never inject markup.
"""
import glob, html, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = "https://safarsync.com"
AU = "Abhay Nama"
CTA = ('<div class="cta"><h2>Bookings aa gayi? Ab unhe sambhalna aasaan banao.</h2><p>SafarSync keeps bookings, duty slips, GST invoices and khata in one place, '
       'so more enquiries do not mean more chaos. See it on your own trips in a free 20-minute demo.</p><a class="btn btn-lg" href="/book-demo/">Book a free demo</a></div>')
NOTE = ('<div class="callout"><p>We do not promise rankings, leads or bookings. Platform rules and features change, so check the official page linked here before you act.</p></div>')


def split(text):
    m = re.match(r"---\n(.*?)\n---\n(.*)", text, re.S)
    if not m:
        raise ValueError("no front matter")
    fm = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fm[k.strip()] = v.strip().strip('"')
    return fm, m.group(2).strip()


def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    def link(m):
        u = m.group(2)
        ext = u.startswith("http")
        return f'<a href="{u}"' + (' rel="noopener"' if ext else "") + f">{m.group(1)}</a>"
    return re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, s)


def md(body):
    out, lines, i = [], body.splitlines(), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln:
            i += 1; continue
        if ln.startswith("### "):
            out.append(f"<h3>{inline(ln[4:])}</h3>"); i += 1
        elif ln.startswith("## "):
            out.append(f"<h2>{inline(ln[3:])}</h2>"); i += 1
        elif ln.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith("> "):
                buf.append(lines[i][2:]); i += 1
            out.append(f'<div class="callout"><p>{inline(" ".join(buf))}</p></div>')
        elif re.match(r"[-*] ", ln):
            items = []
            while i < len(lines) and re.match(r"[-*] ", lines[i]):
                items.append(inline(lines[i][2:])); i += 1
            out.append("<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>")
        elif re.match(r"\d+\. ", ln):
            items = []
            while i < len(lines) and re.match(r"\d+\. ", lines[i]):
                items.append(inline(re.sub(r"^\d+\. ", "", lines[i]))); i += 1
            out.append("<ol>" + "".join(f"<li>{x}</li>" for x in items) + "</ol>")
        elif ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")]); i += 1
            rows = [r for r in rows if not all(re.fullmatch(r":?-{2,}:?", c) for c in r)]
            t = "<div class=\"tblwrap\"><table><tr>" + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr>"
            for r in rows[1:]:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</table></div>")
        else:
            buf = []
            while i < len(lines) and lines[i].strip() and not re.match(r"(#|> |[-*] |\d+\. |\|)", lines[i]):
                buf.append(lines[i].strip()); i += 1
            out.append(f"<p>{inline(' '.join(buf))}</p>")
    return "".join(out)


def parse(path):
    fm, body = split(open(path, encoding="utf-8").read())
    faq, srcs = [], []
    m = re.search(r"\n## Sources\n(.*)\Z", "\n" + body, re.S)
    if m:
        for ln in m.group(1).splitlines():
            if ln.startswith("- ") and "|" in ln:
                t, u = ln[2:].rsplit("|", 1)
                srcs.append((t.strip(), u.strip()))
        body = body[: len(body) - len(m.group(0)) + 1].rstrip()
    m = re.search(r"\n## FAQ\n(.*)\Z", "\n" + body, re.S)
    if m:
        for q, a in re.findall(r"^Q:\s*(.+?)\nA:\s*(.+?)(?=\nQ:|\Z)", m.group(1).strip(), re.S | re.M):
            faq.append((q.strip(), " ".join(a.split())))
        body = body[: len(body) - len(m.group(0)) + 1].rstrip()
    return fm, body, faq, srcs


def page(path):
    fm, body, faq, srcs = parse(path)
    p, date = fm["path"], fm["date"]
    sec = fm.get("section", "Growth")
    sec_path = {"Growth": "/growth/", "Money": "/guides/", "Operations": "/guides/"}.get(sec, "/growth/")
    h = fm["headline"]
    ld = [{"@type": "Article", "@id": D + p + "#article", "headline": h, "description": fm["description"], "url": D + p,
           "datePublished": date, "dateModified": fm.get("modified", date), "inLanguage": "en-IN",
           "author": {"@type": "Person", "name": AU, "url": "https://sfxsupport.com/about/"},
           "publisher": {"@id": D + "/#organization"}, "mainEntityOfPage": D + p}]
    if faq:
        ld.append({"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]})
    page_html = (f'<h1>{html.escape(h)}</h1><p class="byline">By {AU} · SafarSync · Updated {fm.get("updated_label", date)}</p>'
                 f'<div class="answer"><p>{inline(fm["answer"])}</p></div>' + md(body))
    if faq:
        page_html += "<h2>Questions</h2>" + "".join(f"<details><summary>{inline(q)}</summary><p>{inline(a)}</p></details>" for q, a in faq)
    if srcs:
        page_html += "<h2>Sources</h2><ul>" + "".join(f'<li><a href="{u}" rel="noopener">{html.escape(t)}</a></li>' for t, u in srcs) + "</ul>"
    page_html += NOTE + CTA
    return {"path": p, "title": fm["title"] + " | SafarSync", "description": fm["description"], "author": AU, "og_type": "article",
            "crumbs": [("Home", "/"), (sec, sec_path)], "crumb_name": h, "ld": ld, "lastmod": fm.get("modified", date), "body": page_html}


def live_pages():
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, "posts", "*.md"))):
        fm, _ = split(open(f, encoding="utf-8").read())
        if fm.get("status") == "live":
            out.append(page(f))
    return out
