/**
 * SINGLE SOURCE OF TRUTH FOR BRANDING & SITE SETTINGS.
 * Name, domain, author, socials, newsletter and ads live in settings.json
 * (editable from /admin/). Navigation and categories are set here.
 * Colours live in src/styles/tokens.css.
 */
import settings from './settings.json';

// The admin panel may leave out empty fields, so everything optional gets a fallback.
const s: Partial<typeof settings> = settings;

export type Category = { slug: string; name: string; short: string; description: string };

export const site = {
  name: s.name || 'Sheetwork',
  tagline: s.tagline ?? '',
  description: s.description ?? '',
  url: (s.url || 'https://mytechbloggg.netlify.app').replace(/\/+$/, ''),
  locale: 'en',
  ogImage: '/images/og-default.png', // fallback social-sharing image (1200x630)
  logo: { mark: (s.name || 'S').charAt(0).toUpperCase(), text: s.name || 'Sheetwork' }, // swap for an <img> in Nav.astro later
  /** isPerson:true because this is a genuine, real author profile. */
  author: { name: s.authorName || 'Editorial Team', bio: s.authorBio ?? '', url: '/about/', isPerson: Boolean(s.authorName) },
  /** Add real profiles only, e.g. { label: 'YouTube', url: 'https://…' } */
  social: (s.social ?? []) as { label: string; url: string }[],
  newsletter: {
    /** Form action URL from your email provider (Buttondown, Mailchimp, ConvertKit…). Empty = not connected. */
    endpoint: s.newsletterEndpoint ?? '',
    emailField: 'email',
  },
  ads: {
    /** e.g. 'ca-pub-0000000000000000'. Empty: no AdSense script loads and no slots render. */
    adsensePublisherId: s.adsensePublisherId ?? '',
    /** AdSense ad unit IDs. An empty slot renders nothing. */
    slots: { sidebar: s.adSidebar ?? '', inContent: '', bottom: s.adBottom ?? '' },
  },
  contact: { email: s.contactEmail ?? '' }, // shown on /contact/
  nav: [
    { label: 'Home', href: '/' },
    { label: 'Excel', href: '/excel/' },
    { label: 'Google Sheets', href: '/google-sheets/' },
    { label: 'Automation', href: '/automation/' },
    { label: 'Dashboards', href: '/dashboards/' },
    { label: 'Templates', href: '/templates/' },
    { label: 'About', href: '/about/' },
  ],
  categories: [
    { slug: 'google-sheets', name: 'Google Sheets', short: 'Sheets', description: 'Formulas, trackers and shared spreadsheets that stay organised.' },
    { slug: 'excel', name: 'Excel', short: 'Excel', description: 'Functions, tables and reports explained with practical examples.' },
    { slug: 'dashboards', name: 'Business Dashboards', short: 'Dashboards', description: 'Turn raw rows into clear charts and KPIs.' },
    { slug: 'automation', name: 'Automation', short: 'Automation', description: 'Apps Script and simple workflows that remove repetitive work.' },
    { slug: 'ai-workflows', name: 'AI Workflows', short: 'AI', description: 'Using AI tools sensibly in everyday business tasks.' },
    { slug: 'templates', name: 'Free Templates', short: 'Templates', description: 'Ready-to-use spreadsheet resources.' },
  ] as Category[],
};
