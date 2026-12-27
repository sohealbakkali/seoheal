#!/usr/bin/env python3
"""Build the full SEOheal site: 6 portfolio pages + blog + lab + sitemap + feeds.

Usage: python3 build.py SRC_SITE PAGES_DIR OUT_DIR
Reads the original 6-page site from SRC_SITE (never changed), the blog markdown
from PAGES_DIR, and writes a complete site to OUT_DIR (wiped first).
To drop a page before upload: add its slug to EXCLUDE below and rebuild, or
delete blog/<slug>.html and its line in sitemap.xml and feed.xml.
"""
import sys, os, re, json, shutil, html, subprocess, hashlib, math
from datetime import datetime
import yaml, markdown
from PIL import Image, ImageDraw, ImageFont

BASE = "https://seoheal.in"
DATE = "2026-12-27"                    # publish / updated date on every blog page
BLOG_SEO = {}                          # filled from content/main/blog.md by build_v2
EXCLUDE = set()                        # slugs to leave out of the build
AUTHOR = "Md Soheal Bakkali"
LINKEDIN = "https://in.linkedin.com/in/md-soheal-bakkali"
INSTAGRAM = "https://www.instagram.com/seoheal/"
GITHUB = "https://github.com/sohealbakkali/seoheal"
FONT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts") + "/"   # fonts ship with the repo so the host can build

ORDER = ["show-up-in-ai-answers", "aeo-vs-geo-vs-seo",
         "healthcare-seo-india", "seo-for-doctors", "symptom-blogs-traffic-vs-patients",
         "eeat-for-healthcare-websites", "clinic-marketing-job-post",
         "google-business-profile-guide", "location-pages-seo",
         "technical-seo-for-non-coders", "screaming-frog-audit", "regex-for-seo",
         "keyword-research-search-intent", "semantic-seo-topic-clusters",
         "link-building-off-page-seo", "seo-tools-compared", "traffic-drop-core-update",
         "seo-beyond-google",
         "seo-reporting-leads", "google-search-console-guide", "content-refresh",
         "ai-in-my-seo-workflow", "how-i-built-seoheal", "seo-automation-n8n-make"]
CLUSTERS = [
    ("ai-search", "AI search", "Getting picked and cited by ChatGPT, Gemini, Perplexity and Google's AI answers."),
    ("healthcare", "Healthcare SEO", "Hospitals, clinics and doctors in India. On a health page, one wrong line hurts more than a slow month."),
    ("local", "Local SEO", "Business Profiles, Maps, and area pages that don't read like copies of each other."),
    ("technical", "Technical SEO and core skills", "Crawls, indexing, regex, keywords, links, tools, traffic drops, and the engines that aren't Google."),
    ("measure", "Reporting and measurement", "Search Console, tracking calls and enquiries, and fixing pages that already rank."),
    ("ai-workflow", "AI in my workflow", "The AI tools I use, what I never hand to them, and how this site was built."),
]
CL = {c[0]: c for c in CLUSTERS}
MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def esc(s):
    return html.escape(str(s), quote=True)


def nice_date(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {MONTHS[int(m)-1]} {y}"


# ---------------------------------------------------------------- share images
def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=font) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def share_image(path, title, kicker):
    W, H = 1200, 630
    im = Image.new("RGB", (W, H), (11, 11, 11))
    d = ImageDraw.Draw(im)
    bold = ImageFont.truetype(FONT_DIR + "Inter-ExtraBold.otf", 40)
    light = ImageFont.truetype(FONT_DIR + "Inter-Regular.otf", 40)
    small = ImageFont.truetype(FONT_DIR + "Inter-Medium.otf", 26)
    logo = Image.open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets-extra", "brand", "logo-one-line-dark-trimmed.png")).convert("RGBA")
    lh_ = 30
    logo = logo.resize((round(logo.width * lh_ / logo.height), lh_), Image.LANCZOS)
    im.paste(logo, (72, 74), logo)
    d.text((W - 72 - d.textlength(kicker.upper(), font=small), 74), kicker.upper(), font=small, fill=(142, 141, 136))
    size = 76
    while True:
        f = ImageFont.truetype(FONT_DIR + "InterDisplay-SemiBold.otf", size)
        lines = wrap(d, title, f, W - 144)
        if len(lines) <= 4 or size <= 46:
            break
        size -= 4
    lh = int(size * 1.12)
    y = H - 110 - lh * len(lines)
    for ln in lines:
        d.text((72, y), ln, font=f, fill=(241, 240, 236))
        y += lh
    d.line((72, H - 78, W - 72, H - 78), fill=(35, 35, 34), width=2)
    d.text((72, H - 64), "Soheal Bakkali · SEO, Bengaluru", font=small, fill=(142, 141, 136))
    im.save(path, "JPEG", quality=84, optimize=True, progressive=True)


