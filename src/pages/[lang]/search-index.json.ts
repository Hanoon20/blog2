import type { APIRoute } from 'astro';
import { enabledLangs, defaultLang, type Lang } from '../../i18n/ui';
import { getArticles, articleUrl, categoryName } from '../../utils/articles';

export function getStaticPaths() {
  return enabledLangs.filter((l) => l.code !== defaultLang).map((l) => ({ params: { lang: l.code } }));
}
export const GET: APIRoute = async ({ params }) => {
  const lang = params.lang as Lang;
  const items = (await getArticles(lang)).map((a) => ({ t: a.data.title, d: a.data.description, u: articleUrl(a), c: categoryName(a.data.category, lang), tags: a.data.tags }));
  return new Response(JSON.stringify(items), { headers: { 'Content-Type': 'application/json' } });
};
