import { defineCollection } from "astro:content";
import { glob } from "astro/loaders";
import { z } from "astro/zod";

// One Markdown file per post in src/content/blog. The file name becomes the
// URL: src/content/blog/my-post.md is served at /blog/my-post/
const blog = defineCollection({
  loader: glob({ base: "./src/content/blog", pattern: "**/[^_]*.md" }),
  schema: z.object({
    title: z.string(),
    description: z.string(),
    pubDate: z.coerce.date(),
    updatedDate: z.coerce.date().optional(),
    tags: z.array(z.string()).default([]),
    // Drafts show in `pnpm dev` and on the dev preview, never in production
    draft: z.boolean().default(false),
  }),
});

export const collections = { blog };
