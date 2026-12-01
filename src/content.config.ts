import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const categories = ['google-sheets', 'excel', 'dashboards', 'automation', 'ai-workflows', 'templates'] as const;

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string().max(110),
    description: z.string().min(50).max(200),
    category: z.enum(categories),
    tags: z.array(z.string()).default([]),
    author: z.string().optional(), // falls back to site.author.name
    publishedDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    image: z.string().optional(), // path in /public, e.g. /images/x.webp
    imageAlt: z.string().optional(),
    seoTitle: z.string().max(65).optional(),
    seoDescription: z.string().max(165).optional(),
    readingTime: z.number().optional(), // minutes; auto-calculated if omitted
    related: z.array(z.string()).default([]), // slugs of other articles
    download: z.object({ title: z.string(), url: z.string() }).optional(),
    featured: z.boolean().default(false),
    affiliate: z.boolean().default(false), // shows the affiliate disclosure on the article
    /** 'demo' = illustrative content not yet verified; set 'published' after you test every step yourself. */
    status: z.enum(['demo', 'published']).default('demo'),
    draft: z.boolean().default(false),
  }),
});

export const collections = { articles };
