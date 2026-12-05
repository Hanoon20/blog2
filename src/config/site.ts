/**
 * SINGLE SOURCE OF TRUTH FOR BRANDING & SITE SETTINGS.
 * Change the name, domain, author, socials, newsletter and ads here.
 * Colours live in src/styles/tokens.css.
 */
export type Category = { slug: string; name: string; short: string; description: string };

export const site = {
  name: 'Sheetwork',
  tagline: 'Smarter spreadsheets. Better workflows.',
  description:
    'Practical Excel, Google Sheets and automation guides that help you work smarter, simplify business operations and save time.',
  url: 'https://mytechbloggg.netlify.app', // change to your custom domain later (no trailing slash)
  locale: 'en',
  ogImage: '/images/og-default.png', // fallback social-sharing image (1200x630)
  logo: { mark: 'S', text: 'Sheetwork' }, // swap for an <img> in Nav.astro later
  /** Set isPerson:true ONLY when you add a genuine, real author profile. */
  author: {
    name: 'Hanoon',
    bio: 'Mohammed Hanoon is an IT enthusiast specializing in data analytics, spreadsheets, and business automation. He shares practical tech tips and solutions to simplify everyday work.',
    url: '/about/',
    isPerson: true,
  },
  /** Add real profiles only, e.g. { label: 'YouTube', url: 'https://…' } */
  social: [] as { label: string; url: string }[],
  newsletter: {
    /** Form action URL from your email provider (Buttondown, Mailchimp, ConvertKit…). Empty = not connected. */
    endpoint: '',
    emailField: 'email',
  },
  ads: {
    /** e.g. 'ca-pub-0000000000000000'. Leave empty: no AdSense script loads and no slots render. */
    adsensePublisherId: '',
    /** AdSense ad unit IDs. An empty slot renders nothing. */
    slots: { sidebar: '', inContent: '', bottom: '' },
  },
  contact: { email: 'Hanoon.co@gmail.com' }, // shown on /contact/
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
