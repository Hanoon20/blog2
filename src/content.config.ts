import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const categories = ['google-sheets', 'excel', 'dashboards', 'automation', 'ai-workflows', 'templates'] as const;

// The admin panel can save untouched optional fields as '' or null; treat those as not set.
const optional = <T extends z.ZodTypeAny>(schema: T) =>
  z.preprocess((v) => (v === '' || v === null ? undefined : v), schema.optional());

const articles = defineCollection({
  loader: glob({ pattern: '**/*.{md,mdx}', base: './src/content/articles' }),
  schema: z.object({
    title: z.string().max(110),
    description: z.string().min(50).max(200),
    category: z.enum(categories),
    tags: z.array(z.string()).default([]),
    author: optional(z.string()), // falls back to site.author.name
    publishedDate: z.coerce.date(),
    updatedDate: optional(z.coerce.date()),
    image: optional(z.string()), // path in /public, e.g. /images/x.webp
    imageAlt: optional(z.string()),
    seoTitle: optional(z.string().max(65)),
    seoDescription: optional(z.string().max(165)),
    readingTime: optional(z.number()), // minutes; auto-calculated if omitted
    related: z.array(z.string()).default([]), // slugs of other articles
    download: z.preprocess(
      (v) => ((v as { url?: string } | null | undefined)?.url ? v : undefined),
      z.object({ title: z.string().default('Download'), url: z.string() }).optional(),
    ),
    featured: z.boolean().default(false),
    affiliate: z.boolean().default(false), // shows the affiliate disclosure on the article
    /** 'demo' = illustrative content not yet verified; set 'published' after you test every step yourself. */
    status: z.enum(['demo', 'published']).default('demo'),
    draft: z.boolean().default(false),
  }),
});

export const collections = { articles };
