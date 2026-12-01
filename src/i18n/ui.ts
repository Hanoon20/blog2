/**
 * LANGUAGES & UI TEXT.
 * To switch a language on: (1) add its dictionary below (missing keys fall back to English),
 * (2) add translated articles in src/content/articles/<code>/ (same file name as the English one),
 * (3) set enabled: true. Keep it off until it has several real articles, to avoid thin pages.
 */
export type Lang = 'en' | 'es' | 'pt-br' | 'hi' | 'fr' | 'de' | 'id' | 'ar';
export interface Language { code: Lang; label: string; htmlLang: string; dir: 'ltr' | 'rtl'; enabled: boolean }

export const languages: Language[] = [
  { code: 'en', label: 'English', htmlLang: 'en', dir: 'ltr', enabled: true },
  { code: 'es', label: 'Español', htmlLang: 'es', dir: 'ltr', enabled: true },
  { code: 'pt-br', label: 'Português (Brasil)', htmlLang: 'pt-BR', dir: 'ltr', enabled: false },
  { code: 'hi', label: 'हिन्दी', htmlLang: 'hi', dir: 'ltr', enabled: false },
  { code: 'fr', label: 'Français', htmlLang: 'fr', dir: 'ltr', enabled: false },
  { code: 'de', label: 'Deutsch', htmlLang: 'de', dir: 'ltr', enabled: false },
  { code: 'id', label: 'Bahasa Indonesia', htmlLang: 'id', dir: 'ltr', enabled: false },
  { code: 'ar', label: 'العربية', htmlLang: 'ar', dir: 'rtl', enabled: false },
];
export const defaultLang: Lang = 'en';
export const enabledLangs = languages.filter((l) => l.enabled);
export const langPrefix = (l: Lang) => (l === defaultLang ? '' : `/${l}`);
export const localePath = (l: Lang, p: string) => `${langPrefix(l)}${p}`;
export function langFromPath(pathname: string): Lang {
  const seg = pathname.split('/')[1];
  const hit = enabledLangs.find((l) => l.code === seg && l.code !== defaultLang);
  return hit ? hit.code : defaultLang;
}