# ---------------------------------------------------------------- shared chrome
NAV = [("index.html", "Home"), ("work.html", "Work"), ("approach.html", "What I do"),
       ("content.html", "Content"), ("blog/index.html", "Blog"), ("about.html", "About"),
       ("contact.html", "Contact")]


def nav_html(prefix, current):
    links = "".join(
        f'<a href="{prefix}{h}"{" aria-current=\"page\"" if t == current else ""}>{t}</a>'
        for h, t in NAV[1:])
    ov = "".join(
        f'<a href="{prefix}{h}"{" aria-current=\"page\"" if t == current else ""}><span>{t}</span><sup>{i:02d}</sup></a>'
        for i, (h, t) in enumerate(NAV))
    return f'''<div class="prog" aria-hidden="true"><i id="prog"></i></div>
<header class="nav">
  <a class="brand" href="{prefix}index.html" aria-label="SEOheal, home"><b>SEO</b><span>heal</span></a>
  <nav class="links" aria-label="Pages">{links}</nav>
  <button class="menu" type="button" id="menuBtn" aria-expanded="false" aria-controls="ov">Menu <i></i></button>
</header>
<div class="ov" id="ov" aria-hidden="true">
  <div class="top"><a class="brand" href="{prefix}index.html"><b>SEO</b><span>heal</span></a><button class="x" type="button" id="menuX">Close</button></div>
  <nav aria-label="Pages">{ov}</nav>
  <div class="bot"><span>Bengaluru</span><a href="{LINKEDIN}">LinkedIn ↗</a></div>
</div>'''


def foot_html(prefix):
    return f'''  <footer class="foot w rvl">
    <div class="row"><span>Bengaluru</span><span class="fl"><a href="{prefix}blog/index.html">Blog</a><a href="{prefix}lab.html">How I work</a><a href="{GITHUB}">GitHub ↗</a><a href="{LINKEDIN}">LinkedIn ↗</a></span></div>
    <div class="mark" aria-hidden="true">SEO<span class="hl">heal</span></div>
  </footer>'''


