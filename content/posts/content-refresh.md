---
slug: content-refresh
title: "Content refresh SEO: fix the pages that almost made it"
seo_title: "Content Refresh SEO: How to Update Old Pages · SEOheal"
description: "Content refresh SEO: find pages stuck at positions 5 to 10, fix what is outdated or missing, change the date only for big edits, then measure clicks and calls."
keyword: content refresh SEO
secondary_keywords: ["update old blog posts", "content refresh vs new content", "change date on updated post"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: measure
hub: false
answer: "Content refresh SEO means improving pages you already have instead of writing new ones. Find pages that rank around positions 5 to 10 with good impressions, use the queries people actually typed to see what is outdated or missing, and update the page properly. Change the date only if the content changed in a meaningful way, then compare the weeks before and after in Search Console, including calls and form fills."
related: [seo-reporting-leads, google-search-console-guide, eeat-for-healthcare-websites]
sources:
  - name: "Google: Creating helpful, reliable, people-first content"
    url: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
  - name: "Google: Influence your byline dates in Google Search"
    url: https://developers.google.com/search/docs/appearance/publication-dates
  - name: "Google: Build and submit a sitemap"
    url: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
  - name: "Search Console Help: Performance report (Search results)"
    url: https://support.google.com/webmasters/answer/7576553
  - name: "Search Console Help: URL Inspection tool"
    url: https://support.google.com/webmasters/answer/9012289
  - name: "IndexNow: FAQ"
    url: https://indexnow.org/faq
  - name: "Search Engine Roundtable: Google, update dates when you significantly change content (Barry Schwartz, 2022)"
    url: https://www.seroundtable.com/google-update-content-date-32878.html
  - name: "Search Engine Roundtable: Google, evergreen content doesn't need to change (2020)"
    url: https://www.seroundtable.com/google-evergreen-content-date-28816.html
  - name: "Ahrefs: Fresh content, why publish dates make or break rankings and AI visibility (Mateusz Makosiewicz)"
    url: https://ahrefs.com/blog/fresh-content
  - name: "Search Engine Journal: Is it better to refresh content or create new pages? (Adam Riemer, 2025)"
    url: https://www.searchenginejournal.com/ask-an-seo-is-it-better-to-refresh-content-or-create-new-pages/553877/
---

Open Search Console, go to Performance, click the Pages tab and sort by impressions. Somewhere in that list is a blog you wrote a year ago, sitting at position 7, near the bottom of page one where few people scroll. Google has already found it, indexed it and shows it to people every day. It just isn't getting picked.

That page is where content refresh SEO starts. Before anyone writes the next blog, fix the pages that almost made it, then check in Search Console whether clicks and calls moved. Everyone on a content team wants to write something new, and hardly anyone wants to reopen the old post, which is exactly why the old post is often the quickest win.

## What counts as a refresh

You fix the facts that went out of date, answer the questions the page missed, cut the filler and move the answer up where people can find it. Changing the date, swapping a few words or running the page through an AI rewriter doesn't count.

Google calls out the fake version. In its guide to [creating helpful content](https://developers.google.com/search/docs/fundamentals/creating-helpful-content), it lists this as a warning sign: "Are you changing the date of pages to make them seem fresh when the content has not substantially changed?"

It also warns against adding or removing a lot of content mainly because you think it will help rankings. A refresh should exist for the reader first.

Pages slide slowly as facts age and better answers appear, which SEOs call content decay. A page that never matched what people search needs a different fix, and the table below sorts that out.

## Refresh, rewrite, merge or leave it: pick the right fix

Not every weak page needs a refresh. Find the row that matches what you see before you touch anything.

| What you see | What it usually means | What to do |
|---|---|---|
| Position 5 to 10, good impressions, low clicks | Close, but missing something or a weak title | **Refresh** (the method below) |
| Good impressions, but queries show a different need (people want a booking page, you have an article) | Wrong search intent | **Rewrite** or build a different page |
| Two of your pages show up for the same queries | Cannibalization | **Merge** into one and redirect the other |
| Already in the top 3 and bringing calls | Working | **Leave it**, or make small fixes only |
| Almost no impressions for months | No demand, or Google doesn't see it as useful | **Rethink or remove** |
| Facts changed (prices, timings, a doctor left, new guidance) | Outdated, whatever its rank | **Update now** |

For the refresh vs new page choice, I use [Adam Riemer's rule](https://www.searchenginejournal.com/ask-an-seo-is-it-better-to-refresh-content-or-create-new-pages/553877/): refresh when the page is outdated or fluffy, and create a new page only when the answer is different enough to stand alone, then link to it from the old one.

Three rows in that table deserve a warning, because people refresh them anyway. A page built for the wrong intent can't be refreshed into the right one; if people want a booking page and you have a long article, build the booking page. Two of your pages fighting for one query get worse when you update both, so merge them and redirect one. And a page already in the top 3 and bringing calls needs a light touch, because a big rewrite can do more harm than good. Evergreen pages that are still correct can simply be left alone.

For merging and redirects, see [the redirects part of my technical SEO guide](technical-seo-for-non-coders.html). For spotting cannibalization across a whole site, see [semantic SEO and topic clusters](semantic-seo-topic-clusters.html).

## Why refresh before you write

A page already on page one has a head start. Google has found it, indexed it and already shows it for searches. A new page starts from zero and has to be found and indexed before Google even works out where it fits.

So a small, smart update to a page at position 7 can be the faster bet, but it's still a bet. Some refreshes move nothing, and the only way to know is to measure.

## Step 1: Find pages ranking 5 to 10

Use Search Console's Performance report to find pages sitting at the bottom of page one with plenty of impressions.

1. Open **Performance** in Search Console.
2. Turn on **Impressions**, **Clicks**, **CTR** and **Average position**.
3. Pick a date range long enough to be stable, like the last three months.
4. Go to the **Pages** tab and sort by impressions.

The pages you want sit around positions 5 to 10, show plenty of impressions, and bring in fewer clicks than you'd like.

Be careful with that position number. Google says average position is "The average position of the topmost result from your site." In the table, it applies to that one row ([Search Console Help](https://support.google.com/webmasters/answer/7576553)). So a page at "7" might be at 3 for one query and 15 for another.

That's why you click into the page and open the **Queries** tab. Now you see what people actually typed to find it. This list is your brief.

If you check Search Console every week, these pages keep turning up, so keep a running list. A weekly routine is laid out in [my full Search Console walkthrough](google-search-console-guide.html). To filter long query lists fast, [regex for Search Console](regex-for-seo.html) helps.

## Step 2: Check what is outdated or missing

Now take the top queries from Step 1 and read the page as if you'd just typed each one. Would you stay?

| Question | If the answer is no |
|---|---|
| Does the page answer this query near the top? | Move or write a direct answer in the first lines |
| Is every fact still true today? | Fix prices, timings, tool names, services, people |
| Does it cover the questions people clearly ask? | Add a short section for each query it misses |
| Is every section useful? | Cut filler that adds words but no help |
| Does the title match what people search? | Rewrite the title and meta description |

One of my rules for content: 1,500 useful words beat 3,500 filler words.

While you're reading, look for the small stuff too. When I started using AI to help with drafts, I missed things like lots of em dashes, spelling mistakes and the same sentence said three different ways. I noticed them a bit late. Now I check for them on every page I review.

### Extra checks for health pages

On a health page, outdated can mean wrong, so the checks go further.

- Every medical fact is still right and current, checked by a qualified person.
- Doctor names, qualifications and timings still match reality.
- Services and facilities listed still exist.
- Claims still follow the advertising rules that apply to the hospital or clinic.

I check the sources and trust signals (E-E-A-T) on every page my team and intern write before it goes live, and a refreshed page goes through the same review as a new one. The full checklist is in [how I review health pages for trust](eeat-for-healthcare-websites.html).

## Step 3: Update the page properly

Make the changes the queries asked for, biggest impact first.

Start with the answer. Put a clear, short answer at the top, then the detail. How that helps with AI answers too is in [my guide to getting quoted by AI tools](show-up-in-ai-answers.html). Then add the questions the page missed, using the exact words from the Queries tab as headings where it reads naturally.

If CTR is low, fix the title and meta description. A page at position 6 with a weak title loses clicks to the five above it.

Add internal links to the refreshed page from related pages, with varied anchor text. And cut anything wrong or useless, even if the page gets shorter.

Keep the same URL. Changing it turns a refresh into a migration. Better still, don't put dates in URLs in the first place.

## When to change the date on a refreshed page

Change the visible "last updated" date only when the content changed in a meaningful way. Google's documents and staff agree on this, and even the tool companies that push freshness hardest say the same.

### What Google's documents say

Show a clear date. Google's guide on [byline dates](https://developers.google.com/search/docs/appearance/publication-dates) says: "Add a user-visible date to the page and feature it prominently." Label it, for example "Published" or "Last updated". Use `datePublished` and `dateModified` in structured data, and keep them the same as the visible dates.

Don't fake freshness. The helpful content guide calls changing dates without substantial change a search-engine-first habit.

Sitemap lastmod follows the same rule. Google's [sitemap guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) says lastmod "should reflect the date and time of the last significant update to the page." An update to the main content, structured data or links counts. "An update to the copyright date is not." Google uses lastmod only "if it's consistently and verifiably" accurate.

### What Google's staff have said

John Mueller said to change a date when you "write something new or significantly change something existing" ([reported by Barry Schwartz](https://www.seroundtable.com/google-update-content-date-32878.html)). On evergreen pages, Mueller said: "If it's evergreen, then by definition you don't need to change it" ([Search Engine Roundtable](https://www.seroundtable.com/google-evergreen-content-date-28816.html)).

### What the freshness studies add

[Ahrefs' guide to fresh content](https://ahrefs.com/blog/fresh-content) explains Google's "query deserves freshness" idea, where newer pages can get a boost on topics in the news, and cites its own correlation study finding content cited by AI assistants was 25.7% fresher than normal Google results. Even that guide says: "Never update the publish date without making substantial content changes." Studies like this come from companies that sell SEO tools, and they show that fresh pages and good rankings travel together, which isn't proof that updating causes the ranking. Use them as a reason to keep fast-moving pages accurate and leave evergreen ones alone.

## Step 4: Republish and tell search engines

Once the page is live, ask Google to look, and notify Bing and Yandex if you use IndexNow.

For Google, use URL Inspection:

1. Open the **URL Inspection tool** in Search Console and paste the URL.
2. Click **Test live URL** to check Google can reach the new version.
3. If it passes, click **Request indexing**.

Google states two limits in its [URL Inspection help](https://support.google.com/webmasters/answer/9012289). First: "There is a daily limit to how many index requests you can submit." Second: "Submitting a request does not guarantee that the page will appear in the Google Index." If you refreshed many pages, Google suggests submitting a sitemap "with the updated pages marked by <lastmod>."

Bing, Yandex and a few others work differently. They support IndexNow, a way to ping search engines when a page changes. Per the [IndexNow FAQ](https://indexnow.org/faq), one submission is "shared across all IndexNow-enabled search engines", and the listed ones include Bing and Yandex. Google isn't on the list. More on these engines in [my page on Bing, Yandex and other engines](seo-beyond-google.html).

## Step 5: Measure the refresh, then decide

Write down the date you republished, then compare a fair "before" and "after" window for that one page. Without the date, you're guessing.

In Search Console's Performance report, filter to that page and compare equal date ranges before and after the update. Ask:

- Did average position move?
- Did impressions grow?
- Did clicks and CTR improve?
- Did calls, WhatsApp taps or form fills from that page change?

The last question is the one to answer. I plan my month around calls and appointments, not rankings, and a page that climbs to position 3 but still brings no calls hasn't won anything yet. Connecting pages to leads is covered in [SEO reporting for leads](seo-reporting-leads.html).

### Make the comparison fairer

Give it time. One week of data tells you very little, and the newest data in Search Console can still be preliminary. Some searches also rise and fall by month, so compare with the same period last year if you have it.

If you refresh many pages, think about a control group. Adam Riemer suggests leaving some similar pages untouched and comparing the two groups over a few months. If both groups moved the same way, your refresh probably wasn't the cause.

And change one batch at a time. Refresh 30 pages and fix site speed in the same week, and you won't know what worked.

If a page drops sharply after a refresh, or the whole site drops, you're dealing with a different problem. See [why traffic drops](traffic-drop-core-update.html).

### A refresh log you can copy

Keep one row per refresh in a simple sheet.

| Page | Date republished | Main queries targeted | What changed | Date changed? (Y/N) | Position before / after | Clicks before / after | Calls or forms before / after |
|---|---|---|---|---|---|---|---|
| /example-page | DD-MM-YYYY | query 1, query 2 | New answer at top, 2 new sections, title rewritten | Y | _ / _ | _ / _ | _ / _ |

The "What changed" column stops you fudging dates. If it says "fixed a typo", the date stays where it was.

Don't refresh the whole site at once, because then nobody can read the results. Start with the one page closest to leads, log it, measure it, then pick the next. The numbers from sites I've worked on are on [my work page](../work.html).

## People also ask

### Is it better to refresh old content or create new pages?
Refresh when the page already ranks and is outdated, thin or missing answers people search for. Create a new page only when the topic is different enough to need its own answer, then link to it from the old page. Avoid new pages that target the same query as an existing one.

### Should I change the date when I update a post?
Only when the content changed in a meaningful way, like new facts, new sections or a changed answer. Google's helpful content guide warns against changing dates to look fresh, and John Mueller has said to change the date when you significantly change something. Keep the visible date and the dateModified in your markup the same.

### Does updating the date alone improve rankings?
There is no good evidence that it does. Google treats date-only changes as a search-engine-first habit, and even freshness-focused guides like Ahrefs' say not to change the date without substantial changes. Improve the content first.

### How often should I refresh my content?
There is no fixed schedule. Fast-changing topics, like prices, tool lists or service details, need checking more often than evergreen explainers. Check your important pages regularly, and update straight away when a fact on the page stops being true.

### Should I put the year in my title after a refresh?
Only if you will keep it current and the page reflects that year. A year in the title that goes stale makes the page look old. Never put the year in the URL, because you will have to change the URL later.

### Should I change the URL when I update a page?
No. Keep the same URL so the page keeps its history in search. If you must change it, set up a permanent redirect from the old URL to the new one.