const en: Record<string, string> = {
  skip: 'Skip to content', menu: 'Menu', search: 'Search', lang_menu: 'Choose language', home_aria: '{name} – home',
  nav_home: 'Home', nav_excel: 'Excel', nav_sheets: 'Google Sheets', nav_automation: 'Automation', nav_dashboards: 'Dashboards', nav_templates: 'Templates', nav_about: 'About',
  'cat_google-sheets_name': 'Google Sheets', 'cat_google-sheets_desc': 'Formulas, trackers and shared spreadsheets that stay organised.',
  cat_excel_name: 'Excel', cat_excel_desc: 'Functions, tables and reports explained with practical examples.',
  cat_dashboards_name: 'Business Dashboards', cat_dashboards_desc: 'Turn raw rows into clear charts and KPIs.',
  cat_automation_name: 'Automation', cat_automation_desc: 'Apps Script and simple workflows that remove repetitive work.',
  'cat_ai-workflows_name': 'AI Workflows', 'cat_ai-workflows_desc': 'Using AI tools sensibly in everyday business tasks.',
  cat_templates_name: 'Free Templates', cat_templates_desc: 'Ready-to-use spreadsheet resources.',
  hero_eyebrow: 'Spreadsheets · Dashboards · Automation', hero_h1: 'Smarter Spreadsheets. Better Workflows. Less Busywork.',
  hero_lead: 'Practical Excel, Google Sheets and automation guides that help you work smarter, simplify business operations and save time.',
  cta_tutorials: 'Explore Tutorials', cta_templates: 'Browse Free Templates', home_title: 'Excel, Google Sheets & Business Automation Guides',
  featured: 'Featured guides', all_articles: 'All articles →', no_articles: 'No articles published yet.', topics: 'Explore by topic', more_tutorials: 'More tutorials', view_all: 'View all →',
  tpl_eyebrow: 'Free templates', tpl_h2: 'Spreadsheet templates for everyday business tasks',
  tpl_p: 'Download free, ready-to-use .xlsx templates that work in Excel and Google Sheets, each explained step by step. More are on the way.',
  tpl_cta: 'Explore Free Templates', free_download: 'Free download', coming_soon: 'coming soon', in_english: 'in English',
  tn_inventory: 'Inventory tracker', tn_expense: 'Expense tracker', tn_payments: 'Customer payment tracker', tn_planner: 'Weekly planner', tn_sales: 'Sales tracker', tn_invoice: 'Invoice template', tn_dashboard: 'Dashboard template',
  nl_eyebrow: 'Newsletter', nl_h2: 'Make Your Work Simpler.', nl_p: 'Get practical spreadsheet tips, useful templates and automation ideas straight to your inbox.',
  nl_label: 'Email address', nl_btn: 'Subscribe', nl_note: 'Newsletter signup is not connected yet. Set newsletter.endpoint in src/config/site.ts to your email provider\'s form URL.',
  ft_topics: 'Topics', ft_site: 'Site', ft_legal: 'Legal', ft_about: 'About', ft_contact: 'Contact', ft_search: 'Search', ft_newsletter: 'Newsletter',
  privacy: 'Privacy Policy', terms: 'Terms of Use', disclaimer: 'Disclaimer', cookie: 'Cookie Policy', ft_rights: 'All rights reserved.',
  min_read: 'min read', published: 'Published', updated: 'Updated', by: 'By', demo: 'Demo content', on_this_page: 'On this page', related: 'Related articles',
  share: 'Share:', copy_link: 'Copy link', copied: 'Copied', prev: 'Previous', next: 'Next', more_in_topic: 'More in this topic', download_label: 'Download:', download_btn: 'Download resource',
  bc_home: 'Home', bc_articles: 'Articles', page_of: 'Page {n} of {m}', newer: '← Newer', older: 'Older →',
  blog_title: 'All Tutorials & Guides', blog_h1: 'All tutorials', blog_lead: 'Practical guides on spreadsheets, dashboards and automation, newest first.',
  blog_desc: 'Browse every Excel, Google Sheets, dashboard and automation tutorial in one place, newest first.',
  cat_suffix: 'Tutorials & Guides', cat_empty: 'Guides for this topic are being prepared.', cat_empty_link: 'See the English version of this topic',
  search_title: 'Search', search_label: 'Search articles', search_placeholder: 'e.g. SUMIFS, inventory, Apps Script', search_btn: 'Search',
  found: '{n} result(s) for “{q}”', none: 'No results for “{q}”. Try a shorter or different word, or browse by topic below.', browse: 'Or browse by topic:',
};

