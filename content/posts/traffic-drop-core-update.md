---
slug: traffic-drop-core-update
title: "Why did my traffic drop? A diagnosis flow for core updates and everything else"
seo_title: "Why Did My Traffic Drop? Core Update Recovery · SEOheal"
description: "Why did my traffic drop? Rule out tracking, seasonality, indexing and manual actions first. Only then blame a core update or AI Overviews."
keyword: why did my traffic drop
secondary_keywords: ["Google core update traffic drop", "organic traffic drop causes", "recover from core update"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: technical
hub: false
answer: "Traffic usually drops for one of six reasons: broken tracking, normal seasonal demand, a technical or indexing problem, a manual action, a core update, or AI features taking clicks while your rankings stay the same. Check them in that order, cheapest first, using Search Console and your analytics. Only after ruling out the first four should you treat it as a core update."
related: [content-refresh, google-search-console-guide, seo-reporting-leads, aeo-vs-geo-vs-seo]
sources:
  - name: "Google: Google Search's core updates and your website"
    url: https://developers.google.com/search/updates/core-updates
  - name: "Google: Debugging drops in Google Search traffic"
    url: https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops
  - name: "Search Console Help: Why did my site traffic drop?"
    url: https://support.google.com/webmasters/answer/9079473
  - name: "Search Console Help: Manual actions report"
    url: https://support.google.com/webmasters/answer/9044175
  - name: "Google Analytics Help: Troubleshoot tag issues with Tag Diagnostics"
    url: https://support.google.com/analytics/answer/14681508
  - name: "Google: AI features and your website"
    url: https://developers.google.com/search/docs/appearance/ai-features
  - name: "Google: Creating helpful, reliable, people-first content"
    url: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
  - name: "Search Engine Roundtable: Google December 2026 core update done (Barry Schwartz)"
    url: https://www.seroundtable.com/google-december-2026-core-update-done-42784.html
  - name: "GSQi: Google May 2026 broad core update analysis (Glenn Gabe)"
    url: https://www.gsqi.com/marketing-blog/core-roars-back-google-may-2026-core-update-analysis/
  - name: "Ahrefs: AI Overviews reduce clicks by 58% (Ryan Law)"
    url: https://ahrefs.com/blog/ai-overviews-reduce-clicks-update
---

Traffic fell off a cliff, and the first thought is always the same: "Core update. Google hates me."

Could be. But before you go there, open GA4 and Search Console side by side for the same dates. If Search Console clicks are flat and only GA4 fell, nobody at Google hates you. Someone probably broke the tracking code during last week's website change.

That's how most "why did my traffic drop" panics go: the scariest answer gets picked first, and the boring causes never get checked. Ranking updates are only one item on Google's own list, next to tracking glitches, seasonality, technical problems, security, spam and site moves. So check the cheap things before the expensive ones. Below is the order to check them in, what each result means and what to do next.

## Six causes, cheapest check first

Traffic drops come from one of six places. The early checks take minutes and the later ones take weeks, so go in this order.

| Step | Cause | What you will see | Time to check |
|---|---|---|---|
| 1 | Tracking or reporting problem | Analytics falls, Search Console clicks don't | 10 minutes |
| 2 | Seasonality or lower demand | Same dip last year, or Google Trends falls for the whole topic | 15 minutes |
| 3 | Technical or indexing problem | Pages drop out of the index, errors rise, a few URLs lose everything | 30 to 60 minutes |
| 4 | Manual action or security issue | A message in Search Console's Manual actions or Security issues report | 5 minutes |
| 5 | Core update or other ranking change | Positions fall across many pages around a known update date | Days to weeks |
| 6 | AI features and SERP changes taking clicks | Positions hold, impressions hold, clicks fall | 30 minutes |

Keep one line from Google's [debugging guide](https://developers.google.com/search/docs/monitor-debug/debugging-search-traffic-drops) in your head while you work: after an update, "there might not be anything fundamentally wrong with your content."

## Step 1: Is the drop even real?

Make sure the drop shows up in more than one tool. If analytics fell and Search Console clicks didn't, it's almost always a tracking problem. Your SEO is probably fine.

1. **Compare analytics with Search Console for the same dates.** Search Console counts clicks from Google directly. Flat clicks there and falling GA4 sessions put your tag under suspicion.
2. **Open Tag Diagnostics in GA4.** Google's help puts it under the Google tag settings, in "Tag quality". An "Urgent" status can mean [a tag that was seen before has not been detected in the last 48 hours](https://support.google.com/analytics/answer/14681508), and then your data drops to zero.
3. **Check you're in the right Search Console property.** [Search Console's own help](https://support.google.com/webmasters/answer/9079473) says: "Mixing up http and https is probably the most common reason for 'missing' search traffic." Same story with www versus non-www after a site move.
4. **Look at Google's Data Anomalies page** for known reporting issues on those dates. The debugging guide recommends it as a first stop.

If Search Console is calm and only GA4 is screaming, call the developer. You don't need a recovery plan yet.

## Step 2: Are fewer people searching?

Plenty of drops are just lower demand. Put this year next to last year and see whether the whole topic fell, or only your site.

In Search Console, open Performance and set the date range to "Last 16 months". Google's debugging guide suggests exactly this for spotting yearly patterns. Then use Compare to line this period up against the same period last year.

Next, look up your main topics on Google Trends. Trends shows relative interest on a 0 to 100 scale, based on a sample of searches. If the line falls for the whole topic, the market shrank and your rankings had nothing to do with it.

Keep an eye on impressions as well as clicks. Impressions down with average position steady means demand fell.

Health searches show this well. A guide on what to eat during a fever answers a question people ask more in some months than others. If a page like that dips, look at the 16-month view before you touch the content.

## Step 3: Did something break on the site?

Technical drops tend to hit specific URLs or sections hard, and they usually line up with a site change. You're hunting for pages that fell out of the index or started throwing errors. In Search Console:

1. **Pages tab in the Performance report, compare mode.** Sort by click difference. If a handful of URLs lost almost everything, start there.
2. **Page indexing report.** A jump in "Not indexed" pages, or a fall in indexed pages, is a red flag. The usual suspects are a stray `noindex` tag, a robots.txt block, broken redirects, or canonical tags pointing to the wrong URL.
3. **URL Inspection** on the pages that dropped. It shows whether Google can crawl and index them right now.
4. **Crawl stats.** A spike in server errors or a slow server can cut crawling.

Then ask the team one question: what changed on the site in the last 60 days? New theme, plugin, migration, URL change, new developer? Google's guide notes that a misplaced `noindex` causes a slower drop, so the culprit can be a few weeks old.

Not technical yourself? Indexing and these reports are covered in [technical SEO for beginners](technical-seo-for-non-coders.html), the hub for this topic.

## Step 4: Is there a manual action or security issue?

This check takes five minutes: open the Manual actions and Security issues reports in Search Console, and if both say no issues, move on.

A manual action is a penalty set by a person at Google, where the algorithm had no say. Google applies one when [a human reviewer at Google has determined that pages on the site are not compliant with Google's spam policies](https://support.google.com/webmasters/answer/9044175). You get a message in the report and in the Search Console message centre.

If you've got one:

1. Read which policy it names. Google's list includes unnatural links, thin content with little added value, hidden text, keyword stuffing and user-generated spam.
2. Fix it on every affected page. Google is blunt about this: "Fixing the issue on just some pages will not earn you a partial return to search results."
3. Click Request Review and explain what you fixed.
4. Wait. Google says most reviews "can take several days or weeks". Don't resubmit while one is pending.

Security issues like hacked pages or malware can also cut traffic, because Google may warn users before they visit. Clean up the hack first, then request a review in the Security issues report.

## Step 5: Was it a core update?

If steps 1 to 4 came back clean and positions fell across many pages around an announced update, a core update is the likely cause. Core updates hit the whole index at once, so nobody at Google picked out your site.

### Google's definition

[Google describes core updates](https://developers.google.com/search/updates/core-updates) as "significant, broad changes to our search algorithms and systems" that "don't target specific sites or individual web pages". They happen several times a year and are listed on the Search Status Dashboard.

### Get the dates right

Match your drop to the update's start and end dates, which is harder than it sounds.

[Barry Schwartz reported](https://www.seroundtable.com/google-december-2026-core-update-done-42784.html) that the December 2026 core update started on December 2, 2026, but Google only announced it on December 16. It finished on December 18. A spam update also ran on December 8 and 9, overlapping it. So a drop on December 5 could still be the core update, even though nobody had announced it yet.

### Measure it the way Google suggests

Google's core updates page lays out a method:

1. Wait until the rollout is complete, then wait at least a full week more.
2. Compare that week with the week before the rollout started.
3. Look at web, image, video and news search separately.
4. Judge the size. A small slide, like position 2 to 4, needs no drastic action. A large, lasting fall, like position 4 to 29, calls for a hard look at the whole site.

### Who tends to win and lose

Treat this part as patterns other SEOs saw, nothing more. In the May 2026 core update, [Glenn Gabe saw](https://www.gsqi.com/marketing-blog/core-roars-back-google-may-2026-core-update-analysis/) sites that scaled lower-quality content, AI translations included, hit hard. In the March 2026 update, [Aleyda Solis found](https://www.aleydasolis.com/en/search-engine-optimization/google-march-core-update-2026) specialist and official sources gaining in US visibility data while broad middlemen, general health publishers and directories among them, lost ground.

For a hospital or clinic site, both point the same way. Be the place people end up at: named doctors, the services you actually offer, local details, and pages someone has checked before they go live. How I review pages for that is in [E-E-A-T for healthcare websites](eeat-for-healthcare-websites.html).

### What to do after a core update drop

Google's advice is slow and boring, on purpose:

1. Run Google's [helpful content questions](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) across the whole site.
2. Study the pages that lost the most. Search their main queries and ask what the pages ranking now do better for the reader.
3. Get people who don't work for you to review those pages. Google suggests this too.
4. Improve or restructure before you delete. Google calls deleting content a last resort, for content you can't save.
5. Skip the quick fixes. Google warns against removing a page element only because you heard it was bad for SEO.

The hardest part is not doing everything at once. I learnt that from a plan that failed, not from a traffic drop. I once wrote a 90-day action plan I was sure would bring leads and calls, and the strategy didn't work. Instead of throwing more at it, I sat down and audited what still wasn't working, and within 14 days I planned and ran a new strategy. The same habit applies after a core update: audit first, then change the few things the audit points to.

Refreshing the pages that lost ground has its own process, in [content refresh](content-refresh.html).

### How long recovery takes

Nobody can promise a date. Google says some changes show effects in days, but its systems may need several months to see that a site keeps producing helpful content. If nothing moves after a few months, the next core update may be when you see it. Google also runs smaller core updates between the big ones.

"SEO takes time" is already a hard thing to tell someone who wanted leads yesterday. After a core update drop it takes even longer. Better to say so in week one than in month three.

## Step 6: Did AI Overviews take the clicks?

Sometimes your rankings are fine. Average position held, impressions held, and clicks fell anyway. The results page changed around you.

Search Console shows two signs of this. First, position and impressions stay steady while CTR drops. Google's debugging guide covers that case: your title or snippet may look less attractive, or other sites may have a more appealing rich result. Second, question-style queries suffer most. Filter for "what is", "how to" and "symptoms of" and check those first, because a full answer on the results page can satisfy them without a click.

[Ahrefs compared click-through rates for 300,000 keywords](https://ahrefs.com/blog/ai-overviews-reduce-clicks-update). For keywords with an AI Overview, the top result's desktop CTR fell from 7.3% in December 2023 to 1.6% in December 2025, which they modelled as about 58% lower than expected without AI Overviews. It's a correlation study, on desktop data, from a company that sells SEO tools, so read it as a direction.

So start by checking whether you're cited. Google's [AI features page](https://developers.google.com/search/docs/appearance/ai-features) says Search Console shows how people find your content through AI Overviews and AI Mode, including query groups and impression share. Being the cited source can still bring visits. Earning those citations is covered in [how to show up in AI answers](show-up-in-ai-answers.html).

For the queries where CTR fell, rewrite the titles and descriptions. And put more of your time into pages with action intent. On service, booking and local pages the reader still has to call, book or visit, and that needs a click to your site.

## Did the business actually lose anything?

Less traffic doesn't always mean less business. Check whether calls, forms and bookings fell too.

Judging by leads and appointments, not sessions, helps here. If a blog answering general questions lost clicks but the service pages kept their calls, the business barely felt it. If calls fell, that's the emergency.

So look at calls and WhatsApp taps from the site, form submissions and booking clicks, and Google Business Profile calls and direction requests. Those last two can move separately from website traffic.

Tracking those properly is its own job, covered in [SEO reporting tied to leads](seo-reporting-leads.html). For watching Search Console data week to week, see [my Search Console guide](google-search-console-guide.html).

If the drop shows up only in Bing traffic, Google's reports won't explain it. Bing has its own tools, covered in [SEO beyond Google](seo-beyond-google.html).

## When the checklist gets messy

Two causes can land in the same month, say a site change and a core update. They blur together. Fix the technical issue first, then judge the update.

Small sites have noisy data. A page with 40 clicks a month can halve by chance, so look at longer ranges before you act. Rank trackers can also disagree with Search Console; for your own clicks and impressions, go with Search Console.

Recovery isn't guaranteed either. Glenn Gabe said sites hit by an unconfirmed January 2026 update had not recovered in the May 2026 update. Improving the site is still the only path, but it can take more than one update to show. And when AI answers fully satisfy a query, part of that traffic isn't coming back to anyone.

## A copy-ready traffic drop report

Use this when a manager or client asks "what happened?". Fill each line with what you found. If you're guessing, write "guess" next to it.

```
TRAFFIC DROP REPORT
Site:
Drop noticed on:          Compared with:
Size of drop:             Clicks __%   Impressions __%   Leads __%

1. Tracking check:        GA4 vs Search Console match? Yes / No
2. Seasonality:           Same period last year? Trends for topic?
3. Technical/indexing:    Pages lost from index? Errors? Site changes in last 60 days?
4. Manual action/security: None / Found (type):
5. Ranking update:        Update name and dates:   Positions before/after:
6. Clicks vs rankings:    Position held but CTR fell? Which queries?

Most likely cause:
Evidence:
What we will do (owner, date):
When we will check again:
```

The evidence line is the one people skip. "Core update" with no dates and no position changes is a guess.

When it's filled in, attach the Search Console screenshots for both date ranges. My own results across the sites I've worked on are on [my work page](../work.html).

## People also ask

### How do I know if a Google core update affected my site?
Match the start of your drop to the update's dates on Google's Search Status Dashboard, and confirm positions fell across many pages and sections. Rule out tracking, seasonality, indexing and manual actions first. Google suggests comparing the full week after rollout ends with the week before it started.

### How long does it take to recover from a core update?
There is no fixed time. Google says some improvements show within days, but its systems may need several months to confirm a site is improving. Some sites only recover at a later core update, and Google also runs smaller core updates between the big ones.

### Is a core update a penalty?
No. Google says core updates are broad changes that don't target specific sites. A penalty from a person at Google is a manual action, and it shows in the Manual actions report in Search Console.

### Should I delete content after a core update drop?
Usually not as a first step. Google's core updates page says improving or restructuring content is better, and deleting is a last resort for content that can't be saved. Deleting pages can also remove traffic those pages were still earning.

### Why are my impressions steady but clicks dropping?
Your rankings probably held while the results page changed. AI Overviews, other rich results or more attractive competing snippets can take clicks. Check your titles and descriptions for those queries, and check whether you're cited in AI answers.

### How do I check if my site has a manual action?
Open the Manual actions report in Search Console. If there is one, it names the policy and the affected pages. Fix every affected page, then click Request Review.

### Can a website redesign cause a traffic drop?
Yes, often. Changed URLs without redirects, lost content, a stray noindex tag or a broken tracking code after a redesign are common causes. Compare the drop date with the launch date, then check the Page indexing report and analytics tags.
