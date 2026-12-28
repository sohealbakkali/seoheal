---
slug: semantic-seo-topic-clusters
title: "Semantic SEO: topic clusters, entities and cannibalization, shown on this blog"
seo_title: "Semantic SEO: Topic Clusters and Entities · SEOheal"
description: "Semantic SEO worked through on a live blog: entities, topic clusters, internal links and cannibalization, and how 37 planned posts became 24 pages."
keyword: semantic SEO
secondary_keywords: ["topic clusters", "entities in SEO", "keyword cannibalization", "internal linking"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: technical
hub: false
answer: "Semantic SEO means organising your site around topics and the things (entities) inside them, not around single keywords. In practice you group related keywords into one strong page each, connect those pages in clusters with clear internal links, and merge pages that answer the same question so they stop competing."
related: [keyword-research-search-intent, content-refresh, location-pages-seo]
sources:
  - name: "Google: Introducing the Knowledge Graph, things not strings (2012)"
    url: https://blog.google/products/search/introducing-knowledge-graph-things-not/
  - name: "Google: SEO Starter Guide"
    url: https://developers.google.com/search/docs/fundamentals/seo-starter-guide
  - name: "Google: Make your links crawlable"
    url: https://developers.google.com/search/docs/crawling-indexing/links-crawlable
  - name: "Google: Consolidate duplicate URLs"
    url: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
  - name: "Google: Intro to structured data"
    url: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
  - name: "Google: Spam policies for Google web search"
    url: https://developers.google.com/search/docs/essentials/spam-policies
  - name: "Search Engine Land: How semantics and topical authority improve local SEO (Koray Tuğberk Gübür)"
    url: https://searchengineland.com/how-semantics-and-topical-authority-improve-local-seo-482980
  - name: "Search Engine Journal: Google answers SEO question about keyword cannibalization"
    url: https://www.searchenginejournal.com/google-answers-seo-question-about-keyword-cannibalization/556472/
  - name: "Ahrefs: Keyword cannibalization, what it really is (Joshua Hardwick)"
    url: https://ahrefs.com/blog/keyword-cannibalization/
  - name: "Zyppy: 23 million internal links study (Cyrus Shepard)"
    url: https://zyppy.com/seo/internal-links-study/
---

The first plan for this blog had 37 posts in six clusters, one keyword each. On paper it looked very tidy. Then we read the drafts side by side: "Hospital SEO checklist." "Healthcare SEO strategy." "Schema for clinics." One page wearing three shirts.

So the 37 became 24, and that cut is the best example of semantic SEO I can give you, because you can click through every page of it. Semantic SEO means organising a site around topics and the things inside them, called entities, instead of around single keywords. Each group of related keywords gets one strong page, those pages link together in clusters, and pages that answer the same question get merged so they stop competing with each other.

## How this blog went from 37 posts to 24 pages

### The first plan

I built a Gemini Notebook (the new name of NotebookLM) called "SEOheal blog research", loaded with 15 official Google pages, asked it questions and used its cited answers to plan the posts, one keyword each. How I use tools like this is in [my AI workflow for SEO](ai-in-my-seo-workflow.html), and the build of the site itself is in [how I built this site with AI](how-i-built-seoheal.html).

### Why it broke

One keyword per post sounds clean. But several posts were answering the same reader's question from slightly different angles. Someone looking for a hospital SEO plan wants the strategy, the checklist and the schema notes together, in one place. Splitting them gave three thin pages chasing the same searches, and in the end they'd have competed with each other.

### What it became

Six hubs, 18 spokes, 24 pages. Here's where everything went:

| Cluster | Hub page | Spokes | What got merged |
|---|---|---|---|
| AI search | How to show up in AI answers | 1 ([AEO vs GEO](aeo-vs-geo-vs-seo.html)) | Answer-first writing and llms.txt became sections of the hub. "Is SEO dead" joined AEO vs GEO. |
| Healthcare | Healthcare SEO in India | 4 (doctors, symptom blogs, E-E-A-T, [clinic job post](clinic-marketing-job-post.html)) | Hospital checklist and clinic schema joined the hub. The content review checklist joined E-E-A-T. |
| Local | Google Business Profile guide | 1 (location pages) | Maps problems and review replies joined the hub. PG local SEO joined location pages. |
| Technical | Technical SEO for beginners | 8 (Screaming Frog, regex, keyword research, this page, link building, tools, traffic drops, other engines) | Canonical vs noindex and Core Web Vitals joined the hub. Fix lists for developers joined the Screaming Frog page. |
| Measure | SEO reporting tied to leads | 2 (Search Console guide, content refresh) | Looker Studio joined the hub. Weekly checks and the AI Overviews report joined one Search Console guide. |
| AI workflow | AI in my SEO workflow | 2 (building this site, automation) | Claude, NotebookLM and editing AI drafts joined the hub. The n8n and Make.com posts became one automation page. |

The technical cluster ended up biggest because "technical SEO for beginners" is a wide door. People walk in, then need keyword research, tools, regex and audits, and each of those is a separate job with its own searches, so each kept its own page. Start from [the technical SEO hub](technical-seo-for-non-coders.html) and you'll find every spoke linked from it.

To be straight about it: this blog is new, so the structure above is a plan, not a proven result. Search Console will show whether it works once it has a few months of data.

### The keep-apart list

Merging fixes overlap you already have. A keep-apart list stops new overlap before anyone writes a word. For every pair of pages that sound alike, the plan has one line saying what each page owns. A few lines straight from it:

- Keyword research and intent = finding keywords. This page = organising them.
- Diagnosing a traffic drop = one page. Refreshing slipping pages = another.
- The Business Profile guide = the profile itself. Location pages = pages on the website. Link building = citations off the site.

Every page here was drafted with that list open. When a section started drifting into another page's job, it shrank to one line and a link. That's why [keyword research](keyword-research-search-intent.html) and this page can sit side by side without fighting.

## Why "one page per question" works: things, not strings

When Google launched the Knowledge Graph in 2012, the announcement was titled "things, not strings". [Amit Singhal wrote](https://blog.google/products/search/introducing-knowledge-graph-things-not/) that it "understands real-world entities and their relationships to one another", and used an example close to home for us: "taj mahal" can mean the monument or the musician.

That's the shift. The question you ask of a page moves from "which exact words are on it" to "which question does it answer, and does it answer it fully". Google's [SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) puts it in working terms: you don't need to guess every variation of a keyword, because Google's language matching can connect your page to searches that don't use your exact words. One good page can rank for hundreds of related searches. Ten thin pages on ten spellings of one question help nobody, and that's what my 37-post plan was quietly turning into.

I put it this way on my own site: "Google reads like a human now. So I write for the patient, the bride-to-be, the student looking for a PG. Google follows."

## Entities: what a page is actually about

An entity is a distinct thing a search engine can recognise: a person, a place, an organisation, a condition, a product, an idea. Each one has attributes, which are facts about it, and relationships to other entities.

Take a co-living PG in Koramangala. Sit down and map what a full page about it has to cover:

| Entity | Type | Attributes a full page covers | Related entities |
|---|---|---|---|
| The PG brand | Organisation | Name, address, phone, rooms, food, rules | Koramangala, nearby offices, colleges |
| Koramangala | Place | Blocks, landmarks, transport | HSR Layout, BTM Layout, Bengaluru |
| Co-living | Concept | Shared rooms, monthly rent, deposits, amenities | PG, hostel, flat sharing |

A page that covers these clearly, in the words tenants use, is far easier for a search engine to understand than one that repeats "best PG in Koramangala" fifteen times.

When you write, do four things. Name things the same way everywhere, so the brand name, address and phone match across your site and profiles. Cover the attributes people actually ask about: prices, timings, process, who it's for. Link related pages with descriptive anchor text. And add structured data that matches what's visible on the page; Google [recommends JSON-LD](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) and says to mark up only content people can see.

## Topic clusters: one hub, a few spokes

A topic cluster is one hub page on a broad topic plus spoke pages that each go deep on one part of it. The hub links to every spoke, and each spoke links back to the hub and to a couple of close neighbours. Readers move from the overview to the detail they came for, and search engines get a map of how your pages relate.

On a small blog, links do that mapping work. The Starter Guide says organising pages into folders mostly helps sites with more than a few thousand URLs. Big sites with thousands of URLs, where navigation, folders and filter pages carry far more weight, are a different job, and this page doesn't try to cover them.

### How many spokes?

No fixed number. A spoke earns its own page only when its question is different enough to need one. You'll find guides suggesting 10 to 15 spokes per hub. I side with [Koray Tuğberk Gübür](https://searchengineland.com/how-semantics-and-topical-authority-improve-local-seo-482980), who argues that "Publishing more pages doesn't automatically build topical authority" and uses a "Query Deserves a Page" test: a query gets its own page only when it has enough demand, its own entities and low similarity to your other pages. Otherwise it becomes a section on an existing page.

That's why some of my clusters have one or two spokes and one has eight. The topic decided each time. "Topical authority" is itself a debated term, but the steps on this page work whichever side of that debate you're on.

## Internal links hold the cluster together

Internal links tell readers and search engines which pages matter and how they connect. Google's [guide to crawlable links](https://developers.google.com/search/docs/crawling-indexing/links-crawlable) says "Every page you care about should have a link from at least one other page on your site." Use normal `<a href>` links, write anchor text that describes the target, and don't stuff keywords into it. A page nothing links to, an orphan page, can only be reached from a sitemap or an outside link, so fix those first.

How many links per page? Google says there's "no magical ideal number". [Cyrus Shepard's study of 23 million internal links](https://zyppy.com/seo/internal-links-study/) across about 1,800 sites found pages with more internal links tended to get more Google clicks up to roughly 45 to 50 links, and pages linked with more varied anchor text tended to get more traffic. He calls it mostly a correlation study, so take it as a direction.

The rules this blog runs on:

1. Each hub links to every page in its cluster, by name, inside sentences.
2. Each spoke links to its hub and to at least two related pages anywhere on the site.
3. Anchor text changes every time. "Keyword research", "finding the right keywords" and "reading search intent" can all point to the same page.
4. Case studies live in one place, [my work page](../work.html), instead of being repeated on every post.
5. Links sit in the body where the reader needs them, never in a heap at the bottom.

I hold client sites to the same habit; varied internal anchor text is one of my standing rules for content.

## Keyword cannibalization: when your own pages compete

Cannibalization is when two or more of your pages target the same search with the same intent and the split hurts both. Two of your pages showing for one keyword isn't automatically a problem. When Google's John Mueller was asked about it in 2025, [his reply](https://www.searchenginejournal.com/google-answers-seo-question-about-keyword-cannibalization/556472/) was: "IMO it's not really "cannibalization" if it's theoretical." Joshua Hardwick at Ahrefs draws the same line: it counts when the pages serve the same intent and merging would gain more than it loses.

### Spotting it in Search Console

1. Open the Performance report and filter by one query.
2. Switch to the Pages tab and see which of your URLs got impressions for it.
3. Change the date range a few times. If two URLs keep swapping places and neither holds a steady position, look closer.
4. Search the query yourself. If both pages answer the same question the same way, the overlap is real.

More on reading these reports is in [my Search Console guide](google-search-console-guide.html).

### What to do about it

| Situation | What to do | Why |
|---|---|---|
| Two pages, same intent, both weak | Merge into one page, 301 redirect the weaker URL, update internal links | One stronger page instead of two half pages |
| Two pages, different intents (guide vs service page) | Leave both, make the difference obvious in titles and intros, link between them | Each serves a different reader |
| Near-duplicate URLs of the same page (filters, tracking parameters) | Canonical to the main URL | [Google's canonical guidance](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) is for duplicates, and says not to use noindex or robots.txt for this |
| Many pages, one per spelling or city with swapped names | Merge and rewrite | Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies) call mass pages per query variation scaled content abuse |
| An old page still gets steady traffic for its own terms | Usually leave it, or refresh it | Merging could cost more than it gains; see [content refresh](content-refresh.html) |

Merging has a cost too. Redirects take time to settle, and a merged page needs real editing, because two texts pasted one under the other is still two pages. [Hardwick at Ahrefs](https://ahrefs.com/blog/keyword-cannibalization/) warns about two fixes that sound smart and usually backfire: putting noindex on one page removes it from the index entirely, and stripping keywords out of one page hurts its other searches too.

Local sites have their own version: dozens of area pages with the same text and a swapped area name. My rule is that area pages need 30 to 40% truly local content, and [location pages that rank](location-pages-seo.html) goes into how.

## Before you add a new page

Search your own site for the question first. If you've already answered it, what you need is a better page. Then run these five checks before creating any new URL:

1. Is the main question different from every existing page? If not, make it a section.
2. Do the top results for its keyword look different from the results for my existing page? If they look the same, Google sees one intent.
3. Does it have its own entities or attributes to cover, like a new place, product, condition or process?
4. Which hub will link to it, and which two pages will it link to? If you can't answer, it doesn't fit your structure yet.
5. Can I write it better than what ranks now? If not, hold it. A cluster helps good pages get found, but it won't turn a thin page into a good one.

## People also ask

### What does semantic SEO mean?
It means building pages around topics and the things inside them, instead of around one exact keyword. You answer a question fully, cover the related subtopics people ask about, and link related pages so search engines understand how they fit together.

### What is an entity in SEO?
An entity is a distinct thing a search engine can recognise, like a person, place, organisation or concept. Google's Knowledge Graph was built to understand entities and how they relate, which Google summed up as "things, not strings".

### Is keyword cannibalization a real problem?
Sometimes. It is a problem when two of your pages answer the same question with the same intent and both perform worse because of it. Google's John Mueller has said it is not really cannibalization if it's only theoretical.

### Should I use a canonical tag to fix keyword cannibalization?
Usually no. Canonical tags are for duplicate or near-duplicate URLs of the same content. For two different pages fighting over one intent, merging them and redirecting the weaker one is the more common fix.

### How many pages should a topic cluster have?
There is no fixed number. Add a page only when a subtopic needs its own page because its question, entities or search results differ from your existing pages. Otherwise, add a section to the hub or a spoke.

### Does semantic SEO mean I can ignore keywords?
No. Keywords still tell you the words people use and the demand behind a topic. Semantic SEO changes how you group and place them: one main keyword per page, with related terms covered naturally inside it.
