import type { APIRoute } from 'astro';
import { site } from '../config/site';
import { getArticles, articleUrl } from '../utils/articles';

const esc = (s: string) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');

export const GET: APIRoute = async () => {
  const items = (await getArticles()).slice(0, 30);
  const xml =
    `<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel>` +
    `<title>${esc(site.name)}</title><link>${site.url}/</link><description>${esc(site.description)}</description><language>${site.locale}</language>` +
    items.map((a) => {
      const u = site.url + articleUrl(a);
      return `<item><title>${esc(a.data.title)}</title><link>${u}</link><guid isPermaLink="true">${u}</guid><pubDate>${a.data.publishedDate.toUTCString()}</pubDate><description>${esc(a.data.description)}</description></item>`;
    }).join('') + `</channel></rss>\n`;
  return new Response(xml, { headers: { 'Content-Type': 'application/rss+xml; charset=utf-8' } });
};
