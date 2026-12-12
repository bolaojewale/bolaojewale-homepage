# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Build Commands
- `pnpm dev` or `pnpm start`: Start development server
- `pnpm build`: Build for production
- `pnpm preview`: Preview the build
- `pnpm eslint`: Run ESLint on source files (targets `src/**/*.{js,astro}`)
- `pnpm check`: Run Astro TypeScript checker

## Architecture Overview

This is a bento-style portfolio website built with Astro as a fully static site and deployed to Cloudflare Pages.

### Key Configuration
- **Deployment**: Static output (`pnpm build` writes to `dist`), no adapter; see `TODO.md` for the open question of moving to a Worker
- **Tooling**: pnpm 12 (pinned via `packageManager`), Node 24 (`.nvmrc`)
- **Site URL**: https://bolaojewale.com/
- **Blog**: Lives in this site at `/blog`, written as Markdown files in `src/content/blog`

### Frameworks
Astro components (.astro) only. No UI framework integrations (SolidJS, Svelte) are installed.

### UnoCSS Theming
- Custom color palette defined in `uno.config.ts`:
  - `darkslate-*`: Dark background colors (primary is `#171717`)
  - `primary-*`: Green accent colors (from `#DCFCE7` to `#14532D`)
  - `gray-*`: Neutral grays
- Custom shadows: `shadow-custom` and `shadow-custom-hover` for bento box effects
- Fonts: Cabinet Grotesk (headings), Satoshi (body text) via Fontshare

## Code Style Guidelines
- **TypeScript**: Use `interface Props` for component props with strict type checking
- **Imports**: Group external/internal imports, sort alphabetically
- **CSS**: UnoCSS utility classes only (Tailwind-like); avoid inline styles
- **Naming**: PascalCase for components, camelCase for variables/functions
- **Linting**: ESLint enforces `no-unused-vars` (warn), `no-undef` (error), `no-console` (warn)

## Project Structure
- `/src/components`: UI components (Card system, ContactsCard, IntroCard, MyStack, AboutMe, Now)
- `/src/layouts`:
  - `BasicLayout.astro`: Base layout with SEO, meta tags, and structured data (Person schema)
  - `Layout.astro`: Main layout with loader animation
- `/src/pages`: Route definitions (index, resume, blog, rss.xml)
- `/src/content/blog`: Blog posts (Markdown)
- `/src/lib`:
  - `constants.ts`: Social links (LINKS object) and animations
  - `helpers.ts`: Utility functions
  - `blog.ts`: Post loading, draft filtering, URLs, reading time

## Important Notes
- Personal info in `constants.ts` (LINKS), `BasicLayout.astro` (schema), and `astro.config.mjs` (site URL) should be customized for the owner
- SEO metadata and structured data use schema.org Person schema
- Blog card on homepage links to `/blog`

## Blog
- One Markdown file per post in `src/content/blog`; the file name is the URL slug. Copy `_template.md` to start (files starting with `_` are ignored)
- Frontmatter (schema in `src/content.config.ts`): `title`, `description`, `pubDate`, optional `updatedDate`, `tags`, `draft`
- `draft: true` posts show in `pnpm dev` and on Cloudflare Pages preview branches (e.g. `dev`), never on `main`; the logic is in `src/lib/blog.ts`
- Pages: `src/pages/blog/index.astro` (featured latest post + list + topics), `src/pages/blog/[id].astro` (post, with Markdown styles), `src/pages/blog/tags/[tag].astro`, `src/pages/rss.xml.ts`
- Blog pages use `BasicLayout` with `centered={false}` (no loader animation)
- To turn pasted text or a Word/Markdown file into a post, use the `new-post` skill in `.claude/skills/new-post`