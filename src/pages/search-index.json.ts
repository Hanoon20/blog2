import type { APIRoute } from 'astro';
import { getArticles, articleUrl, categoryName } from '../utils/articles';

export const GET: APIRoute = async () => {
  const items = (await getArticles()).map((a) => ({
    t: a.data.title, d: a.data.description, u: articleUrl(a), c: categoryName(a.data.category), tags: a.data.tags,
  }));
  return new Response(JSON.stringify(items), { headers: { 'Content-Type': 'application/json' } });
};
