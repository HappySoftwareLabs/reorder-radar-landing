---
name: Reorder Radar
description: Reorder suggestions for Shopify, ranked by the profit a stockout would cost.
colors:
  paper: "#fbfaf7"
  paper-deep: "#f3f0e8"
  card: "#ffffff"
  line: "#e6e1d6"
  line-strong: "#cfc7b6"
  ink: "#1c2430"
  ink-2: "#444d5a"
  muted: "#646b76"
  red: "#b23a26"
  red-tint: "#fbe9e4"
  ochre: "#8a5a06"
  ochre-mark: "#d39a2a"
  ochre-tint: "#fbf0d9"
  green: "#1d6b47"
  green-dark: "#155537"
  green-tint: "#e5f1ea"
typography:
  display:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(2.5rem, 5.4vw, 4.25rem)"
    fontWeight: 750
    lineHeight: 1.08
    letterSpacing: "-0.035em"
  headline:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "clamp(1.85rem, 3.4vw, 2.75rem)"
    fontWeight: 750
    lineHeight: 1.08
    letterSpacing: "-0.025em"
  title:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.25rem"
    fontWeight: 750
    lineHeight: 1.08
    letterSpacing: "-0.015em"
  figure:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "2.125rem"
    fontWeight: 800
    lineHeight: 1.1
    letterSpacing: "-0.03em"
  lede:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.1875rem"
    fontWeight: 400
    lineHeight: 1.6
  body:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.6
  label:
    fontFamily: "Schibsted Grotesk, ui-sans-serif, system-ui, sans-serif"
    fontSize: "0.8125rem"
    fontWeight: 700
    letterSpacing: "0.02em"
rounded:
  sm: "8px"
  md: "12px"
  pill: "999px"
spacing:
  gutter: "clamp(20px, 4vw, 40px)"
  section: "clamp(72px, 10vw, 128px)"
  grid-gap: "16px"
  card-pad: "18px"
  max-w: "1160px"
components:
  button-primary:
    backgroundColor: "{colors.green}"
    textColor: "{colors.card}"
    rounded: "{rounded.sm}"
    padding: "12px 22px"
    height: "48px"
  button-primary-hover:
    backgroundColor: "{colors.green-dark}"
  button-quiet:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.sm}"
    padding: "12px 22px"
    height: "48px"
  button-quiet-hover:
    backgroundColor: "{colors.paper-deep}"
  stock-card:
    backgroundColor: "{colors.card}"
    textColor: "{colors.ink}"
    rounded: "{rounded.md}"
    padding: "18px"
  band-now:
    backgroundColor: "{colors.red-tint}"
    textColor: "{colors.red}"
    typography: "{typography.label}"
    padding: "10px 16px"
  band-soon:
    backgroundColor: "{colors.ochre-tint}"
    textColor: "{colors.ochre}"
    typography: "{typography.label}"
    padding: "10px 16px"
  band-ok:
    backgroundColor: "{colors.green-tint}"
    textColor: "{colors.green}"
    typography: "{typography.label}"
    padding: "10px 16px"
  band-neutral:
    backgroundColor: "{colors.paper-deep}"
    textColor: "{colors.ink-2}"
    typography: "{typography.label}"
    padding: "10px 16px"
  chip-confidence-high:
    backgroundColor: "{colors.ink}"
    textColor: "{colors.card}"
    rounded: "{rounded.pill}"
    padding: "2px 9px"
  chip-confidence-medium:
    textColor: "{colors.ink-2}"
    rounded: "{rounded.pill}"
    padding: "2px 9px"
---

# Design System: Reorder Radar

## Overview

**Creative North Star: "The Stock Card Drawer"**

Every product is an index card in a drawer: white card stock on warm paper,
a coloured status band along the top, ruled rows underneath, and the working
written out beside the answer. The site sells by showing the cards, not by
describing them. The hero is a dealt row of four ranked cards; the home page's
second act takes one card apart line by line with leader-line captions; the
scope and pricing sections reuse the same card so the whole site reads as one
drawer.

The register is a careful shopkeeper's ledger, not a SaaS dashboard: light
paper ground, deep ink navy type, one grotesk family, colour spent only on
status. Trust comes from arithmetic on the page and labelled example data,
never from glow, gradients or big claims. The world explicitly replaces the
earlier dark-navy and neon-green template and refuses the bare
headline-over-screenshot page.

**Key Characteristics:**

- Warm paper ground (`paper`) with white card stock and fine warm-grey rules.
- Status lives in a full-width band across each card's top edge: red now,
  ochre soon, green covered, paper-deep neutral.
