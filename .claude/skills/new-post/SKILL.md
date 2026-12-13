---
name: new-post
description: Turn a piece of writing into a blog post file for bolaojewale.com. Use when the user pastes post text, points to a Word (.docx), Markdown or text file, or says "new post", "add this to the blog", or "publish this".
---

# New blog post

Create one Markdown file in `src/content/blog/` from whatever the author
provides, then get it in front of them as a draft.

## 1. Get the text

- **Pasted text:** use it as given.
- **`.md` or `.txt` file:** read it. If it already has a frontmatter block,
  keep any of its fields that match the schema and drop the rest.
- **`.docx` file:** convert it with
  `python3 .claude/skills/new-post/docx_to_md.py <file>`, which prints
  Markdown (headings, lists, bold, italic, links). If `pandoc` is installed,
  `pandoc -t gfm --wrap=none <file>` is also fine. Images in a Word file are
  not extracted: tell the author which ones are missing.

## 2. Convert to Markdown, keeping the author's words

- The first line is usually the title. Take it out of the body and put it in
  `title`; the page already renders the title as the `h1`.
- Short standalone lines that introduce a section become `##` headings.
  Never use `#` in the body.
- Lines starting with `-`, `•`, `*` or a number become list items.
- Commands, code, file paths and log lines go in backticks or fenced blocks
  with a language (`bash`, `python`, `yaml`).
- Do not rewrite, tighten or "improve" the prose. This is a personal blog and
  the voice is the point.
- Fix typos as you go: misspellings, missing or doubled words, stray or
  missing punctuation, and wrong-word slips where the intended word is
  obvious ("Sit bank" for "Sit back"). Keep a list of every fix, as
  written and as changed, and give it to the author in your report.
- A fix must not change meaning, tone or word choice. Leave slang, sentence
  fragments, informal phrasing and deliberate emphasis alone. If you are not
  sure what the author meant, do not change it: put it in the report as a
  question instead.

## 3. Fill in the frontmatter

```yaml
---
title: "The post title"
description: "One or two sentences."
pubDate: 2026-01-31
tags: ["homelab"]
draft: true
---
```

- **File name:** the title in lowercase with dashes, without filler words,
  ideally under six words. It becomes the URL (`/blog/<file-name>/`) and
  should not change after publishing. Check no file has that name already.
- **`description`:** shown on the blog index, in search results and in RSS.
  Use the author's own if they gave one. Otherwise write one in plain words
  from what the post says, and tell them you wrote it so they can change it.
- **`pubDate`:** today, unless the author gives a date.
- **`tags`:** one to three, lowercase, single words or dashed. Reuse existing
  tags first (`grep -h "^tags:" src/content/blog/*.md`) so topic pages do not
  fragment (`homelab` and `home-lab` would be two topics).
- **`draft`:** always start with `true`. Drafts show in `pnpm dev` and on the
  `dev` preview and never on the live site. Change it to `false` only when
  the author says the post is ready to publish.

## 4. Check it

- Run `pnpm check` and `pnpm build`. A frontmatter mistake fails the build
  with the field name.
- Look at the post in the browser (`pnpm dev`, then `/blog/<file-name>/`).

## 5. Hand it over

`main` is protected, so posts travel by pull request.

1. Commit the post on a branch named `post/<file-name>`, cut from `main`.
2. Open a pull request into `main`.
3. For a preview, merge the branch into `dev` and give the author the link:
   `https://dev.bolaojewale-homepage.pages.dev/blog/<file-name>/` (behind
   their Cloudflare Access login).
4. When they approve, set `draft: false`, push, wait for CI, and merge only
   on their say-so.

Report back: the file path, the description and tags you chose, a table of
every typo you fixed (as written, as changed), any wording you were unsure
about and left alone, and anything you could not carry over (images, tables
from Word).