def head_html(prefix, title, desc, canon, img, og_type="website", extra=""):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="author" content="{AUTHOR}">
<meta name="theme-color" content="#0b0b0b">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="SEOheal">
<meta property="og:title" content="{esc(title.replace(' · SEOheal', ''))}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="en_IN">
<meta name="twitter:card" content="summary_large_image">
<link rel="alternate" type="application/rss+xml" title="SEOheal blog" href="{BASE}/blog/feed.xml">
<link rel="icon" href="{prefix}favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300..800&family=Caveat:wght@700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{prefix}site.css">
{extra}</head>'''


def ld(obj):
    return '<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + "</script>\n"


PERSON = {"@type": "Person", "@id": BASE + "/about.html#soheal", "name": AUTHOR,
          "alternateName": "Soheal Bakkali", "url": BASE + "/about.html",
          "jobTitle": "SEO", "worksFor": {"@type": "Organization", "name": "Tensys Innovation"},
          "address": {"@type": "PostalAddress", "addressLocality": "Bengaluru", "addressCountry": "IN"},
          "knowsLanguage": ["en", "hi", "mr", "gu"], "sameAs": [LINKEDIN, "https://github.com/sohealbakkali", INSTAGRAM]}


# ---------------------------------------------------------------- blog pages
def parse_extra(raw, where):
    """Optional extra schema typed in the editor: JSON for one object or a list. A typo stops the build, so the live site never breaks."""
    if not raw or not str(raw).strip():
        return []
    try:
        obj = json.loads(raw)
    except Exception as e:
        raise SystemExit(f"extra_schema in {where} is not valid JSON: {e}")
    obj = obj if isinstance(obj, list) else [obj]
    for o in obj:
        o.pop("@context", None)
    return obj


def all_slugs(pages):
    """Fixed order first, then any new post from the editor, newest first."""
    extra = sorted([s for s in pages if s not in ORDER], key=lambda s: pages[s]["published"], reverse=True)
    return [s for s in ORDER if s in pages] + extra


def load_pages(pdir):
    pages = {}
    for f in os.listdir(pdir):
        if not f.endswith(".md"):
            continue
        raw = open(os.path.join(pdir, f), encoding="utf-8").read()
        _, fm, body = raw.split("---", 2)
        d = yaml.safe_load(fm)
        if d.get("draft"):
            continue                      # draft posts stay out of the live site
        d["body"] = body.strip("\n")
        for k in ("published", "updated"):
            if d.get(k):
                d[k] = str(d[k])[:10]
        d["published"] = d.get("published") or DATE
        d["updated"] = d.get("updated") or d["published"]
        d["_extra"] = parse_extra(d.get("extra_schema"), f)
        pages[d["slug"]] = d
    return pages


def split_body(body):
    """Return (main_md, paa_list[(q, md)], closing_question)."""
    m = re.search(r"^## People also ask\s*$", body, re.M)
    main, paa_md = (body[:m.start()], body[m.end():]) if m else (body, "")
    closing = ""
    lines = paa_md.rstrip().split("\n")
    if lines and lines[-1].strip().endswith("?") and not lines[-1].startswith("#"):
        closing = lines[-1].strip()
        paa_md = "\n".join(lines[:-1])
    paa = []
    for blk in re.split(r"^### ", paa_md, flags=re.M)[1:]:
        q, _, a = blk.partition("\n")
        paa.append((q.strip(), a.strip()))
    return main, paa, closing


def md_to_html(text):
    md = markdown.Markdown(extensions=["extra", "sane_lists", "toc"],
                           extension_configs={"toc": {"toc_depth": "2-3", "permalink": False}})
    out = md.convert(text)
    return out, md.toc_tokens


def polish(h):
    h = re.sub(r"<table>", '<div class="tbl" tabindex="0" role="region" aria-label="Table"><table>', h)
    h = h.replace("</table>", "</table></div>")
    # Soheal says quotes
    h = re.sub(r"<blockquote>\s*<p><strong>Soheal says:</strong>",
               '<blockquote class="says"><p><span class="who">Soheal says</span>', h)
    # external links open normally but carry rel for safety
    h = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener"', h)
    return h


def words(text):
    t = re.sub(r"```.*?```", " ", text, flags=re.S)
    return len(re.findall(r"[A-Za-z0-9’']+", t))


def blog_page(p, pages, prefix="../"):
    slug = p["slug"]
    main_md, paa, closing = split_body(p["body"])
    main_html, toc = md_to_html(main_md)
    main_html = polish(main_html)
    wc = words(p["body"])
    mins = max(1, round(wc / 220))
    canon = f"{BASE}/blog/{slug}.html"
    img = f"{BASE}/assets/og/{slug}.jpg"
    cname = CL[p["cluster"]][1]
    PUB, UPD = p.get("published", DATE), p.get("updated", DATE)
    toc_items = "".join(f'<li><a href="#{t["id"]}">{esc(html.unescape(t["name"]))}</a></li>' for t in toc)
    if paa:
        toc_items += '<li><a href="#people-also-ask">People also ask</a></li>'
    paa_html = ""
    if paa:
        items = []
        for q, a in paa:
            ah, _ = md_to_html(a)
            items.append(f'<details class="pa"><summary><span>{esc(q)}</span><i aria-hidden="true"></i></summary><div class="pa-a">{polish(ah)}</div></details>')
        paa_html = f'<section class="paa" aria-labelledby="people-also-ask"><h2 id="people-also-ask">People also ask</h2>{"".join(items)}</section>'
    series = ""
    if p.get("hub"):
        rows = [s for s in all_slugs(pages) if pages[s]["cluster"] == p["cluster"] and s != slug]
        if rows:
            lis = "".join(f'<li><a href="{s}.html">{esc(pages[s]["title"])}</a></li>' for s in rows)
            series = f'<section class="series"><h2>Everything in {esc(cname)}</h2><ul>{lis}</ul></section>'
    srcs = "".join(f'<li><a href="{esc(s["url"])}" rel="noopener">{esc(s["name"])}</a></li>' for s in p.get("sources", []))
    rel = [s for s in p.get("related", []) if s in pages][:4]
    rn = "".join(f'<a class="rn" href="{s}.html"><small>{esc(CL[pages[s]["cluster"]][1])}</small><b>{esc(pages[s]["title"])}</b><i aria-hidden="true">→</i></a>' for s in rel)
    hub = next((s for s in all_slugs(pages) if pages[s]["cluster"] == p["cluster"] and pages[s].get("hub")), None)
    hub_link = ""
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": canon + "#post", "headline": p["title"][:110],
         "description": p["description"], "url": canon, "mainEntityOfPage": canon,
         "datePublished": PUB, "dateModified": UPD, "inLanguage": "en-IN",
         "image": img, "wordCount": wc, "keywords": p["keyword"],
         "articleSection": cname, "author": {"@id": PERSON["@id"]}, "publisher": {"@id": PERSON["@id"]},
         "isPartOf": {"@type": "Blog", "@id": BASE + "/blog/#blog", "name": "SEOheal blog", "url": BASE + "/blog/"}},
        PERSON,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": BASE + "/blog/"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": canon}]}] + p.get("_extra", [])}
    extra = f'<link rel="stylesheet" href="{prefix}blog.css">\n<meta property="article:published_time" content="{PUB}">\n<meta property="article:modified_time" content="{UPD}">\n<meta property="article:author" content="{LINKEDIN}">\n' + ld(graph)
    head = head_html(prefix, p["seo_title"], p["description"], canon, img, "article", extra)
    close = ""
    if closing:
        close = f'<aside class="close"><p>{esc(closing)}</p><a href="{LINKEDIN}" rel="noopener">Tell me on LinkedIn ↗</a></aside>'
    return f'''{head}
