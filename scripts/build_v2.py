#!/usr/bin/env python3
"""Restructured SEOheal (v2): Home, Work, How I work, Blog, About (with contact).
Old addresses (approach, content, contact, lab) get permanent redirects in _redirects.
Usage: python3 build_v2.py SRC_SITE PAGES_DIR OUT_DIR AI_CHART
"""
import sys, os, re, shutil, json, hashlib
from datetime import datetime
sys.path.insert(0, os.path.dirname(__file__))
import build as b
from build import esc, ld, BASE, DATE, LINKEDIN, INSTAGRAM, GITHUB, PERSON, CL, ORDER, CLUSTERS

EMAIL = "sohealbakkali21@gmail.com"
b.NAV = [("index.html", "Home"), ("work.html", "Work"), ("how-i-work.html", "How I work"),
         ("blog/index.html", "Blog"), ("about.html", "About")]


def foot_html(prefix):
    return f'''  <footer class="foot w rvl">
    <div class="row"><span>Bengaluru</span><span class="fl"><a href="{prefix}blog/index.html">Blog</a><a href="{prefix}how-i-work.html">How I work</a><a href="{GITHUB}">GitHub ↗</a><a href="{LINKEDIN}">LinkedIn ↗</a><a href="{INSTAGRAM}" target="_blank" rel="noopener noreferrer">Instagram ↗</a><a href="mailto:{EMAIL}">Email</a></span></div>
    <div class="mark" aria-hidden="true">SEO<span class="hl">heal</span></div>
  </footer>'''


b.foot_html = foot_html

MAIN = {}   # SEO fields for the main pages, from content/main/*.md (edited in the editor)


def load_main(mdir):
    if not os.path.isdir(mdir):
        return
    for f in os.listdir(mdir):
        if f.endswith(".md"):
            raw = open(os.path.join(mdir, f), encoding="utf-8").read()
            d = b.yaml.safe_load(raw.split("---", 2)[1]) or {}
            d["_extra"] = b.parse_extra(d.get("extra_schema"), f)
            MAIN[f[:-3]] = d


def seo(page, field, default):
    v = MAIN.get(page, {}).get(field)
    return v.strip() if isinstance(v, str) and v.strip() else default


CERTS = []  # shown on About, from content/certificates.yml (edited in the editor)


def load_certs(path, out):
    """Read the certificates, leave out expired ones, copy their pictures."""
    CERTS.clear()
    if not os.path.exists(path):
        return
    today = datetime.now().strftime("%Y-%m-%d")
    pics = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets-extra", "certificates")
    for c in (b.yaml.safe_load(open(path, encoding="utf-8")) or {}).get("certificates") or []:
        c = {k: str(v).strip() for k, v in c.items() if v}
        if not (c.get("name") and c.get("issuer") and re.match(r"\d{4}-\d{2}(-\d{2})?$", c.get("issued", ""))):
            raise SystemExit(f"certificates.yml: each one needs a name, an issuer and an issued date like 2026-09: {c}")
        if c.get("expires") and c["expires"] < today[:len(c["expires"])]:
            print("certificate expired, not shown:", c["name"])
            continue
        if c.get("image"):
            from PIL import Image
            os.makedirs(f"{out}/assets/certificates", exist_ok=True)
            shutil.copy(os.path.join(pics, c["image"]), f"{out}/assets/certificates/{c['image']}")
            c["size"] = Image.open(os.path.join(pics, c["image"])).size
        CERTS.append(c)


def month(d):
    return datetime.strptime(d[:7], "%Y-%m").strftime("%b %Y")


def certs_html():
    if not CERTS:
        return ""
    rows = ""
    for c in CERTS:
        when = month(c["issued"]) + (f", valid till {month(c['expires'])}" if c.get("expires") else "")
        inner = ""
        if c.get("image"):
            w, h = c["size"]
            inner += f'<img src="assets/certificates/{c["image"]}" width="{w}" height="{h}" loading="lazy" decoding="async" alt="{esc(c["name"])} certificate from {esc(c["issuer"])}, issued to Soheal Bakkali">'
        if c.get("link"):
            inner += f'<p><a href="{esc(c["link"])}" target="_blank" rel="noopener noreferrer">Check it on {esc(c["issuer"])} ↗</a></p>'
        rows += f'<details class="crt fd"><summary><b>{esc(c["name"])}</b><span>{esc(c["issuer"])} · {when}</span><i aria-hidden="true"></i></summary><div class="crt-in">{inner}</div></details>'
    return f'''  <section class="w rvl" id="certificates">
    <div class="lab fd"><h2>Certificates</h2></div>
    <div class="crts">{rows}</div>
  </section>
'''


def certs_schema():
    out = []
    for c in CERTS:
        o = {"@type": "EducationalOccupationalCredential", "name": c["name"], "credentialCategory": "certificate",
             "recognizedBy": {"@type": "Organization", "name": c["issuer"]}, "dateCreated": c["issued"]}
        if c.get("expires"):
            o["expires"] = c["expires"]
        if c.get("link"):
            o["url"] = c["link"]
        out.append(o)
    return {"hasCredential": out} if out else {}


def xtra(page):
    return MAIN.get(page, {}).get("_extra", [])

# which blog post explains each result (by case name on the Work page)
CASE_POSTS = [
    ("Vascular surgeon", "symptom-blogs-traffic-vs-patients", "What the leg-swelling blog taught me"),
    ("Multi-speciality hospital", "healthcare-seo-india", "How I plan healthcare SEO"),
    ("Heart hospital", "eeat-for-healthcare-websites", "Trust signals on health pages"),
    ("Diagnostics brand", "google-search-console-guide", "Reading Search Console charts like these"),
    ("Co-living PG, Koramangala", "location-pages-seo", "Area pages that aren't copies"),
]

