# reorder-radar-landing — agent guide

Static marketing site for the Reorder Radar Shopify app, live at
https://radar.happy.software. Hand-written HTML and one shared stylesheet,
no build step, no dependencies. Its one job: send visitors to the App Store
listing.
Workspace status and history: `architecture/STATUS.md`,
`architecture/repos/reorder-radar-landing.md`.

## Commands

- `make verify` — runs `scripts/check_site.py` (stdlib Python 3, under a
  second). Fails on any internal `href`/`src` to a missing file, on any
  `sitemap.xml` URL with no file, and on a same-page `#fragment` link (such
  as the skip link to `#main`) whose id is missing. It also checks the
  served set (below) and runs `scripts/test_check_site.py`. Run it before
  saying a change is done.
- Preview: `python3 -m http.server 8000`, then open http://localhost:8000/.
  Extensionless paths like `/terms` 404 locally; the live nginx serves them.

## Rules that must not break

- The free-tier number matches the app: `FREE_PLAN_PRODUCT_LIMIT` in
  `reorder_radar/app/constants.ts` (50 today). It is repeated in
  `index.html`, `faq/index.html` (visible text and the JSON-LD FAQ block)
  and `vs/stocky/index.html`. Growth is $14.99/month (unlimited products)
  and Pro $49/month (Growth plus the weekly email); both appear on the home,
  FAQ and Stocky pages. Change them together.
- Stocky wording follows `reorder_radar/docs/growth/DECISIONS.md` D-005:
  "reorder suggestions after Stocky", never "Stocky replacement".
- Guides under `guides/` are generated from the `reorder_radar`
  `docs/growth/drafts/seo-*.md` drafts; edit the HTML directly now.
- Every App Store link carries
  `?utm_source=landing&utm_medium=web&utm_campaign=<page>-<cta>` and a
  matching `data-umami-event="install-<page>-<cta>"`. A new CTA gets a new,
  unique campaign: the Shopify Partner dashboard attributes installs by it.
- Every page keeps the Umami snippet in `<head>`
  (`stats.happy.software/script.js`, `data-domains="radar.happy.software"`).
  No other analytics, cookies or trackers: `privacy.html` says Umami is the
  only one and sets no cookies. Background: `docs/analytics-plan.md`.

## Gotchas

- A new public page goes in `sitemap.xml` (`make verify` checks each URL
  has a file) and in the page footers. `robots.txt` points at the sitemap.
- Pages are directories (`faq/index.html` is served as `/faq/`); link them
  with the trailing slash. Legal pages stay at `/privacy.html` and
  `/terms.html`.
- Shared styles live in `assets/site.css` (tokens, nav, footer, stock-card
  component, the `main.legal` article shell). Pages keep only
  page-specific CSS inline; `index.html` has the home-page layout. Fonts
  are self-hosted in `assets/fonts/` so no third party sees visitors.
- Design intent: `PRODUCT.md` (product truth, claim limits) and
  `.impeccable/surfaces/index-html.md` (the "stock cards" direction).

## Deploy

- Merging to `master` redeploys the site: Coolify app `radar-landing` in
  agent-kit's `config/apps.toml`, static build pack on `nginx:alpine`. It
  copies the whole build context into nginx, so `.dockerignore` is the
  allowlist of what is public. A new public file or directory must be added
  there; `make verify` fails if a page links to a dropped file or if an
  internal file (Markdown, scripts, dot-directories) would be served. CI
  only runs `make verify`; it does not deploy.
- Smoke check after deploy: `curl -sI https://radar.happy.software/` should
  return 200; repeat for each changed page and `/sitemap.xml`.
  `/CLAUDE.md` and `/Makefile` should return 404.