<body class="blog">
{nav_html(prefix, "Blog")}
<main class="post w">
  <nav class="crumbs" aria-label="Breadcrumb"><a href="{prefix}index.html">Home</a><span>/</span><a href="index.html">Blog</a><span>/</span><a href="index.html#{p["cluster"]}">{esc(cname)}</a></nav>
  <header class="bh">
    <h1>{esc(p["title"])}</h1>
    <p class="by">By <a href="{prefix}about.html" rel="author">Soheal Bakkali</a> · SEO, Bengaluru · Updated <time datetime="{UPD}">{nice_date(UPD)}</time> · {mins} min read</p>
  </header>
  <div class="ans"><p>{esc(p["answer"])}</p></div>
  <div class="cols">
    <details class="toc" open><summary>On this page</summary><ol>{toc_items}</ol></details>
    <article class="prose">
{main_html}
{paa_html}
{series}
{close}
      <section class="srcs"><h2>Sources</h2><ol>{srcs}</ol></section>
      <p class="made">Every source is listed above. I use AI for research and first drafts, and you can see <a href="{prefix}lab.html">how I work with it</a>.</p>
    </article>
  </div>
  <section class="next-read"><div class="lab"><span>Read next</span><span>{esc(cname)}{hub_link}</span></div>{rn}</section>
</main>
{foot_html(prefix)}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{prefix}site.js" defer></script>
</body>
</html>
'''


def blog_index(pages, prefix="../"):
    canon = BASE + "/blog/"
    img = BASE + "/assets/og/blog.jpg"
    secs, items = [], []
    pos = 0
    for cid, cname, cdesc in CLUSTERS:
        rows = [s for s in all_slugs(pages) if pages[s]["cluster"] == cid]
        if not rows:
            continue
        rows.sort(key=lambda s: 0 if pages[s].get("hub") else 1)
        cards = ""
        for s in rows:
            pg = pages[s]
            pos += 1
            items.append({"@type": "ListItem", "position": pos, "url": f"{BASE}/blog/{s}.html", "name": pg["title"]})
            tag = ""
            cards += f'<a class="card-b" href="{s}.html">{tag}<b>{esc(pg["title"])}</b><span>{esc(pg["description"])}</span></a>'
        secs.append(f'<section class="cl" id="{cid}"><div class="clh"><h2>{esc(cname)}</h2><p>{esc(cdesc)}</p></div><div class="bcards">{cards}</div></section>')
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": ["Blog", "CollectionPage"], "@id": BASE + "/blog/#blog", "name": "SEOheal blog", "url": canon,
         "description": "Step-by-step guides on SEO, AI search, local SEO and healthcare SEO in India.",
         "inLanguage": "en-IN", "author": {"@id": PERSON["@id"]},
         "mainEntity": {"@type": "ItemList", "itemListElement": items}}, PERSON,
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": canon}]}]}
    graph["@graph"] += BLOG_SEO.get("_extra", [])
    head = head_html(prefix, BLOG_SEO.get("seo_title") or "SEO blog: AI search, local and healthcare SEO guides · SEOheal",
                     BLOG_SEO.get("description") or "SEO guides from Bengaluru you can work through step by step: AI search, Business Profile, healthcare SEO, Search Console, regex, tools and more.",
                     canon, img, "website", f'<link rel="stylesheet" href="{prefix}blog.css">\n' + ld(graph))
    return f'''{head}
<body class="blog">
{nav_html(prefix, "Blog")}
<main class="w bi">
  <header class="bh">
    <div class="lab"><span>Blog</span><span>{sum(1 for s in pages)} guides</span></div>
    <h1>How I do SEO, step by step.</h1>
    <p class="lede">Hospitals, clinics, a PG in Koramangala, and this site. Pick what you're stuck on. Every claim links to its source.</p>
    <nav class="jump" aria-label="Topics">{"".join(f'<a href="#{c[0]}">{esc(c[1])}</a>' for c in CLUSTERS if any(pages[s]["cluster"] == c[0] for s in pages))}</nav>
  </header>
  {"".join(secs)}