AUTHOR_BOX = '''<aside class="who-box"><p><b>Soheal Bakkali</b> does SEO in Bengaluru, mostly for hospitals, clinics and diagnostics, plus one co-living PG. The results behind these guides are on <a href="{p}work.html">Work</a>, and the rest is on <a href="{p}about.html">About</a>.</p></aside>'''

V2_CSS = """
/* v2 additions */
.who-box{margin-top:2em;border:1px solid var(--ln);border-radius:6px;padding:18px 20px;font-size:15px;color:var(--soft)}
.who-box p{margin:0}.who-box a{color:var(--ink)}
.howlist{margin-top:26px}
.aiblk{max-width:980px}
.aiblk .big{font-size:clamp(40px,7vw,92px);font-weight:600;letter-spacing:-.05em;line-height:1;margin:18px 0 6px}
.aiblk p{color:var(--soft);max-width:640px;margin:10px 0 0}
.aiblk figure{margin:26px 0 0}
.aiblk img{width:100%;height:auto;border-radius:8px;border:1px solid var(--ln);background:#fff}
.aiblk figcaption{font-size:13px;color:var(--mut);margin-top:8px}
.aiblk a.more-l{display:inline-block;margin-top:18px;color:var(--ink)}
.card .fb .more+.more{margin-top:6px}
.contact-blk{margin-top:clamp(70px,11vh,130px);border-top:1px solid var(--ln);padding-top:22px;scroll-margin-top:80px}
.contact-blk .say{display:block;text-decoration:none;font-size:clamp(52px,11vw,150px);font-weight:500;letter-spacing:-.06em;line-height:.92;margin-top:16px}
.contact-blk .ln{display:block}
.contact-blk p{color:var(--soft);margin:18px 0 0;font-size:clamp(16px,2vw,20px)}
.contact-blk p a{color:var(--ink)}
.picks{margin-top:26px}

/* UX fixes, Dec 27 */
.cur{width:34px;height:34px;margin:16px 0 0 16px;font-size:0;background:var(--ink);box-shadow:0 4px 14px rgba(0,0,0,.35)}
.cur svg{width:17px;height:17px;display:block}
.card:not(.flipped) .fb,.card.flipped .fa{pointer-events:none}
.fb .more{padding:6px 0 3px;margin-top:10px}
.fb .more:first-of-type{margin-top:14px}
.card{min-height:clamp(400px,52vh,450px)}
.fb .fact{margin-top:14px;padding-top:12px}
.fb{overflow-y:auto;scrollbar-width:none}
.foot .row{position:relative;z-index:2}
.foot .mark{position:relative;z-index:1}
.foot .row a{display:inline-block;padding:10px 0}
.foot .row .fl{gap:0 18px}
.crumbs a{display:inline-block;padding:8px 0}
.lab a{display:inline-block;padding:10px 0;margin:-10px 0}
.toc li a{display:inline-block;padding:4px 0}
.by a{display:inline-block;padding:6px 0;margin:-6px 0}
.aiblk a.more-l{padding:8px 0}
.contact-blk p a{display:inline-block;padding:6px 0}
.ov .bot a{display:inline-block;padding:12px 0;margin:-12px 0}

/* certificates on About: tap a row to see it */
.lab h2{font:inherit;letter-spacing:inherit;margin:0}
#certificates{scroll-margin-top:80px}
.crts{margin-top:40px;border-bottom:1px solid var(--ln);max-width:980px}
.crt{border-top:1px solid var(--ln)}
.crt summary{list-style:none;cursor:pointer;display:grid;grid-template-columns:minmax(0,1fr) 24px;gap:4px 14px;align-items:center;padding:20px 0;-webkit-tap-highlight-color:transparent}
.crt summary::-webkit-details-marker{display:none}
.crt summary b{font-size:clamp(17px,2vw,21px);font-weight:500;letter-spacing:-.02em;line-height:1.3}
.crt summary span{grid-column:1;color:var(--mut);font-size:15px}
.crt summary i{grid-column:2;grid-row:1/3;position:relative;width:16px;height:16px}
.crt summary i::before,.crt summary i::after{content:"";position:absolute;left:0;top:7px;width:16px;height:1.5px;background:var(--mut);transition:transform .4s}
.crt summary i::after{transform:rotate(90deg)}
.crt[open] summary i::after{transform:rotate(0)}
.crt[open] .crt-in{animation:dn .45s var(--out)}
.crt-in{padding:4px 0 26px}
.crt-in img{display:block;width:100%;max-width:560px;height:auto;border-radius:8px;filter:grayscale(1)}
.crt-in p{margin:14px 0 0}
.crt-in a{display:inline-block;padding:10px 0;margin:-10px 0;color:var(--ink)}
"""


def head(prefix, title, desc, canon, img, extra=""):
    return b.head_html(prefix, title, desc, canon, img, "website", extra)


def body_of(src):
    return src[src.index("<body"):]


def swap_chrome(body, current):
    body = re.sub(r'<div class="prog".*?</div>\n<header class="nav">.*?</header>\n<div class="ov".*?</div>\n</div>',
                  lambda m: b.nav_html("", current), body, count=1, flags=re.S)
    body = re.sub(r'  <footer class="foot w rvl">.*?</footer>', lambda m: foot_html(""), body, count=1, flags=re.S)
    return body


