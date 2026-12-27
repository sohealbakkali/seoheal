---
slug: google-search-console-guide
title: "How to use Google Search Console: the complete guide, AI reports included"
seo_title: "How to Use Google Search Console: Full Guide · SEOheal"
description: "How to use Google Search Console: setup, the Performance and Generative AI reports, indexing fixes, URL Inspection and a weekly routine for busy sites."
keyword: how to use Google Search Console
secondary_keywords: ["Search Console performance report", "page indexing report", "URL inspection tool", "AI Overviews in Search Console"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: measure
hub: false
answer: "To use Google Search Console, verify your site, submit a sitemap, then check a few reports on a routine: Performance for clicks and queries, Page indexing for pages Google left out, URL Inspection for new pages, and the Generative AI report for AI Overviews and AI Mode. Google emails new issues, and suggests a look about once a month or after changes."
related: [seo-reporting-leads, content-refresh, regex-for-seo, technical-seo-for-non-coders, show-up-in-ai-answers, seo-beyond-google]
sources:
  - name: "Google Search Central: How to use Search Console"
    url: https://developers.google.com/search/docs/monitor-debug/search-console-start
  - name: "Google Search Console Help: Verify your site ownership"
    url: https://support.google.com/webmasters/answer/9008080
  - name: "Google Search Console Help: Performance report (Search results)"
    url: https://support.google.com/webmasters/answer/7576553
  - name: "Google Search Console Help: Performance report, advanced filtering and comparison"
    url: https://support.google.com/webmasters/answer/17011165
  - name: "Google Search Console Help: Insights report"
    url: https://support.google.com/webmasters/answer/16308503
  - name: "Google Search Console Help: Generative AI performance report (Search)"
    url: https://support.google.com/webmasters/answer/16984139
  - name: "Google Search Console Help: Search generative AI control"
    url: https://support.google.com/webmasters/answer/16908024
  - name: "Google Search Console Help: Page indexing report"
    url: https://support.google.com/webmasters/answer/7440203
  - name: "Google Search Console Help: URL Inspection tool"
    url: https://support.google.com/webmasters/answer/9012289
  - name: "Search Engine Roundtable (Barry Schwartz): Crawled or discovered, currently not indexed, a site quality issue"
    url: https://www.seroundtable.com/google-crawled-discovered-currently-not-indexed-42507.html
---

Verify your site, submit a sitemap, then check a handful of reports on a routine. That's how to use Google Search Console day to day: Performance for clicks and queries, Page indexing for pages Google left out, URL Inspection for anything new, and the Generative AI report for AI Overviews and AI Mode. Google emails you when it finds new issues, so you don't have to log in daily.

So why give it an hour a week? Because it's the only place Google tells you, for your own site, which searches showed your pages and which ones got the click. Across the 5 client sites I worked on, Search Console logged 82,477 clicks and 94.5 lakh impressions from Aug 2025 to Dec 2026, and no other tool gives you those numbers straight from Google. On an active site, an hour covers it: about 20 minutes on the Performance report, the rest on new pages and whichever monthly report is due.

Every feature below matches Google's own help pages as of Dec 2026.

## Google's own four steps

Search Console is free. You don't need it to appear in Google, but without it you can't see what Google sees. Google's [getting started page](https://developers.google.com/search/docs/monitor-debug/search-console-start) gives four steps:

1. Verify that you own the site.
2. Check that Google can find and read your pages.
3. Consider submitting a sitemap.
4. Monitor your search performance.

How often should you look? Google says there is "no need to sign in to the tool every day" and suggests around once a month, or when you change the site. On an active site, a short weekly look catches problems sooner, and the routine near the end shows what to check.

### What I open first on a new site

When a new site lands on my desk, I open three things before I touch anything: Google Search Console, Semrush and Ahrefs. Then I go through the site in every aspect, what's there and what's not. Search Console is the only one of the three that shows Google's own numbers for the site, so I start there and use the other two to fill in what it can't show, like competitors and backlinks. If the site has no Search Console access yet, getting it is job one. How the paid tools compare is in [my SEO tools comparison](seo-tools-compared.html).

## Set up your property the right way

Pick a Domain property if you can, because it covers every version of your site. Verify it with a DNS record, and never delete that record afterwards.

Search Console has [two property types](https://support.google.com/webmasters/answer/9008080):

| Feature | Domain property | URL-prefix property |
|---|---|---|
| Example | example.com | https://www.example.com/ |
| Covers | All subdomains, http and https | Only that exact prefix |
| Verification | DNS record only | HTML file, HTML tag, Google Analytics, Google Tag Manager, or DNS |
| Best for | Seeing the whole site in one place | A section, or when you can't touch DNS |

Keep the verification token in place. Remove the file, tag or DNS record and you lose verification, because Search Console checks again from time to time. A bonus of DNS: verify a URL-prefix property that way and you're auto-verified for the Domain property too.

Remember one warning from Google's users page: if you see an owner you don't recognise, you might have been hacked.

### Owners and users

Search Console has four roles: Owner, Full user, Restricted user and Associate. Only owners can add or remove people.

- **Owner** has full control. A verified owner has a token. A delegated owner was added by a verified owner.
- **Full user** sees all data and can take some actions, like submitting sitemaps.
- **Restricted user** has view rights on most data.
- **Associate** is a linked account, like Merchant Center, that can't open your data.

To add someone: Settings, then Users and permissions, then Add user. As of Dec 2026, a property can have up to 100 non-owners. When an agency or outside helper leaves, remove their token from the site as well, or they can simply verify again.

## The Performance report: clicks and queries for your site

The Performance report shows how many times your site appeared in Google and how many people clicked. Open it first. Nothing else gives these numbers for your own site.

### The four metrics

Here is how Google's [Performance report help](https://support.google.com/webmasters/answer/7576553) defines them:

| Metric | Google's definition |
|---|---|
| Clicks | Times someone clicked your site from Google Search results |
| Impressions | Times your site appeared in Search results |
| CTR | Clicks divided by impressions |
| Average position | The average position of your topmost result |

Average position needs care. In the chart it's for the whole site; in the table it's for that one row. A heart hospital site I worked on moved from an average position of 20.2 to 8.5, page 2 to page 1 on average. Most of that change came in the first three months, and the first month was a partial month, so don't read it as a steady climb. It's also an average, so individual keywords can sit well above or below 8. Google's own advice is to "focus more on trends in impressions and clicks than on position alone."

### Dimensions and search types

The tabs under the chart split the data six ways: Queries, Pages, Countries, Devices, Search appearance and Dates. Pages means the final URL after redirects. Dates are in Pacific Time, so a "day" won't line up with Indian time.

Don't skip the Devices tab if your audience is in India. Across the 5 client sites I worked on, about 80% of clicks came from mobile.

The Search type filter has more options now than most guides show:

- **Web: text-based** for normal typed searches.
- **Web: multimodal** for image-based searches, including Google Lens and Circle to Search.
- **Image, Video** and **News** for those tabs.

Discover and Google News have their own reports, and they only appear with enough traffic.

### Filters, regex and compare

Filters let you cut the data by query, page, country, device and more, all at once. Google's [filtering help](https://support.google.com/webmasters/answer/17011165) covers the details.

Regex filters sit under "Custom (regex)". They use RE2 syntax, they aren't case-sensitive by default, and they match part of the text unless you use `^` or `$`.

Compare puts two values of one dimension side by side: two date ranges, two countries, two devices. You get one comparison at a time.

Expect totals to change when you filter by query or URL. Google puts this down to data truncation and anonymized queries being left out.

Regex is where Search Console gets fun. On a multi-speciality hospital site I work on, one Hindi fever food query had 10,856 impressions and 9 clicks at an average position of 9.0 (1 Feb to 11 Dec 2026), and a one-line regex for Devanagari script finds queries like that in seconds. Copy-ready, tested patterns are on my [regex for SEO page](regex-for-seo.html).

### The branded filter

Search Console can now split queries into branded and non-branded for you, with data from March 11, 2025. As of Dec 2026, it doesn't work for sub-properties or sites with few impressions, and Google warns the classification may be inaccurate. It replaces most old regex workarounds anyway. Use the filter, then spot-check it once with your own brand regex.

### A few smaller features

Google's common tasks page mentions annotations, so you can mark the day a change went live. Use them. Three months later nobody remembers when the new menu went up.

The newest data shows as a dotted line. It's preliminary and can still change, so don't panic about today.

There's also an AI configuration tool, an experimental helper that builds filters from a typed request. As of Dec 2026, Google limits it to 20 requests a day per user, and Google says it may produce filters that don't match your request. Check what it builds before you trust it.

### Questions to ask the Performance report

1. Did clicks go up or down? Which pages caused it?
2. Which pages have many impressions but low CTR? Google suggests sorting by CTR and revising titles and descriptions.
3. Which pages sit just below page one? Those are refresh candidates, and my [content refresh method](content-refresh.html) covers what to change.
4. Which new queries appeared that no page targets yet?

Don't try to read every number. Find the one that changed and ask why.

## The Insights report: the one-screen summary

The Insights report shows top content, trending pages, top queries, countries and traffic sources on one screen. It's slowly replacing the old standalone Search Console Insights.

The [Insights report](https://support.google.com/webmasters/answer/16308503) has these cards:

| Card | What it shows |
|---|---|
| Clicks and impressions | Totals for the period |
| Your content | Top, trending up and trending down pages |
| Queries leading to your content | Top and trending queries, in two parts: all search results, and Search generative AI features |
| Top countries | Where people who clicked are |
| Branded and non-branded traffic | Brand searches against general searches |
| Additional traffic sources | Image, Video, News and Discover clicks |

Two details catch people out. Trending is sorted by the change in clicks, not the percentage change. And on bigger sites, queries come in groups, each "named after the best-performing query within that group."

It's still rolling out, so you may not have it yet.

## AI Overviews and AI Mode in Search Console

Search Console shows AI Overviews and AI Mode data in two places: the Generative AI performance report, and the AI card in the Insights report. Between them you can see which pages earn AI clicks and which topics you appear for.

### The Generative AI performance report

What the [Generative AI report](https://support.google.com/webmasters/answer/16984139) covers:

- **Covers:** AI Overviews and AI Mode, and Google expects to add more.
- **Doesn't cover:** Search Labs experiments, the Gemini app or other Google products. Discover has its own Generative AI report.
- **Metrics:** clicks, impressions and CTR.
- **Tabs:** Pages, Countries, Dates and Devices. There is no Queries tab and no position metric.
- **Rollout:** "As of August 31, 2026, we've rolled out these insights to all properties worldwide."
- **Availability:** the report usually doesn't appear until a property has enough impressions in these features.

What those clicks added up to on client sites is on my [work page](../work.html).

Watch one counting rule. The chart is counted by property, so two links from your site in one AI answer count as one impression. The table by page is counted by page. That's why chart and table totals don't always match.

### Impression share in the Insights report

Impression share is the percentage of AI responses for a query group that included a link to your site. Google shows it as a range (0 to 20%, 20 to 40% and so on). As of Dec 2026, it appears only for groups with at least 100 impressions.

Treat it as a direction. Nobody should be reporting "20 to 40%" to two decimals.

### Reading the AI data

Google's page on AI features suggests a few uses. As steps:

1. **Open the Pages tab.** Read the top pages the way a patient or student would. Is the answer near the top?
2. **Study high-CTR pages.** Google suggests asking what makes them work, and even comparing CTR with other metrics in a bubble chart.
3. **Use Compare.** Separate pages that earn clicks steadily from pages that spike and fade.
4. **Read the trending-up query groups.** They can point to your next page.
5. **Check impression share on core topics.** If share is low on a topic that brings you business, Google suggests reviewing or updating that content.

How pages earn these appearances in the first place is a separate topic, covered in my guide to [getting cited in AI answers](show-up-in-ai-answers.html).

### The Search generative AI control

Search Console has a [Search generative AI control](https://support.google.com/webmasters/answer/16908024) under Settings, with three options:

- **Include** your links and content in Search generative AI features. This is the default.
- **Exclude** them. Your links won't appear, and your crawled content won't be used to generate AI responses.
- **Inherit control from parent**, for properties that sit under a parent property.

The control isn't a ranking signal for other parts of Search, and it doesn't affect AI training. For training, Google points to Google-Extended. Changes generally take a few days.

If a site shows zero AI data, check this setting first. Someone may have switched it off.

### Can you see AI clicks in analytics?

Only partly. Google [adds a parameter](https://developers.google.com/search/docs/monitor-debug/identify-google-search-traffic), `googsrc=ai-uk`, to organic links in AI features, but only for users in the UK. For an Indian audience that covers very little.

There's newer help, though. In December 2026 Google Analytics started showing Search Console's Generative AI pages report once the two are linked, with a gradual rollout. For measuring the leads behind these clicks, see my page on [SEO KPIs that track leads](seo-reporting-leads.html).

## The Page indexing report: what Google left out

The Page indexing report shows how many of your URLs are indexed and why the rest aren't. A page that isn't indexed can't bring a single click.

Start with the "Why pages aren't indexed" table in Google's [Page indexing help](https://support.google.com/webmasters/answer/7440203). It lists reasons like noindex, robots.txt blocks, 404s, redirects, duplicates and server errors. Then check the Source column. Google says you can generally fix only issues where the source is "Website".

Not every excluded URL is a problem. "Alternate page with proper canonical tag" means things are working, and a 404 for a page you removed on purpose is fine.

After a fix, click Validate fix and give it time: validation "typically takes up to about two weeks," sometimes longer.

Small sites can mostly skip this report. Google says: "If your site has fewer than 500 pages, you probably don't need to use this report." A `site:` search and URL Inspection are enough there.

Two reasons confuse everyone: "Discovered, currently not indexed" and "Crawled, currently not indexed". Seeing these at scale can be a quality signal. In November 2026 John Mueller of Google [said](https://www.seroundtable.com/google-crawled-discovered-currently-not-indexed-42507.html) it can mean "Google's quality systems are unconvinced about your site." Fixes for both are in my [technical SEO guide for beginners](technical-seo-for-non-coders.html).

## URL Inspection: one page, in detail

URL Inspection tells you what Google knows about one URL and lets you test the live page. Paste the full URL into the bar at the top of Search Console.

What the [URL Inspection](https://support.google.com/webmasters/answer/9012289) result tells you:

- **"URL is on Google"** means the page is eligible to appear, which isn't a promise that it shows in results.
- **Canonical** shows the user-declared canonical and the Google-selected canonical. If they differ, look closer.
- **Crawl** shows whether robots.txt allowed the crawl and whether Google could fetch the page.
- **Test live URL** checks the page right now. **View tested page** shows a screenshot, the rendered HTML, headers and console messages.
- **Request indexing** asks Google to crawl the page. There is a daily limit and no guarantee of indexing, so for many pages, use a sitemap.

Run it on every important page you publish. It takes a minute and catches noindex tags left over from staging.

## Sitemaps: the list you hand to Google

The Sitemaps report shows whether Google could read your sitemap and how many URLs it found there. You need owner rights to submit one.

Three fields matter:

| Field | What to look for |
|---|---|
| Status | "Success" is good. "Has errors" means some URLs still went through. "Couldn't fetch" needs fixing |
| Last read | When Google last fetched it. An old date is a warning |
| Discovered pages | Roughly the number of URLs you expect? |

Resubmit after major changes. Removing a sitemap from the report doesn't make Google forget the URLs in it, and Google is clear that a URL in a sitemap may still not be crawled or indexed.

## Core Web Vitals: speed as visitors feel it

The Core Web Vitals report shows how fast and stable your pages feel to people who actually visit, using Chrome field data. Mobile and desktop are reported separately.

The three metrics and Google's thresholds:

| Metric | What it measures | Good | Poor |
|---|---|---|---|
| LCP | How fast the main content loads | 2.5 s or less | Over 4 s |
| INP | How fast the page responds to taps and clicks | 200 ms or less | Over 500 ms |
| CLS | How much the layout jumps | 0.1 or less | Over 0.25 |

A group of URLs takes the status of its worst metric. Only indexed URLs with enough data appear, so small sites may see little. After a fix, Start Tracking opens a 28-day check.

## Manual actions, security issues and links

These reports stay quiet most of the time. Check them monthly anyway, because the day one of them lights up, it jumps to the top of your list.

**Manual actions.** A manual action means a human reviewer at Google found pages that break its spam policies. Google lists types like unnatural links, thin content, cloaking and hidden text. Fix every affected page, then click Request Review. Reviews usually take days or weeks.

**Security issues.** This report lists problems like hacked content that Google detected on your site. If it ever shows something, fix the site first, before any SEO task.

**Links.** The Links report shows top linked pages, top linking sites, top linking text and your most internally linked pages. It's a sample, tables stop at 1,000 rows (as of Dec 2026), and it doesn't say which links are nofollow. Still, it's free and it comes straight from Google.

## Settings worth knowing

Search Console's Settings area holds a few tools that are easy to miss:

- **Crawl stats.** How often Google crawls your site, response codes and host status. It works only for root-level properties, and sites under a thousand pages rarely need it.
- **robots.txt report.** Whether Google can process your robots.txt.
- **Removals.** Hides a URL from Search temporarily, or clears its snippet.
- **Change of address.** Tells Google when you move to a new domain.
- **Associations.** Links the property to Google Analytics and other services.
- **Bulk data export.** Sends performance data to BigQuery for large analysis.
- **Achievements.** Milestones like your first 1,000 clicks. Nice for a client update.

## A weekly and monthly Search Console routine

It's easy to open Search Console like a fridge. Open, stare, close, "hmm, nothing new." A short routine fixes that, and it beats a long audit you never repeat. This is the one I'd suggest for an active site. Google's own minimum is a monthly look plus its emails.

| When | What to check | The question |
|---|---|---|
| Weekly, about 20 minutes | Performance, last 7 days against the 7 before | What moved, and which pages caused it? |
| Weekly | URL Inspection for pages published that week | Is each new page on Google? |
| Weekly | Sitemaps | Still "Success", with a recent Last read? |
| Monthly | Page indexing | Any new "Website" source issues? |
| Monthly | Generative AI report and Insights | Which pages and topics earn AI clicks? |
| Monthly | Core Web Vitals, Manual actions, Security issues | Anything red? |
| Monthly | Links | Any strange linking sites? |

Then write a short note for the team:

1. What moved.
2. Why I think it moved.
3. What we will do next.

If something needs a developer, it goes on a simple fix list for them. The Search Console numbers then feed a monthly report that sits next to the leads. That report is on my page about [measuring SEO by leads](seo-reporting-leads.html).

## What Search Console can't tell you

Search Console is the best free source for your Google data, and it still has blind spots.

It shows Google only. Bing has its own free tool, which I cover in my page on [search engines beyond Google](seo-beyond-google.html).

It doesn't show leads. No report tells you who called the clinic or booked the bed. For that you need analytics, call tracking and the business's own records.

Some queries are hidden. Google leaves out anonymized queries to protect privacy, so query totals come out lower than site totals. And it won't tell you why something happened: you see which page got AI clicks, but not which line the AI used or why it picked you.

Analytics won't match it either. Search Console counts a click when someone selects your link, while Analytics counts a visit only after the page loads and tracking runs.

Fresh data is rough. Preliminary numbers can change, so wait a few days before you call a drop. Small sites also see less: the AI report, Insights groups and Core Web Vitals all need enough data, and low data doesn't mean zero visibility.

## People also ask

### Is Google Search Console free?
Yes. Google describes it as a free service. You only need a Google account and proof that you own or manage the site.

### What is the difference between a Domain and a URL-prefix property?
A Domain property covers every subdomain and both http and https, and you verify it with a DNS record. A URL-prefix property covers only the exact address you enter. You can verify it with an HTML file, a meta tag, Google Analytics, Google Tag Manager or DNS.

### How often should I check Search Console?
Google says there is no need to sign in daily and suggests about once a month, or after you change the site, and it emails you about new issues. For a site that publishes often, a short weekly look catches problems sooner.

### Why can't I see the Generative AI performance report?
Usually your property hasn't had enough impressions in AI Overviews or AI Mode yet. The other common reason is that the site is set to Exclude under Settings, then Search generative AI.

### What does average position mean in Search Console?
It is the average position of your site's topmost result. In the chart it covers the whole site, and in the table it covers one query or page. Use it to spot trends, not as the exact rank for every search.

### Why are Search Console clicks different from Google Analytics?
They count different things. Search Console counts a click when someone selects your result. Analytics counts a visit only after the page loads and tracking code runs, and privacy settings or ad blockers can stop that.

### Does Request indexing guarantee my page will show on Google?
No. Google says a request doesn't guarantee indexing, and there is a daily limit. For many pages at once, submit a sitemap instead.