</main>
{foot_html(prefix)}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="{prefix}site.js" defer></script>
</body>
</html>
'''


def lab_page(pages):
    canon = BASE + "/lab.html"
    img = BASE + "/assets/og/lab.jpg"
    def L(s, t=None):
        return f'<a href="blog/{s}.html">{esc(t or pages[s]["title"])}</a>' if s in pages else esc(t or s)
    kit = [
        ("Research", "Gemini Notebook (the new NotebookLM). I load it with Google's own docs and ask it questions. It answers from those pages and shows where each line came from."),
        ("Drafting and code", "Claude and ChatGPT for first drafts, outlines, regex and small scripts. Then I edit. A draft never goes live the way it came out."),
        ("Audits", "Screaming Frog and Semrush crawl the site. Search Console tells me what Google actually indexed. Then I write the fix list for the developer."),
        ("Keyword and link data", "Ahrefs, Semrush and Moz. Good for competitors. For our own site I trust Search Console over their guesses."),
        ("Reporting", "Search Console and Looker Studio. Calls and enquiries go at the top, because that's what my manager asks about first."),
        ("Automation", "n8n for Google Business Profile posts. Make.com, Google Sheets and ChatGPT for LinkedIn posts."),
    ]
    kit_html = "".join(f'<div class="kit-r"><b>{esc(a)}</b><p>{esc(b)}</p></div>' for a, b in kit)
    never = ["AI never has the final word on medical facts.", "No AI draft goes live as it came out, not even a title.",
             "If I can't find where a claim came from, it goes.", "No made-up examples, quotes or numbers.",
             "If two pages say the same thing, I merge them."]
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": canon, "url": canon, "name": "How I work: AI, tools and automation", "inLanguage": "en-IN",
         "author": {"@id": PERSON["@id"]}, "about": {"@id": PERSON["@id"]}}, PERSON]}
    head = head_html("", "How I work: AI, SEO tools and automation · SEOheal",
                     "The tools behind my SEO work: Gemini Notebook research, Claude, Screaming Frog, Search Console, n8n and Make.com, and what I never let AI do.",
                     canon, img, "website", '<link rel="stylesheet" href="blog.css">\n' + ld(graph))
    return f'''{head}
<body class="blog">
{nav_html("", "")}
<main class="w lab-p">
  <header class="bh">
    <div class="lab"><span>How I work</span><span>AI, tech and content</span></div>
    <h1>I do the SEO. AI and a few tools handle the slow parts.</h1>
    <p class="lede">I'm not a coder. I came from sales. I picked up the technical side by fixing live sites, and AI is in my day the way Excel used to be.</p>
  </header>
  <section class="blk"><h2>The kit, job by job</h2><div class="kit">{kit_html}</div>
    <p class="more-l">The full setup, with what Google says about AI content: {L("ai-in-my-seo-workflow")}.</p></section>
  <section class="blk"><h2>Automations that run in my work</h2>
    <div class="kit"><div class="kit-r"><b>LinkedIn, Make.com</b><p>Google Sheets and ChatGPT feed a Make.com flow. It published 26 posts in 90 days, and my profile impressions went from about 560 to 3,951. My best post, though, was a rant about a clinic job post.</p></div>
    <div class="kit-r"><b>Business Profile, n8n</b><p>I built an n8n flow that handles Google Business Profile posts.</p></div></div>
    <p class="more-l">How they are set up: {L("seo-automation-n8n-make")}.</p></section>
  <section class="blk"><h2>This site</h2>
    <p>HTML, CSS and a bit of JavaScript, written with Claude. I planned the pages and made the calls, Claude wrote the code with me. It's hosted free on Cloudflare Pages, and the code is public if you want to look.</p>
    <p class="gh"><a class="btn-l" href="{GITHUB}" rel="noopener">See the code on GitHub ↗</a></p>
    <p class="more-l">The full build, mistakes included: {L("how-i-built-seoheal")}.</p></section>
  <section class="blk"><h2>What AI never does here</h2><ul class="never">{"".join(f"<li>{esc(n)}</li>" for n in never)}</ul></section>
  <a class="next" href="blog/index.html"><small>Next</small><b>Read the blog <i>→</i></b></a>
