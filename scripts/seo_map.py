#!/usr/bin/env python3
"""SEO map: one row per page, built from the content files and the built site.
Usage: python3 scripts/seo_map.py content dist out.csv [out.xlsx]
Flags two pages that share a primary keyword, or a primary keyword used as another page's secondary.
"""
import sys, os, re, json, csv, yaml
from collections import defaultdict

content, dist, out_csv = sys.argv[1:4]
out_xlsx = sys.argv[4] if len(sys.argv) > 4 else None

def fm(path):
    raw = open(path, encoding="utf-8").read()
    return yaml.safe_load(raw.split("---", 2)[1]) or {}

rows = []
main_files = {"home": "index.html", "work": "work.html", "how-i-work": "how-i-work.html", "about": "about.html", "blog": "blog/index.html", "review-reply-check": "tools/review-reply-check.html"}
for name, html in main_files.items():
    p = os.path.join(content, "main", name + ".md")
    if os.path.exists(p):
        d = fm(p); d["_html"] = html; d["_type"] = "Main page"; d["_name"] = d.get("page", name)
        rows.append(d)
for f in sorted(os.listdir(os.path.join(content, "posts"))):
    if f.endswith(".md"):
        d = fm(os.path.join(content, "posts", f))
        if d.get("draft"):
            continue
        d["_html"] = f"blog/{d['slug']}.html"; d["_type"] = "Blog post"; d["_name"] = d["title"]
        rows.append(d)

def page_info(html):
    p = os.path.join(dist, html)
    s = open(p, encoding="utf-8").read()
    title = re.search(r"<title>(.*?)</title>", s, re.S).group(1)
    desc = re.search(r'<meta name="description" content="(.*?)"', s).group(1)
    h1 = re.sub(r"<[^>]+>", " ", re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))
    h1 = re.sub(r"\s+", " ", h1).strip()
    types = []
    for m in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
        for g in json.loads(m).get("@graph", []):
            t = g.get("@type"); types += t if isinstance(t, list) else [t]
    main = re.search(r"<main.*?</main>", s, re.S).group(0)
    base = os.path.dirname(html)
    links = set()
    for href in re.findall(r'href="([^"#]+)', main):
        if href.startswith(("http", "mailto:")):
            continue
        links.add(os.path.normpath(os.path.join(base, href)).lstrip("./"))
    return title, desc, h1, sorted(dict.fromkeys(types)), sorted(links)

import html as H
inbound = defaultdict(int); infos = {}
for r in rows:
    infos[r["_html"]] = page_info(r["_html"])
    for l in infos[r["_html"]][4]:
        inbound[l] += 1

out = []
for r in rows:
    title, desc, h1, types, links = infos[r["_html"]]
    url = "https://seoheal.in/" + r["_html"].replace("index.html", "")
    url = url[:-5] if url.endswith(".html") else url   # Cloudflare Pages serves clean URLs
    out.append({
        "Type": r["_type"], "Page": r["_name"], "URL": url,
        "Primary keyword": r.get("keyword", ""), "Secondary keywords": ", ".join(r.get("secondary_keywords") or []),
        "Search intent": r.get("intent", ""), "Search volume": "not checked yet",
        "Title tag": H.unescape(title), "Title length": len(H.unescape(title)),
        "Meta description": H.unescape(desc), "Description length": len(H.unescape(desc)),
        "H1": H.unescape(h1), "Schema types": ", ".join(types),
        "Links out to": ", ".join(l for l in links if l.endswith(".html") or l.endswith("/")),
        "Internal links in": inbound.get(r["_html"], 0), "Cluster": r.get("cluster", ""),
    })

# cannibalization check
norm = lambda k: re.sub(r"[^a-z0-9 ]", "", (k or "").lower()).strip()
prim = defaultdict(list)
for o in out:
    prim[norm(o["Primary keyword"])].append(o["Page"])
issues = []
for k, pages in prim.items():
    if k and len(pages) > 1:
        issues.append(f"Same primary keyword '{k}' on: {' | '.join(pages)}")
for o in out:
    for sk in [s.strip() for s in o["Secondary keywords"].split(",") if s.strip()]:
        n = norm(sk)
        if n in prim and o["Page"] not in prim[n]:
            issues.append(f"'{sk}' is a secondary keyword on '{o['Page']}' but the primary keyword of '{prim[n][0]}'")
for o in out:
    if o["Title length"] > 65: issues.append(f"Title over 65 characters on '{o['Page']}' ({o['Title length']})")
    if not 70 <= o["Description length"] <= 160: issues.append(f"Description length {o['Description length']} on '{o['Page']}' (aim 70 to 160)")

cols = list(out[0].keys())
with open(out_csv, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(out)
print(f"{len(out)} pages written to {out_csv}")
print("Checks:", "none found" if not issues else "")
for i in issues: print(" -", i)

if out_xlsx:
    from openpyxl import Workbook
    from openpyxl.styles import Font, PatternFill, Alignment
    wb = Workbook(); ws = wb.active; ws.title = "SEO map"
    ws.append(cols)
    for o in out: ws.append([o[c] for c in cols])
    for c in ws[1]:
        c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill("solid", fgColor="1F1F1F")
    widths = {"Type": 11, "Page": 40, "URL": 46, "Primary keyword": 30, "Secondary keywords": 50, "Search intent": 22, "Search volume": 16,
              "Title tag": 55, "Title length": 8, "Meta description": 70, "Description length": 8, "H1": 50, "Schema types": 40,
              "Links out to": 60, "Internal links in": 9, "Cluster": 12}
    for i, c in enumerate(cols, 1):
        ws.column_dimensions[ws.cell(1, i).column_letter].width = widths.get(c, 20)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "C2"; ws.auto_filter.ref = ws.dimensions
    w2 = wb.create_sheet("Checks")
    w2.append(["What the check found"]); w2["A1"].font = Font(bold=True)
    for i in issues or ["No two pages share a primary keyword. Titles and descriptions are within length."]:
        w2.append([i])
    w2.column_dimensions["A"].width = 120
    w3 = wb.create_sheet("How to use")
    for line in ["This sheet is a view of the site. It is rebuilt from the page files, so edit pages in the editor, not here.",
                 "Search volume is not checked yet. Fill it from Semrush or Ahrefs on screen, or Google Keyword Planner.",
                 "Intent labels: Informational (learn), Commercial investigation (compare before choosing), Navigational (looking for this site or person).",
                 "Before adding a new page, check its primary keyword is not already in the Primary keyword column."]:
        w3.append([line])
    w3.column_dimensions["A"].width = 120
    wb.save(out_xlsx); print("saved", out_xlsx)
