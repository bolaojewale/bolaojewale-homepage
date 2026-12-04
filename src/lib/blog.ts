import { getCollection, type CollectionEntry } from "astro:content";

export type Post = CollectionEntry<"blog">;

// Cloudflare Pages sets CF_PAGES_BRANCH during its builds. Drafts are shown
// locally and on preview branches (e.g. dev), and hidden on the main branch.
const pagesBranch = process.env.CF_PAGES_BRANCH;
const showDrafts =
  import.meta.env.DEV || (pagesBranch !== undefined && pagesBranch !== "main");

export async function getPosts(): Promise<Post[]> {
  const posts = await getCollection(
    "blog",
    ({ data }) => showDrafts || !data.draft,
  );
  return posts.sort(
    (a, b) => b.data.pubDate.getTime() - a.data.pubDate.getTime(),
  );
}

export function getTags(posts: Post[]): string[] {
  return [...new Set(posts.flatMap((post) => post.data.tags))].sort();
}

export function postUrl(post: Post): string {
  return `/blog/${post.id}/`;
}

export function tagUrl(tag: string): string {
  return `/blog/tags/${encodeURIComponent(tag)}/`;
}

export function readingTime(body: string | undefined): string {
  const words = (body ?? "").trim().split(/\s+/).filter(Boolean).length;
  return `${Math.max(1, Math.round(words / 200))} min read`;
}
