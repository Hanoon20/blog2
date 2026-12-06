# Business Tools & Automation Blog (Astro)

Static, SEO-first blog about Google Sheets, Excel, dashboards and automation.

## Quick start
```bash
npm install
npm run dev      # http://localhost:4321
npm run build    # outputs to dist/
npm run preview
```
Requires Node 22+.

## Admin panel
Posts, uploads and site settings can be edited at `/admin/`. See [ADMIN.md](ADMIN.md).

## Branding (two files)
- `src/config/settings.json` – name, domain (`url`), author, socials, newsletter endpoint, AdSense ID (editable in `/admin/`)
- `src/config/site.ts` – nav and categories
- `src/styles/tokens.css` – colours and fonts

## Adding an article
Create `src/content/articles/my-slug.md`. The file name becomes the URL slug: `/<category>/my-slug/`.
Fields are validated by `src/content.config.ts`. New articles default to `status: demo` (shown with a
"Demo content" badge) until you set `status: published` after verifying every step yourself.

## Not connected yet (by design)
- **Newsletter**: set `newsletter.endpoint` in `site.ts`. Until then the newsletter section is hidden.
- **AdSense**: set `ads.adsensePublisherId`. Until then no ad script loads.

## Deploy to Netlify
1. Push to GitHub.
2. Netlify → Add new site → Import from Git → choose the repo.
3. Build command `npm run build`, publish directory `dist` (already in `netlify.toml`).
4. Put your real domain in `src/config/site.ts` (`url`) and redeploy.

## Status
Stages 1-4 done: homepage, blog index (paginated), category pages, tag pages, article pages (TOC, related, share,
prev/next, JSON-LD), search page, 404, about/contact/legal pages, sitemap.xml, robots.txt, two starter articles.
Empty categories and tag pages are `noindex` and left out of the sitemap.

## Affiliate links
Use the plain HTML form so rel is correct: `<a href="..." rel="sponsored nofollow noopener">`.
Set `affiliate: true` in an article's front matter to show the disclosure box.

## Languages and the publishing workflow
Languages are configured in `src/i18n/ui.ts` (dictionary + `enabled` flag). Live now: English only. The other seven languages are switched off until they have more articles.

**Every new post = one English file plus one file per enabled language, same file name:**
```
src/content/articles/my-post.md        English
src/content/articles/es/my-post.md     Spanish
src/content/articles/pt-br/my-post.md  Portuguese (Brazil)
src/content/articles/fr/my-post.md     French
src/content/articles/de/my-post.md     German
src/content/articles/id/my-post.md     Indonesian
src/content/articles/hi/my-post.md     Hindi
src/content/articles/ar/my-post.md     Arabic (right-to-left)
```
Translate the front matter text (title, description, imageAlt, tags, seoTitle, seoDescription) and the body. Keep `category`, `image` and dates the same. Link to the same language (`/es/excel/...`) when that translation exists, otherwise to the English page.
Excel/Sheets function names and argument separators change with the language (SUM = SUMA, SOMA, SOMME, SUMME), so check every formula in each translation.
Run `python3 tools/translation_status.py -v` to see which translations are still missing.