def rn(href, small, big):
    return f'<a class="rn" href="{href}"><small>{esc(small)}</small><b>{esc(big)}</b><i aria-hidden="true">→</i></a>'


def build_index(src, pre, pages):
    body = swap_chrome(body_of(src), "Home")
    links = [("blog/symptom-blogs-traffic-vs-patients.html", "The lesson behind it →"),
             ("blog/eeat-for-healthcare-websites.html", "How trust was built →"),
             ("blog/location-pages-seo.html", "How the area pages work →")]
    parts = body.split('<a class="more" href="work.html">See the chart →</a>')
    assert len(parts) == 4, len(parts)
    out = parts[0]
    for i, (h, t) in enumerate(links):
        out += f'<a class="more" href="work.html">See the chart →</a><a class="more" href="{h}">{t}</a>' + parts[i + 1]
    body = out
    chap = '<nav class="chap" aria-label="Pages">' + "".join(
        f'<a href="{h}" class="fd" style="transition-delay:{i*0.05:g}s"><span class="n">0{i+1}</span><span class="t">{t}</span><span class="ar" aria-hidden="true">↗</span></a>'
        for i, (h, t) in enumerate([("work.html", "Work"), ("how-i-work.html", "How I work"), ("blog/index.html", "Blog"), ("about.html", "About")])) + '</nav>'
    body = re.sub(r'<nav class="chap" aria-label="Pages">.*?</nav>', lambda m: chap, body, count=1, flags=re.S)
    picks = [s for s in ["symptom-blogs-traffic-vs-patients", "show-up-in-ai-answers", "healthcare-seo-india"] if s in pages]
    blog_sec = (f'\n  <section class="w rvl">\n    <div class="lab fd"><span>From the blog</span><span><a href="blog/index.html">All {len(pages)} guides</a></span></div>\n    <div class="picks">'
                + "".join(rn(f"blog/{s}.html", CL[pages[s]["cluster"]][1], pages[s]["title"]) for s in picks) + '</div>\n  </section>\n')
    body = body.replace('  <section class="w rvl">\n    <div class="lab fd"><span>More</span></div>', blog_sec + '  <section class="w rvl">\n    <div class="lab fd"><span>More</span></div>', 1)
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": BASE + "/#site", "url": BASE + "/", "name": "SEOheal", "inLanguage": "en-IN", "author": {"@id": PERSON["@id"]}}, PERSON] + xtra("home")}
    h = head("", seo("home", "seo_title", "SEOheal · Found on Google, Maps and AI answers"),
             seo("home", "description", "I get businesses found on Google, Maps and AI answers. Real Search Console results, healthcare to co-living, from Bengaluru."),
             BASE + "/", BASE + "/assets/og/index.jpg", '<link rel="stylesheet" href="blog.css">\n' + ld(graph))
    return h + "\n" + body


def build_work(src, pre, pages):
    body = swap_chrome(body_of(src), "Work")
    body = body.replace('<div class="cur" id="cur">View</div>', '<div class="cur" id="cur" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" stroke="#0b0b0b" stroke-width="2.4" stroke-linecap="round"><circle cx="10.5" cy="10.5" r="6.5"/><path d="M15.5 15.5 21 21"/></svg></div>', 1)
    body = body.replace('<div class="res" id="res"></div>', f'<div class="res" id="res">{pre["res"]}</div><div class="cases-txt" hidden>{pre["cases_txt"]}</div>')
    rows = "".join(rn(f"blog/{s}.html", nm, t) for nm, s, t in CASE_POSTS if s in pages)
    extra = f'''
  <section class="w rvl">
    <div class="lab fd"><span>How each one was done</span></div>
    <div class="howlist">{rows}</div>
  </section>
  <section class="w rvl">
    <div class="aiblk">
      <div class="lab fd"><span>Clicks from Google's AI answers</span></div>
      <div class="big">About 13,000</div>
      <p>That's clicks from AI Overviews and AI Mode across the five sites, 18 May to mid-December 2026, from the generative AI report in Search Console.</p>
      <figure><img src="assets/c1-ai.webp" alt="Search Console generative AI report for one of the five client sites, 9.25K clicks" width="1082" height="315" loading="lazy" decoding="async"><figcaption>One of the five sites: 9.25K clicks from AI features.</figcaption></figure>
      <a class="more-l" href="blog/show-up-in-ai-answers.html">How pages get picked for AI answers →</a>
    </div>
'''
    body = re.sub(r'\n    <a class="next rvl fd" href="approach.html"><small>Next</small><b>What I do <i>→</i></b></a>\n  </section>',
                  lambda m: '\n  </section>' + extra + '    <a class="next rvl fd" href="how-i-work.html"><small>Next</small><b>How I work <i>→</i></b></a>\n  </section>', body, count=1)
    assert "how-i-work.html\"><small>Next" in body
    canon = BASE + "/work.html"
    wtitle = seo("work", "seo_title", "Work: real SEO results from Search Console · SEOheal")
    wdesc = seo("work", "description", "Five SEO results with Google Search Console charts, healthcare and co-living, plus about 13,000 clicks from Google's AI answers.")
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "CollectionPage", "@id": canon, "url": canon, "name": "Work: real SEO results", "description": wdesc,
         "inLanguage": "en-IN", "isPartOf": {"@id": BASE + "/#site"}, "about": {"@id": PERSON["@id"]}, "author": {"@id": PERSON["@id"]},
         "primaryImageOfPage": {"@type": "ImageObject", "contentUrl": BASE + "/assets/c1-ai.webp", "width": 1082, "height": 315,
                                "caption": "One of the five sites: 9.25K clicks from AI features."},
         "hasPart": [{"@type": "WebPage", "url": f"{BASE}/blog/{s}.html", "name": t} for nm, s, t in CASE_POSTS if s in pages]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Work", "item": canon}]},
        PERSON] + xtra("work")}
    h = head("", wtitle, wdesc, canon, BASE + "/assets/og/work.jpg", '<link rel="stylesheet" href="blog.css">\n' + ld(graph))
    return h + "\n" + body