</main>
{foot_html("")}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="site.js" defer></script>
</body>
</html>
'''


# ---------------------------------------------------------------- old pages
OLD_META = {
    "index.html": ("SEOheal · Found on Google, Maps and AI answers", None, "Found on Google, Maps and AI answers", "/"),
    "work.html": ("Work: real SEO results from Search Console · SEOheal", None, "The receipts: five real SEO results", "/work.html"),
    "approach.html": ("What I do: SEO, local, AI answers and social · SEOheal", None, "What I do: search, local, AI answers, technical, social", "/approach.html"),
    "content.html": ("Content: social plans and AI reels · SEOheal", None, "Content plans and AI-made reels", "/content.html"),
    "about.html": ("About Soheal Bakkali · SEO in Bengaluru · SEOheal", None, "About Soheal Bakkali", "/about.html"),
    "contact.html": ("Contact Soheal Bakkali · SEOheal", "Say hi to Soheal Bakkali on LinkedIn. SEO, local search and AI answers, from Bengaluru.", "Say hi on LinkedIn", "/contact.html"),
}


def js_array(src, name):
    i = src.index(f"const {name}=[") + len(f"const {name}=")
    depth, j = 0, i
    while True:
        c = src[j]
        if c == "[":
            depth += 1
        elif c == "]":
            depth -= 1
            if depth == 0:
                break
        elif c in "'`\"":
            q = c; j += 1
            while src[j] != q:
                j += 2 if src[j] == "\\" else 1
        j += 1
    lit = src[i:j+1]
    out = subprocess.run(["node", "-e", f"console.log(JSON.stringify({lit}))"], capture_output=True, text=True, check=True)
    return json.loads(out.stdout)


def prerender(src_js):
    """Static HTML for blocks site.js used to inject, so text-only crawlers see them."""
    C = js_array(src_js, "CASES"); W = js_array(src_js, "W"); S = js_array(src_js, "S"); Q = js_array(src_js, "Q")
    res = "".join(f'<button type="button" class="rr fd" data-i="{i}" style="transition-delay:{i*.06:g}s"><span class="i">0{i+1}</span><span><span class="nm">{esc(c["nm"])}</span><span class="tg">{esc(c["tg"])}</span></span><span class="mt">{esc(c["big"])}<small>{esc(c["mtl"])}</small></span></button>' for i, c in enumerate(C))
    # full case text, shown in the panel on tap; kept in the HTML for crawlers
    cases_txt = "".join(
        f'<article><h3>{esc(c["nm"])}: {esc(c["h"])}</h3><p>{esc(c["how"])}</p><ul>' +
        "".join(f"<li>{esc(b)} {esc(s)}</li>" for b, s in c["mets"]) + "</ul></article>" for c in C)
    words_ = "".join(f'<button type="button" class="wd" aria-expanded="false"><span class="n">0{i+1}</span><span class="t">{esc(t)}</span><span class="p">+</span><span class="d"><p>{esc(d)}</p></span></button>' for i, (t, d) in enumerate(W))
    steps = "".join(f'<li class="fd" style="transition-delay:{i*.06:g}s"><button type="button" aria-expanded="false"><span class="n">0{i+1}</span><h3>{esc(h)}</h3><span class="wh">{esc(w)}</span><i aria-hidden="true">+</i></button><p>{esc(p)}</p></li>' for i, (h, p, w) in enumerate(S))
    qs = "".join(f'<div class="q fd" style="transition-delay:{i*.04:g}s"><button type="button" aria-expanded="false" aria-controls="qa{i}" id="qb{i}">{esc(q)}<i aria-hidden="true"></i></button><div class="a" id="qa{i}" role="region" aria-labelledby="qb{i}"><p>{esc(a)}</p></div></div>' for i, (q, a) in enumerate(Q))
    return {"res": res, "cases_txt": cases_txt, "words": words_, "steps": steps, "qs": qs, "Q": Q}


def patch_js(js):
    """Let site.js keep static HTML when it is already there."""
    js = js.replace("res.innerHTML=CASES.map(", "if(!res.children.length)res.innerHTML=CASES.map(")
    js = js.replace("words.innerHTML=W.map(", "if(!words.children.length)words.innerHTML=W.map(")
    js = js.replace("steps.innerHTML=S.map(", "if(!steps.children.length)steps.innerHTML=S.map(")
    js = js.replace("qs.innerHTML=Q.map(", "if(!qs.children.length)qs.innerHTML=Q.map(")
    assert js.count("children.length") == 4, "site.js changed shape"
    return js


def old_page(name, src, pre):
    title, desc_override, og_title, path = OLD_META[name]
    desc = desc_override or re.search(r'<meta name="description" content="([^"]*)">', src).group(1)
    stem = name[:-5]
    canon = BASE + path
    img = f"{BASE}/assets/og/{stem}.jpg"
    extra = ""
    if name == "about.html":
        extra = ld({"@context": "https://schema.org", "@graph": [
            {"@type": "ProfilePage", "@id": canon, "url": canon, "name": "About Soheal Bakkali", "inLanguage": "en-IN",
             "dateModified": DATE, "mainEntity": {"@id": PERSON["@id"]}}, PERSON,
            {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in pre["Q"]]}]})
        # FAQPage dropped below: Google no longer shows FAQ results; keep markup honest and lean
        extra = ld({"@context": "https://schema.org", "@graph": [
            {"@type": "ProfilePage", "@id": canon, "url": canon, "name": "About Soheal Bakkali", "inLanguage": "en-IN",
             "dateModified": DATE, "mainEntity": {"@id": PERSON["@id"]}}, PERSON]})
    if name == "index.html":
        extra = ld({"@context": "https://schema.org", "@graph": [
            {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "SEOheal", "inLanguage": "en-IN",
             "author": {"@id": PERSON["@id"]}}, PERSON]})
    head = head_html("", title, desc, canon, img, "website", extra)
    head = head.replace(f'<meta property="og:title" content="{esc(title.replace(" · SEOheal", ""))}">', f'<meta property="og:title" content="{esc(og_title)}">')
    body = src[src.index("<body"):]
    # nav and overlay
    cur = re.search(r'<a href="([a-z]+\.html)" aria-current="page">', body)
    cur_t = dict(NAV).get(cur.group(1)) if cur else ("Home" if name == "index.html" else "")
    body = re.sub(r'<div class="prog".*?</div>\n<header class="nav">.*?</header>\n<div class="ov".*?</div>\n</div>', lambda m: nav_html("", cur_t), body, count=1, flags=re.S)
    body = re.sub(r'  <footer class="foot w rvl">.*?</footer>', lambda m: foot_html(""), body, count=1, flags=re.S)
    if 'id="res"' in body:
        body = body.replace('<div class="res" id="res"></div>', f'<div class="res" id="res">{pre["res"]}</div><div class="cases-txt" hidden>{pre["cases_txt"]}</div>')
    body = body.replace('<div class="words" id="words"></div>', f'<div class="words" id="words">{pre["words"]}</div>') if 'id="words"></div>' in body else body
    body = re.sub(r'(<ol[^>]*id="steps"[^>]*>)(</ol>)', lambda m: m.group(1) + pre["steps"] + m.group(2), body)
    body = body.replace('<div class="qs" id="qs"></div>', f'<div class="qs" id="qs">{pre["qs"]}</div>')
    body = body.replace(' aria-label="Example: a customer asks an AI assistant and a local business is recommended. Tap for another example."', '')
    if name == "contact.html" and "mailto:" not in body:
        body = body.replace('<div class="say-note fd"><span>I reply faster than Google indexes a page.</span></div>', '<div class="say-note fd"><span>I reply faster than Google indexes a page.</span></div>\n    <p class="mail fd"><a href="mailto:sohealbakkali21@gmail.com">sohealbakkali21@gmail.com</a></p>')
    if "<h1" not in body and '<a class="say"' in body:
        body = re.sub(r'(<a class="say".*?</a>)', r'<h1 class="say-h" style="margin:0;font:inherit;letter-spacing:inherit">\1</h1>', body, count=1, flags=re.S)
    return head + "\n" + body


FAVICON = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#0b0b0b"/><text x="32" y="44" font-family="Inter,Arial,sans-serif" font-size="34" font-weight="800" fill="#f1f0ec" text-anchor="middle">S</text></svg>'


def main():
    src, pdir, out = sys.argv[1:4]
    if os.path.exists(out):
        shutil.rmtree(out)
    shutil.copytree(src, out, ignore=shutil.ignore_patterns("README.md", ".gitignore"))
    os.makedirs(f"{out}/blog", exist_ok=True)
    os.makedirs(f"{out}/assets/og", exist_ok=True)
    pages = {k: v for k, v in load_pages(pdir).items() if k not in EXCLUDE and k in ORDER}
    missing = [s for s in ORDER if s not in pages and s not in EXCLUDE]
    if missing:
        print("WARNING missing pages:", missing)
    js = open(f"{src}/site.js", encoding="utf-8").read()
    pre = prerender(js)
    open(f"{out}/site.js", "w", encoding="utf-8").write(patch_js(js))
    css = open(f"{src}/site.css", encoding="utf-8").read()
    css = css.replace("--dim:#5a5955", "--dim:#7c7b75").replace("color:#55544f", "color:#4a4944").replace(".wd .t{font-weight:600;text-transform:uppercase;font-size:clamp(36px,9vw,108px);letter-spacing:-.045em;line-height:.92;color:#2c2c2a", ".wd .t{font-weight:600;text-transform:uppercase;font-size:clamp(36px,9vw,108px);letter-spacing:-.045em;line-height:.92;color:#686762")
    css += "\n.mail{margin-top:22px;font-size:clamp(16px,2vw,20px)}.mail a{color:var(--soft)}\n/* footer links */\n.foot .row .fl{display:flex;flex-wrap:wrap;gap:8px 18px}\n.cases-txt[hidden]{display:none}\n"
    open(f"{out}/site.css", "w", encoding="utf-8").write(css)
    shutil.copy(os.path.join(os.path.dirname(__file__), "blog.css"), f"{out}/blog.css")
    open(f"{out}/favicon.svg", "w").write(FAVICON)
    for name in OLD_META:
        s = open(f"{src}/{name}", encoding="utf-8").read()
        open(f"{out}/{name}", "w", encoding="utf-8").write(old_page(name, s, pre))
        share_image(f"{out}/assets/og/{name[:-5]}.jpg", OLD_META[name][2], "SEOheal")
    for slug in ORDER:
        if slug not in pages:
            continue
        p = pages[slug]
        open(f"{out}/blog/{slug}.html", "w", encoding="utf-8").write(blog_page(p, pages))
        share_image(f"{out}/assets/og/{slug}.jpg", p["title"], CL[p["cluster"]][1])
    open(f"{out}/blog/index.html", "w", encoding="utf-8").write(blog_index(pages))
    share_image(f"{out}/assets/og/blog.jpg", "How I do SEO, step by step.", "Blog")
    open(f"{out}/lab.html", "w", encoding="utf-8").write(lab_page(pages))
    share_image(f"{out}/assets/og/lab.jpg", "I do the SEO. AI and a few tools handle the slow parts.", "How I work")
    # sitemap
    urls = [(BASE + "/", DATE)] + [(BASE + "/" + n, DATE) for n in OLD_META if n != "index.html"] + \
           [(BASE + "/lab.html", DATE), (BASE + "/blog/", DATE)] + [(f"{BASE}/blog/{s}.html", DATE) for s in ORDER if s in pages]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
         "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n"
    open(f"{out}/sitemap.xml", "w").write(sm)
    open(f"{out}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    # RSS
    rfc = datetime.strptime(DATE, "%Y-%m-%d").strftime("%a, %d %b %Y 06:00:00 +0530")
    items = "".join(f'''  <item><title>{esc(pages[s]["title"])}</title><link>{BASE}/blog/{s}.html</link><guid>{BASE}/blog/{s}.html</guid><pubDate>{rfc}</pubDate><description>{esc(pages[s]["description"])}</description></item>\n''' for s in ORDER if s in pages)
    feed = f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">
<channel>
  <title>SEOheal blog</title>
  <link>{BASE}/blog/</link>
  <atom:link href="{BASE}/blog/feed.xml" rel="self" type="application/rss+xml"/>
  <description>Step-by-step SEO guides by Soheal Bakkali, Bengaluru.</description>
  <language>en-in</language>
  <lastBuildDate>{rfc}</lastBuildDate>
{items}</channel>
</rss>
'''
    open(f"{out}/blog/feed.xml", "w").write(feed)
    # IndexNow key file (only works once he chooses to use IndexNow; harmless otherwise)
    key = hashlib.sha256(b"seoheal-indexnow-2026").hexdigest()[:32]
    open(f"{out}/{key}.txt", "w").write(key)
    open(f"{out}/_headers", "w").write("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.css\n  Cache-Control: public, max-age=86400\n/*.js\n  Cache-Control: public, max-age=86400\n")
    # 404 page
    nf = head_html("", "Page not found · SEOheal", "This page does not exist.", BASE + "/404.html", BASE + "/assets/og/index.jpg").replace('<link rel="canonical" href="' + BASE + '/404.html">', '<meta name="robots" content="noindex">')
    open(f"{out}/404.html", "w").write(nf + f'\n<body>\n{nav_html("/", "")}\n<main class="w"><header class="phead"><h1>Not here.</h1><p>This page does not exist. Try the <a href="/blog/index.html">blog</a> or go <a href="/index.html">home</a>.</p></header></main>\n{foot_html("/")}\n<script src="/site.js" defer></script>\n</body>\n</html>\n')
    print("built", len(pages), "blog pages; indexnow key", key)


if __name__ == "__main__":
    main()
