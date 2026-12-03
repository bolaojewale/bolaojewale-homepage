# TODO

## Evaluate moving hosting from Cloudflare Pages to a Cloudflare Worker

The site is currently built as a fully static Astro site (`pnpm build` → `dist`)
and deployed through Cloudflare Pages. Weigh the pros and cons of migrating to
a Worker before doing any work.

- [ ] Confirm the current setup in the Cloudflare dashboard (Pages project,
      build command, output directory, Node and pnpm versions)
- [ ] Weigh pros and cons of migrating, then decide
- [ ] If going ahead: plan the cutover of the `bolaojewale.com` domain

Points to weigh:

- **For:** `@astrojs/cloudflare` 13+ supports Workers only, so any future
  server-side feature (sessions, form handlers, API routes, on-demand
  rendering) needs a Worker. Cloudflare is steering new projects to Workers
  with static assets, and Workers get new platform features first.
- **For:** a static site can also be served from a Worker (static assets
  only, no adapter), which keeps the door open without adding server code.
- **Against:** the site needs nothing server-side today; Pages already works
  and a migration is pure overhead until a concrete need appears.
- **Against:** migration means a new `wrangler` config, a new deploy pipeline
  (Workers Builds or `wrangler deploy`), and moving the custom domain, with
  some risk of downtime during cutover.
- **Check:** whether Pages features in use (preview deployments per branch,
  `_headers` / `_redirects`, the bot-challenge / WAF rules on the domain)
  have equivalents set up on the Worker side.
- **Check:** cost and limits — static asset requests are free on both; any
  Worker invocations count against the Workers plan.