def build_how(approach, content, pre, pages):
    ap = approach[approach.index("<main>"):approach.index("</main>")]
    co = content[content.index("<main>"):content.index("</main>")]
    sections = re.findall(r'  <section class="w rvl">.*?\n  </section>', ap, flags=re.S)
    assert len(sections) == 3
    chat, words, steps = sections
    chat = chat.replace("<span class=\"ln\"><span>People don’t just</span></span><span class=\"ln\"><span>Google anymore.</span></span><span class=\"ln\"><span>They ask AI.</span></span>",
                        "<span class=\"ln\"><span>People still Google.</span></span><span class=\"ln\"><span>Now they ask</span></span><span class=\"ln\"><span>AI too.</span></span>")
    chat = chat.replace(' aria-label="Example: a customer asks an AI assistant and a local business is recommended. Tap for another example."', '')
    words = words.replace('<div class="words" id="words"></div>', f'<div class="words" id="words">{pre["words"]}</div>')
    steps = re.sub(r'(<ol[^>]*id="steps"[^>]*>)(</ol>)', lambda m: m.group(1) + pre["steps"] + m.group(2), steps)
    steps = re.sub(r'\n    <a class="next rvl fd" href="content.html">.*?</a>', '', steps)
    steps = steps.replace('<div class="lab fd"><span>How I work</span></div>', '<div class="lab fd"><span>The order I work in</span></div>')
    cont = re.findall(r'  <section class="w rvl">.*?\n  </section>', co, flags=re.S)[0]
    cont = re.sub(r'\n    <a class="next rvl fd" href="about.html">.*?</a>', '', cont)
    cont = cont.replace('<div class="so">', '<div class="lab fd"><span>Content and reels</span></div>\n    <div class="so">', 1)

    def L(s, t=None):
        return f'<a href="blog/{s}.html">{esc(t or pages[s]["title"])}</a>' if s in pages else esc(t or s)
    kit = [
        ("Research", "Gemini Notebook (the new NotebookLM). I load it with Google's own docs and ask it questions. It answers from those pages and shows where each line came from."),
        ("Drafting and code", "Claude and ChatGPT for first drafts, outlines, regex and small scripts. Then I edit. A draft never goes live the way it came out."),
        ("Audits", "Screaming Frog and Semrush crawl the site. Search Console tells me what Google actually indexed. Then I write the fix list for the developer."),
        ("Keyword and link data", "Ahrefs, Semrush and Moz. Good for competitors. For our own site I trust Search Console over their guesses."),
        ("Reporting", "Search Console and Looker Studio. Calls and enquiries go at the top, because that's what my manager asks about first."),
    ]
    kit_html = "".join(f'<div class="kit-r"><b>{esc(a)}</b><p>{esc(c)}</p></div>' for a, c in kit)
    never = ["AI never has the final word on medical facts.", "No AI draft goes live as it came out, not even a title.",
             "If I can't find where a claim came from, it goes.", "No made-up examples, quotes or numbers.", "If two pages say the same thing, I merge them."]
    tools = f'''
  <section class="w rvl blk">
    <h2>The tools, job by job</h2><div class="kit">{kit_html}</div>
    <p class="more-l">The longer version, with what Google says about AI content: {L("ai-in-my-seo-workflow")}.</p>
  </section>
  <section class="w rvl blk">
    <h2>Automations in my week</h2>
    <div class="kit"><div class="kit-r"><b>LinkedIn, Make.com</b><p>Google Sheets and ChatGPT feed a Make.com flow. It published 26 posts in 90 days, and my profile impressions went from about 560 to 3,951. My best post, though, was a rant about a clinic job post.</p></div>
    <div class="kit-r"><b>Business Profile, n8n</b><p>I built an n8n flow that handles Google Business Profile posts.</p></div></div>
    <p class="more-l">How they're set up: {L("seo-automation-n8n-make")}.</p>
  </section>
  <section class="w rvl blk">
    <h2>This site</h2>
    <p>I'm not a coder. I came from sales. This site is HTML, CSS and a bit of JavaScript, written with Claude. I planned the pages and made the calls, Claude wrote the code with me. It's hosted free on Cloudflare Pages, and the code is public if you want to look.</p>
    <p class="gh"><a class="btn-l" href="{GITHUB}" rel="noopener">See the code on GitHub ↗</a></p>
    <p class="more-l">This site's home page scores 100 on mobile PageSpeed. <a href="https://pagespeed.web.dev/analysis?url=https%3A%2F%2Fseoheal.in%2F&amp;form_factor=mobile" target="_blank" rel="noopener noreferrer">Check it</a>, then <a href="https://pagespeed.web.dev/" target="_blank" rel="noopener noreferrer">check yours</a>.</p>
    <p class="more-l">The full build, mistakes included: {L("how-i-built-seoheal")}.</p>
  </section>
  <section class="w rvl blk">
    <h2>What I never hand to AI</h2><ul class="never">{"".join(f"<li>{esc(n)}</li>" for n in never)}</ul>
    <a class="next rvl fd" href="blog/index.html"><small>Next</small><b>Blog <i>→</i></b></a>
  </section>'''
    main = f'''<main>
  <header class="phead w rvl now">
    <div class="lab fd"><span>How I work</span><span></span></div>
    <h1><span class="ln"><span>Plan first.</span></span><span class="ln"><span>Then the work,</span></span><span class="ln"><span><span class="mk">step by step.</span></span></span></h1>
    <p class="fd">Search, Maps, AI answers, the technical fixes and the content. Plus the tools, and what I keep away from AI.</p>
  </header>
{chat}

{words}

{steps}

{cont}
{tools}
</main>'''
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebPage", "@id": BASE + "/how-i-work.html", "url": BASE + "/how-i-work.html", "name": "How I work", "inLanguage": "en-IN",
         "about": {"@id": PERSON["@id"]}, "author": {"@id": PERSON["@id"]}, "isPartOf": {"@id": BASE + "/#site"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "How I work", "item": BASE + "/how-i-work.html"}]},
        PERSON] + xtra("how-i-work")}
    h = head("", seo("how-i-work", "seo_title", "How I work: SEO, AI answers, content and tools · SEOheal"),
             seo("how-i-work", "description", "How I plan SEO for hospitals and local businesses, the content and reels, the tools and AI I use, and what I never hand to AI."),
             BASE + "/how-i-work.html", BASE + "/assets/og/how-i-work.jpg", '<link rel="stylesheet" href="blog.css">\n' + ld(graph))
    return f'''{h}
<body>
{b.nav_html("", "How I work")}
{main}
{foot_html("")}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="site.js"></script>
</body>
</html>
'''


