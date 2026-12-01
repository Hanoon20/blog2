import type { APIRoute } from 'astro';
import { site } from '../config/site';

// Generated automatically from site.ads.adsensePublisherId (e.g. 'ca-pub-1234567890123456').
export const GET: APIRoute = () => {
  const id = site.ads.adsensePublisherId.replace(/^ca-/, '');
  const body = id ? `google.com, ${id}, DIRECT, f08c47fec0942fa0\n` : '# AdSense not configured yet\n';
  return new Response(body, { headers: { 'Content-Type': 'text/plain; charset=utf-8' } });
};
