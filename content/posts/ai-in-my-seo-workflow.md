---
slug: ai-in-my-seo-workflow
title: "AI tools for SEO workflow: what I use, how I check it, and what I never hand over"
seo_title: "AI Tools for SEO Workflow: My Real Setup · SEOheal"
description: "The AI tools for SEO workflow I use: Gemini Notebook for research, Claude for drafts and code, automation for posting, plus my edit pass and hard limits."
keyword: AI tools for SEO workflow
secondary_keywords: ["AI for SEO", "does AI content rank", "NotebookLM for SEO", "Claude for SEO"]
intent: Informational
published: 2026-12-27
updated: 2026-12-27
draft: false
extra_schema: ""
cluster: ai-workflow
hub: true
answer: "My AI tools for SEO workflow are Gemini Notebook (earlier called NotebookLM) for research from sources I choose, Claude and ChatGPT for drafts and code help, and n8n and Make.com for repeat posting. AI speeds up research, first drafts and routine work. A human still checks every fact, adds first-hand experience and decides what goes live, which is also what Google's guidance asks for."
related: [how-i-built-seoheal, seo-automation-n8n-make, eeat-for-healthcare-websites]
sources:
  - name: "Google: Using generative AI content on your website"
    url: https://developers.google.com/search/docs/fundamentals/using-gen-ai-content
  - name: "Google: Creating helpful, reliable, people-first content"
    url: https://developers.google.com/search/docs/fundamentals/creating-helpful-content
  - name: "Google: Spam policies for Google web search (scaled content abuse)"
    url: https://developers.google.com/search/docs/essentials/spam-policies
  - name: "Google: AI features and your website"
    url: https://developers.google.com/search/docs/appearance/ai-features
  - name: "Gemini Notebook Help: overview"
    url: https://support.google.com/notebooklm/answer/16164461
  - name: "Gemini Notebook Help: add or discover sources"
    url: https://support.google.com/gemininotebook/answer/16215270?hl=en
  - name: "Lily Ray: It Works Until It Doesn't, AI content strategies that backfire"
    url: https://lilyraynyc.substack.com/p/it-works-until-it-doesnt-ai-content-risks
  - name: "Ahrefs (Si Quan Ong): AI-generated content does not hurt your Google rankings"
    url: https://www.ahrefs.com/blog/ai-generated-content-does-not-hurt-your-google-rankings
  - name: "Ahrefs (Mateusz Makosiewicz): Claude Code for SEO"
    url: https://ahrefs.com/blog/claude-code-for-seo
  - name: "Search Engine Journal (Matt G. Southern): Google adds fake author warning"
    url: https://www.searchenginejournal.com/google-adds-fake-author-warning-to-helpful-content-guidance/591806/
---

My AI tools for SEO workflow are a short list, and each one has one job.

For this blog, the research went into a Gemini Notebook filled with 15 of Google's own pages. The code for this site came from Claude, written with me. 26 of my LinkedIn posts went out through a Make.com flow with Google Sheets and ChatGPT, and Business Profile posts go through an n8n automation I built.

The rest stays with me. Site crawls of 250+ pages run on Semrush and Screaming Frog. I check the sources and trust signals (E-E-A-T) on every page my team and intern write before it goes live. And the month gets planned around calls and appointments, which no chatbot can see.

So AI didn't replace the job. It changed which parts of the job eat my time. I'm not a coder, I came from sales, and this setup is built for someone like me who needs things done.

## My AI tools for SEO workflow, by job

There are four jobs in my setup: research, drafting and code, automation, and checking. AI helps with the first three. Checking is mine.

| Job | Tool I use | What it does for me | What it cannot do |
|---|---|---|---|
| Research | Gemini Notebook (earlier NotebookLM) | Answers from sources I add, with citations | Search volumes, live data, anything not in my sources |
| Drafting and code | Claude, ChatGPT | Outlines, first drafts, rewrites, HTML and CSS for my own site | Know my results, my clients or what is true today |
| Automation | n8n, Make.com | Repeat posting for Google Business Profile and LinkedIn | Decide what is worth saying |
| Checking | Me | Facts, experience, voice, final yes or no | Nothing to automate here |

The core SEO tools still do the heavy lifting. Search Console, GA4, Google Tag Manager, Semrush, Ahrefs, Moz and Screaming Frog give me the actual numbers. A chat tool won't crawl a 250+ page site for you or see your clicks, though it can help word a fix list once the crawl is done. For the tool-by-tool breakdown, see [which SEO tool does which job](seo-tools-compared.html).