def build_about(src, contact_src, pre):
    body = swap_chrome(body_of(src), "About")
    body = body.replace('<div class="qs" id="qs"></div>', f'<div class="qs" id="qs">{pre["qs"]}</div>')
    contact = f'''<section class="contact-blk" id="contact">
      <div class="lab fd"><span>Contact</span></div>
      <a class="say" href="{LINKEDIN}"><span class="ln"><span>Let’s</span></span><span class="ln"><span>talk <i>↗</i></span></span></a>
      <p>LinkedIn is quickest. Or email <a href="mailto:{EMAIL}">{EMAIL}</a>. I reply faster than Google indexes a page.</p>
    </section>
    <a class="next rvl fd" href="work.html"><small>Next</small><b>Work <i>→</i></b></a>'''
    body2 = body.replace('<a class="next rvl fd" href="contact.html"><small>Next</small><b>Contact <i>→</i></b></a>', contact, 1)
    assert body2 != body
    if CERTS:
        paa = '  <section class="w rvl">\n    <div class="lab fd"><span>People also ask</span></div>'
        assert paa in body2
        body2 = body2.replace(paa, certs_html() + paa, 1)
    canon = BASE + "/about.html"
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "ProfilePage", "@id": canon, "url": canon, "name": "About Soheal Bakkali", "inLanguage": "en-IN",
         "dateModified": DATE, "mainEntity": {"@id": PERSON["@id"]}, "isPartOf": {"@id": BASE + "/#site"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "About", "item": canon}]},
        dict(PERSON, email="mailto:" + EMAIL, **certs_schema())] + xtra("about")}
    h = head("", seo("about", "seo_title", "About Soheal Bakkali, SEO in Bengaluru · SEOheal"),
             seo("about", "description", "Who I am, how I moved from sales into SEO, answers to the questions people ask, and how to reach me on LinkedIn or email."),
             canon, BASE + "/assets/og/about.jpg", '<link rel="stylesheet" href="blog.css">\n' + ld(graph))
    return h + "\n" + body2


def build_reply_tool(src, out):
    """The Google review reply checker: /tools/review-reply-check. It runs in the browser and sends nothing.
    Its styles and scripts sit inside the page, so a visit in the middle of a deploy can't get half of it."""
    os.makedirs(f"{out}/tools", exist_ok=True)
    T = {f: open(f"{src}/tools/{f}", encoding="utf-8").read().strip() for f in ("reply.css", "reply-rules.js", "reply.js")}
    assert "</" + "script" not in T["reply-rules.js"] + T["reply.js"]
    canon, img = BASE + "/tools/review-reply-check.html", BASE + "/assets/og/review-reply-check.jpg"
    title = seo("review-reply-check", "seo_title", "Google Review Reply Checker for Clinics (Free) · SEOheal")
    desc = seo("review-reply-check", "description", "Paste your clinic's reply to a Google review and see which words give the patient away.")
    graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebApplication", "@id": canon + "#app", "name": "Google review reply checker for clinics", "description": desc, "url": canon,
         "applicationCategory": "BusinessApplication", "operatingSystem": "Any, runs in the browser", "browserRequirements": "Needs JavaScript",
         "isAccessibleForFree": True, "offers": {"@type": "Offer", "price": "0", "priceCurrency": "INR"}, "inLanguage": ["en-IN", "hi"], "image": img,
         "datePublished": TOOL_DATE, "author": {"@id": PERSON["@id"]}, "publisher": {"@id": PERSON["@id"]}, "isPartOf": {"@id": BASE + "/#site"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Google review reply checker", "item": canon}]},
        PERSON] + xtra("review-reply-check")}
    h = head("../", title, desc, canon, img, f'<link rel="stylesheet" href="../blog.css">\n<style>\n{T["reply.css"]}\n</style>\n' + ld(graph))
    body = open(f"{src}/tools/review-reply-check.main.html", encoding="utf-8").read().strip()
    open(f"{out}/tools/review-reply-check.html", "w", encoding="utf-8").write(f'''{h}
<body class="blog">
{b.nav_html("../", "")}
{body}
{foot_html("../")}
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="../site.js" defer></script>
<script>
{T["reply-rules.js"]}
</script>
<script>
{T["reply.js"]}
</script>
</body>
</html>
''')
    b.share_image(f"{out}/assets/og/review-reply-check.jpg", "Does your reply give the patient away?", "Free tool")
    return canon


