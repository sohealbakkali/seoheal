---
slug: seo-automation-n8n-make
title: "SEO automation with n8n and Make.com: what I automate and what stays human"
seo_title: "SEO Automation with n8n and Make.com · SEOheal"
description: "SEO automation with n8n and Make.com from my own use: Business Profile and LinkedIn posts, plus tested Sheets formulas and an Apps Script status checker."
keyword: SEO automation with n8n and Make.com
secondary_keywords: ["n8n Google Business Profile", "Make.com LinkedIn automation", "Google Sheets for SEO", "Apps Script status codes"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: ai-workflow
hub: false
answer: "SEO automation with n8n and Make.com works best for repeat jobs with clear rules: scheduled posts, moving data between Google Sheets and other tools, and simple checks. n8n has a Google Business Profile node that can create posts and reply to reviews, and Make has LinkedIn modules for profile and company posts. Keep a human review before anything goes live, and use Google Sheets formulas or Apps Script for small checks like titles and status codes."
related: [ai-in-my-seo-workflow, seo-reporting-leads, regex-for-seo, google-business-profile-guide]
sources:
  - name: "n8n Docs: Google Business Profile node"
    url: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlebusinessprofile/
  - name: "n8n Docs: LinkedIn node"
    url: https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.linkedin
  - name: "n8n Docs: Sustainable Use License FAQ"
    url: https://docs.n8n.io/n8n-community-license/community-license/license-faq
  - name: "Make: LinkedIn app modules"
    url: https://apps.make.com/linkedin
  - name: "Make: Google Business Profile app modules"
    url: https://apps.make.com/google-my-business
  - name: "Make: Pricing"
    url: https://www.make.com/pricing
  - name: "Google Docs Editors Help: IMPORTXML"
    url: https://support.google.com/docs/answer/3093342
  - name: "Apps Script: Class UrlFetchApp"
    url: https://developers.google.com/apps-script/reference/url-fetch/url-fetch-app
  - name: "Apps Script: Quotas for Google Services"
    url: https://developers.google.com/apps-script/guides/services/quotas
  - name: "Google: Using generative AI content on your website"
    url: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
---

My LinkedIn automation put out 26 posts over about 90 days, and my profile impressions went from about 560 to 3,951. Make.com ran it, Google Sheets held the content, and ChatGPT handled the writing step. Separately, I built a Google Business Profile post automation with n8n.

That is where SEO automation with n8n and Make.com pays off: jobs that repeat on a schedule and quietly stop the week someone gets busy. Where it falls over is judgement. A flow can't tell you what to say or whether it's true.

Below: what each flow is made of, what I keep human in it, and the Google Sheets formulas and Apps Script I'd hand a junior on day one.

## What SEO automation is good for

Give it the jobs that repeat and follow clear rules, especially the ones nobody notices until they've been skipped for a month.

When you handle several businesses, small repeat jobs pile up. Posting is one of the first to slip, because nothing breaks when you skip it and the profile just goes quiet.

Posting is only one use. [Make's blog on SEO automation](https://www.make.com/en/blog/seo-automation) lists others, like query clustering, rank alerts, reports and checks for broken links and title lengths, and n8n's public template library has audit and report workflows too. I'm sticking to the two flows I built and a few small helpers.

A split that works:

| Automate | Keep human |
|---|---|
| Posting on a schedule | Deciding what to post |
| Moving rows from a sheet to a tool | Writing anything with a health, money or legal claim |
| Pulling titles, meta tags and status codes into a sheet | Deciding which fix comes first |
| Sending a reminder or alert | Replying to an unhappy customer or patient |
| Filling a report template with numbers | Explaining why the numbers moved |

Two rules from [Si Quan Ong at Ahrefs](https://ahrefs.com/blog/automated-seo/) are worth taping to your screen: run each automation by hand once and check every step before you schedule it, and keep an approval step so nothing publishes unreviewed. Make's own blog agrees that final approval, outreach and keyword strategy should stay with people.

Google's [guidance on generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) asks for a human check too, and its spam policies call mass, unoriginal pages made to manipulate rankings "scaled content abuse". So automate the posting and keep the thinking with a person. A flow that posts nonsense on time is still posting nonsense.

## n8n for Google Business Profile posts

n8n has a built-in Google Business Profile node that can create, update and delete posts and reply to reviews. That makes it a good fit for keeping a profile active without someone remembering every week.

The [node's docs](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.googlebusinessprofile/) list these actions:

- **Posts:** create, delete, get, get many, update.
- **Reviews:** get, get many, reply, delete a reply.

There is also a separate Google Business Profile Trigger node that can start a workflow from profile events. If you need something the node does not offer, n8n's docs point to its HTTP Request node with your Google credential.

### The shape of a posting flow

A posting flow has three parts:

1. **Something starts it**, like a schedule.
2. **It picks up the post content** from somewhere, like a sheet.
3. **The node creates the post** on the profile.

Build it in that order and test each part on its own before you join them. If step 2 picks up the wrong row, you want to find out in a test run, not on the live profile.

### What should stay human on Business Profile

Someone should read every post before it goes out. A profile post sits right next to the business name, so a mistake there gets seen.

Health claims need extra care. Most of my work is for hospitals, clinics and diagnostics, and a post there must never promise a result or give medical advice. Offers and timings have to match what the business offers on the day.

Review replies are the other one. The node can reply to reviews, but a flow shouldn't answer patients on its own. A reply to an unhappy patient needs someone who knows what happened, and the [Business Profile guide](google-business-profile-guide.html) covers how to write one.

### Is n8n free?

The self-hosted version can be. n8n's [licence FAQ](https://docs.n8n.io/n8n-community-license/community-license/license-faq) says you can use it free when only you or people in your organisation build and edit the workflows. Building workflows for clients is allowed if they cannot edit them. What is not allowed: hosting n8n as a service where your clients build their own workflows. Read the FAQ before you build anything for others.

## Make.com for LinkedIn posts: 26 posts

Steady posting through Make.com moved my profile numbers. The post that did best, though, was an opinion post.

### What Make's LinkedIn app offers

Make connects to LinkedIn with two connection types listed on its [app page](https://apps.make.com/linkedin): "LinkedIn" and "LinkedIn (OpenID Connect)". The app has modules to create posts on a personal profile and on company pages, plus company follower and share statistics.

One useful note from Make's page: if a module returns a 403 permission error, wait up to 5 minutes and run it again, because permission changes take time.

My setup tied three tools together: Make.com to run it, Google Sheets as the content source, and ChatGPT for the writing step. The sheet is the part to get right first. If the rows are messy, the flow will post the mess.

### The numbers

26 automated posts, and profile impressions from about 560 to 3,951. That's roughly seven times, on a profile with 527 followers today, so a big jump for its size. I can't prove the automation caused all of it. The numbers moved in the same stretch that I posted on a steady schedule, and that's as far as I'd take it.

### What did best

My best post, at **1,815 impressions**, was a rant about a clinic job post that wanted one person to do every marketing job. One line from it, as I wrote it on LinkedIn:

"You didn't hire a marketer. You posted a job no sane person should accept."

My E-E-A-T explainer was clear and correct, and it got **706 impressions**. The rant did more than twice as well.

A generic explainer looks like a hundred others now, AI's included. An opinion from someone who does the work doesn't. The full rant is in [my take on clinic marketing job posts](clinic-marketing-job-post.html). Automation gets you into the feed, but it won't write the post people stop scrolling for.

### Is Make free?

Make has a free plan. As of Dec 2026, Make's [pricing page](https://www.make.com/pricing) lists 1,000 credits a month, 2 active scenarios, and a 15-minute minimum gap between runs on the free plan. Credits are Make's billing unit since August 2025. Make's help centre says most features use 1 credit per operation, but some AI modules use more.

## n8n or Make: which one for SEO jobs

Both can run the jobs on this page, so pick the one your team can build and fix. Everything in the table comes from their own docs.

| Feature | n8n | Make |
|---|---|---|
| Free option | Self-hosted, free under its licence rules for your own organisation | Free plan: 1,000 credits a month, 2 active scenarios, 15-minute minimum interval (as of Dec 2026) |
| Business Profile | Built-in node: posts and review replies | [App](https://apps.make.com/google-my-business) with post modules and a review reply module (verified locations only) |
| LinkedIn | [Node](https://docs.n8n.io/integrations/builtin/app-nodes/n8n-nodes-base.linkedin) with one action, create a post, as a person or an organization | App with profile and company post modules |
| Building blocks | Nodes in a workflow | Modules in a scenario |
| What I used it for | Business Profile posts | LinkedIn posts |

A note on maintenance. Every flow breaks sometimes, usually because a login expired or someone moved a sheet column. The worst breaks are quiet ones, like a Search Console step that returns "no data" with no error because a date range was hardcoded. So open your flows on a schedule even when nothing looks wrong.

## Google Sheets formulas that help SEO

Google Sheets can pull titles, meta tags and canonicals from live pages with IMPORTXML, and sort URLs and queries with REGEXMATCH and REGEXEXTRACT. The XPath and regex in the formulas below were checked before they went on this page: the XPath on sample HTML, the regex in both Python's regex engine and RE2, which Sheets uses.

Put your URLs in column A, starting at A2.

### Pull on-page elements with IMPORTXML

[Google's syntax](https://support.google.com/docs/answer/3093342) is `IMPORTXML(url, xpath_query, locale)`. It can read HTML, XML, CSV, TSV and RSS or ATOM feeds.

| What you want | Formula |
|---|---|
| Title tag | `=IMPORTXML(A2,"//title")` |
| Meta description | `=IMPORTXML(A2,"//meta[@name='description']/@content")` |
| H1 | `=IMPORTXML(A2,"//h1")` |
| Canonical URL | `=IMPORTXML(A2,"//link[@rel='canonical']/@href")` |
| Robots meta tag | `=IMPORTXML(A2,"//meta[@name='robots']/@content")` |

Then check the results:

| Check | Formula |
|---|---|
| Title length (title in B2) | `=LEN(B2)` |
| Duplicate title in column B | `=COUNTIF(B:B,B2)>1` |
| Missing meta (meta in C2) | `=IF(C2="","Missing","OK")` |

Use whatever title length rule your team follows. The formula only counts.

A page with two H1 tags will spill into the next cell. That is a finding too.

### Know the limits of IMPORTXML

Google's help on import functions lists these limits:

- They refresh about every hour while the sheet is open. Reopening the sheet does not force a refresh.
- There are usage limits per sheet owner. Too many calls show "Loading data may take a while because of the large number of requests."
- The first time you add one, Sheets shows a banner. An editor must click "Allow access" before any import works.
- They cannot reference NOW, RAND or similar changing functions.

Two more you'll hit in practice. IMPORTXML does not work inside ARRAYFORMULA, as [Joshua Hardwick at Ahrefs](https://ahrefs.com/blog/google-sheets-formulas-seo) notes, so drag it down instead. And XPath written for one page's layout breaks when that layout changes, which is why the formulas above stick to standard tags.

If a value shows in your browser but IMPORTXML returns nothing, check that page in a crawler. A sheet is comfortable up to 20 to 50 URLs. Past that, use the crawler for the whole job.

### Sort URLs and queries with REGEX formulas

Google's help says Sheets uses RE2 for regex, except Unicode character class matching. The functions only take text, so wrap numbers in TEXT first.

Is the query a question?

```
=REGEXMATCH(LOWER(A2),"^(what|how|why|when|which|who|can|does|is|are|should)\b")
```

Is it a "near me" search, in any case?

```
=REGEXMATCH(A2,"(?i)near me|nearby")
```

Domain from a URL:

```
=REGEXEXTRACT(A2,"^https?://([^/]+)")
```

First folder of a URL (shows "(root)" when there is no folder):

```
=IFERROR(REGEXEXTRACT(A2,"^https?://[^/]+/([^/?#]+)/"),"(root)")
```

Page type from the URL:

```
=IF(REGEXMATCH(A2,"/blog/"),"Blog",IF(REGEXMATCH(A2,"/doctors?/"),"Doctor","Other"))
```

A few notes:

- RE2 is case sensitive. Use LOWER() or start the pattern with `(?i)`.
- `\b` means a word edge, so "isha" does not count as a question starting with "is".
- REGEXEXTRACT returns the part in brackets when the pattern has a capture group.

The full set of regex patterns for Search Console, GA4 and crawlers is in my [regex guide for SEO](regex-for-seo.html).

## An Apps Script that checks status codes

Apps Script can fetch each URL in your sheet and write its status code and redirect target next to it. This is handy for checking a list of old URLs after a site change, without opening a crawler.

### The script

Open your sheet, go to **Extensions > Apps Script**, paste this, and save.

```javascript
/**
 * Adds an "SEO tools" menu when the sheet opens.
 */
function onOpen() {
  SpreadsheetApp.getUi()
    .createMenu('SEO tools')
    .addItem('Check status codes', 'checkStatusCodes')
    .addToUi();
}

/**
 * Reads URLs in column A (from row 2) and writes the status code
 * to column B and the redirect target, if any, to column C.
 */
function checkStatusCodes() {
  var sheet = SpreadsheetApp.getActiveSheet();
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return;

  var urls = sheet.getRange(2, 1, lastRow - 1, 1).getValues();
  var output = [];

  for (var i = 0; i < urls.length; i++) {
    var url = String(urls[i][0]).trim();
    if (!url) {
      output.push(['', '']);
      continue;
    }
    try {
      var res = UrlFetchApp.fetch(url, {
        muteHttpExceptions: true,
        followRedirects: false
      });
      var headers = res.getHeaders();
      var location = headers['Location'] || headers['location'] || '';
      output.push([res.getResponseCode(), location]);
    } catch (e) {
      output.push(['Error', e.message]);
    }
  }

  sheet.getRange(2, 2, output.length, 2).setValues(output);
}

/**
 * Returns the HTTP status code of one URL, without following redirects.
 * Use it like =HTTPSTATUS(A2) for short lists.
 * @param {string} url The full URL, with https://
 * @return The status code, or an error note.
 * @customfunction
 */
function HTTPSTATUS(url) {
  if (!url) return '';
  try {
    var res = UrlFetchApp.fetch(url, {
      muteHttpExceptions: true,
      followRedirects: false
    });
    return res.getResponseCode();
  } catch (e) {
    return 'Error: ' + e.message;
  }
}
```

Before it went on this page, the script's logic was run against test URLs that returned 200, 301 and 404, plus a blank row and a domain that does not exist. Each came back as expected. Still, run it on a few of your own URLs first.

### How to use it

1. Put full URLs, with https://, in column A from row 2.
2. Reload the sheet. A new **SEO tools** menu appears.
3. Click **SEO tools > Check status codes**. Google asks you to authorise the script the first time.
4. Column B shows the status code. Column C shows where a redirect points.

For a handful of URLs you can also type `=HTTPSTATUS(A2)` in a cell.

### What the settings do

- **muteHttpExceptions: true.** Google's [UrlFetchApp docs](https://developers.google.com/apps-script/reference/url-fetch/url-fetch-app) say that with this on, the fetch does not throw an error when the response code shows a failure. So a 404 is written down instead of stopping the script.
- **followRedirects: false.** By default the fetch follows redirects. Turning it off means you see the 301 or 302 itself and where it points, which is what you want when checking old URLs.
- **The try and catch.** A domain that does not exist fails before any status code comes back. The catch writes "Error" and keeps going.

### Limits from Google's quota page

For a normal Google account, Google's [quota page](https://developers.google.com/apps-script/guides/services/quotas) lists these limits, as of Dec 2026:

- 20,000 URL fetch calls a day,
- 6 minutes per script run,
- 30 seconds per custom function call.

So the menu version suits a few hundred URLs per run, depending on how fast the sites answer. The `=HTTPSTATUS()` version suits short lists, because Google's custom function guide says every use is a separate call to its servers.

### Running it on a schedule

If you want the check to run by itself, Apps Script has time-driven triggers. In the editor, click the **Triggers** alarm icon, then **Add Trigger**. Google notes the start time may be slightly randomised, so a 9 AM trigger can run any time between 9 and 10.

## When not to automate

If nobody has time to check posts before they go out, don't automate them. And if it's one profile with a few posts a month, writing them by hand is probably quicker than building a flow and fixing it every time a login expires.

Get the basics done first. A flow on a half-set-up profile just posts into a weak profile.

Unedited AI text is the next trap. More posts won't fix boring posts, and on my LinkedIn the opinion post beat the explainer by more than two to one. Scale it up into many near-identical pages and you can land in Google's scaled content abuse policy.

Watch for silent failures. Expired logins and empty data often show no error, so check what the flow produced, not only that it ran.

The rest of my tools, and the jobs I never give to AI, are in [how AI fits into my SEO workflow](ai-in-my-seo-workflow.html). Reporting is a good place for small automations too, once your tracking is right; see [how I report SEO by leads](seo-reporting-leads.html). For the results these workflows supported on client sites, see [my work](../work.html).

## People also ask

### Can n8n post to Google Business Profile automatically?
Yes. n8n's Google Business Profile node can create, update, get and delete posts, and a schedule can start the workflow. Keep a human review step before posts go live, especially for health or money claims.

### Is n8n free for SEO automation?
The self-hosted version is free under n8n's licence when only you or your organisation build and edit the workflows. You may build workflows for clients if they cannot edit them. Hosting n8n so clients build their own workflows is not allowed under that licence.

### Is Make.com free to use?
Make has a free plan. As of Dec 2026 its pricing page lists 1,000 credits a month, 2 active scenarios and a 15-minute minimum interval. Most actions use one credit, and some AI modules use more.

### Can Google Sheets check HTTP status codes?
Not with a built-in formula, but Apps Script can. Its UrlFetchApp service fetches a URL and getResponseCode() returns the status, such as 200, 301 or 404. Turn off followRedirects to see redirects themselves.

### Why is IMPORTXML not working in my sheet?
Common reasons from Google's help: an editor has not clicked "Allow access" yet, the sheet has hit its import limits, the formula references a changing function like NOW, or the result is too large. It also refreshes only about hourly, so a recent page change may not show yet.

### Is it safe to automate SEO content?
Automating the posting and data work is fine. Automating the writing without review is risky, because Google expects AI content to be checked by a human and treats mass unoriginal pages as spam. Keep a person between the draft and the publish button.