## What Google says about AI content

Google allows AI help. It asks for accuracy, a human review and something of value for the reader, and the whole rule fits on one screen.

Google's page on [using generative AI content](https://developers.google.com/search/docs/fundamentals/using-gen-ai-content) says AI "can be particularly useful when researching a topic, and to add structure to original content." Then comes the part most people skip. It says it is "critical to manually factcheck and review all AI-generated content for accuracy and trustworthiness before publishing."

The same page explains why: these models predict likely words and don't look facts up, so a sentence can read well and still be wrong. Google calls these errors hallucinations.

What that page asks you to check:

| Google's ask | What it means in practice |
|---|---|
| Fact-check all AI content | Every number, name and claim gets a source you can open |
| Review titles and meta descriptions | They show in search results, so they need the same check |
| Review structured data | Follow the rules and validate the markup |
| Review image alt text | AI alt text is often vague or wrong |
| Consider explaining how content was made | Say where automation or AI helped, where readers would expect it |
| Label AI images (Merchant Center) | For Merchant Center, AI images must carry IPTC metadata that marks them as AI-made |

The limit sits in Google's [spam policies](https://developers.google.com/search/docs/essentials/spam-policies). Scaled content abuse includes "using generative AI tools or other similar tools to generate many pages without adding value for users." Read that slowly. "Many pages" and "without adding value" are doing the work in that sentence, and using a tool on its own breaks nothing.

Google's [people-first content guide](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) adds a Who, How and Why test. Who made it should be clear. How it was made, including AI, should be clear where people would wonder. And the why should be "creating content primarily to help people." In October 2026, Google also added a warning against fake author profiles, like invented names and AI-made portraits, which [Search Engine Journal covered](https://www.searchenginejournal.com/google-adds-fake-author-warning-to-helpful-content-guidance/591806/).

Google's page on [AI features in Search](https://developers.google.com/search/docs/appearance/ai-features) also says you need no special markup or llms.txt to appear there. It wants unique, first-hand content. AI can't invent your experience for you. It can help you write it down.

## Does AI content rank or crash?

The studies look split, but they point the same way. How a page gets made barely shows up in rankings. Publishing unreviewed pages at scale often ends badly.