TOOL_DATE = "2026-12-30"


LINK_RE = re.compile(r'<a ([^>]*?)href="((?:\.\./)?(?:blog/)?)([a-z0-9-]+)\.html(#[^"]*)?"([^>]*)>(.*?)</a>', re.S)


# Sentences that point to a live page and a hidden one: keep the live part (launch builds only).
LAUNCH_FIXES = [
    (", then area pages with genuine local detail using this location pages method.", ", then area pages with genuine local detail for each place you serve."),
    (" and my guide to using Search Console well.", "."),
    (", and my routine is in the Search Console guide.", "."),
    ("This sits under technical SEO for beginners on this blog, and what the method led to", "What the method led to"),
]


def drop_pointers(m, hidden):
    """Drop a sentence whose only job was pointing to a post that isn't live yet."""
    tag, inner = m.group(1), m.group(2)
    if not any(re.search(r'href="[^"]*\b' + h + r'\.html', inner) for h in hidden):
        return m.group(0)
    parts = re.split(r'(?<=[.!?])\s+(?=[A-Z<"\u201c])', inner)
    keep = []
    for sen in parts:
        links = LINK_RE.findall(sen)
        hid = [l for l in links if l[2] in hidden]
        if hid and len(hid) == len(links):
            continue
        keep.append(sen)
    if not keep:
        return ""
    return f"<{tag}>{' '.join(keep)}</{tag}>"


BRAND_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets-extra", "brand")
LOGO_SVG = open(os.path.join(BRAND_DIR, "logo-inline.svg"), encoding="utf-8").read().strip()
BRAND_RE = re.compile(r'(<a class="brand" href="[^"]*")( aria-label="SEOheal, home")?><b>SEO</b><span>heal</span></a>')
ICON_RE = re.compile(r'<link rel="icon" href="((?:\.\./)*|/?)favicon\.svg" type="image/svg\+xml">')


ASSET_VER = {}


def bust(t, out):
    """Add ?v=<content hash> to site.css, blog.css and site.js, so browsers fetch the new file after a change instead of a cached copy."""
    def rep(m):
        name = m.group(2)
        if name not in ASSET_VER:
            ASSET_VER[name] = hashlib.sha256(open(os.path.join(out, name), "rb").read()).hexdigest()[:10]
        return f'{m.group(1)}{name}?v={ASSET_VER[name]}"'
    return re.sub(r'((?:href|src)="(?:\.\./)*/?)(site\.css|blog\.css|site\.js)"', rep, t)


# Fonts served from seoheal.in itself (same Inter and Caveat files Google Fonts sends, latin and latin-ext),
# so the page doesn't wait on two other servers before it can show text. Both fonts are free to self-host (OFL).
GFONTS_RE = re.compile(r'<link rel="preconnect" href="https://fonts\.googleapis\.com">\s*<link rel="preconnect" href="https://fonts\.gstatic\.com" crossorigin>\s*<link href="https://fonts\.googleapis\.com/css2\?[^"]*" rel="stylesheet">')
LOCAL_FONTS = ('<link rel="preload" href="/assets/inter-latin.woff2" as="font" type="font/woff2" crossorigin>'
               '<link rel="preload" href="/assets/caveat-latin.woff2" as="font" type="font/woff2" crossorigin>'
               "<style>@font-face {font-family:'Caveat';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/caveat-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF;}@font-face {font-family:'Caveat';font-style:normal;font-weight:700;font-display:swap;src:url(/assets/caveat-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}@font-face {font-family:'Inter';font-style:normal;font-weight:300 800;font-display:swap;src:url(/assets/inter-latin-ext.woff2) format('woff2');unicode-range:U+0100-02BA,U+02BD-02C5,U+02C7-02CC,U+02CE-02D7,U+02DD-02FF,U+0304,U+0308,U+0329,U+1D00-1DBF,U+1E00-1E9F,U+1EF2-1EFF,U+2020,U+20A0-20AB,U+20AD-20C4,U+2113,U+2C60-2C7F,U+A720-A7FF;}@font-face {font-family:'Inter';font-style:normal;font-weight:300 800;font-display:swap;src:url(/assets/inter-latin.woff2) format('woff2');unicode-range:U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD;}</style>")


def local_fonts(t):
    return GFONTS_RE.sub(lambda m: LOCAL_FONTS, t)


# Reveals what is already on the first screen two frames after the first paint, before site.js has
# downloaded. Same check as site.js (15% visible, bottom 6% ignored) and the same fade, just sooner.
EARLY_REVEAL = ("<script>requestAnimationFrame(()=>requestAnimationFrame(()=>{const h=innerHeight*.94;"
                "for(const e of document.querySelectorAll('.rvl,.now')){const r=e.getBoundingClientRect();"
                "if(r.height&&(Math.min(r.bottom,h)-Math.max(r.top,0))/r.height>=.15)e.classList.add('in')}}))</script>")


def early_reveal(t):
    """Put EARLY_REVEAL just before the site.js tag, once per page."""
    if EARLY_REVEAL in t:
        return t
    return re.sub(r'(<script src="(?:\.\./)*/?site\.js)', EARLY_REVEAL.replace("\\", "\\\\") + r"\1", t, count=1)


