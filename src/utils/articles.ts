import { getCollection, type CollectionEntry } from 'astro:content';
import { site } from '../config/site';
import { defaultLang, enabledLangs, languages, localePath, t, type Lang } from '../i18n/ui';

export type Article = CollectionEntry<'articles'>;
export type Alt = { code: Lang; url: string };

/** English articles live in src/content/articles/*.md, translations in src/content/articles/<lang>/*.md */
export const articleLang = (a: Article): Lang => {
  const p = a.id.split('/');
  return (p.length > 1 && languages.some((l) => l.code === p[0]) ? p[0] : defaultLang) as Lang;
};
export const articleSlug = (a: Article) => a.id.split('/').pop() as string;

export async function getAllArticles(): Promise<Article[]> {
  return getCollection('articles', ({ data }) => !data.draft);
}
export async function getArticles(lang: Lang = defaultLang): Promise<Article[]> {
  const all = await getAllArticles();
  return all.filter((a) => articleLang(a) === lang).sort((a, b) => b.data.publishedDate.valueOf() - a.data.publishedDate.valueOf());
}
export const articleUrl = (a: Article) => localePath(articleLang(a), `/${a.data.category}/${articleSlug(a)}/`);
export const readingMinutes = (a: Article) =>
  a.data.readingTime ?? Math.max(1, Math.round((a.body ?? '').split(/\s+/).filter(Boolean).length / 200));
export const categoryName = (slug: string, lang: Lang = defaultLang) => t(lang, `cat_${slug}_name`) || site.categories.find((c) => c.slug === slug)?.name || slug;
export const categoryDesc = (slug: string, lang: Lang = defaultLang) => t(lang, `cat_${slug}_desc`);
export const fmtDate = (d: Date, lang: Lang = defaultLang) =>
  d.toLocaleDateString(lang === 'en' ? 'en-GB' : languages.find((l) => l.code === lang)?.htmlLang ?? 'en-GB', { day: 'numeric', month: 'short', year: 'numeric', timeZone: 'UTC' });

export const slugify = (s: string) => s.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');

export function relatedFor(a: Article, all: Article[], n = 3): Article[] {
  const others = all.filter((x) => x.id !== a.id);
  const explicit = a.data.related.map((slug) => others.find((x) => articleSlug(x) === slug)).filter(Boolean) as Article[];
  const score = (x: Article) => (x.data.category === a.data.category ? 2 : 0) + x.data.tags.filter((t) => a.data.tags.includes(t)).length;
  const rest = others.filter((x) => !explicit.includes(x)).sort((x, y) => score(y) - score(x));
  return [...explicit, ...rest].slice(0, n);
}

export function tagMap(all: Article[]) {
  const m = new Map<string, { label: string; items: Article[] }>();
  for (const a of all) for (const t of a.data.tags) {
    const k = slugify(t);
    if (!k) continue;
    if (!m.has(k)) m.set(k, { label: t, items: [] });
    m.get(k)!.items.push(a);
  }
  return m;
}

/** Alternate-language URLs (for hreflang and the language switcher). */
export const altsForStatic = (path: string): Alt[] => enabledLangs.map((l) => ({ code: l.code, url: localePath(l.code, path) }));
export async function altsForCategory(cat: string): Promise<Alt[]> {
  const all = await getAllArticles();
  return enabledLangs.filter((l) => all.some((a) => a.data.category === cat && articleLang(a) === l.code)).map((l) => ({ code: l.code, url: localePath(l.code, `/${cat}/`) }));
}
export async function altsForArticle(a: Article): Promise<Alt[]> {
  const slug = articleSlug(a);
  const all = await getAllArticles();
  return all.filter((x) => articleSlug(x) === slug && enabledLangs.some((l) => l.code === articleLang(x))).map((x) => ({ code: articleLang(x), url: articleUrl(x) }));
}
