import { site } from '../config/site';

const abs = (p: string) => new URL(p, site.url).href;

export const websiteLd = () => ({
  '@context': 'https://schema.org', '@type': 'WebSite', name: site.name, url: site.url, description: site.description,
});
export const organizationLd = () => ({
  '@context': 'https://schema.org', '@type': 'Organization', name: site.name, url: site.url,
  ...(site.social.length ? { sameAs: site.social.map((s) => s.url) } : {}),
});
export const breadcrumbLd = (items: { name: string; path: string }[]) => ({
  '@context': 'https://schema.org', '@type': 'BreadcrumbList',
  itemListElement: items.map((it, i) => ({ '@type': 'ListItem', position: i + 1, name: it.name, item: abs(it.path) })),
});