- Ruled ledger rows (key left, bold value right) inside every card.
- Leader-line captions that name what each field means and how it is worked
  out.
- Confidence shown as ink weight: solid ink chip for high, hairline outline
  for medium.
- One family, Schibsted Grotesk, self-hosted, heavy weights for figures.

## Colors

A warm paper-and-ink neutral set carries everything; three stamp colours
appear only where they mean a stock status, and green doubles as the single
action colour.

### Primary

- **Ledger Green** (#1d6b47): the install button, links, the "Covered"
  band, a full meter and zero-risk figures. **Ledger Green Deep** (#155537)
  is its hover only.

### Status

- **Stamp Red** (#b23a26): "Order now" band, days-left and order-by values
  that are already late, the total profit at risk, and the final row of the
  worked example. Tint **Red Wash** (#fbe9e4) backs those bands and rows.
- **Ochre** (#8a5a06): "Order soon" band text. **Ochre Mark** (#d39a2a) is a
  non-text fill only (the soon meter, the focus outline); never set text in
  it. **Ochre Wash** (#fbf0d9) backs the soon band.
- **Green Wash** (#e5f1ea) backs the covered band.

### Neutral

- **Paper** (#fbfaf7): page ground and the translucent sticky nav.
- **Paper Deep** (#f3f0e8): neutral bands, table heads, meter tracks, the
  formula panel, inline code.
- **Card Stock** (#ffffff): every card, callout, table wrapper and figure.
- **Rule** (#e6e1d6): card borders, ledger rules, section dividers.
- **Rule Strong** (#cfc7b6): quiet-button borders, the deck's top rule,
  dashed leader lines and the dashed "Example store" tag.
- **Ink** (#1c2430): headings, values, the high-confidence chip.
- **Ink 2** (#444d5a): body copy in secondary roles, ledger keys, ledes.
- **Muted** (#646b76): notes, SKUs, ranks, footers, crumbs.

### Named Rules

**The Colour Means Status Rule.** Red, ochre and green appear only on a
band, meter, value or figure that states a stock status (green also marks the
one action); headings, section grounds and decoration stay paper and ink.

**The No Dark Ground Rule.** No section or page sits on a dark fill; ink is
for type and the high-confidence chip only.

## Typography

**Display, Body and Label Font:** Schibsted Grotesk (variable, 400–900,
self-hosted woff2 in `assets/fonts/`), falling back to `ui-sans-serif,
system-ui, -apple-system, "Segoe UI", sans-serif`. A newsprint grotesk with
enough weight range to make figures shout and ledger keys whisper in one
family.

### Hierarchy

- **Display** (750, clamp 2.5–4.25rem, 1.08, -0.035em): the one `h1` per
  page; the home hero caps at 13ch, article pages at 18–20ch.
- **Headline** (750, clamp 1.85–2.75rem, 1.08, -0.025em): section `h2`s;
  article `h2`s step down to clamp 1.5–1.875rem with a rule above.
- **Title** (750, 1.25rem, -0.015em): `h3`; card titles sit at 1.0625rem /
  700.
- **Figure** (800, 2.125rem, 1.1, -0.03em): profit at risk on a card;
  prices push to 2.75rem / 800 / -0.035em, the worked total to 1.75rem.
- **Lede** (400, 1.1875rem, 1.6): section-head and page-head paragraphs,
  max 62ch on articles, 44ch beside the hero.
- **Body** (400, 1.0625rem, 1.6): running text; article measure 72ch.
- **Label** (700, 0.8125rem, +0.02em): band text and risk labels; notes and
  meta run 0.875rem in `muted`.

All headings use `text-wrap: balance`, paragraphs `text-wrap: pretty`.

## Layout

A single 1160px container with a fluid gutter (clamp 20–40px). Home sections
pad clamp 72–128px vertically and are divided by a 1px `line` rule; section
heads cap at 720px. Card grids use a 16px gap: the hero deck runs four
columns, two below 1020px, and becomes a horizontal snap-scroll at 82% card
width below 620px. Scope and pricing run three columns, collapsing to one
(max 560px) below 1020px. The worked example is a two-column grid (400px
card column, captions beside it) that stacks below 860px.

Inner pages (FAQ, guides, Stocky comparison, privacy, terms) share the
`main.legal` article shell: one column at 72ch plus gutters, h2s separated by
a top rule. The nav is sticky at 68px with a blurred paper backdrop; at 760px
the secondary links hide and only FAQ plus Install remain.

## Elevation & Depth

Mostly flat paper with one ambient lift for card stock, so cards read as
objects resting on a desk rather than floating panels.

**Shadow Vocabulary:**

- `card` (`0 1px 2px rgba(28,36,48,.05), 0 8px 24px rgba(28,36,48,.06)`):
  stock cards, shots, callouts, CTA boxes, guide list items.
- `card-featured` (`0 1px 2px rgba(28,36,48,.05), 0 14px 36px
  rgba(29,107,71,.12)`): the featured Growth plan only, with a
  `#b7d3c3` border.
- `button` (`inset 0 1px 0 rgba(255,255,255,.12), 0 2px 6px
  rgba(29,107,71,.22)`), rising to `0 6px 14px` and a 1px lift on hover.

**The Resting Card Rule.** Shadows stay soft, ink-tinted and low; no hard
offset shadows and no coloured glows.

## Shapes

Gently rounded card stock (12px) and slightly tighter controls (8px: buttons,
blockquotes, pre). Pills (999px) are reserved for chips and the example-data
tag. Every card clips its content (`overflow: hidden`) so the status band
follows the corner. Borders are always 1px; dashed strokes mean "annotation"
(leader lines, the example-data tag) and never frame content.

## Components

### Buttons

Solid and plain, like a stamped green tab. **Primary** is Ledger Green,
white 650-weight text, 48px tall, 12px × 22px padding, with an optional
18px right-arrow SVG; hover deepens to Ledger Green Deep and lifts 1px.
**Quiet** is Card Stock with a Rule Strong border and ink text, used for
secondary plan buttons and the Stocky link; hover turns Paper Deep with an
Ink 2 border. **Small** (40px, 8px × 16px, 0.9375rem) is the nav Install.
Every install link keeps its `utm_*` and `data-umami-event`.

### Stock card (signature)

The world's one component. Card Stock, 1px Rule border, 12px radius, resting
shadow. Anatomy top to bottom: status band (label text with a currentColor
8px dot, rank `#n` right-aligned in muted); body (18px padding) with title,
SKU line, "Profit at risk" label over the figure; ruled ledger rows (9px
vertical padding, Rule top border, key in Ink 2, value 700 right-aligned,
late values in Stamp Red); a 6px days-left meter on a Paper Deep track,
filled red, ochre-mark or green by status; a second ledger for reorder,
order-by and confidence. The same card, with a neutral band and a check or
dash list, carries scope and pricing.

### Confidence chip

Pill, 0.75rem / 700. High is solid Ink with white text; medium is a 1px Ink 2
outline with Ink 2 text. Low is not yet shown on the site.

### Worked-example rows with leader captions

Each row pairs a ledger cell (Card Stock, Rule side borders) with a caption
to its right, joined by a 48px dashed Rule Strong leader ending in a 7px Ink 2
dot. Captions explain the source or arithmetic, with the sum itself in bold
ink. The final row is washed red and carries the 1.75rem red total. Below
860px captions drop under their cell inside the card on Paper Deep.

### Navigation

Sticky 68px bar on 92% Paper with backdrop blur and a bottom Rule. Logo
(30px app icon, 750-weight wordmark) left; text links in Ink 2 at 550 weight,
underlined on hover or `aria-current`; the small primary button last.

### Article shell, callouts and tables

`main.legal` pages use Card Stock callouts and CTA boxes (12px radius, resting
shadow), tables in a bordered `table-wrap` with Paper Deep header cells, and
inline code as a bordered Paper Deep lozenge in the body font.

## Do's and Don'ts

### Do:

- **Do** show the working: every figure on a card or in copy should have its
  inputs visible nearby, as ledger rows or a leader caption.
- **Do** label demo numbers as example data (the dashed "Example store" tag
  and a muted note) wherever cards or screenshots show figures.
- **Do** reuse the stock card (band, body, ledger) for any new grouped
  content before inventing a new container.
- **Do** keep status colour on bands, meters and values: Stamp Red
  (#b23a26) now, Ochre (#8a5a06) soon, Ledger Green (#1d6b47) covered.
- **Do** set body text in Ink 2 (#444d5a) or Ink (#1c2430) on Paper
  (#fbfaf7) or Card Stock (#ffffff).
- **Do** use dashed Rule Strong (#cfc7b6) strokes only for annotation.

### Don't:

- **Don't** put any section on a dark ground or add gradients, neon or
  glow; the old dark-navy and neon-green template is retired.
- **Don't** use Ochre Mark (#d39a2a) for text.
- **Don't** add kickers or eyebrow labels above headings; section heads are
  a heading and an optional lede.
- **Don't** add hard offset shadows; the only lift is the soft resting
  shadow.
- **Don't** introduce a second typeface or a system display face; Schibsted
  Grotesk carries every role.
- **Don't** show reviews, install counts, logos or market statistics that
  the product does not have.
