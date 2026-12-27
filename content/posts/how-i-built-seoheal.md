---
slug: how-i-built-seoheal
title: "Build a portfolio website with AI: how I made SEOheal, and the SEO setup behind it"
seo_title: "Build a Portfolio Website With AI: SEO Notes · SEOheal"
description: "How I used Claude to build a portfolio website with AI as a non-coder: plain HTML built by Python, free Cloudflare Pages hosting, GitHub and the SEO setup."
keyword: build a portfolio website with AI
secondary_keywords: ["portfolio website with Claude", "static site SEO", "build website without coding"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: ai-workflow
hub: false
answer: "You can build a portfolio website with AI even if you cannot code. I planned the pages and made every call, and Claude wrote the code with me: plain HTML pages that Python scripts build from simple text files, hosted on Cloudflare Pages' free plan. For search, the build is only half the job: each page needs its own title and canonical, important content must be in the HTML rather than added by JavaScript, and a sitemap, robots.txt and structured data help search engines and AI tools read the site."
related: [ai-in-my-seo-workflow, technical-seo-for-non-coders, seo-beyond-google]
sources:
  - name: "Google: JavaScript SEO basics"
    url: https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics
  - name: "Google: Build and submit a sitemap"
    url: https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap
  - name: "Google: Introduction to robots.txt"
    url: https://developers.google.com/search/docs/crawling-indexing/robots/intro
  - name: "Google: Consolidate duplicate URLs (canonicals)"
    url: https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls
  - name: "Google: Introduction to structured data"
    url: https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data
  - name: "Google: Profile page structured data"
    url: https://developers.google.com/search/docs/appearance/structured-data/profile-page
  - name: "Vercel and MERJ: The rise of the AI crawler"
    url: https://vercel.com/blog/the-rise-of-the-ai-crawler
  - name: "Cloudflare Pages"
    url: https://pages.cloudflare.com/
  - name: "Cloudflare Pages Docs: Limits"
    url: https://developers.cloudflare.com/pages/platform/limits/
  - name: "Cloudflare Pages Docs: Serving Pages"
    url: https://developers.cloudflare.com/pages/configuration/serving-pages/
  - name: "Pages CMS"
    url: https://pagescms.org/
---

I can't write code. I still wanted a portfolio that sounded like me, not a builder template with my photo swapped in. So I built SEOheal with Claude. I planned the pages and made the calls, and Claude wrote the code with me.

If you want to build a portfolio website with AI as a non-coder, that's most of it: you plan, the AI types. Then you check its work the way you'd check a junior's, because my first version had gaps any crawl would flag. They're listed further down, with the fixes.

This page describes the site as it's built today, before the domain goes live. Where something is set up but not running yet, I say so.

## What I used to build a portfolio website with AI

Plain HTML pages, built by small Python scripts from simple text files, hosted on Cloudflare Pages' free plan. No framework, no database and no site builder.

| Part | What I used |
|---|---|
| Pages | Five: Home, Work, How I work, Blog, and About (with contact) |
| How pages are made | Python scripts turn markdown files into plain HTML pages |
| Built with | Claude. I planned and decided, Claude wrote the code with me |
| Hosting | Cloudflare Pages, Free plan |
| Domain | seoheal.in, bought on GoDaddy, DNS on Cloudflare |
| Code home | GitHub, at github.com/sohealbakkali/seoheal |
| Search | Site added to Google Search Console |
| Editing | Planned: Pages CMS, free, where each save becomes a GitHub commit |
| Proof | Google Search Console screenshots from client sites |
| Blog | 24 deep pages, one keyword each |

Most guides that rank for this topic are website builder sales pages. One promises its builder "handles the SEO basics" and stops there. SEOheal went the other way: a small hand-made site, checked against the basics a site audit looks for.

### The routes you can take

| Route | Examples seen in search results | Good for | Watch for |
|---|---|---|---|
| AI website builder | Wix, GoDaddy's Airo | A fast start, editing by clicking | SEO settings you can't see or change, and a template look |
| AI app builder | Lovable | Apps with logins or data | Check what the raw HTML holds before you trust it for SEO |
| AI coding assistant with plain files | Claude, for this site | Full control and light pages | You check every file and tag yourself |

I took the third route. It's slower, and I have to check every tag myself. In return I get full control and light pages.

## Who did what

I planned the pages and made every decision: which pages the site needs and what each one is for, the voice, the proof, and a yes or no on every design and every change.

Claude turned that plan into HTML, CSS and JavaScript, wrote the Python build scripts, got the small effects working, and fixed things whenever I said something looked off. People think you type "make me a website" and walk away. It didn't go like that.

I wrote about the rest of my AI setup, and the jobs I never hand over, in [the AI tools I use across my SEO work](ai-in-my-seo-workflow.html).

## How the site is put together

Every page starts as a text file. The design sits in one folder, the blog posts sit in another, and a Python script joins them into finished HTML pages.

Each blog post is one markdown file. At the top of the file sit the fields an SEO cares about: the title tag, meta description, main keyword, secondary keywords, search intent, dates, a short answer and the sources. Below that is the article itself. The four main pages have their own small settings files with the same SEO fields.

When the build runs, it is set up to add these on its own:

- A title, meta description, canonical, Open Graph tags and a share image for every page.
- Structured data: BlogPosting, BreadcrumbList and Person on posts, Blog and ItemList on the blog home, CollectionPage on Work, ProfilePage on About, and WebSite on Home.
- A sitemap.xml with each post's own last-updated date, a robots.txt, an RSS feed and an IndexNow key file.
- Redirects from the old page addresses to the new ones.

If something in a file is broken, like bad JSON in a schema field, the build stops instead of publishing a broken page. That rule matters more than it sounds. A mistake in one post should never take the whole site down.

## Editing without touching code

I'm not going to open a code editor every time I fix a typo. So the plan is to edit through [Pages CMS](https://pagescms.org/), which is free and open source. It opens the markdown files in my GitHub repo as a simple form, and Pages CMS says "Every save becomes a commit." Cloudflare Pages can watch the repo, so each commit triggers a fresh build of the site.

That gives me a full history for free. Every change has a date and a note, and any bad edit can be rolled back.

There's one limit to plan around. Cloudflare's [Pages limits page](https://developers.cloudflare.com/pages/platform/limits/) gives the Free plan 500 builds a month, one at a time. That's plenty for a blog, but I still batch edits: fix five things, then save once. Bandwidth isn't the worry here, since the [Pages page](https://pages.cloudflare.com/) lists unlimited bandwidth and unlimited static requests on Free.

## Why plain HTML is good for speed and crawling

Plain HTML gives every page its content in the first response, with nothing extra to load. Phones get the words faster, and so do AI crawlers that never run JavaScript.

Google reads JavaScript pages in three steps: crawl, render, index. Its [JavaScript SEO guide](https://developers.google.com/search/docs/crawling-indexing/javascript/javascript-seo-basics) says pages can wait in a render queue before Google runs the script, and that server-side or pre-rendering is still a good idea because "not all bots can run JavaScript."

That last bit is the one to worry about if you care about AI answers. In a [study of AI crawlers by Vercel and MERJ](https://vercel.com/blog/the-rise-of-the-ai-crawler), OpenAI's crawlers, Anthropic's ClaudeBot and PerplexityBot fetched JavaScript files but did not run them. The study is from December 2024 and crawlers change, so check for newer data before you lean on it. Bing's [Webmaster Guidelines](https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a) also list "Hiding critical content behind client-side rendering" as something to avoid.

What keeps SEOheal light:

- All pages share one CSS file and one JavaScript file.
- Moving between pages uses the browser's cross-document view transitions, set in a few lines of CSS. No routing library.
- If a phone is set to reduce motion, the animations switch off.
- The Search Console charts are small WebP files with width and height set, so the page doesn't jump while loading.
- Flip cards, counters and the menu run on JavaScript, but the main words don't depend on any of them.

One trade-off I haven't fixed yet: the fonts load from Google Fonts, which is an extra request to another server. Hosting the font files with the site would remove it.

## The SEO setup, part by part

The basics don't change between five pages and five hundred. Each page needs a clear title and one canonical URL, crawlers need a way to find every page, and the structured data has to match what's on the page.

### Titles, descriptions and headings

Every page has its own title, its own meta description and one h1. The main pages follow one pattern: the page name, then " · SEOheal", like "Work · SEOheal". Blog titles lead with the page's main keyword, so each one says what it answers, and no blog page chases a topic a main page already owns.

### Canonicals

Every page points to itself as the canonical, with a full URL. Google's [canonical guide](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) asks for absolute URLs and warns against using noindex or robots.txt to pick a canonical.

Hosts make this come up more than people expect. Cloudflare Pages gives every deploy its own preview address, so copies of your pages can exist at other URLs. Its [docs](https://developers.cloudflare.com/pages/configuration/serving-pages/) say it adds a noindex header on preview URLs, but a self-canonical on every page still tells search engines which address is the main one. Static sites also trip on ".html" and trailing slashes, where one page loads at two URLs. Cloudflare Pages redirects "/contact.html" to "/contact" on its own, so I dropped ".html" everywhere and kept canonicals, sitemap and links the same.

```html
<link rel="canonical" href="https://seoheal.in/work">
```

### robots.txt and the sitemap

The sitemap follows Google's [sitemap build guide](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap): full URLs only, and a lastmod date only when the page really changed, since Google uses lastmod only if it is "consistently and verifiably" accurate. Google ignores priority and changefreq, so I leave those out. The sitemap is listed in robots.txt and goes into Search Console once the domain is live.

robots.txt manages crawling. Google's [robots.txt intro](https://developers.google.com/search/docs/crawling-indexing/robots/intro) says it is "not a mechanism for keeping a web page out of Google." For a portfolio, the file can stay short:

```
User-agent: *
Allow: /

Sitemap: https://seoheal.in/sitemap.xml
```

Whether to block or allow AI crawlers like GPTBot or ClaudeBot is a separate choice. I explain the options in [how pages get found and cited in AI answers](show-up-in-ai-answers.html).

## What the first version missed

The first version of SEOheal, before this rebuild, went up without some of the setup above. Showing it here is more useful than hiding it, because these are the same gaps a crawl finds on many sites.

| Issue in version one | What it cost | Fix in the current build |
|---|---|---|
| Work page results added by JavaScript | AI crawlers that don't run JavaScript would see an empty list of results | Results and numbers now sit in the HTML. JavaScript only runs the open and close effect |
| No canonical tags | Preview and deploy copies had no pointer to the main page | One self-canonical per page |
| No robots.txt or sitemap.xml | Fine for a handful of pages, not for a growing blog | Both are made by the build |
| No structured data | No clear "who wrote this" signal | Schema added per page type |
| No Open Graph tags | Shared links on LinkedIn could show a poor preview | Title, description and image tags on every page |

The Work page hurt the most. That's the page with the proof, and a text-only crawler couldn't read a word of it. Fancy effects are fine, as long as the words are in the HTML.

I wrote this on my own site, and the Work page is a good example of it:

> **Soheal says:** "I'm proud of all my work. The serious stuff, the fun stuff, and the failures. Honestly, the failures taught me the most."

## The structured data

Structured data tells search engines who wrote a page and where it sits. Google's [structured data intro](https://developers.google.com/search/docs/appearance/structured-data/intro-structured-data) recommends JSON-LD, says to mark up only what is visible, and says it is not required to appear in AI features. So it helps search engines read the page correctly, and that's all it does.

On blog pages the build writes BlogPosting with the headline, author and dates, plus a BreadcrumbList for Home, Blog and the page. On About it writes a ProfilePage with a Person, which Google's [profile page guide](https://developers.google.com/search/docs/appearance/structured-data/profile-page) lists as eligible for a blog's "About Me" page. Name is required there, and sameAs is recommended:

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "ProfilePage",
  "mainEntity": {
    "@type": "Person",
    "name": "Md Soheal Bakkali",
    "alternateName": "Soheal Bakkali",
    "sameAs": [
      "https://in.linkedin.com/in/md-soheal-bakkali",
      "https://github.com/sohealbakkali"
    ]
  }
}
</script>
```

Two rules apply: the markup must match what the page shows, and every block gets validated before it goes live.

## Bing and IndexNow

Bing's guidelines now cover Bing search, Copilot and grounding API results in one place, so a page Bing can read well has more places to show up. The build already makes an IndexNow key file. The plan is to verify the site in Bing Webmaster Tools, submit the sitemap there, and ping IndexNow whenever a blog page is published or updated. I go deeper on Bing in [SEO for Bing, Yandex and the rest](seo-beyond-google.html).

## Five pages and a blog of 24

The main site is five pages of proof and context. The blog adds depth: 24 pages in 6 clusters, each with one main keyword, so no two pages fight for the same search.

The first plan had 37 posts. Many overlapped, so I merged them into 24 deeper pages. Each cluster has a hub that links to every page in it. If you want to see how that structure works, read [how I organise topics into clusters](semantic-seo-topic-clusters.html). If the technical words on this page are new to you, start with [technical SEO explained without code](technical-seo-for-non-coders.html).

## Screenshots over a pretty template

The design is black and white on purpose, so nothing fights with the proof. The charts are Search Console screenshots from client sites I worked on. One vascular surgeon's site went from 165 to 3,067 clicks a month. That and the other results are on [the work page](../work.html). For a portfolio, your own numbers are the first-hand part, and a template can't fake them.

## If you're building yours with AI

Write the plan before the first prompt: the pages, who reads them, and the one job each page has. Ask vaguely and you get a generic site.

Then say no, a lot. AI will happily build something that looks fine and says nothing, and your taste is the only filter it has.

A few habits that save you later:

- Keep the important words in the HTML and use JavaScript for effects.
- Ask the AI to write the title, meta description, canonical, sitemap and robots.txt, then check each one yourself.
- Open every page and tap every link on your phone. AI can't tell when something feels off.
- Keep the code simple. Simple code is easier to fix, even for a non-coder.
- If you'll edit often, set up an editor like Pages CMS early, and check your host's monthly build limit before you start saving every comma.

## When to pick something else

A shop, bookings or logins need more than plain HTML on free hosting. Get a proper platform or a developer.

If you'll never touch the files, a builder you can edit by clicking may suit you better. If your site will carry heavy traffic or video, check the free plan's credit limit before you rely on it.

And if you have nothing to show yet, fix that first. A fast site with no proof is still empty.

## People also ask

### Can I build a website with AI if I can't code?
Yes. I did it with Claude, and the AI wrote the code while I planned and decided. You still need to plan the pages, approve the copy and check every page yourself, including the SEO tags, because AI does not know what your site is for.

### Is an AI-built website bad for SEO?
Not by itself. Search engines read the HTML that arrives, not who typed it. Problems come from what the build leaves out, like missing canonicals or content loaded only by JavaScript, so check those before launch.

### Can ChatGPT and Claude read content that loads with JavaScript?
Often not. A Vercel and MERJ study found that OpenAI's crawlers, ClaudeBot and PerplexityBot did not run JavaScript, while Google's crawler did. Put your main content in the HTML so every reader gets it.

### What structured data should a personal portfolio use?
A ProfilePage with a Person on the About page, and BlogPosting plus BreadcrumbList on blog pages. Mark up only what the page shows, and validate it. Google says structured data is not required for AI features, so use it to make the page clear and don't expect a ranking boost from it.

### Is Cloudflare Pages free for a portfolio website?
Yes, for a site like this. Cloudflare lists a Free plan with unlimited bandwidth and unlimited static requests, and its limits page gives 500 builds a month. A portfolio that publishes a few times a week stays well inside that.

### How can I edit a static site without coding?
Use a Git-based editor like Pages CMS. It shows your content files as forms, and each save becomes a commit in your GitHub repo. If your host builds from that repo, every save publishes a new version, so batch your edits on a free plan.
