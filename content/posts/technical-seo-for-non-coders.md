---
slug: technical-seo-for-non-coders
title: "Technical SEO for beginners, from an SEO who doesn't code"
seo_title: "Technical SEO for Beginners, No Code · SEOheal"
description: "Technical SEO for beginners from an SEO who doesn't code: indexing statuses, canonical vs noindex, titles, images, Core Web Vitals and what to ask a developer."
keyword: technical SEO for beginners
secondary_keywords: ["technical SEO checklist", "canonical vs noindex", "robots.txt and sitemap", "Core Web Vitals WordPress"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: technical
hub: true
answer: "Technical SEO makes sure search engines can find, open, read and store your pages. Google's minimum is short: Googlebot is not blocked, the page returns a 200 status, and it has indexable content. After that, beginners should fix indexing problems first, then duplicates and redirects, then page speed, and keep titles, headings and images clean."
related: [screaming-frog-audit, regex-for-seo, traffic-drop-core-update]
sources:
  - name: "Google: Search Essentials, technical requirements"
    url: https://developers.google.com/search/docs/essentials/technical
  - name: "Search Console Help: Page indexing report"
    url: https://support.google.com/webmasters/answer/7440203
  - name: "Google: Introduction to robots.txt"
    url: https://developers.google.com/search/docs/crawling-indexing/robots/intro
  - name: "Google: Learn about sitemaps"
    url: https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview
  - name: "Google: How to specify a canonical URL"
    url: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
  - name: "Google: Block Search indexing with noindex"
    url: https://developers.google.com/search/docs/crawling-indexing/block-indexing
  - name: "Google: Redirects and Google Search"
    url: https://developers.google.com/search/docs/crawling-indexing/301-redirects
  - name: "Google: Image SEO best practices"
    url: https://developers.google.com/search/docs/appearance/google-images
  - name: "Search Console Help: Core Web Vitals report"
    url: https://support.google.com/webmasters/answer/9205520
  - name: "web.dev: Optimize Largest Contentful Paint"
    url: https://web.dev/articles/optimize-lcp
---

When a new site lands on my desk, I open three things before I form any opinion: Google Search Console, Semrush and Ahrefs. Then I go through the site in every aspect I can, what's there and what's missing. On clinic and hospital sites, the biggest problems I find are technical SEO issues. Every time.

That's why this page exists. I don't code; I came into SEO from sales. You don't need to code to do technical SEO for beginners either, because most of the job is finding the problem, knowing how much it costs, and explaining it so well that a developer can fix it in one go.

## Can Google find, open, read and store the page?

Everything in technical SEO comes back to those four questions. Google's [technical requirements](https://developers.google.com/search/docs/essentials/technical) put the minimum in three lines: Googlebot isn't blocked, the page returns an HTTP 200 (success) status, and the page has indexable content. Meeting them only makes a page eligible. Google still decides whether to store it.

Every page goes through four stages, and each one breaks in its own way. Work out the stage before you touch anything. Rewriting content won't help a page robots.txt blocks, and fixing robots.txt won't help a page that is indexed but weak.

| Stage | What happens | What usually breaks it |
|---|---|---|
| Discovery | Google learns the URL exists, from links or a sitemap | No internal links to the page, page missing from the sitemap |
| Crawling | Googlebot visits and downloads the page | robots.txt block, server errors, login walls, slow server |
| Indexing | Google decides whether to store the page, and which version | noindex, duplicates, thin or unhelpful content |
| Ranking | Google picks which stored pages to show for a search | Weak content, weak trust, a better page elsewhere |

Google finds most pages through ordinary `<a href>` links. A menu built some other way can hide a whole section of the site, so if a section seems invisible, ask the developer how the menu links are built.

## robots.txt and the sitemap, and the mistake people make with them

robots.txt tells crawlers where not to go. An XML sitemap lists the pages you want found. Neither one decides what gets indexed.

Google's [robots.txt introduction](https://developers.google.com/search/docs/crawling-indexing/robots/intro) says the file is mainly for managing crawler traffic, and that it won't keep a page out of Google. A blocked URL can still show up in results, without a description, if other pages link to it. If you want a page out of Google, that's a job for noindex or a password. Also check that robots.txt isn't blocking CSS or JavaScript files the page needs to make sense.

For the sitemap, keep the instruction to your developer boring: list only the main version of each page you want in Google, and keep that list matching your canonical tags. Google's [sitemap overview](https://developers.google.com/search/docs/crawling-indexing/sitemaps/overview) says a small, well-linked site of about 500 pages or fewer may not even need one, and that a sitemap never guarantees every URL gets crawled.

## Reading the Page indexing report

Search Console's Page indexing report lists the pages Google didn't index and why. Read the reason before you panic. Some reasons need a fix, and some mean the site is behaving exactly as it should.

Google's [Page indexing report help](https://support.google.com/webmasters/answer/7440203) explains every status. Here are the ones you'll see most, with a column for who usually has to act.

| Status | What it means | Act? | Who acts |
|---|---|---|---|
| Discovered, currently not indexed | Google knows the URL but hasn't crawled it yet | Only for important pages | SEO first |
| Crawled, currently not indexed | Google visited and chose not to store it for now | Only for important pages | SEO and writer |
| URL marked 'noindex' | The page tells Google not to index it | Only if you want it in Google | Developer |
| Blocked by robots.txt | robots.txt stops Google crawling it | Only if you want it crawled | Developer |
| Duplicate, Google chose different canonical than user | You named a main page, Google picked another | Check why | SEO |
| Alternate page with proper canonical tag | The page points to its main version correctly | No | Nobody |
| Page with redirect | The URL redirects elsewhere | No, check the target | Nobody |
| Not found (404) | The page doesn't exist | Only if you still link to it | Developer |
| Soft 404 | Looks like an error page but returns "success" | Yes | Developer or writer |
| Server error (5xx) | The server failed when Google asked | Yes, quickly | Developer or host |

Two things from that help page calm most people down. Google doesn't expect every URL to be indexed, only the main version of each page, so your homepage and service pages should be there but thank-you pages and filter URLs don't need to be. And a 404 for a page you deleted on purpose is fine; fix the ones you still link to.

### The two "not indexed" statuses that worry people most

**Discovered, currently not indexed** means Google found the URL but hasn't visited. On a small site, server load is rarely the reason. Google can't judge a page it hasn't crawled, so it guesses from similar pages in the same section. If a section is full of thin pages, new pages there wait longer. Link the page from pages Google visits often, like the homepage or a hub, make sure it's in the sitemap, and merge or remove the thin pages around it.

**Crawled, currently not indexed** means Google visited and passed. In November 2026, [Barry Schwartz reported](https://www.seroundtable.com/google-crawled-discovered-currently-not-indexed-42507.html) John Mueller of Google saying these statuses usually mean Google's quality systems are "unconvinced about your site." So rule out the quick technical causes first with URL Inspection: a noindex, a block, content that only loads with JavaScript, or Google treating the page as a duplicate. If all of that is clean, read the page as a stranger would. If it says what ten other pages already say, pressing "Request indexing" again won't change anything. Fix the page, then ask.

New pages need patience too. Google says a new page can take a day or two to a few weeks, and after a sitemap or indexing request it asks you to allow at least a week.

## Canonical vs noindex vs redirect

Use a redirect when a page has moved. Use a canonical tag when the same content sits at several addresses. Use noindex when a page should stay out of Google completely. Mixing these up is how good pages vanish.

Think of noindex as a remove button and canonical as a which-one button. Press remove when you meant which-one, and a service page quietly drops out of Google.

| Situation | Use |
|---|---|
| Page renamed or moved for good | Permanent redirect (301 or 308) |
| Two old blogs merged into one | Permanent redirect from the old one |
| Page down for a short time | Temporary redirect (302 or 307) |
| Same page with tracking codes or filters | Canonical to the clean URL |
| Same content at two paths, both must work | Canonical to the main one |
| Thank-you page, internal search, login | Noindex |
| Remove a page from Google | Noindex, and don't block it in robots.txt |

A few details from Google's own guides are worth pasting straight into a developer's task:

- [Redirects](https://developers.google.com/search/docs/crawling-indexing/301-redirects): server-side redirects are the most reliable. A temporary redirect keeps the old URL in results, so don't use one for a page that moved for good.
- [Canonicals](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls): use full https URLs, have main pages point to themselves, and link internally to the main URL. Google says it doesn't recommend noindex for choosing a main version, because noindex removes the page from Search completely.
- [Noindex](https://developers.google.com/search/docs/crawling-indexing/block-indexing): Google has to crawl the page to see the tag. If robots.txt blocks the page, the noindex is never read and the URL can still appear.

All three are signals, and Google has the final say. Line them up, with the redirect, the internal links and the sitemap all pointing at the same URL, and your choice has a much better chance of winning.

## Titles, descriptions, headings and images

These break at the template level, which is why they end up on a technical list. One broken template can give 200 pages the same title.

Write a unique, descriptive title for every page. There's no fixed character limit; Google cuts titles to fit the screen, so put the important words first. When lots of pages share near-identical titles, Google may rewrite them from the h1 or other text. Meta descriptions work the same way: one per page, with real facts like the speciality, the area or the timings, never a keyword list.

Use one clear h1 that matches the page. Google's SEO Starter Guide says heading order doesn't matter for Search, but keep it tidy anyway for people using screen readers.

For images, Google's [image guide](https://developers.google.com/search/docs/appearance/google-images) gives the rules I forward most:

1. Write alt text that describes the image in context. It's the most important image detail.
2. Use real image elements. Google doesn't index images set as CSS backgrounds.
3. Name files clearly: `knee-replacement-ward.jpg`, never `IMG00023.jpg`.
4. Place images near the text they relate to.

## Core Web Vitals on WordPress, without code

Core Web Vitals measure how a page feels: how fast the main content shows, how fast it reacts to a tap, and how much it jumps around. On WordPress, the theme, page builder or plugins cause most of it, so one template fix often moves many pages at once.

| Measure | What it checks | Good | Poor |
|---|---|---|---|
| LCP, Largest Contentful Paint | Time until the main image or heading shows | 2.5 s or less | over 4 s |
| INP, Interaction to Next Paint | Time to react to a tap or click | 200 ms or less | over 500 ms |
| CLS, Cumulative Layout Shift | How much the layout jumps | 0.1 or less | over 0.25 |

The thresholds come from Search Console's [Core Web Vitals report help](https://support.google.com/webmasters/answer/9205520). The numbers come from real Chrome users, similar pages are grouped together, and the worst measure decides the group's status. Small sites may show no data at all. Most clicks on the sites I work on come from phones, so I open the mobile report first.

Don't install another speed plugin. Find the measure that fails, then send the developer questions about that one:

| If this fails | Ask the developer |
|---|---|
| LCP | Is the top banner lazy-loaded? [web.dev says](https://web.dev/articles/optimize-lcp) "Never lazy-load your LCP image." Is the image oversized? Do plugins add blocking scripts to the head? Is the server slow to respond? |
| CLS | Do images have width and height set? Is space reserved for late banners, offer bars and embeds? |
| INP | Which plugins run JavaScript on every page? Is the page builder layout huge? |

Google says good Core Web Vitals align with what its ranking systems reward, without saying how much. A fast page with a weak answer still won't rank.

## Writing it up for the developer

Finding the issue is half my job. The other half is the write-up. Each issue gets one row: what's wrong, which pages or template, why it matters in one line, what "done" looks like, and a priority. The "done means" column saves the most time, because a test can be checked and a wish can't.

I wrote the full method, with a copy-ready template, in my [Screaming Frog audit walkthrough](screaming-frog-audit.html). If you're still picking tools, here's [which SEO tool does which job](seo-tools-compared.html).

## Where a beginner should start

Start with indexing. A page Google never stored gets zero visits, however fast or pretty it is. Then work down:

1. **Indexing.** Key pages indexed, no stray noindex, no robots.txt blocks on pages you want.
2. **Duplicates and redirects.** One clear version of each page, old URLs redirecting to the right new ones.
3. **Templates.** Unique titles and descriptions, one h1, alt text on images.
4. **Speed and stability.** Mobile first, templates first.
5. **Structured data.** Useful, but it helps pages that already work. Clinic and hospital markup is in my [healthcare SEO strategy page](healthcare-seo-india.html).

Inside each step, the pages that bring enquiries go first. A broken booking page beats a missing alt text on an old blog every single time. You can see where this kind of work ends up on my [results page](../work.html).

When you want to filter Search Console data by folder or page type, my [regex patterns for Search Console](regex-for-seo.html) are tested and ready to copy. If traffic suddenly falls, go through the [traffic drop diagnosis](traffic-drop-core-update.html) before changing anything. And for Bing and Yandex, which read some rules differently, see [SEO beyond Google](seo-beyond-google.html).

On a small site built with a hosted website builder, much of this is handled for you. Check indexing, fix broken links, and put the hours you save into the pages themselves: [the right keywords and the intent behind them](keyword-research-search-intent.html), then [clusters so your pages don't compete](semantic-seo-topic-clusters.html).

## People also ask

### How long does it take Google to index a new page?

Google says a new page typically takes a day or two to a few weeks. After you submit a sitemap or request indexing, it says to allow at least a week before assuming there's a problem. Indexing is never instant, and it is never guaranteed.

### Should every page on my website be indexed?

No. Google says not to expect every URL to be indexed, only the main (canonical) version of each page. Thank-you pages, internal search results, filter URLs and copies don't need to be there, but your homepage, service pages and key articles do.

### What is the difference between canonical and noindex?

A canonical tag tells Google which of several similar URLs is the main one, so the others fold into it. Noindex tells Google to keep a page out of Search entirely. Use canonical for duplicates and noindex only for pages nobody should land on from Google.

### How long should a title tag be?

There's no official limit. Google cuts title links to fit the device width. Write a short, specific title that describes the page and put the most important words first so they survive the cut.

### Is crawl budget a problem for a small website?

Usually not. Google's crawl budget guide is written for very large sites, roughly a million pages, or 10,000+ pages that change every day. On a small site, pages stuck as not indexed usually point to weak internal links, duplicates or thin content.

### Can I learn technical SEO without coding?

Yes. Most of the work is finding issues, sorting them and explaining them clearly. Search Console and a crawler show the problems without code. A developer makes the actual change, and your job is to say what "done" looks like.
