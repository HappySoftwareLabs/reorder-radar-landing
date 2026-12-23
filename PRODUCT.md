# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Primary: the owner of a small Shopify store (roughly 20–500 products) who
restocks by gut feel or a spreadsheet. They arrive from the Shopify App Store
listing, one of the reorder guides on this site, or a LinkedIn post. Their job
is deciding what to reorder this week before a bestseller runs out.

Secondary: merchants who used Stocky's reorder suggestions, which Shopify
retired after 31 August 2026. They get a clear path to `/vs/stocky/`, not top
billing.

## Product Purpose

Reorder Radar is an embedded Shopify app that answers one question: what
should I reorder first, and what does waiting cost me? It reads the store's
products and the last 60 days of orders, works out how fast each item sells,
and ranks every product by profit at risk. This site exists to send visitors
to the App Store listing; success is install clicks.

## Positioning

Products are ranked by profit at risk — the margin lost by waiting another
week to reorder — rather than by units or days alone: velocity × price ×
margin × (days empty if ordered in 7 days − days empty if ordered today),
where days empty = max(0, wait + lead time − days of stock).
Reorder quantity = velocity × (lead time + safety stock + reorder cover) −
stock − incoming. Source: `reorder_radar/app/services/forecasting.server.ts`.

## Operating Context

The merchant opens the app inside Shopify admin. Each product row shows stock,
velocity per day, days left, profit at risk, reorder quantity, order-by date
and a high/medium/low confidence label. A product page shows recent sales and
per-product margin, lead time and supplier overrides. Settings hold store
defaults. Pro sends a Monday email with the top reorder priorities.

## Capabilities and Constraints

All verified in `reorder_radar/docs/growth/drafts/claims-audit.md`, with the
digest (RR-003) and live stock updates (RR-004) confirmed in production per
DECISIONS.md D-006:

- Ranks every product by profit at risk.
- Days of stock, reorder quantity and order-by date per product; order-by
  shows "Now!" when past and appears only within 30 days.
- Lead time per product, then supplier, then store default; margin per
  product, else store default; one store-wide safety stock in days.
- High / medium / low confidence from sales count.
- CSV import of supplier, lead time, margin or unit cost (all plans).
- New orders, product edits, restocks and adjustments sync automatically.
- Read-only: never changes store inventory.
- Not offered: purchase orders, receiving, transfers, stocktakes,
  multi-location. No "priority support".
- Money is shown in `$` whatever the shop currency.
- Plans: Free $0 (analyses every product, shows the top 50 by profit at
  risk); Growth $14.99/month (unlimited); Pro $49/month (Growth plus the
  weekly Monday email). Prices in USD.

Site constraints: static HTML with inline CSS, no build, no JS required.
Every install link carries `utm_*` and a matching `data-umami-event`; the
Umami snippet stays in every `<head>`; no other trackers or cookies.

## Brand Commitments

- Name "Reorder Radar", by Happy Software. App icon `icon.svg`.
- Stocky wording: "reorder suggestions after Stocky", never "Stocky
  replacement" (D-005).
- Plain, specific, unhyped voice.
- Look (user's choice, 2026-12-21): simple, clean and modern, built for the
  trust of small shop owners; evidence-based — show the working behind every
  number rather than claiming it.

## Evidence on Hand

- Real app media, the same as the App Store listing
  (`reorder_radar/listing/media/`): `screenshots/demo.mp4` (24 s demo),
  `screenshots/app-1-dashboard.png` ("1 product needs reordering — $6,840
  profit at risk"), `app-2-import.png`, `app-3-settings.png`, with crops
  `crop-*.png`. The data in them is demo-store data.
- No reviews, testimonials, customer logos, install counts or market
  statistics. Do not invent them; the old "$22B+ lost to stockouts" figure
  was unsourced and is dropped.

## Product Principles

1. Show the ranked list; the mechanism is the pitch.
2. Every claim traces to the claims audit.
3. Honest about scope: forecasting and ranking, not a full inventory suite.
4. One action: install from the Shopify App Store.