def apply_brand(t):
    """Swap the text wordmark for the SEOheal logo, and the old favicon link for the full icon set."""
    t = BRAND_RE.sub(lambda m: m.group(1) + ' aria-label="SEOheal, home">' + LOGO_SVG + "</a>", t)
    return ICON_RE.sub(lambda m: (f'<link rel="icon" href="{m.group(1)}favicon.ico" sizes="32x32">'
                                  f'<link rel="icon" href="{m.group(1)}favicon.svg" type="image/svg+xml">'
                                  f'<link rel="icon" href="{m.group(1)}favicon-48.png" sizes="48x48" type="image/png">'
                                  f'<link rel="apple-touch-icon" href="{m.group(1)}apple-touch-icon.png">'), t)


def finish(out, live, all_posts, pretty):
    """Unlink posts that aren't published yet, and (for Cloudflare) drop .html from every URL."""
    hidden = all_posts - live
    for root, _, files in os.walk(out):
        for f in files:
            if not f.endswith((".html", ".xml", ".txt")) or re.match(r"google[0-9a-f]{16}\.html$", f):
                continue
            path = os.path.join(root, f)
            t = open(path, encoding="utf-8").read()
            o = t
            if f.endswith(".html"):
                t = local_fonts(early_reveal(bust(apply_brand(t), out)))
            if hidden:
                t = re.sub(r"<(p|li)>(.*?)</\1>", lambda m: drop_pointers(m, hidden), t, flags=re.S)
                t = LINK_RE.sub(lambda m: m.group(6) if m.group(3) in hidden else m.group(0), t)
                for a, b_ in LAUNCH_FIXES:
                    t = t.replace(a, b_)
            if pretty:
                t = re.sub(re.escape(BASE) + r"/((?:[a-z0-9-]+/)*)index\.html", BASE + r"/\1", t)
                t = re.sub(re.escape(BASE) + r"/([a-z0-9/-]+)\.html", BASE + r"/\1", t)
                def rel(m):
                    pre, stem, frag = m.group(1), m.group(2), m.group(3) or ""
                    if stem == "index" or stem.endswith("/index"):
                        stem = stem[:-5]
                        if not stem and not pre:
                            stem = "./"
                    return f'href="{pre}{stem}{frag}"'
                t = re.sub(r'href="(/?(?:\.\./)*)((?:[a-z0-9-]+/)*[a-z0-9-]+)\.html(#[^"]*)?"', rel, t)
            if t != o:
                open(path, "w", encoding="utf-8").write(t)
    if hidden:
        for root, _, files in os.walk(out):
            for f in files:
                if f.endswith(".html"):
                    t = open(os.path.join(root, f), encoding="utf-8").read()
                    for h in hidden:
                        if re.search(r'href="[^"]*\b' + h + r'(\.html)?["#]', t):
                            raise SystemExit(f"{f} still links to unpublished post {h}")