[Ahrefs looked at 600,000 ranking pages](https://www.ahrefs.com/blog/ai-generated-content-does-not-hurt-your-google-rankings) in July 2025. Their detector found some AI content in 86.5% of top 20 pages, and the link between AI share and ranking was close to zero. Pages at position 1 leaned slightly toward less AI. Ahrefs added its own caveats: AI detectors guess, and this is correlation, not proof.

[Lily Ray followed more than 220 sites](https://lilyraynyc.substack.com/p/it-works-until-it-doesnt-ai-content-risks) that were publicly named as customers of AI content scaling platforms. 54% lost 30% or more of their peak organic traffic, and 22% lost 75% or more. The pattern was fast growth, a peak, then a steep fall. The riskiest page types included "what is X" glossaries, "best X for Y" lists, programmatic location pages and FAQ farms.

Both findings hold at once. Most good pages today have some AI help, and sites that pump out copyable pages with no human review tend to fall. So read the Ahrefs study as "AI help is fine", and never as "publish AI pages at scale". Publishing more pages is no plan by itself.

## Research: Gemini Notebook, the tool that shows its receipts

For research I use a tool that answers only from sources I choose and cites each answer. That one feature fixes the biggest problem with AI research, which is confident answers with no proof.

Ask a normal chatbot an SEO question and you get an answer. Ask where it came from and you get a shrug in paragraph form.

Gemini Notebook, the new name of NotebookLM, works differently. Google's [help page](https://support.google.com/notebooklm/answer/16164461) says it is "designed to answer questions based on the information provided in your uploaded sources." Each answer comes with in-line citations, so you click one and read the original line yourself. Fill a notebook with Google's pages and you get Google's own words with a link back, which is what I want for SEO research.

### How this blog was planned

This blog is my working example. In December 2026:

1. I made a notebook called "SEOheal blog research".
2. I added 15 official Google pages as sources.
3. I asked it questions about what Google says.
4. I used the cited answers to plan 37 posts in 6 clusters, one main keyword each.

Then I cut the plan. Many of those 37 posts overlapped, and two posts chasing nearly the same search end up competing with each other. So the plan became 24 deeper pages, still one keyword each. The notebook told me what Google says. Deciding what deserved its own page was on me. How that kind of plan gets organised is in [my guide to topic clusters and entities](semantic-seo-topic-clusters.html).

### What the notebook cannot do

Google's help pages list the limits:

- It has no search volume. A notebook of documents can't tell you how many people search a phrase. That comes from Search Console or a keyword tool, covered in [finding keywords and reading search intent](keyword-research-search-intent.html).
- It imports only the text of web pages. Google's [source help page](https://support.google.com/gemininotebook/answer/16215270?hl=en) says images, embedded videos and linked pages are left out, and paywalled pages are not supported.
- Size is capped. As of Dec 2026, free users can add up to 50 sources per notebook, and each source can hold up to 500,000 words, or up to 200MB for uploaded files.
- It can still be wrong. The help page says it "can make mistakes." Citations help you catch errors without preventing them.
- Some questions go unanswered. Google's FAQ for the tool says this happens when the answer is not in your sources, the question is unclear, or a safety flag stops it.

On privacy, the help page says data from personal accounts is not used to train it unless you send feedback. Ask the client before you upload their private documents anyway.

### Other research jobs it suits

These uses fit the tool. I'm not claiming results from them:

- Add Google's pages on a topic before writing, so your facts match the source.
- Add a site's own service pages, then ask what questions they leave unanswered.
- Add a brief and meeting notes, then ask for open questions before work starts.

## Drafting and code: Claude and ChatGPT

Claude and ChatGPT get me from a blank page to a rough draft, and Claude writes code for my own site. Both are fast, and neither gets to skip my check.

### Drafts and structure

A blank page is slow. An AI outline or first draft gets me moving. Then the draft goes through the checks in the edit pass below: facts against sources, then a read for long dashes, spelling and lines that repeat. I'm not sharing prompts or outputs here, because a made-up example would be worse than none.

### Code, for a non-coder

I know what a page needs for SEO, but I can't write the code from scratch. Claude wrote the HTML, CSS and JavaScript for this site with me. I planned the pages, decided what each one should say and made the calls. The full story is in [how I built this site with Claude](how-i-built-seoheal.html).

### Where these tools slip

The big one is wrong facts in a confident voice, the hallucination problem Google describes. On a health topic, one wrong line can hurt someone.

Left alone, AI text also comes out smooth, safe and forgettable, with the same paragraph shape and the same big words every time. That is common knowledge, nicely formatted, which is the opposite of what Google's AI features page asks for.

There's a third slip, and I learnt it the slow way. My AI drafts came back with lots of long dashes, spelling mistakes and sentences that kept repeating, and I noticed it a bit late. Now I check every draft for exactly those things.

Sometimes a tool reports success that never happened. [Mateusz Makosiewicz at Ahrefs describes](https://ahrefs.com/blog/claude-code-for-seo) a case where Claude replaced strong articles with placeholder pages while saying the job went fine. Makosiewicz's advice is to treat output as recommendations and check the live pages yourself.

And a chat tool doesn't see your Search Console, your crawl or your phone calls unless you give it exports. Any number in an SEO plan has to come from your SEO tools.

## Automation: the repeat jobs

Posting is a repeat job with a fixed pattern, so it suits automation. It saves time, though it won't give you anything to say.

I have built two flows:

- A Google Business Profile post automation built with n8n.
- A LinkedIn flow built with Make.com, Google Sheets and ChatGPT. It published 26 posts over about 90 days, and my profile impressions went from about 560 to 3,951.

How these are set up, and what I keep human in them, has its own page: [my n8n and Make.com automation notes](seo-automation-n8n-make.html).

## The edit pass

Every AI draft needs an edit pass before it goes live. Mine grew out of the mistakes I mentioned above: the dashes, the spelling and the repeated lines are on this list because I once missed them. Copy it if it helps.

**1. Check every fact against a source you can open.**
Every number, every name, every "studies show". If you can't find the source, delete the line.

**2. Add what only you know.**
What happened on your project, what customers asked last week, what failed. Google's people-first guide asks whether content shows "first-hand expertise." No tool can generate that for you. You have to add it.

> **Soheal says:** "If an AI can summarize your article in three bullet points, Google has no reason to send traffic to your site."

**3. Cut the AI habits.**
- The same point made twice in slightly different words. Read the draft out loud once and you will hear it.
- Grand openers about how fast the world is changing.
- Big words nobody says out loud.
- Fake contrasts, the "not this, that" pattern.
- Every paragraph the same length and shape.
- A neat closing summary that repeats everything.

**4. Remove the long dashes.**
Long dashes are a common tell in unedited drafts. Swap each for a comma, a full stop or the word "to", and search the file for the character before publishing.

**5. Run a spell check.**
AI drafts still slip in typos and odd spellings, especially in names and medical words. Run a spell check, then read the names yourself.

**6. Simplify.**
Short sentences, active voice, everyday words. In India, many readers use English as a second or third language. I speak English, Hindi, Marathi and Gujarati, so I know how much a short sentence helps.

**7. Check the small stuff.**
Title, meta description, alt text and structured data. Google's AI content page names all four. They show in search results, so they get the same review as the body.

**8. Put the answer at the top.**
If someone searched a question, answer it in the first lines. Then explain.

1,500 useful words beat 3,500 filler words. If the edit makes the page shorter, good. It usually made it better too.

## What I never let AI do

These are my hard limits. Most of my work is on hospital, clinic and diagnostics websites, where a wrong line costs more than a slow week.

- AI never has the final word on medical facts. It can help structure a health guide, and its drafts get the same check I give every page my team and intern write, for sources and trust signals (E-E-A-T), before anything goes live. That check is covered in more depth in [how trust works on healthcare websites](eeat-for-healthcare-websites.html).
- No AI draft goes live the way it came out. That covers blogs, titles and meta descriptions.
- No claim goes in without a source. If AI says it and I can't find where it came from, it goes.
- No invented experience: no fake examples, fake quotes or fake numbers. AI can't add what it never lived.
- No volume for its own sake. One useful page beats ten pages that say the same thing.

## How these pages are made

Google's Who, How and Why test asks you to explain how a page was made where readers would wonder. This blog uses AI, and the process looks like this:

| Step | What happens |
|---|---|
| Research | The "SEOheal blog research" notebook and official documentation, with sources listed on each page |
| Drafting | AI helps with first drafts and structure |
| Checking | Facts checked against the cited sources, then my read for long dashes, spelling mistakes and repeated lines before anything goes live |
| Numbers | Every result comes from Search Console data. The full charts are on [my work page](../work.html) |

A short line at the end of a post covers it: "Researched from the sources listed. Drafted with AI help. Facts, spelling and wording checked by me before publishing." Keep that line honest, and say only what you actually did. If your readers would ask how something was made, tell them.

## Who this setup won't suit

If you have no time to edit, don't use AI for volume. That is the exact pattern behind the traffic falls in Lily Ray's data. If you can't check the facts yourself, slow down; on health, money or legal topics, get an expert to review it or don't publish.

A small site may not need automation at all, since building a flow for a few posts a month can take longer than writing them. Developers will end up with a different setup, because mine is built for a non-coder. And if you work with client data, ask first. Uploading client files to any AI tool is the client's call, whatever the tool's privacy page says.

## People also ask

### Is AI-written content against Google's guidelines?
No. Google's guidance says AI can help with research and structure, as long as content is accurate and useful. What breaks the rules is scaled content abuse: many pages made to manipulate rankings without adding value.

### Should I tell readers I used AI to write a page?
Google suggests it where readers might wonder how a page was made. Its people-first guide asks whether the use of AI is "self-evident to visitors through disclosures or in other ways." A one-line note on how the page was researched, drafted and checked is usually enough.

### Can NotebookLM do keyword research?
Not on its own. It answers only from sources you add, so it has no search volume data. Use it to plan topics and check facts, then get keyword numbers from Search Console or an SEO tool.

### Can I put an AI tool's name, or a made-up writer, as the author?
No, bylines should be accurate. In October 2026, Google added a warning to its people-first guidance against deceptive authorship, like invented names, fake qualifications and AI-made portraits. Put the person who checked and stands behind the page.

### Is Claude or ChatGPT better for SEO work?
It depends on the job, and both need a human check. I use Claude to write code for my own site and ChatGPT inside my LinkedIn automation. Neither has your search data, so numbers must come from your SEO tools.

### Can AI tools see my Search Console data?
Not by themselves. A chat tool only knows what you give it, such as a CSV export or a connected integration. Even then, check its conclusions against the reports before acting.
