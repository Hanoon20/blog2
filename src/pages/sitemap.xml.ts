import type { APIRoute } from 'astro';
import { site } from '../config/site';
import { defaultLang, enabledLangs, languages, localePath, type Lang } from '../i18n/ui';
import { getAllArticles, articleUrl, articleLang, articleSlug, tagMap, getArticles } from '../utils/articles';

type Alt = { hreflang: string; href: string };
type Entry = { loc: string; lastmod?: string; alts?: Alt[] };
const hl = (c: Lang) => languages.find((l) => l.code === c)!.htmlLang;
const abs = (p: string) => site.url + p;
const mkAlts = (items: { code: Lang; url: string }[]): Alt[] | undefined =>
  items.length > 1 ? [...items.map((i) => ({ hreflang: hl(i.code), href: abs(i.url) })), { hreflang: 'x-default', href: abs((items.find((i) => i.code === defaultLang) ?? items[0]).url) }] : undefined;

// Only canonical, indexable URLs: no search, no 404, no empty categories, no thin tag pages.
export const GET: APIRoute = async () => {
  const all = await getAllArticles();
  const enabled = all.filter((a) => enabledLangs.some((l) => l.code === articleLang(a)));
  const day = (d: Date) => d.toISOString().slice(0, 10);
  const entries: Entry[] = ['/about/', '/contact/', '/privacy-policy/', '/terms/', '/disclaimer/', '/cookie-policy/'].map((loc) => ({ loc }));

  for (const path of ['/', '/blog/']) {
    const items = enabledLangs.map((l) => ({ code: l.code, url: localePath(l.code, path) }));
    for (const it of items) entries.push({ loc: it.url, alts: mkAlts(items) });
  }
  for (const c of site.categories) {
    const items = enabledLangs.filter((l) => enabled.some((a) => a.data.category === c.slug && articleLang(a) === l.code)).map((l) => ({ code: l.code, url: localePath(l.code, `/${c.slug}/`) }));
    for (const it of items) entries.push({ loc: it.url, alts: mkAlts(items) });
  }
  for (const a of enabled) {
    const group = enabled.filter((x) => articleSlug(x) === articleSlug(a));
    entries.push({ loc: articleUrl(a), lastmod: day(a.data.updatedDate ?? a.data.publishedDate), alts: mkAlts(group.map((x) => ({ code: articleLang(x), url: articleUrl(x) }))) });
  }
  for (const [k, v] of tagMap(await getArticles())) if (v.items.length >= 3) entries.push({ loc: `/tags/${k}/` });

  const xml = `<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n` +
    entries.map((e) => `  <url><loc>${abs(e.loc)}</loc>${e.lastmod ? `<lastmod>${e.lastmod}</lastmod>` : ''}${(e.alts ?? []).map((a) => `<xhtml:link rel="alternate" hreflang="${a.hreflang}" href="${a.href}"/>`).join('')}</url>`).join('\n') + `\n</urlset>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'application/xml' } });
};