def main():
    src, pdir, out, ai_chart = sys.argv[1:5]
    opts = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[5:])
    all_posts = {f[:-3] for f in os.listdir(pdir) if f.endswith(".md")}
    load_main(os.path.join(os.path.dirname(os.path.abspath(pdir)), "main"))
    if "blog" in MAIN:
        b.BLOG_SEO.update({k: MAIN["blog"].get(k) for k in ("seo_title", "description", "_extra")})
    if os.path.exists(out):
        shutil.rmtree(out)
    os.makedirs(f"{out}/blog"); os.makedirs(f"{out}/assets/og")
    for f in os.listdir(f"{src}/assets"):
        shutil.copy(f"{src}/assets/{f}", f"{out}/assets/{f}")
    shutil.copy(ai_chart, f"{out}/assets/c1-ai.webp")
    load_certs(os.path.join(os.path.dirname(os.path.abspath(pdir)), "certificates.yml"), out)
    pages = {k: v for k, v in b.load_pages(pdir).items() if k not in b.EXCLUDE}
    if opts.get("launch"):
        keep = [l.strip() for l in open(opts["launch"], encoding="utf-8") if l.strip() and not l.startswith("#")]
        missing = [k for k in keep if k not in pages]
        if missing:
            raise SystemExit("launch list names posts that don't exist: " + ", ".join(missing))
        pages = {k: v for k, v in pages.items() if k in keep}
    for k, v in pages.items():
        if v.get("cluster") not in CL:
            raise SystemExit(f"{k}: cluster must be one of {', '.join(CL)}")
    SLUGS = b.all_slugs(pages)
    js = open(f"{src}/site.js", encoding="utf-8").read()
    pre = b.prerender(js)
    open(f"{out}/site.js", "w").write(b.patch_js(js))
    css = open(f"{src}/site.css", encoding="utf-8").read()
    css = css.replace("--dim:#5a5955", "--dim:#7c7b75").replace("color:#55544f", "color:#4a4944").replace(
        ".wd .t{font-weight:600;text-transform:uppercase;font-size:clamp(36px,9vw,108px);letter-spacing:-.045em;line-height:.92;color:#2c2c2a",
        ".wd .t{font-weight:600;text-transform:uppercase;font-size:clamp(36px,9vw,108px);letter-spacing:-.045em;line-height:.92;color:#686762")
    css += "\n.foot .row .fl{display:flex;flex-wrap:wrap;gap:8px 18px}\n.cases-txt[hidden]{display:none}\n" + V2_CSS
    open(f"{out}/site.css", "w").write(css)
    shutil.copy(os.path.join(os.path.dirname(__file__), "blog.css"), f"{out}/blog.css")
    # favicon set from the final SEOheal logo (assets-extra/brand)
    for f in ("favicon.svg", "favicon.ico", "favicon-48.png", "apple-touch-icon.png"):
        shutil.copy(os.path.join(BRAND_DIR, f), f"{out}/{f}")
    R = lambda n: open(f"{src}/{n}", encoding="utf-8").read()
    open(f"{out}/index.html", "w").write(build_index(R("index.html"), pre, pages))
    open(f"{out}/work.html", "w").write(build_work(R("work.html"), pre, pages))
    open(f"{out}/how-i-work.html", "w").write(build_how(R("approach.html"), R("content.html"), pre, pages))
    open(f"{out}/about.html", "w").write(build_about(R("about.html"), R("contact.html"), pre))
    for stem, title in [("index", "Found on Google, Maps and AI answers"), ("work", "The receipts: five real SEO results"),
                        ("how-i-work", "How I work: plan first, then the work"), ("about", "About Soheal Bakkali")]:
        b.share_image(f"{out}/assets/og/{stem}.jpg", title, "SEOheal")
    for slug in SLUGS:
        p = pages[slug]
        html = b.blog_page(p, pages)
        html = html.replace('<a href="../lab.html">how I work with it</a>', '<a href="../how-i-work.html">how I work with it</a>')
        html = html.replace('<p class="made">', AUTHOR_BOX.format(p="../") + '\n      <p class="made">', 1)
        assert "lab.html" not in html
        open(f"{out}/blog/{slug}.html", "w").write(html)
        b.share_image(f"{out}/assets/og/{slug}.jpg", p["title"], CL[p["cluster"]][1])
    open(f"{out}/blog/index.html", "w").write(b.blog_index(pages))
    b.share_image(f"{out}/assets/og/blog.jpg", "How I do SEO, step by step.", "Blog")
    tool_url = build_reply_tool(src, out)
    newest = max([DATE] + [pages[s]["updated"] for s in SLUGS])
    urls = [(BASE + "/", DATE), (BASE + "/work.html", DATE), (BASE + "/how-i-work.html", DATE), (BASE + "/about.html", DATE), (BASE + "/blog/", newest), (tool_url, TOOL_DATE)] + [(f"{BASE}/blog/{s}.html", pages[s]["updated"]) for s in SLUGS]
    open(f"{out}/sitemap.xml", "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
                                          "".join(f"  <url><loc>{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
    open(f"{out}/robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n")
    rfc = datetime.strptime(DATE, "%Y-%m-%d").strftime("%a, %d %b %Y 06:00:00 +0530")
    items = "".join(f'  <item><title>{esc(pages[s]["title"])}</title><link>{BASE}/blog/{s}.html</link><guid>{BASE}/blog/{s}.html</guid><pubDate>{datetime.strptime(pages[s]["published"], "%Y-%m-%d").strftime("%a, %d %b %Y 06:00:00 +0530")}</pubDate><description>{esc(pages[s]["description"])}</description></item>\n' for s in SLUGS)
    open(f"{out}/blog/feed.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom">\n<channel>\n  <title>SEOheal blog</title>\n  <link>{BASE}/blog/</link>\n  <atom:link href="{BASE}/blog/feed.xml" rel="self" type="application/rss+xml"/>\n  <description>Step-by-step SEO guides by Soheal Bakkali, Bengaluru.</description>\n  <language>en-in</language>\n  <lastBuildDate>{rfc}</lastBuildDate>\n{items}</channel>\n</rss>\n')
    open(f"{out}/google9bbc56eed07f3218.html", "w").write("google-site-verification: google9bbc56eed07f3218.html")
    key = hashlib.sha256(b"seoheal-indexnow-2026").hexdigest()[:32]
    open(f"{out}/{key}.txt", "w").write(key)
    open(f"{out}/_headers", "w").write("/assets/*\n  Cache-Control: public, max-age=31536000, immutable\n/*.css\n  Cache-Control: public, max-age=86400\n/*.js\n  Cache-Control: public, max-age=86400\n")
    ext = "" if opts.get("pretty") else ".html"
    red = "" if opts.get("pretty") else "# the free netlify.app address sends everyone to the real domain\nhttps://seoheal.netlify.app/*   https://seoheal.in/:splat   301!\n\n"
    red += "# old pages moved in the Dec 2026 restructure (permanent)\n"
    for old in ("approach", "content", "lab"):
        red += f"/{old}.html   /how-i-work{ext}   301\n/{old}   /how-i-work{ext}   301\n"
    red += f"/contact.html   /about{ext}#contact   301\n/contact   /about{ext}#contact   301\n"
    open(f"{out}/_redirects", "w").write(red)

    nf = b.head_html("", "Page not found · SEOheal", "This page does not exist.", BASE + "/404.html", BASE + "/assets/og/index.jpg").replace(f'<link rel="canonical" href="{BASE}/404.html">', '<meta name="robots" content="noindex">').replace('href="favicon.svg"', 'href="/favicon.svg"').replace('href="site.css"', 'href="/site.css"')
    open(f"{out}/404.html", "w").write(nf + f'\n<body>\n{b.nav_html("/", "")}\n<main class="w"><header class="phead"><h1>Not here.</h1><p>This page moved or never existed. Try the <a href="/blog/index.html">blog</a> or go <a href="/index.html">home</a>.</p></header></main>\n{foot_html("/")}\n<script src="/site.js" defer></script>\n</body>\n</html>\n')
    finish(out, set(pages), all_posts, pretty=bool(opts.get("pretty")))
    print("v2 built", len(pages), "posts", "(clean URLs)" if opts.get("pretty") else "")


if __name__ == "__main__":
    main()
