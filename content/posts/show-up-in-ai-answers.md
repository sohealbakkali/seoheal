---
slug: show-up-in-ai-answers
title: "How to rank in AI Overviews, ChatGPT and Perplexity: the AI SEO guide"
seo_title: "How to Rank in AI Overviews: AI SEO Guide · SEOheal"
description: "How to rank in AI Overviews and get cited by ChatGPT, Perplexity and Copilot, going by each engine's own docs, plus which AI bots to let in."
keyword: how to rank in AI Overviews
secondary_keywords: ["get cited by ChatGPT", "AI Overviews optimization", "llms.txt", "AI crawlers robots.txt"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: ai-search
hub: true
answer: "To rank in AI Overviews, your page must be indexed and eligible to show in Google with a snippet, and Google says no special file, markup or schema is needed. ChatGPT, Perplexity, Claude and Copilot each need their own search crawler to reach your page. After that, the pages that get cited answer the question clearly and add something first-hand that other pages don't have."
related: [aeo-vs-geo-vs-seo, google-search-console-guide, seo-beyond-google, regex-for-seo, seo-reporting-leads]
sources:
  - name: "Google: AI features and your website"
    url: https://developers.google.com/search/docs/appearance/ai-features
  - name: "Google Search Console Help: Search generative AI control"
    url: https://support.google.com/webmasters/answer/16908024
  - name: "Google: Google-Extended"
    url: https://developers.google.com/crawling/docs/google-extended
  - name: "Google: Robots meta tag, data-nosnippet, and X-Robots-Tag specifications"
    url: https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag
  - name: "OpenAI: Overview of OpenAI crawlers"
    url: https://developers.openai.com/api/docs/bots
  - name: "Perplexity: Perplexity crawlers"
    url: https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md
  - name: "Anthropic: Does Anthropic crawl data from the web, and how can site owners block the crawler?"
    url: https://support.claude.com/en/articles/8896518
  - name: "Bing Webmaster Guidelines"
    url: https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a
  - name: "Bing Webmaster Blog: Introducing AI Performance in Bing Webmaster Tools (Feb 2026)"
    url: https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview
  - name: "Google Analytics Help: Default channel group"
    url: https://support.google.com/analytics/answer/9756891
---

Put your page into URL Inspection in Search Console. Is it indexed? Then open the page source and make sure nobody added `nosnippet`. If you're asking how to rank in AI Overviews, that's where it starts, and Google says no extra file, markup or schema gets you in any faster. ChatGPT, Perplexity, Claude and Copilot work the same way, each with its own crawler. Let the right bot in, get into its index, then give it something worth quoting.

Everyone wants a trick, usually a special file or some magic schema. Meanwhile Google, OpenAI, Perplexity, Anthropic and Bing have written down what they want on their own pages, and this guide goes by those. Most of it is boring, and none of it costs money.

## Before any AI can quote you

An answer engine gets to your page in a fixed order. First its crawler has to be able to fetch the page, so no robots.txt rule, firewall or login wall can be in the way. Then the page has to sit in that engine's index, which for Google means indexed and eligible for a snippet. Only after both does anyone judge whether it answers the question well and says something other pages don't.

Most "AI SEO" advice jumps straight to that last part. But if the bot can't fetch the page, nobody quotes it, however well it's written. So the crawl comes first. On sites of 250+ pages I run Semrush and Screaming Frog and sort whatever they find by impact.

One access detail people miss: JavaScript. Google says it can process content in JavaScript "as long as it isn't blocked". Bing is stricter, and its [Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) list "Hiding critical content behind client-side rendering" as something to avoid. So keep the main answer, facts and links in the raw HTML. If your answer only shows up after a script runs, test that page. If you are new to that side, start with my guide to [technical SEO for people who don't code](technical-seo-for-non-coders.html).

People now call this work AEO or GEO. If the labels confuse you, I explain [what AEO, GEO and SEO actually mean](aeo-vs-geo-vs-seo.html) on a separate page, along with the "is SEO dead" debate.

## How each AI engine finds and cites pages

Each engine finds pages through its own search system, so you have to be reachable by each one separately. Everything in this table comes from the company's own documentation, and where a company says nothing, the cell says so.

| Engine | How it finds pages (per its own docs) | Bot that must reach you | Where to see your data |
|---|---|---|---|
| Google AI Overviews and AI Mode | Built on Google Search. Page must be indexed and snippet-eligible | Googlebot | Search Console |
| Gemini app (outside Search) | Google-Extended controls training and grounding in Google's AI products outside Search | Google-Extended (a control token, not a separate bot) | Not documented |
| ChatGPT search | "Any public website can appear in ChatGPT search" if the crawler is not blocked | OAI-SearchBot | GA4 (ChatGPT adds utm_source=chatgpt.com) |
| Perplexity | PerplexityBot helps sites appear in Perplexity search results | PerplexityBot | GA4 referrals |
| Microsoft Copilot | Bing reports citations in Copilot, AI summaries in Bing and select partners | Bing's crawler | Bing Webmaster Tools, AI Performance |
| Claude | Claude-SearchBot improves Claude's search results; Claude-User fetches pages for users | Claude-SearchBot, Claude-User | GA4 referrals |

Each row comes from that company's own crawler or help page: Google's AI features page (linked below), [OpenAI](https://developers.openai.com/api/docs/bots), [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers.md), [Anthropic](https://support.claude.com/en/articles/8896518) and [Bing](https://blogs.bing.com/webmaster/February-2026/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview).

Notice there's no single "AI index". Google's AI answers sit on Google Search. Copilot reports come from Bing. ChatGPT, Perplexity and Claude each run their own search bot. OpenAI's publisher FAQ also says ChatGPT can learn a page's URL from another search provider, so being findable in normal search engines still counts there. Bing works differently enough that I wrote a separate page on [ranking in Bing, Yandex and other engines](seo-beyond-google.html).

So ranking well in normal search pays off here too. Several of these engines either sit on a search index or can borrow from one, which is why I never run AI search as a separate project from normal SEO.

## What Google asks for in AI Overviews and AI Mode

Google's rule is short: be indexed, be eligible for a snippet, and stay included in its AI features in Search Console. There is no extra file, markup or schema.

Google's page on [AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) says it directly. To show in AI Overviews or AI Mode, "a page must be indexed and eligible to be shown in Google Search with a snippet."

The same page shoots down most of the tricks people will try to sell you:

- "You don't need to create new machine readable files, AI text files, markup, or Markdown" to appear in Search.
- "Structured data isn't required for generative AI search, and there's no special schema.org markup you need to add." It still helps with rich results.
- "There's no requirement to break your content into tiny pieces for AI to better understand it."
- "You don't need to write in a specific way just for generative AI search."

So the boring SEO work still does the heavy lifting. Google says its AI features are "rooted in our core Search ranking and quality systems."

Google also admits that "Indexing and serving aren't guaranteed." Anyone promising you a spot in AI Overviews is guessing.

### The Search Console switch most people never check

Search Console now has a setting called Search generative AI. "Include" is the default. If someone set it to "Exclude", Google says: "You won't receive any traffic or impressions from these features." Google also says the setting "isn't used as a ranking or inclusion signal affecting other parts of Search," and it "doesn't affect AI training" ([Search Console Help](https://support.google.com/webmasters/answer/16908024)).

Google first tested this with some site owners in the UK, and its [August 31, 2026 update](https://blog.google/products-and-platforms/products/search/new-controls-website-owners/) says it is now available to all websites worldwide. Open it on every property you manage. One wrong click here wipes out everything you'd get from Google's AI features.

### Snippet rules now reach AI answers too

If a page uses `nosnippet`, Google says this "will also prevent the content from being used as a direct input for AI Overviews and AI Mode." `max-snippet` also limits how much can be used ([Google's robots meta tag spec](https://developers.google.com/search/docs/crawling-indexing/robots-meta-tag)). So if a developer adds `nosnippet` to a whole template to tidy up search results, those pages also drop out of AI answers. Search the templates for it whenever you audit a site.

## Write the answer first, then go deeper

Put a 2 to 3 sentence answer at the top of the page, then add the details, exceptions and next questions below. People on phones get the answer fast, and you give any engine a clean piece to quote.

I wrote this on my own site: "SEO people writing for Google instead of the person reading it." The fix is dull and it works: answer the question, then explain.

Most of your readers are on a phone, and nobody on a phone scrolls past five paragraphs of warm-up to find out if you answered them.

To be fair to Google, it says you don't need a special writing style for its AI features, so I don't treat this as an AI trick. Bing's guidelines do ask for it: "Place essential information near the top of the URL", make "Facts and definitions" explicit, and avoid long introductions.

A skeleton you can copy. It's a template, so fill in your own topic:

```
Question: [the exact words people type]
Answer: [2 to 3 sentences, complete on their own]
It depends on: [the 1 to 3 conditions that change the answer]
Details: [short sections, one smaller question each]
When this doesn't apply: [honest limits]
People also ask: [5 to 7 follow-up questions, short answers]
```

To test it, read only the first three sentences. If someone stopped there, would they be okay? If not, rewrite them. When the reader has to scroll to find the answer, your blog is a waiting room.

### When the answer up top costs you the click

I put it this way on LinkedIn:

> **Soheal says:** "If an AI can summarize your article in three bullet points, Google has no reason to send traffic to your site."

So does a full answer at the top let the AI skip your page? For a one-line fact, sometimes, yes. The answer up top is what gets quoted. The visit comes from whatever a summary can't copy, like your own cases and the exceptions to the rule.

Clicks aren't the finish line either: my leg swelling blog for a vascular surgeon got 2,777 clicks and no calls I could trace, which I unpack in [symptom blogs that bring traffic but not patients](symptom-blogs-traffic-vs-patients.html).

## Earning the citation

Getting crawled only gets you into the pool. Why one page gets picked over another is much harder to pin down, and the studies don't agree with each other. So keep two piles in your head: what Google says, and what someone measured.

### Say something only you can say

Google's first best practice is valuable, non-commodity content. Its words: "Don't just recycle what others on the internet have already said, or could easily be produced by a generative AI model."

I wrote it shorter on LinkedIn: "Experience is the only moat left." In practice that means your own cases and numbers, and the local detail a generic page doesn't have.

### Cover the follow-up questions

Google describes query fan-out: "A set of concurrent, related queries generated by the model to request more information." Its example: a question about a lawn full of weeds can fan out into searches like "best herbicides for lawns."

In a study [Ahrefs ran with Surfer](https://ahrefs.com/blog/how-to-rank-in-ai-overviews), pages ranking for fan-out queries were 161% more likely to be cited. That's a correlation, but it fits Google's own description, so plan the follow-up questions together with the main one. My page on [semantic SEO and topic clusters](semantic-seo-topic-clusters.html) shows how to group them.

### Mentions from other sites

The same Ahrefs research found branded web mentions had a high correlation (0.664) with a brand appearing in AI Overviews. Google warns that "seeking inauthentic 'mentions' across the web isn't as helpful as it might seem." Those two sit together fine. Mentions people chose to give you can help, and bought or fake ones put you at risk. The clean way to earn them is in my guide to [link building and brand mentions](link-building-off-page-seo.html).

### The page basics Google lists

Google's AI features page also lists the usual page basics. The page should work on every device, load fast, and make the main content easy to tell apart from the rest. Images and video should support the text where they fit. Important facts should stay current, so AI answers don't misquote you. For products and services, Google says Merchant Center and a Business Profile can help you show up in AI responses as well as normal results.

And Google says there is "no ideal page length," so stop padding pages to hit a word count.

### Where the evidence disagrees

| Question | One finding | Another finding |
|---|---|---|
| Do AI Overview citations come from the top 10? | Ahrefs, July 2025: about 76% did | [Ahrefs, March 2026](https://ahrefs.com/blog/ai-overview-citations-top-10): about 38% did, and 31% ranked outside the top 100. Ahrefs also changed its method, and suggests fan-out as one reason |
| Is longer content better? | Many guides push "ultimate guides" | Google says there is "no ideal page length", and Ahrefs found near-zero correlation between word count and AI Overview citations |
| Do you need schema for AI? | Semrush and Ahrefs guides recommend it | Google says it isn't required for AI features |
| Should you split content into chunks? | Some guides say yes | Google says there's no requirement |

Strip out the noise and the safe bets are the boring ones. Rank well, answer clearly, keep each page on one job, and don't pay for a tactic Google calls unnecessary. My own rule is that 1,500 useful words beat 3,500 filler words, and nothing in the newer data argues with it.

## AI crawlers and robots.txt: which bots to allow

Allow the search bots if you want to be cited, and decide the training bots separately. Each company now splits its bots by job, and blocking the wrong one can remove you from AI answers without touching training at all.

The main AI bots, from each company's own page:

| Bot | Company | Job (per its own docs) | Respects robots.txt? | If you block it |
|---|---|---|---|---|
| Googlebot | Google | Crawls for Google Search, including all Search features | Yes | You leave Google Search, AI Overviews and AI Mode |
| Google-Extended | Google | Control token for training, and grounding outside Search. No separate user agent | It is a robots.txt token | No effect on Google Search inclusion or ranking. Not used for AI Overviews or AI Mode |
| OAI-SearchBot | OpenAI | Surfaces sites in ChatGPT search | Managed with robots.txt | You won't appear in ChatGPT search answers, though navigational links may still show |
| GPTBot | OpenAI | Crawls content that may train OpenAI's foundation models | Managed with robots.txt | Signals your content shouldn't be used for training |
| ChatGPT-User | OpenAI | Visits a page when a user asks. Not automatic crawling | "robots.txt rules may not apply" | May not work, since it is user-initiated |
| PerplexityBot | Perplexity | Helps sites appear in Perplexity search results. Not used for model training | Yes | You lose visibility in Perplexity results |
| Perplexity-User | Perplexity | Fetches a page when a user asks | "generally ignores robots.txt" | May not work |
| ClaudeBot | Anthropic | Collects content that may be used for model training | Yes | Future content excluded from training |
| Claude-SearchBot | Anthropic | Improves Claude's search results | Yes | May reduce your visibility in Claude's search answers |
| Claude-User | Anthropic | Fetches pages when users ask Claude | Yes, Anthropic says its bots honor robots.txt | May reduce your visibility in user-directed search |

Every row comes from the company's own crawler page, the same pages linked under the first table, plus Google's [Google-Extended page](https://developers.google.com/crawling/docs/google-extended). Copilot works differently: it uses Bing's index, so there's no separate AI bot to allow. Bing's guidelines say noindex keeps a URL out of Copilot, and noarchive "prevents content from being used in Copilot responses and grounding results", so check your templates for noarchive too.

### Deciding bot by bot

Search bots are the easy call. If you want to be cited, OAI-SearchBot, PerplexityBot and Claude-SearchBot need access, and OpenAI's own page recommends allowing OAI-SearchBot.

Training bots are a business decision. GPTBot, ClaudeBot and Google-Extended are about model training (and for Google-Extended, grounding outside Search). Blocking Google-Extended keeps you out of Gemini app grounding, while Google says AI Overviews are unaffected. For most clinic and local business sites I'd allow it. The case for blocking is content where the exact words are the product, like paid or licensed material.

User fetchers are the awkward ones. OpenAI and Perplexity both say their user-triggered fetchers may not follow robots.txt, so if you truly need them out, that's a server or firewall rule. Treat each bot as its own decision, start from your server logs, and look at the list again every quarter.

### A robots.txt template

This template lets AI search bots in and opts out of training. Adapt it to your own site before you use it. If you're fine with training too, delete the second half.

```
# AI search: allow, so pages can be found and cited
User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Claude-SearchBot
Allow: /

# Model training: opt out (optional, a business decision)
User-agent: GPTBot
Disallow: /

User-agent: ClaudeBot
Disallow: /

User-agent: Google-Extended
Disallow: /
```

Before it goes live:

- Never block Googlebot to stop AI. That takes you out of Google Search itself. Use the Search Console control or `nosnippet` instead.
- Give it a day. OpenAI and Perplexity both say robots.txt changes can take about 24 hours.
- Every subdomain needs its own file. Anthropic says to block each subdomain separately.
- Look at the firewall and CDN too. Perplexity's docs mention WAF settings, and Anthropic says IP blocking is not a reliable opt-out. A security plugin can block a search bot without anyone ever deciding to, and your server logs are where you'll catch it.

## llms.txt: do you need one?

For Google, no. Google's AI features page lists AI text files under things you don't need, and llms.txt is the best-known example. For other engines, none of the crawler pages I read say their bots use your llms.txt file.

What it is: [llms.txt](https://llmstxt.org/) is a proposal by Jeremy Howard, published September 3, 2024. It describes itself as "a proposal to standardise on using an /llms.txt file to provide information to help agents use a website." Only one part is required: an H1 with the site name. It can sit at the root or inside a folder. The spec says it is "open for community input."

Oddly, OpenAI's crawler page links to OpenAI's own docs index as an llms.txt file. So OpenAI publishes one for its docs, and still doesn't say OAI-SearchBot reads yours.

So skip it for Google. For any other tool, add one only if that tool's own docs say it reads llms.txt. Big documentation sites, which the proposal was written for, can treat it as a low-risk extra once the crawl and index problems are fixed. If your developer has one free hour, spend it on the pages Google can't index, not on the trendy file.

## Track AI referral traffic in GA4

GA4 now has a built-in AI assistant channel, but it misses some sources, so add a custom channel with a tested regex. This only measures visits from AI tools. It can't show answers where you were cited but nobody clicked.

### What GA4 does on its own

Google's [default channel group page](https://support.google.com/analytics/answer/9756891) now lists an AI assistant channel. It covers referrers from "a list of AI Assistants," with examples "like ChatGPT, Gemini, Deepseek, Copilot, or Grok." Google's AI Overviews and AI Mode are not in it. Those visits stay in Organic Search.

It doesn't catch everything. Visits from AI mobile apps often arrive with no referrer, so they land in Direct, and an AI source missing from Google's list stays in Referral. Treat the built-in channel as a floor.

### Build your own AI channel (5 minutes)

1. In GA4, go to Admin, then Data display, then Channel groups. You need Editor access.
2. Click Create new channel group. GA4 copies the default group for you.
3. Add a new channel called "AI tools". Set the condition to Source, matches regex, and paste the pattern below.
4. Click Reorder and drag "AI tools" above Referral. Google says "Traffic is included in the first channel whose definition it matches," so the order decides where a visit lands.
5. Save. Google says custom channel groups apply to your reports retroactively. Standard properties get 2 custom groups, as of Dec 2026 ([Google Help](https://support.google.com/analytics/answer/13051316)).

The pattern:

```
(.*[./])?(chatgpt\.com|chat\.openai\.com|perplexity\.ai|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai)([/:].*)?
```

It looks fussy for a reason:

- GA4 matches the full value and is case sensitive by default, per Google's regex help. A bare `chatgpt` would not match `chatgpt.com`, so the optional parts at both ends are there to handle that.
- It works on a bare domain or a full URL. It was tested with Python against `chatgpt.com`, `www.perplexity.ai` and `https://www.perplexity.ai/search/abc` (all match), and against `google`, `(direct)`, `mychatgpt.com`, `chatgpt-tips.example.com` and `claude.ai.evil.com` (none match).
- No lookaheads or backreferences. Google's regex help links to RE2 syntax, which doesn't support them.
- ChatGPT tags its own links. OpenAI says ChatGPT "automatically includes the UTM parameter utm_source=chatgpt.com" in referral URLs, so ChatGPT visits should show that source.

Before you trust it, look at your own Session source report for 90 days. If you see an AI source missing from my list, add it inside the brackets. For more patterns like this, see my [regex guide for Search Console and GA4](regex-for-seo.html).

### What this can't tell you

App visits hide in Direct, as covered above. Clicks from Google's own AI answers sit in Organic Search, so for AI Overviews and AI Mode you need Search Console. I walk through that report in my [Google Search Console guide](google-search-console-guide.html).

And a visit is still only a visit. Whether that person calls, books or fills a form is a conversion question, which my page on [SEO KPIs for lead generation](seo-reporting-leads.html) covers, calls and WhatsApp taps included.

AI referrals are still a small slice for most sites next to search, so measure them and keep them in proportion.

## Track AI mentions without fooling yourself

Run the same prompts many times and track how often your brand shows up, not its "rank". AI answers change from run to run, so one screenshot proves almost nothing.

In a [SparkToro study](https://sparktoro.com/blog/new-research-ais-are-highly-inconsistent-when-recommending-brands-or-products-marketers-should-take-care-when-tracking-ai-visibility/), about 600 volunteers ran 12 prompts through ChatGPT, Claude and Google's AI nearly 3,000 times, and the chance of getting the same list of brands twice was under 1 in 100. Rand Fishkin's line from it: "Repeat presence means something. Exact rank does not."

So track it like this, and run each round within a day or two so the answers are comparable:

1. Write 10 to 20 prompts a customer would type. Use their words, not your brand's.
2. Run each prompt 3 to 5 times per engine, in the same short window.
3. Log one thing per run: were you mentioned or cited, yes or no.
4. Your number is the share of runs that included you. Track it monthly.
5. Note the pages that get cited, yours and competitors'. That shows you what to improve.

Copilot is the one place you get first-party numbers. Bing's AI Performance report in Bing Webmaster Tools shows total citations, cited pages and a sample of grounding queries across Copilot, Bing's AI summaries and select partners. Bing says citation counts don't show ranking or importance. Treat them as a trend line.

## What not to waste time on

Skip anything Google calls unnecessary (special files, chunking, schema as a secret) and anything that looks like old spam with a new name.

Fake mentions and self-promotional "best of" lists come first. Google warns that inauthentic mentions aren't as helpful as they seem, and Bing's guidelines list link schemes and "artificial social promotion" as abuse. Hidden text aimed at AI tools is out too, since Bing names prompt injection aimed at Bing or Copilot in the same list.

Then there's the "500 AI pages by Friday" plan. Google's spam policies call mass unoriginal pages made to manipulate rankings scaled content abuse.

If someone sells you a "secret AI Overviews hack", ask whether it's in Google's docs. If it isn't, keep your money.

## What I've seen on client sites

Across 5 client sites I worked on, Search Console's generative AI report shows 13,038 clicks from Google's AI features (AI Overviews and AI Mode) between 18 May and mid-December 2026. The work behind them is on my [results page](../work.html): pages built around what people actually search, written for patients rather than for Google, with a clear answer near the top.

I can't tell you one change caused those clicks. Search Console shows which pages got clicks, and it doesn't show why. Most of these sites are hospitals and clinics, and I check the sources and trust signals (E-E-A-T) on every page my team and intern write before it goes live.

## What nobody can promise you

Nobody guarantees a place. Google says indexing and serving aren't guaranteed, OpenAI makes no placement promise, and Bing's guidelines say GEO "does not guarantee grounding or citations in AI experiences."

If the whole page is one fact, the AI answer may be enough and nobody clicks. Pages like that win citations and lose visits.

The docs move fast. Several pages I used were updated in late 2026. Google says it will support a shared machine-readable training signal in early 2027, and Anthropic began recognising one in October 2026. Check the bot table again every few months.

Tracking will always be partial. GA4 misses app visits and can't see citations without clicks, and prompt tracking is only a sample. Use both, and don't trust either one alone.

## People also ask

### Does blocking GPTBot remove my site from ChatGPT search?

No. OpenAI says GPTBot is for training and OAI-SearchBot is for ChatGPT search, and each robots.txt setting is independent. You can block GPTBot and still allow OAI-SearchBot, so you stay eligible for ChatGPT search answers.

### Does blocking Google-Extended remove me from AI Overviews?

No. Google says Google-Extended doesn't affect inclusion in Google Search and is not a ranking signal. AI Overviews and AI Mode are controlled by the Search generative AI setting in Search Console, or by `nosnippet` on the page.

### Do I need schema markup to appear in AI Overviews?

No. Google says structured data isn't required for generative AI search and there's no special schema for it. Keep schema where it earns rich results, but don't expect it to get you into AI answers on its own.

### Why does my ChatGPT traffic show as Direct in GA4?

Visits from AI mobile apps often arrive without a referrer, so GA4 files them under Direct. Visits from the ChatGPT website should carry utm_source=chatgpt.com, which OpenAI says it adds to referral links.

### Can I pay to get my brand cited in ChatGPT or Perplexity answers?

Not through any route the engines document. OpenAI's crawler page does list OAI-AdsBot, which checks landing pages submitted as ads on ChatGPT, so ads are a separate product. Citations in answers come from the search systems described above.

### Do AI Overviews only cite pages that rank on page one?

Not always. In its March 2026 study, Ahrefs found about 38% of cited pages ranked in the top 10, against about 76% in its July 2025 study (with a changed method). Ranking well still helps, but follow-up queries can pull in pages that don't rank for the main question.
