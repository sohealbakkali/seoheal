# SEOheal

Source for [seoheal.in](https://seoheal.in), the portfolio and SEO blog of Soheal Bakkali, Bengaluru.

I'm not a coder. I came from sales. I planned the pages, wrote the posts and made the calls, and Claude wrote the code with me. It's a plain HTML site: small Python scripts build it from text files, and Cloudflare Pages hosts it on the free plan. No database, no plugins.

## Where things live

| Folder | What it holds |
| --- | --- |
| `content/posts/` | One file per blog post: title tag, meta description, primary and secondary keywords, intent, dates, short answer, sources and the article |
| `content/main/` | SEO settings for Home, Work, How I work, About and the Blog home |
| `content/certificates.yml` | The certificates shown on About |
| `site-src/` | The design and page layouts (HTML, CSS, JS, images) |
| `site-src/tools/` | The free Google review reply checker: its page text, word rules and script |
| `scripts/` | The build. `build_v2.py` makes the site, `seo_map.py` makes the SEO map |
| `docs/seo-map.csv` | Every page with its keyword, intent, title, description, schema and internal links |
| `fonts/` | Inter, used to draw the share images (SIL Open Font License) |

## What the build adds by itself

- Title, meta description, canonical, Open Graph and a share image for every page
- Schema: BlogPosting, BreadcrumbList and Person on posts, Blog and ItemList on the blog home, CollectionPage on Work, ProfilePage on About, WebSite on Home
- `sitemap.xml` with each post's own last-updated date, `robots.txt`, an RSS feed and an IndexNow key
- Clean URLs (no `.html`), and redirects for old addresses

If something in a file is broken, such as bad JSON in the extra schema field, the build stops instead of publishing a broken page.

## Build it yourself

```
pip install -r requirements.txt
python3 scripts/build_v2.py site-src content/posts dist assets-extra/c1-ai.webp --pretty
python3 scripts/seo_map.py content dist docs/seo-map.csv
```

The finished site is in `dist/`.

## The numbers

The charts in `site-src/assets` are Google Search Console screenshots from client sites I worked on, with client names left out.

## Use

The code is here to show how the site works. The words, charts and video are mine, so please don't copy them.

[LinkedIn](https://in.linkedin.com/in/md-soheal-bakkali)

## Logo and favicon

The SEOheal logo files used by the build are in `assets-extra/brand`. The build puts the one-line logo in the header and menu, adds the favicon set (`favicon.svg`, `favicon.ico`, `favicon-48.png`, `apple-touch-icon.png`) to every page, and draws the logo on each share image. The full logo package lives outside the repo.