const es: Record<string, string> = {
  skip: 'Saltar al contenido', menu: 'Menú', search: 'Buscar', lang_menu: 'Elegir idioma', home_aria: '{name} – inicio',
  nav_home: 'Inicio', nav_excel: 'Excel', nav_sheets: 'Google Sheets', nav_automation: 'Automatización', nav_dashboards: 'Paneles', nav_templates: 'Plantillas', nav_about: 'Acerca de',
  'cat_google-sheets_name': 'Google Sheets', 'cat_google-sheets_desc': 'Fórmulas, registros y hojas de cálculo compartidas que se mantienen ordenadas.',
  cat_excel_name: 'Excel', cat_excel_desc: 'Funciones, tablas e informes explicados con ejemplos prácticos.',
  cat_dashboards_name: 'Paneles de control', cat_dashboards_desc: 'Convierte filas de datos en gráficos e indicadores claros.',
  cat_automation_name: 'Automatización', cat_automation_desc: 'Apps Script y flujos de trabajo sencillos que eliminan tareas repetitivas.',
  'cat_ai-workflows_name': 'Flujos de trabajo con IA', 'cat_ai-workflows_desc': 'Cómo usar herramientas de IA con criterio en el trabajo diario.',
  cat_templates_name: 'Plantillas gratuitas', cat_templates_desc: 'Recursos de hojas de cálculo listos para usar.',
  hero_eyebrow: 'Hojas de cálculo · Paneles · Automatización', hero_h1: 'Hojas de cálculo más inteligentes. Mejores flujos de trabajo. Menos trabajo repetitivo.',
  hero_lead: 'Guías prácticas de Excel, Google Sheets y automatización que te ayudan a trabajar mejor, simplificar las operaciones de tu negocio y ahorrar tiempo.',
  cta_tutorials: 'Explorar tutoriales', cta_templates: 'Ver plantillas gratuitas', home_title: 'Guías prácticas de Excel, Google Sheets y automatización',
  featured: 'Guías destacadas', all_articles: 'Todos los artículos →', no_articles: 'Aún no hay artículos publicados.', topics: 'Explora por tema', more_tutorials: 'Más tutoriales', view_all: 'Ver todos →',
  tpl_eyebrow: 'Plantillas gratuitas', tpl_h2: 'Plantillas de hojas de cálculo para las tareas diarias de tu negocio',
  tpl_p: 'Descarga plantillas .xlsx gratuitas y listas para usar que funcionan en Excel y Google Sheets, cada una explicada paso a paso. Pronto habrá más.',
  tpl_cta: 'Explorar plantillas gratuitas', free_download: 'Descarga gratuita', coming_soon: 'próximamente', in_english: 'en inglés',
  tn_inventory: 'Control de inventario', tn_expense: 'Control de gastos', tn_payments: 'Seguimiento de pagos de clientes', tn_planner: 'Planificador semanal', tn_sales: 'Control de ventas', tn_invoice: 'Plantilla de factura', tn_dashboard: 'Plantilla de panel de control',
  nl_eyebrow: 'Boletín', nl_h2: 'Haz tu trabajo más sencillo.', nl_p: 'Recibe en tu correo consejos prácticos de hojas de cálculo, plantillas útiles e ideas de automatización.',
  nl_label: 'Correo electrónico', nl_btn: 'Suscribirme', nl_note: 'La suscripción al boletín aún no está conectada. Configura newsletter.endpoint en src/config/site.ts con la URL del formulario de tu proveedor de correo.',
  ft_topics: 'Temas', ft_site: 'Sitio', ft_legal: 'Legal', ft_about: 'Acerca de', ft_contact: 'Contacto', ft_search: 'Buscar', ft_newsletter: 'Boletín',
  privacy: 'Política de privacidad', terms: 'Términos de uso', disclaimer: 'Aviso legal', cookie: 'Política de cookies', ft_rights: 'Todos los derechos reservados.',
  min_read: 'min de lectura', published: 'Publicado', updated: 'Actualizado', by: 'Por', demo: 'Contenido de demostración', on_this_page: 'En esta página', related: 'Artículos relacionados',
  share: 'Compartir:', copy_link: 'Copiar enlace', copied: 'Copiado', prev: 'Anterior', next: 'Siguiente', more_in_topic: 'Más sobre este tema', download_label: 'Descarga:', download_btn: 'Descargar recurso',
  bc_home: 'Inicio', bc_articles: 'Artículos', page_of: 'Página {n} de {m}', newer: '← Más recientes', older: 'Más antiguos →',
  blog_title: 'Todos los tutoriales y guías', blog_h1: 'Todos los tutoriales', blog_lead: 'Guías prácticas sobre hojas de cálculo, paneles y automatización, de más reciente a más antiguo.',
  blog_desc: 'Explora en un solo lugar todos los tutoriales de Excel, Google Sheets, paneles y automatización, de más reciente a más antiguo.',
  cat_suffix: 'Tutoriales y guías', cat_empty: 'Estamos preparando guías en español para este tema.', cat_empty_link: 'Ver la versión en inglés de este tema',
  search_title: 'Buscar', search_label: 'Buscar artículos', search_placeholder: 'p. ej. SUMAR.SI.CONJUNTO, inventario, Apps Script', search_btn: 'Buscar',
  found: '{n} resultado(s) para “{q}”', none: 'No hay resultados para “{q}”. Prueba con otra palabra más corta o explora por tema abajo.', browse: 'O explora por tema:',
};

const ui: Partial<Record<Lang, Record<string, string>>> = { en, es };
export const t = (lang: Lang, key: string): string => ui[lang]?.[key] ?? en[key] ?? '';
