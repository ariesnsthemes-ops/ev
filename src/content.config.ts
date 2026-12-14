// Blog posts: one Markdown file per post in src/content/blog/<slug>.md (the file name is the address: blog/<slug>).
import { defineCollection, z } from 'astro:content';
import { glob } from 'astro/loaders';

const blog = defineCollection({
  loader: glob({ pattern: '**/*.md', base: './src/content/blog' }),
  schema: z.object({
    title: z.string(),            // <title> and the card heading
    h1: z.string().optional(),    // page heading, when it should differ from the title
    description: z.string(),      // meta description (up to ~155 characters)
    lead: z.string(),             // the answer paragraph under the heading
    category: z.enum(['Punjenje', 'Kupovina', 'Poređenja', 'Saveti', 'Vesti']),
    published: z.coerce.date(),
    updated: z.coerce.date().optional(),
    image: z.string().optional(), // file in public/img; without it the post shows the photos of its `compare` models
    imageAlt: z.string().default(''),
    featured: z.boolean().default(false),
    draft: z.boolean().default(false),
    keybox: z.array(z.tuple([z.string(), z.string()])).default([]),
    faq: z.array(z.tuple([z.string(), z.string()])).default([]),
    sources: z.array(z.tuple([z.string(), z.string()])).default([]),
    related: z.array(z.string()).default([]),
    compare: z.array(z.string()).max(3).default([]),   // model ids: side-by-side table under the summary + link to uporedi?modeli=
    modelBrands: z.array(z.string()).default([]),      // brand slugs: table of all their models in the catalogue
    modelIds: z.array(z.string()).default([]),         // or an explicit list of model ids for that table
    listTitle: z.string().optional(),
    heroModels: z.array(z.string()).max(3).default([]), // photos for the post image when it has no `image` (default: `compare`)
  }),
});

export const collections = { blog };
