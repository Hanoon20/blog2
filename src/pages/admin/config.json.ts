import type { APIRoute } from 'astro';
import { site } from '../../config/site';

// Settings for the /admin/ editor (Sveltia CMS). Field limits mirror src/content.config.ts,
// so a post that saves in the editor will also build.
const text = (name: string, label: string, extra: object = {}) => ({ name, label, widget: 'string', ...extra });
const optionalText = (name: string, label: string, extra: object = {}) => text(name, label, { required: false, ...extra });
const toggle = (name: string, label: string, hint: string) => ({ name, label, widget: 'boolean', required: false, default: false, hint });
const date = (name: string, label: string, extra: object = {}) => ({ name, label, widget: 'datetime', type: 'date', format: 'YYYY-MM-DD', ...extra });
const adSlot = (name: string, label: string) => optionalText(name, label, { pattern: ['^[0-9]*$', 'Numbers only'] });

export const GET: APIRoute = () => {
  const config = {
    backend: { name: 'github', repo: 'Hanoon20/blog2', branch: 'main', auth_methods: ['token'], skip_ci: true },
    site_url: site.url,
    app_title: `${site.name} Admin`,
    media_folder: 'public/images',
    public_folder: '/images',
    media_libraries: {
      default: {
        config: {
          max_file_size: 10 * 1024 * 1024,
          slugify_filename: true,
          transformations: { raster_image: { format: 'webp', quality: 85, width: 1600, height: 1600 }, svg: { optimize: true } },
        },
      },
    },
    slug: { encoding: 'ascii', clean_accents: true, maxlength: 70 },
    output: { omit_empty_optional_fields: true },
    collections: [
      {
        name: 'articles',
        label: 'Posts',
        label_singular: 'Post',
        folder: 'src/content/articles',
        create: true,
        extension: 'md',
        format: 'yaml-frontmatter',
        slug: '{{slug}}',
        preview_path: '{{fields.category}}/{{slug}}/',
        summary: '{{title}}',
        sortable_fields: { fields: ['publishedDate', 'title', 'category'], default: { field: 'publishedDate', direction: 'descending' } },
        view_filters: [{ name: 'drafts', label: 'Drafts', field: 'draft', pattern: true }],
        view_groups: [{ name: 'category', label: 'Category', field: 'category' }],
        fields: [
          text('title', 'Title', { maxlength: 110 }),
          { name: 'description', label: 'Short description', widget: 'text', minlength: 50, maxlength: 200, hint: '50 - 200 letters. Home page card-la theriyum.' },
          { name: 'category', label: 'Category', widget: 'select', options: site.categories.map((c) => ({ label: c.name, value: c.slug })) },
          { name: 'tags', label: 'Tags', label_singular: 'Tag', widget: 'list', required: false },
          { name: 'image', label: 'Cover image', widget: 'image', required: false, choose_url: false, hint: 'Best size 1200 x 630. Automatic-ah WebP aagum.' },
          optionalText('imageAlt', 'Cover image description (alt text)'),
          { name: 'body', label: 'Article', widget: 'markdown', modes: ['raw', 'rich_text'], hint: 'Heading-ku ## use pannunga. Pazhaya posts-la table irundha raw mode-la edit pannunga.' },
          {
            name: 'download', label: 'Download file', widget: 'object', required: false,
            fields: [
              text('title', 'Button text', { hint: 'Example: Sales tracker template (.xlsx)' }),
              { name: 'url', label: 'File', widget: 'file', media_folder: '/public/downloads', public_folder: '/downloads', accept: '.xlsx,.xlsm,.xls,.csv,.pdf,.docx,.pptx,.zip' },
            ],
          },
          date('publishedDate', 'Published date', { default: '{{now}}' }),
          date('updatedDate', 'Updated date', { required: false, hint: 'Pazhaya post-ah maathinaa mattum.' }),
          toggle('draft', 'Draft (hide from site)', 'On-la irundha site-la theriyaadhu.'),
          toggle('featured', 'Featured on home page', 'Home page-la periya card-ah kaattum.'),
          toggle('affiliate', 'Has affiliate links', 'Disclosure box kaattum.'),
          { name: 'status', label: 'Status', widget: 'select', default: 'published', options: [{ label: 'Tested and ready', value: 'published' }, { label: 'Not tested yet (shows a "Demo content" notice)', value: 'demo' }] },
          { name: 'related', label: 'Related posts', widget: 'relation', required: false, multiple: true, collection: 'articles', value_field: '{{slug}}', search_fields: ['title'], display_fields: ['title'] },
          optionalText('seoTitle', 'SEO title', { maxlength: 65 }),
          optionalText('seoDescription', 'SEO description', { maxlength: 165 }),
          optionalText('author', 'Author (empty = site author)'),
          { name: 'readingTime', label: 'Reading time in minutes (empty = automatic)', widget: 'number', value_type: 'int', min: 1, required: false },
        ],
      },
    ],
    singletons: [
      {
        name: 'settings',
        label: 'Site settings',
        file: 'src/config/settings.json',
        format: 'json',
        fields: [
          text('name', 'Site name'),
          optionalText('tagline', 'Tagline'),
          { name: 'description', label: 'Site description', widget: 'text' },
          text('url', 'Site address', { pattern: ['^https://[^/ ]+$', 'Example: https://yourdomain.com (no slash at the end)'], hint: 'Pudhu domain connect panna apram mattum maathunga.' }),
          text('authorName', 'Author name'),
          { name: 'authorBio', label: 'Author bio', widget: 'text', required: false },
          text('contactEmail', 'Contact email', { pattern: ['^[^@ ]+@[^@ ]+\\.[^@ ]+$', 'Enter a valid email'] }),
          optionalText('adsensePublisherId', 'AdSense publisher ID', { pattern: ['^(ca-pub-[0-9]{16})?$', 'Format: ca-pub- followed by 16 numbers'] }),
          adSlot('adSidebar', 'Ad unit ID: article sidebar'),
          adSlot('adBottom', 'Ad unit ID: end of article'),
          optionalText('newsletterEndpoint', 'Newsletter form URL'),
          { name: 'social', label: 'Social links', label_singular: 'Link', widget: 'list', required: false, fields: [text('label', 'Name'), text('url', 'URL', { pattern: ['^https://.+', 'Start with https://'] })] },
        ],
      },
    ],
  };
  return new Response(JSON.stringify(config, null, 2), { headers: { 'Content-Type': 'application/json' } });
};
