# Business Tools & Automation Blog (Astro)

Static, SEO-first blog about Google Sheets, Excel, dashboards and automation.

## Quick start
```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # outputs to dist/
npm run preview
```
Requires Node 20+.

## Branding (two files)
- `src/config/site.ts` – name, domain (`url`), logo text, author, socials, newsletter endpoint, AdSense ID, nav, categories
- `src/styles/tokens.css` – colours and fonts

## Adding an article
Create `src/content/articles/my-slug.md`. The file name becomes the URL slug: `/<category>/my-slug/`.
Fields are validated by `src/content.config.ts`. New articles default to `status: demo` (shown with a
"Demo content" badge) until you set `status: published` after verifying every step yourself.

## Not connected yet (by design)
- **Newsletter**: set `newsletter.endpoint` in `site.ts`. Until then the form is disabled.
- **AdSense**: set `ads.adsensePublisherId`. Until then no ad script loads.

## Deploy to Netlify
1. Push to GitHub.
2. Netlify → Add new site → Import from Git → choose the repo.
3. Build command `npm run build`, publish directory `dist` (already in `netlify.toml`).
4. Put your real domain in `src/config/site.ts` (`url`) and redeploy.

## Status
Stages 1-4 done: homepage, blog index (paginated), category pages, tag pages, article pages (TOC, related, share,
prev/next, JSON-LD), search page, 404, about/contact/legal pages, sitemap.xml, robots.txt, two starter articles.
Empty categories and tags with fewer than 3 articles are `noindex` and left out of the sitemap.

## Affiliate links
Use the plain HTML form so rel is correct: `<a href="..." rel="sponsored nofollow noopener">`.
Set `affiliate: true` in an article's front matter to show the disclosure box.
