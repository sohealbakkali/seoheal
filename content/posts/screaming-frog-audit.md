---
slug: screaming-frog-audit
title: "A Screaming Frog SEO audit, step by step, from crawl to fix list"
seo_title: "Screaming Frog SEO Audit, Step by Step · SEOheal"
description: "A Screaming Frog SEO audit from first crawl to fix list: the Issues tab, custom extraction, log files, and how to sort it all before the developer sees it."
keyword: Screaming Frog SEO audit
secondary_keywords: ["Screaming Frog tutorial", "SEO Spider custom extraction", "log file analysis basics"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: technical
hub: false
answer: "A Screaming Frog SEO audit means crawling your site with the SEO Spider, then checking response codes, titles, headings, canonicals, directives and images, and exporting the Issues report. Custom extraction pulls any extra detail from every page, and server logs show what Googlebot really crawled. The audit only counts once it becomes a short, sorted fix list a developer can ship."
related: [regex-for-seo, seo-tools-compared, show-up-in-ai-answers]
sources:
  - name: "Screaming Frog: SEO Spider"
    url: https://www.screamingfrog.co.uk/seo-spider/
  - name: "Screaming Frog: SEO Spider pricing"
    url: https://www.screamingfrog.co.uk/seo-spider/pricing/
  - name: "Screaming Frog: SEO Spider FAQ"
    url: https://www.screamingfrog.co.uk/seo-spider/faq/
  - name: "Screaming Frog: Over 300 SEO issues and how to fix them"
    url: https://www.screamingfrog.co.uk/seo-spider/issues/
  - name: "Screaming Frog: Web scraping and custom extraction tutorial"
    url: https://www.screamingfrog.co.uk/seo-spider/tutorials/web-scraping/
  - name: "Screaming Frog: Log File Analyser"
    url: https://www.screamingfrog.co.uk/log-file-analyser/
  - name: "Google: Verify requests from Google crawlers and fetchers"
    url: https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests
  - name: "Search Console Help: Crawl Stats report"
    url: https://support.google.com/webmasters/answer/9679690
  - name: "Google: Block Search indexing with noindex"
    url: https://developers.google.com/search/docs/crawling-indexing/block-indexing
  - name: "Google: Redirects and Google Search"
    url: https://developers.google.com/search/docs/crawling-indexing/301-redirects
---

Screaming Frog says its SEO Spider identifies over 300 SEO issues, warnings and opportunities. Forward all 300 to a developer and watch what happens: they pick the three easy ones, or the file sits in an inbox until the next "any update?" call.

So I'll start this Screaming Frog SEO audit where most guides end, with the fix list. On clinic and hospital sites the crawl always turns up technical issues, every time, so finding them is the easy part. Getting them fixed is the work. Once you know what the fix list needs, you'll know what to look for in the crawl, and the steps after that will make more sense.

## The fix list developers actually ship

A good audit report for developers is a short task list. Charts, a score out of 100 and hundreds of red warnings make a report look busy. They don't get anything fixed.

Every row needs five columns:

1. **Issue.** Words a non-SEO understands. "Service page has a noindex tag" beats "Indexability: non-indexable".
2. **Pages or template.** "The doctor profile template" tells the developer to fix it once, not 40 times.
3. **Why it matters, in one line.** Base it on an official doc and link it. That ends the argument before it starts.
4. **Done means.** A test the developer can check. "Page returns 200" can be checked. "Improve redirects" can't.
5. **Priority.** Set by what it costs in enquiries, whatever colour the warning is.

Here's a template you can copy:

| # | Issue | Pages or template | Why it matters (one line) | Done means | Priority |
|---|---|---|---|---|---|
| 1 | Service pages carry noindex | /services/ template | Google removes noindex pages from Search ([Google](https://developers.google.com/search/docs/crawling-indexing/block-indexing)) | No noindex in page source or response headers | High |
| 2 | Moved page uses a temporary redirect | /old-page/ to /new-page/ | Temporary redirects keep the old URL in results ([Google](https://developers.google.com/search/docs/crawling-indexing/301-redirects)) | Old URL returns 301 straight to the new URL, one hop | High |
| 3 | Internal links point to 404 pages | 12 source pages, list attached | Visitors and crawlers hit dead ends | Links updated, no internal 4xx in a recrawl | Medium |
| 4 | Service pages have no tap-to-call link | Service template | Mobile visitors can't call in one tap | Every service page shows a `tel:` link in a recrawl | Medium |
| 5 | Blog images missing alt text | Blog template | Alt text is how Google and screen readers understand images | Alt text filled on new and top 20 posts | Low |

### Deciding the priority

Ask three questions, in this order. Does it touch pages that bring leads, meaning service, contact and booking pages and the blogs that actually get clicks? How many pages does it hit? A template issue beats a one-off. And how much effort is it? A five-minute fix with big impact goes first, while a two-week rebuild with small impact waits.

Some rows need a decision before anyone can code: which of two duplicate pages stays, or whether an old page should redirect at all. That call belongs to the SEO, so make it before the row goes out.

### Habits that get fixes shipped

Group rows by template so one fix clears many pages. Next to every technical term, add one line a non-SEO can follow. Send ten rows in the first batch, then ship, check and send the next ten. And say thank you when something gets fixed, because the developer will remember it next time.

If the developer has to call you to understand a row, that row isn't finished.

## What the SEO Spider sees, and what it can't

The SEO Spider is a crawler. It starts at one page and follows every link it can find, the way a search engine bot does, and records what's on each URL: whether it loaded, broke or redirected, its title, description and h1, any canonical or noindex, and the images and structured data on it.

It can't tell you what Google did with each page. A page can look perfect in the crawl and still be missing from Google, so pair every crawl with Search Console. My [beginner's guide to technical SEO](technical-seo-for-non-coders.html) covers how the two fit together, Page indexing statuses included. The crawler also has no idea which pages make you money. That judgment is yours.

## Before you crawl

Ten minutes of checks here saves a wasted afternoon.

**Licence.** The free version crawls up to 500 URLs and, per the [product page](https://www.screamingfrog.co.uk/seo-spider/), doesn't give full access to the configuration or saving crawls. As of Dec 2026, the [pricing page](https://www.screamingfrog.co.uk/seo-spider/pricing/) shows €245 per licence per year. Count URLs, not pages: images, PDFs, CSS files and old redirects all count, so a 250-page site can cross 500 URLs once everything is in.

**Access.** Some hosts and security tools block unknown crawlers. Screaming Frog's [FAQ](https://www.screamingfrog.co.uk/seo-spider/faq/) covers the two errors you'll hit most:

| Error | What it means | What to try |
|---|---|---|
| 403 Forbidden | The server or security layer refuses the crawler | Set a browser user-agent, or ask the developer to allowlist your IP and the Screaming Frog user-agent |
| 429 Too Many Requests | You're crawling too fast for the server | Lower the crawl speed |

Tell the developer before you crawl a live site. A fast crawl on cheap hosting can slow the site for real visitors.

**JavaScript.** By default the SEO Spider doesn't run JavaScript. If menus, prices or text load with JavaScript, switch on rendering in the configuration. It's slower, so test it on a few URLs first.

## The crawl, step by step

**Step 1. Start the crawl.** Enter the homepage and press Start. To crawl one section, like `/blog/`, enter that folder and pick Subfolder from the switcher; the folder URL must return a 200 and link to other pages inside it. Include and Exclude rules take regular expressions, so `.*\?price.*` skips URLs with a price filter. Test those patterns before a big crawl. My [regex guide for SEO](regex-for-seo.html) has tested ones to copy.

**Step 2. Read the Crawl Overview.** Reports, then Crawl Overview, shows URLs found, crawled and blocked, content types and response codes on one screen. It tells you how big the problem is before you open a single tab.

**Step 3. Response codes.** A 200 means the page works. A 3xx is a redirect: one hop is fine, but update internal links that point at redirects. A 4xx is broken, and fixing the link at its source is often easier than fixing the page. A 5xx is a server error, so tell the developer the same day.

**Step 4. Titles, meta descriptions and h1.** Look for missing and duplicate ones. Duplicates usually come from a template, and one template fix can clear a hundred rows.

**Step 5. Canonicals and directives.** The costly mistakes hide here. Look first for any page you want in Google that carries noindex. If it's a main service page, it goes to the top of the list.

**Step 6. Images and structured data.** Check for missing alt text, and see which templates carry schema and which don't.

**Step 7. Export.** Bulk Export, then Issues, saves every issue with its inlinks as a spreadsheet. Keep that file for yourself and turn it into the fix list above.

## Reading the Issues tab without panic

Screaming Frog's [issues reference](https://www.screamingfrog.co.uk/seo-spider/issues/) sorts findings into three types, and only one of them means "fix this":

| Type | Screaming Frog's meaning | How I read it |
|---|---|---|
| Issue | An error that should ideally be fixed | If it touches lead pages, it goes on the list |
| Warning | Not necessarily a problem, but should be checked | Look, decide, often leave |
| Opportunity | A potential improvement | Batch for later |

Each also gets a High, Medium or Low priority, which Screaming Frog says reflects potential impact "rather than definitive action." Read it as a hint. A missing meta description on a three-year-old blog is an issue. So is a noindex on the appointment page. Only one of them costs calls this week.

## Custom extraction: pull any detail from every page

Custom extraction tells the crawler to copy one specific thing from every page: the author, the last updated date, the phone link. Your crawl turns into a spreadsheet you designed.

From the [custom extraction tutorial](https://www.screamingfrog.co.uk/seo-spider/tutorials/web-scraping/): it needs a paid licence, you can set up to 100 extractors, and you point at the data with XPath, CSSPath or Regex (regex is handy for things like JSON inside a script). Results show in the Custom Extraction tab and as columns in the Internal tab. It reads raw HTML by default, so turn on rendering if the detail loads with JavaScript.

You don't have to write XPath by hand. Open a page in the tool's built-in browser, click the element, and it suggests the expression.

### Extractions worth copying

Each of these was tested on a sample page. Your theme may differ, so test on one page of your own first.

| What you want | Method | Expression | Why it helps |
|---|---|---|---|
| Number of h1s per page | XPath, Function Value | `count(//h1)` | Finds pages with zero or several h1s |
| Open Graph title | XPath | `//meta[@property='og:title']/@content` | Checks how pages look when shared on WhatsApp |
| Last modified date | XPath | `//meta[@property='article:modified_time']/@content` | Finds stale blogs for a refresh list |
| Phone links | XPath | `//a[starts-with(@href,'tel:')]/@href` | Confirms every service page has tap-to-call |
| WhatsApp links | XPath | `//a[contains(@href,'wa.me') or contains(@href,'api.whatsapp.com')]/@href` | Confirms the WhatsApp button exists and points to the right number |
| Schema type in JSON-LD | Regex | `"@type"\s*:\s*"([^"]+)"` | Lists which schema types each template carries |
| Google Tag Manager ID | Regex | `GTM-[A-Z0-9]+` | Finds pages missing the tracking container |

The phone, WhatsApp and Tag Manager rows are the ones tied to leads. A service page with no working call button leaks calls and appointments. A crawl finds every one in minutes.

## Log files for non-coders

A server log is the building's visitor register. Every request to your site, from people and bots, gets written down with the time, the address asked for, the status code returned and the user-agent. It's the only record of what Googlebot actually requested.

You usually can't download logs yourself. Ask the developer or host for the raw access logs for a set period, say the last 30 days. Shared hosting may give limited access or none.

Anyone can write "Googlebot" in a user-agent, so check visits are genuine. Google's [verification guide](https://developers.google.com/crawling/docs/crawlers-fetchers/verify-google-requests) says to look up the IP, confirm the host name ends in `googlebot.com`, `google.com` or `googleusercontent.com`, then confirm that host name points back to the same IP. The [Log File Analyser](https://www.screamingfrog.co.uk/log-file-analyser/) does this on import and flags fakes. Its free version reads 1,000 log lines in one project.

For a first look, check five things: the 404s and 5xx errors bots hit most often; filter URLs and old parameters bots keep revisiting; pages on your site bots never requested (the "Not In Log File" view, after importing your crawl); URLs bots visit that your crawl never found ("Not In URL Data"), which are often orphans or old addresses; and AI bots like GPTBot, ClaudeBot and PerplexityBot, which the analyser has presets for. What to allow or block is in my guide to [getting cited in AI answers](show-up-in-ai-answers.html).

Most small sites can skip logs. Google's [Crawl Stats help](https://support.google.com/webmasters/answer/9679690) says a site with fewer than a thousand pages shouldn't need that report, and Crawl Stats already shows requests, response codes and response time without anyone opening a log. Logs earn their place on large sites, during a migration, or when you need hard proof of what a bot did. Screaming Frog itself recommends the SEO Spider for crawls below 2 million URLs, so very large sites hit memory and storage limits before they hit anything else.

## After "done": recheck in List mode

When the developer says a row is fixed, switch to List mode, paste only the URLs that had problems and crawl again. It takes minutes and saves the awkward "it's still broken" call two weeks later. Then run the same URLs through Search Console's URL Inspection: the crawler confirms the site changed, and Search Console confirms Google noticed.

I crawl sites of 250+ pages with Semrush and Screaming Frog, sort the issues by impact and write fix lists like the one at the top of this page. The kind of sites this work sits behind are on my [results page](../work.html). If you're wondering whether you need a desktop crawler next to a cloud tool, I wrote up [what each SEO tool is good at](seo-tools-compared.html).

## People also ask

### Is Screaming Frog free?

Yes, up to a point. As of Dec 2026, the free version crawls up to 500 URLs per crawl, without full configuration or saved crawls. A yearly paid licence removes the limit and adds features like custom extraction.

### Why does Screaming Frog show 403 errors on my own site?

Your server or a security service is refusing the crawler. Screaming Frog suggests trying a browser user-agent, or asking your developer to allowlist your IP and the Screaming Frog user-agent. If you see 429 instead, slow the crawl down.

### Can Screaming Frog crawl JavaScript websites?

Yes, but not by default. Turn on JavaScript rendering in the configuration, which runs the pages in a built-in Chrome browser. It is slower, so test on a sample of URLs first.

### How do I crawl only one folder in Screaming Frog?

Enter the folder URL, such as your blog section, and choose Subfolder from the switcher next to the URL box. The folder page must load with a 200 and link to other pages inside it, or the crawl finds nothing.

### How do I check if a visit in my server logs is really Googlebot?

Look up the visiting IP address, confirm the host name ends in googlebot.com, google.com or googleusercontent.com, then confirm that host name points back to the same IP. Screaming Frog's Log File Analyser runs this check for you on import.

### What should an SEO audit report for developers include?

One row per issue, with the exact pages or template, one line on why it matters, a clear test for "done", and a priority. Skip scores and charts. Developers need tasks they can start and finish.
