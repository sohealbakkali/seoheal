---
slug: regex-for-seo
title: "Regex for SEO: tested patterns for Search Console, GA4 and Screaming Frog"
seo_title: "Regex for SEO: Search Console Patterns · SEOheal"
description: >-
  Regex for SEO with copy-ready, tested patterns: questions, brand, long-tail,
  near me, Hinglish and folders in Search Console, plus GA4 and Screaming Frog.
  Test
keyword: regex for SEO
secondary_keywords:
  - regex Search Console
  - regex GA4
  - Screaming Frog regex
  - RE2 regex
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
cluster: technical
hub: false
answer: >-
  Regex for SEO means using short text patterns to filter data, like all
  question searches or all blog URLs, in one go. Search Console uses RE2 regex,
  matches part of a query by default and ignores case. GA4 matches the whole
  value and is case sensitive, and Screaming Frog include and exclude rules must
  match the whole URL. RE2 has no lookaheads or backreferences, so use the
  Doesn't match regex option instead.
related:
  - screaming-frog-audit
  - keyword-research-search-intent
  - google-search-console-guide
sources:
  - name: "Search Console Help: Performance report advanced filtering and comparison"
    url: https://support.google.com/webmasters/answer/17011165
  - name: "Search Console Help: Performance report dimensions and data groupings"
    url: https://support.google.com/webmasters/answer/17011259
  - name: "Google: Search Analytics API query reference"
    url: https://developers.google.com/webmaster-tools/v1/searchanalytics/query
  - name: "Google Analytics Help: Apply filters to detail reports"
    url: https://support.google.com/analytics/answer/11377859
  - name: "Google Analytics Help: About regular expressions"
    url: https://support.google.com/analytics/answer/1034324
  - name: "Screaming Frog: How to use the include feature"
    url: https://www.screamingfrog.co.uk/guides/include
  - name: RE2 syntax reference (Google, GitHub wiki)
    url: https://github.com/google/re2/wiki/Syntax
  - name: >-
      Search Engine Journal (Matt G. Southern): Google Search Console adds new
      regex filter options
    url: https://www.searchenginejournal.com/google-search-console-adds-new-regex-filter-options/409177/
  - name: "Jean-Christophe Chouinard: Regex in Google Search Console"
    url: https://www.jcchouinard.com/regex-in-google-search-console/
  - name: "Rank Math: Regex in Google Search Console"
    url: https://rankmath.com/kb/regex-in-google-search-console/
---
Paste `^(who|what|when|where|why|how|which|can|does|do|is|are|should)\b` into a Search Console Query filter and the report shows only searches that start with a question word. That's regex for SEO: you filter by a pattern instead of one exact word. Swap the pattern and you get only the Hinglish searches, only the long-tail ones, or only your blog pages.

I tested every pattern below with AI help before it went up. A small script ran each one in two regex engines against searches it should catch and searches it should skip, because some popular regex guides get case sensitivity and Hindi text wrong.

## Seven symbols that do most of the work

You don't need all of regex. You describe a shape instead of typing an exact word, like "any query that starts with how" or "any URL with /blog/ in it", and the tool shows every row that fits. Seven symbols cover almost everything on this page:

| Symbol | Means | Example | Matches |
|---|---|---|---|
| `.` | any one character | `c.t` | cat, cot |
| `*` | the thing before it, zero or more times | `.*` | anything, even nothing |
| `+` | the thing before it, one or more times | `\S+` | one or more non-space characters |
| `^` | start of the text | `^how` | "how to..." but not "know how" |
| `$` | end of the text | `pdf$` | URLs ending in pdf |
| `\b` | edge of a word | `\bwhat\b` | "what" but not "whatsapp" |
| `\` | treat the next symbol as plain text | `\.` | an actual full stop |

Add the vertical bar, which means OR: `pg|hostel` matches either word. It shows up in almost every pattern below.

## Each tool reads regex differently

The same pattern can work in Search Console and fail in GA4, because the tools match in different ways. Check how your tool matches before you blame the pattern.

| Tool | Regex type | Match | Case | Length limit |
|---|---|---|---|---|
| Search Console (Queries and Pages filters) | RE2 | Part of the text is enough | Ignores case by default | 4,096 characters (see note) |
| GA4 detail report filters | Not named (help links to RE2) | "matches regex" needs the whole value; "matches partial regex" needs only part | Case sensitive | 250 characters |
| Screaming Frog include and exclude | Not named in its docs | Must match the whole URL | Not stated | Not stated |

Where these come from:

- As of Dec 2026, Search Console's [advanced filtering help](https://support.google.com/webmasters/answer/17011165) says it uses RE2, matches partially by default, and is case-insensitive unless you add `(?-i)` at the start. It offers regex for two dimensions only: Queries and Pages.
- On the limit: Google's [Search Analytics API reference](https://developers.google.com/webmaster-tools/v1/searchanalytics/query) lists a 4,096-character maximum for filters. [Jean-Christophe Chouinard](https://www.jcchouinard.com/regex-in-google-search-console/) and others report the same limit in the Search Console screen, while Google's help page for the screen gives no number. If your pattern gets anywhere near that long, split it.
- GA4's [filter help](https://support.google.com/analytics/answer/11377859) lists "matches regex" and "matches partial regex", says regex is case sensitive, and sets a 250-character limit (as of Dec 2026). Its [regex help](https://support.google.com/analytics/answer/1034324) says full matching is the default.
- Screaming Frog's [include guide](https://www.screamingfrog.co.uk/guides/include) says the expression must match the whole URL, which is why its own examples wrap patterns in `.*`.

Drop one myth while you're here. [Rank Math's guide](https://rankmath.com/kb/regex-in-google-search-console/) says Search Console regex is case-sensitive by default, and Google's own help page says the opposite for query filters. Page filters are different: case can matter in a URL, so add `(?-i)` when you need an exact case.

## What RE2 can't do

Search Console runs on RE2, Google's own regex engine. It's fast and safe, but it drops a few features you may know from other tools, and patterns that use them simply fail.

The [RE2 syntax reference](https://github.com/google/re2/wiki/Syntax) marks these as not supported:

- Lookahead and lookbehind, like `(?!brand)` or `(?<=pg )in`.
- Backreferences, like `\1`.
- Possessive quantifiers and atomic groups.

When I ran test patterns with a lookahead, a lookbehind and a backreference through RE2, it rejected all three.

For an "everything except" filter, forget the negative lookahead. Write the normal pattern, then pick Doesn't match regex in the filter menu. Google [added that option in 2021](https://www.searchenginejournal.com/google-search-console-adds-new-regex-filter-options/409177/).

Indian sites have one extra trap. In RE2, `\w` only means English letters, digits and underscore, so a word-count pattern built on `\w` never matches a Hindi query typed in Devanagari. I ran a popular `\w` style pattern on a Hindi query and it failed in both RE2 and Python. The word-count patterns below use `\S` instead, which means "any character that isn't a space" and works for Hindi too.

## How every pattern was tested

I wrote the tests with AI help while researching this page. A small Python script runs each pattern in two engines, Python's standard regex and Google's RE2 library, against a short list of searches it should catch and a list it should skip. The script also copies each tool's rules: Search Console tests are partial and case-insensitive, GA4 "matches regex" tests need a full match and respect case, and Screaming Frog tests need the whole URL to match.

All 21 patterns passed. One early version failed and got fixed: the first year pattern, `\b20[0-9]{2}\b`, also caught "pg for 2000 rupees". The version below only catches 2020 to 2039.

Be clear about what that proves. The test searches were written to look like real ones; they aren't rows from a client's Search Console. So the patterns behave as described, and you should still spot check each one on your own data before you build a report on it. A wrong filter is worse than no filter, because the report still looks confident.

## Search Console patterns for queries

Paste these into the Performance report: **+ Add filter**, then **Query**, then choose **Custom (regex)**. Pick **Matches regex** or **Doesn't match regex** from the menu.

### Questions that start with a question word

```
^(who|what|when|where|why|how|which|can|does|do|is|are|should)\b
```

Catches: "how to reduce leg swelling", "is pg safe for girls". Skips: "whatsapp number of clinic", "doctor who treats piles".

The `^` means the query must start with the word. The `\b` stops "what" from matching "whatsapp". Use this list when you plan FAQ sections and People also ask answers.

### Question words anywhere in the query

```
\b(who|what|when|where|why|how|which)\b
```

Catches: "fever diet what to eat", "doctor who treats piles". Skips: "whatsapp booking", "whole body checkup".

Some searches put the question word in the middle or at the end. This one catches those too.

### Brand searches (placeholder brand: acme)

```
acme|acmee|akme|acme hospital
```

Swap "acme" for your brand and add the misspellings you see in your own data. Use **Matches regex** to see brand searches, and **Doesn't match regex** to see everything else.

Search Console now also has a built-in **branded queries filter**. Its [dimensions help](https://support.google.com/webmasters/answer/17011259) says it isn't offered to sites with low impressions and that some queries might be identified wrongly, and [Search Engine Land reported](https://searchengineland.com/google-search-console-branded-queries-filter-expands-471387) that Google uses an AI-assisted system for it. Use the built-in filter if your site has it, and keep a brand regex for small sites and for cross-checking.

### Long-tail queries, five words or more

```
^(\S+\s+){4,}\S+$
```

Catches: "what to eat during fever for adults", and a five-word Hindi query in Devanagari. Skips: "pg koramangala", "best heart hospital bengaluru".

Read it as four "word plus space" pairs, then one last word. Change the 4 to 6 for seven words or more.

### Short head queries, one or two words

```
^\S+(\s+\S+)?$
```

Catches: "cardiologist", "pg koramangala". Skips: "pg in koramangala".

### Near me searches

```
\bnear\s?(me|by)\b|\b(close to|around) me\b
```

Catches: "mri scan near me", "clinic near by", "dentist close to me". Skips: "nearest metro station".

For these searches, your Google Business Profile and location pages do most of the work.

### Hinglish searches (Hindi typed in English letters)

```
\b(kya|kaise|kaisa|kab|kahan|kyun?|kitna|kitne|kaun|mein|ke liye|karna|hota|hoti|hai)\b
```

Catches: "bukhar mein kya khaye", "pg ke liye documents", "mri kaise hota hai". Skips: "mri near me", "kabab centre", "hair fall".

I left out "me" on purpose, since it would catch every "near me" search. `kyun?` covers both "kyu" and "kyun".

### Hindi in Devanagari script

```
\p{Devanagari}
```

Catches any query with at least one Hindi letter, like "बुखार में क्या खाएं" or "mri स्कैन". Skips Hinglish in English letters.

This one uses an RE2 script class, so it was tested in RE2 only, since Python's standard regex doesn't support it. Chouinard notes these classes work on queries but not on URLs in Search Console. It also catches Marathi, which uses the same script.

On a multi-speciality hospital site I work on, one Hindi fever food query had 10,856 impressions and 9 clicks at an average position of 9.0 (1 Feb to 11 Dec 2026). Read only the top English rows and you'd never see it. My page on [finding keywords and the intent behind them](keyword-research-search-intent.html) goes into planning pages for Hindi and Hinglish demand.

### Cost and booking searches

```
\b(cost|price|prices|charges|fee|fees|rent|book|booking|appointment)\b
```

Catches: "mri scan cost in bengaluru", "pg rent koramangala", "angioplasty charges". Skips: "costume shop", "bookstore near me".

Look through your own query list and add the words your people actually type for price. In India, "charges" comes up a lot.

### Queries with a recent year

```
\b20[23][0-9]\b
```

Catches: "best hospitals 2026". Skips: "pg for 2000 rupees", "room 2019".

Use it to find searches that want fresh content, then check whether your page actually shows the current year.

## Search Console patterns for pages

Choose **Page** instead of Query, then **Custom (regex)**. Page filters see the full URL, including https and the domain.

### All blog URLs

```
/blog/
```

Catches: "https://www.example.com/blog/fever-diet/". Skips: "/blogging-tips/". Search Console matches part of the URL, so you don't need `.*` around it.

### Two sections at once

```
^https://www\.example\.com/(services|doctors)/
```

Catches service and doctor pages. Skips "/blog/services-we-offer/" and the non-www version. Watch the `\.` before "example" and "com": a bare dot would mean any character.

### URLs with parameters

```
\?
```

Catches any URL with a question mark, like tracking tags. If these get impressions, check your canonical tags. My [technical SEO basics page](technical-seo-for-non-coders.html) walks through how canonicals work.

## Screaming Frog include and exclude patterns

Screaming Frog uses regex to limit a crawl: **Configuration**, then **Include** or **Exclude**. Its guide says the pattern must match the whole URL, so start and end with `.*` when you mean "anywhere in the URL". Matching happens on the URL-encoded address.

### Crawl only the blog (Include)

```
.*/blog/.*
```

The start URL must link to at least one matching page, or the crawl stops at once.

### Skip URLs with parameters (Exclude)

```
.*\?.*
```

Handy on sites with sort and filter options that create endless URL versions.

### Skip images and PDFs (Exclude)

```
.*\.(jpg|jpeg|png|gif|webp|svg|pdf)$
```

Catches "/uploads/a.jpg" and "/brochure.pdf". Skips "/jpg-to-pdf-guide/", because the `$` needs the extension at the very end.

### Skip WordPress tag, author and page archives (Exclude)

```
.*/(tag|author|page)/.*
```

Catches "/tag/fever/" and "/blog/page/2/". Skips "/landing-page-tips/", because the slashes force "page" to be a full folder name.

The full crawl flow, custom extraction patterns included, is in my [Screaming Frog audit walkthrough](screaming-frog-audit.html).

## GA4 patterns

GA4 report filters offer **matches regex**, which needs the whole value to match, and **matches partial regex**, which needs only part. Both are case sensitive, with a 250-character limit.

### Blog pages only (matches regex, on Page path)

```
/blog/.+
```

Catches "/blog/fever-diet/". Skips "/blog/" itself and "/Blog/fever-diet/", because GA4 respects case.

### Service pages, one level deep (matches regex)

```
/services/[^/]+/?
```

Catches "/services/cardiology/". Skips "/services/cardiology/faq/". `[^/]+` means "one or more characters that are not a slash".

### Area pages (matches regex)

```
/pg-in-[a-z-]+/?
```

Catches "/pg-in-koramangala/" and "/pg-in-btm-layout". Skips deeper pages under them. Swap the prefix for your own area page pattern.

### AI tools as referrers (matches partial regex, on Session source)

```
chatgpt|openai|perplexity|gemini\.google|copilot|claude\.ai
```

Catches "chatgpt.com", "chat.openai.com", "perplexity.ai", "gemini.google.com", "copilot.microsoft.com", "claude.ai". Skips "google", "bing", "l.instagram.com".

New AI tools keep appearing, so review the list every few months. Turning this into a proper report is covered on my page about [tracking visits from AI answers](show-up-in-ai-answers.html).

## How to test your own patterns

Test every new pattern on actual rows before you trust a report built on it. Three ways, from easiest to strongest:

1. **Spot check in the tool.** Apply the filter and read the first 20 rows. Then flip to "Doesn't match" and read 20 more. Anything in the wrong list means the pattern needs work.
2. **Use a tester site set to the right engine.** Many regex testers let you pick a flavour. Choose one close to RE2 for Search Console and GA4, and paste sample queries.
3. **Keep a test list.** Write five searches that should match and five that shouldn't, and run them every time you edit the pattern. My test script does nothing more than that, only faster.

The mistakes that come up most:

- A bare dot where you meant a full stop. Write `\.` instead.
- A short word without `\b`. "vs" without word edges also matches inside other words.
- Forgetting the tool's match mode. `/blog/` works in Search Console and fails as a GA4 "matches regex" filter, because GA4 wants the whole path.

## Where regex won't help

Regex sorts the data you have. It can't add data that isn't there.

Search Console hides some queries for privacy. Google's dimensions help notes these anonymized queries drop out of the totals once you apply a query filter, so a regex filter total can look smaller than the true total.

Regex can't read meaning either. "Doctor who treats piles" has the word "who" in it, but nobody is asking a question. A pattern finds shapes, and you still have to read the rows. For what all these numbers add up to in leads, see my [full results](../work.html) and my guide to [using Search Console well](google-search-console-guide.html).

## People also ask

### What regex does Google Search Console use?

Search Console uses RE2, a regex engine made by Google. It supports the common symbols like `|`, `^`, `$`, `\b` and `{4,}`, but not lookaheads, lookbehinds or backreferences. Use the "Doesn't match regex" option when you want to exclude something.

### Is Search Console regex case sensitive?

Not by default. Google's help page says matching is case-insensitive, and you can add `(?-i)` at the start to make it case sensitive. GA4 is the opposite: its regex filters are case sensitive.

### What is the character limit for regex in Search Console?

As of Dec 2026, Google's API reference gives a 4,096-character maximum for filters, and SEO guides report the same limit in the Search Console screen. Google's help page for the screen doesn't state a number. If a pattern gets that long, split it into two filters or two reports.

### Can I use a negative lookahead in Search Console?

No. RE2 doesn't support lookaheads, so a pattern like `^(?!brand)` fails. Write the brand pattern normally and choose "Doesn't match regex" from the filter menu instead.

### How do I see only non-branded queries in Search Console?

Filter Queries with "Doesn't match regex" and a pattern listing your brand and its misspellings. If your site is eligible, the built-in branded queries filter does this automatically, though Google says it can misclassify some queries.

### Why does my regex work in Search Console but not in GA4?

Usually it's the match mode. Search Console matches part of the text, while GA4's "matches regex" needs the whole value to match and is case sensitive. Add `.*` at both ends, or switch to "matches partial regex".
