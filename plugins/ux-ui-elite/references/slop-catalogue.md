# AI slop catalogue

Source: R4 skills and slop research, section 5 (147 tells across 11 groups, with detection rules, confidence, why it reads as slop and the elite alternative). The live rules in `scripts/slop_scan.py` implement the most reliable of these. Tells marked DOM or computed need the rendered page (`page_audit.py`) or a human look.

Second-generation slop: several popular design skills now prescribe pill badges, glass navs, fade-up on everything, hover-scale cards and Geist or Satoshi by default. Treat those 'premium defaults' as tells too. This list is versioned: add new defaults as they appear.

## 5. AI slop catalogue

### 5.0 How to use this catalogue

- **ID scheme.** L = layout, C = colour and surface, T = type, K = components and chrome, I = imagery and icons, W = words, M = motion, D = detail and states, P = product/dashboard, X = code and provenance fingerprints.
- **Confidence (how diagnostic the tell is on its own):**
  - **H:** strongly diagnostic even alone.
  - **M:** diagnostic in combination.
  - **L:** weak alone. Count it only with co-occurrence.
- **Scoring suggestion for a linter:**
  - H = 3, M = 2, L = 1 points.
  - Per viewport-sized section: 0–2 is clean, 3–5 is generic, 6+ is slop.
  - A page verdict is the worst section, plus the page-level rules (L06, W-series density, X-series).
  - Suppress a rule when the brief explicitly asked for that look. The brief wins; say the trade-off once.
  - Apply register permissions (OPERATE surfaces may use Inter and system fonts, and dense card-free tables).
- **Regex notation:**
  - Patterns are JS-flavoured and run against class strings (`class="..."`/`className="..."`), CSS text, or visible text as noted.
  - `CLS` means "within the same class attribute value", implemented as `[^"'\`]*`.
  - Where a DOM or computed-style heuristic is better, it is given instead.
  - Regexes are starting points and must be calibrated on a corpus (gap 3).

### 5.1 Layout and structure

**L01 Centred hero stack in a full-viewport box.** (H)
- *Detect:*
  - Visual: eyebrow, H1, lede and CTAs all share one vertical centre axis inside a box about 100vh tall.
  - Regex: `/\b(min-h-screen|h-screen|min-h-\[100d?vh\])\b[^"'`]*\b(items-center|justify-center|text-center)\b/`
  - DOM: the first `section`/`header` has height ≥ 0.9 × viewport, and at least 3 of its text children compute to `text-align:center` with `|centerX - viewportCenterX| < 8px`.
- *Why:* the zero-decision composition, the first thing every generator emits.
- *Elite:* the hero is the height of its content. Bias the alignment left or right and centre at most two elements. Open with the most characteristic artefact of the subject: product, photo, live demo or number.

**L02 Hero → 3 features → testimonials → pricing → CTA → footer.** (H)
- *Detect:*
  - Visual: section order matches the template.
  - DOM: section headings in order match `/features?|why|benefits/`, `/testimonials?|what (our )?customers/`, `/pricing|plans/`, `/ready to|get started/`.
  - Count matches ≥ 4.
- *Why:* the template macrostructure. The page could belong to anyone.
- *Elite:* pick a macrostructure from the content: a long document, a stat-led argument, a catalogue, a workbench, a manifesto, a single demo. Persist it and vary it across projects (hallmark).

**L03 The 3-equal-column feature grid.** (H)
- *Detect:*
  - Regex: `/\b(md|lg):grid-cols-3\b/` on a parent whose 3–6 children each contain `svg|img` + `h3` + `p`.
  - Computed: equal widths ±2px and equal heights.
- *Why:* the single most recognised AI layout. Unequal content gets equal boxes.
- *Elite:* size by importance. Use a lead feature plus a list, a 2-column zig-zag only if the content alternates, a spec table, or plain typographic rhythm with no boxes.

**L04 Bento grid by default.** (M)
- *Detect:*
  - Regex: `/\b(col-span-2|row-span-2)\b/` inside a `grid-cols-3|grid-cols-4` features section.
  - Or the class or component name contains `bento`.
  - Or holes in the grid (cells with no child, computed via `grid-auto-flow` gaps).
- *Why:* the 2024–26 "premium" default (Apple Control Center by way of Vercel and Linear). Now as generic as the 3-card grid.
- *Elite:* use a bento only when the content really is heterogeneous tiles of comparable importance. Otherwise use a sequence or a document.

**L05 Identical section rhythm.** (M)
- *Detect:*
  - Regex: every `section` carries the same `py-(16|20|24|32)` value. Count distinct section paddings = 1 with section count ≥ 4.
  - Computed: the standard deviation of section heights / mean < 0.15.
  - No rules, colour shifts or ornaments between sections.
- *Why:* monotony. Nothing tells the reader where the argument turns.
- *Elite:* vary density and spacing by role. Use a structural device (rule, colour field, full-bleed image, change of measure) at real transitions.

**L06 Section header kit repeated.** (H)
- *Detect:*
  - The pattern `eyebrow + centred H2 + muted subtitle max-w-2xl mx-auto` appears ≥ 3 times.
  - Regex: `/\bmax-w-(2xl|3xl)\b[^"'`]*\bmx-auto\b[^"'`]*\btext-center\b/` count ≥ 3, plus `text-muted-foreground|text-gray-(500|600)` subtitles.
- *Why:* every section announces itself with the same three-line preamble.
- *Elite:* let headings state what the section is or does. Drop the subtitle where the heading suffices. Vary heading placement.

**L07 Uniform zig-zag image/text rows.** (M)
- *Detect:* ≥ 3 consecutive two-column rows alternating `md:flex-row` / `md:flex-row-reverse` (or `order-` swaps) with the same image aspect ratio.
- *Why:* mechanical alternation that pretends to be rhythm.
- *Elite:* break the pattern with a full-bleed moment, a different measure, or by merging two rows into one comparative view.

**L08 Everything in containers ("prison of boxes").** (M)
- *Detect:*
  - DOM: depth of nested bordered or shadowed elements ≥ 3.
  - The proportion of text blocks wrapped in a bordered or shadowed box > 70%.
- *Why:* boxing is the lazy grouping device. Nesting doubles the laziness.
- *Elite:* group with proximity, alignment and type. One containment layer at most.

**L09 Nested cards.** (H)
- *Detect:* DOM: an element with (border or shadow) and radius > 0 contains a descendant with (border or shadow) and radius > 0, both with a non-transparent background.
- *Why:* always wrong (impeccable, gstack).
- *Elite:* remove the outer container. Use a background tint or a divider for the inner grouping.

**L10 Max-width boilerplate container on every section.** (L)
- *Detect:* `/\bmax-w-7xl\s+mx-auto\s+px-4\s+sm:px-6\s+lg:px-8\b/` (the exact Tailwind UI string) on every section.
- *Why:* copied scaffold. Also, nothing ever breaks the column.
- *Elite:* define grid tokens. Let some content go full-bleed and some go narrow (measure), on purpose.

**L11 Hero split: headline left, screenshot right, two buttons.** (M)
- *Detect:* the first section has 2 columns, the left one with h1 + p + 2 buttons, the right one with an img or mockup in a rounded shadowed frame.
- *Why:* the second most common generator hero.
- *Elite:* show the product doing the job at real size, or lead with the one fact only this product has.

**L12 Symmetric vertical padding and a floating hero.** (L)
- *Detect:* computed `padding-top == padding-bottom` on the hero, or a top-heavy hero. Hallmark rule: bottom padding should be ≥ 1.3× top.
- *Why:* optically the block floats instead of sitting into the page.
- *Elite:* make the bottom padding heavier, and lead the eye into the next section.

**L13 Off-canvas horizontal scroll or overflow.** (M)
- *Detect:* rendered: `document.documentElement.scrollWidth > innerWidth` at any width from 320 to 1920. Or a `<main className="overflow-x-hidden">` band-aid.
- *Why:* careless decorative elements and animations. The `overflow-x-hidden` band-aid is itself a tell (gpt-taste prescribes it).
- *Elite:* constrain decorative elements. Use `overflow-x: clip` only where intended, and `minmax(0,1fr)` tracks.

**L14 Dashboard shell = sidebar + header + card mosaic.** (M, OPERATE)
- *Detect:* a left `aside` with 6–10 icon+label links, a top bar with search and avatar, and a main area of `grid-cols-4` KPI cards then `grid-cols-2` charts then a "Recent activity" table.
- *Why:* the admin-template skeleton, regardless of the task.
- *Elite:* design around the primary job and object. One primary workspace, secondary context in a panel, density where it pays.

### 5.2 Colour and surface

**C01 Purple/violet/indigo to blue/pink gradients.** (H)
- *Detect:*
  - Tailwind: `/\bbg-(gradient|linear)-to-(r|l|t|b|tr|tl|br|bl)\b[^"'`]*\bfrom-(purple|violet|indigo|fuchsia)-\d{2,3}\b[^"'`]*\bto-(blue|indigo|purple|pink|cyan|sky|violet|fuchsia)-\d{2,3}\b/`
  - CSS: `/linear-gradient\([^)]*#(8b5cf6|7c3aed|6d28d9|a855f7|9333ea|6366f1|4f46e5|ec4899|d946ef)[^)]*\)/i`
  - OKLCH: hue 270–320 with chroma > 0.15 as a gradient stop.
- *Why:* the single most recognised AI aesthetic, seeded by Tailwind docs and training data.
- *Elite:* derive one anchor hue from the brand or subject. If you use a gradient, it is a lighting effect inside one hue family, not a two-hue rainbow.

**C02 indigo-500/600 as the primary.** (M)
- *Detect:* `/\b(bg|text|border|ring|from|to|fill|stroke)-indigo-(500|600)\b/` count ≥ 3, or `#6366f1`/`#4f46e5` used as `--primary`.
- *Why:* the Tailwind default accent. It reads as "nobody chose a colour".
- *Elite:* choose the hue from brand provenance and record why.

**C03 Gradient text headline.** (H)
- *Detect:*
  - Tailwind: `/\b(bg-clip-text\b[^"'`]*\btext-transparent|text-transparent\b[^"'`]*\bbg-clip-text)\b/`
  - CSS: `background-clip:\s*text` together with `-webkit-text-fill-color:\s*transparent` or `color:\s*transparent`.
- *Why:* decorative emphasis with no meaning. A top-3 tell (all sources).
- *Elite:* solid ink. Emphasis comes from size, weight, placement or real content.

**C04 Animated or shimmering gradient text.** (H)
- *Detect:* `/\bbg-\[length:(200|300)%/` or `animate-(gradient|shimmer|text-shimmer)`, or `background-size:\s*(200|300)%` plus a keyframe on background-position.
- *Why:* the "AI" component-library effect (Magic UI `AnimatedGradientText`).
- *Elite:* remove it.

**C05 Neon glow / zero-offset coloured shadow on dark.** (H)
- *Detect:*
  - Tailwind: `/\bshadow-\[0_0_\d+px_[^\]]*\]/`, `/\bshadow-(purple|violet|indigo|cyan|blue|fuchsia|emerald)-\d{3}\/\d+/`, `/\bdrop-shadow-\[0_0_/`
  - CSS: `/box-shadow:\s*0(px)?\s+0(px)?\s+\d+px(\s+\d+px)?\s+(rgba?\((?![^)]*0,\s*0,\s*0)|#(?!000))/i` (a zero-offset, non-black shadow)
  - Also `text-shadow: 0 0 Npx <colour>`.
- *Why:* "look two" (near-black plus neon). Depth has an offset; a halo is decoration.
- *Elite:* on dark, convey elevation by surface lightness steps. If you need shadow, keep it tight, dark and offset.

**C06 Radial halo / spotlight behind the hero.** (H)
- *Detect:*
  - `/radial-gradient\(/` on the first section or its pseudo-elements.
  - `/\bbg-\[radial-gradient/`
  - A Spotlight, Lamp or Aurora component import.
- *Why:* "look two" again. It fills an empty composition with light.
- *Elite:* fill the hero with content or a real asset. Use texture only if it comes from the brand.

**C07 Floating blurred orbs / aurora blobs.** (H)
- *Detect:*
  - `/\babsolute\b[^"'`]*\brounded-full\b[^"'`]*\bblur-(2xl|3xl|\[\d{2,3}px\])\b/`, or the same with `opacity-(20|30|40|50)` and `bg-(purple|pink|blue|cyan|violet)-`.
  - CSS `filter: blur(>=40px)` on an absolutely positioned circle.
  - Mesh-gradient keyframes over the whole page.
- *Why:* the 2022–23 generated-design default. It implies "something needed to be here".
- *Elite:* cut them. The hero needs a typographic or photographic anchor, not depth.

**C08 Glassmorphism everywhere.** (H when the count is ≥ 3)
- *Detect:*
  - `/\bbackdrop-blur(-(sm|md|lg|xl|2xl|3xl))?\b/` count ≥ 3, or on non-fixed, non-overlay elements.
  - Paired `bg-white\/(5|10|20)` + `border-white\/(10|20)`.
  - CSS `backdrop-filter: blur` on cards in normal flow.
- *Why:* decoration masquerading as depth. Also a performance cost.
- *Elite:* one translucent layer where content really scrolls beneath it (sticky chrome, sheets).

**C09 Glass pill nav floating at the top.** (M, a 2026 tell)
- *Detect:* `/\bfixed\b[^"'`]*\btop-(4|6)\b[^"'`]*\b(left-1\/2|inset-x-0|mx-auto)\b[^"'`]*\brounded-full\b[^"'`]*\bbackdrop-blur/` (any order; test each token).
- *Why:* prescribed by the taste family. Now everywhere.
- *Elite:* a nav that matches the genre: masthead, edge-aligned minimal, side rail, command pill. (hallmark N1–N13)

**C10 Cream background + high-contrast serif + terracotta accent.** (M, H if all three)
- *Detect:*
  - Background OKLCH L 0.93–0.97, C 0.01–0.03, H 70–95 (about `#F4F1EA`, `#FAF7F2`, `#F5F0E8`).
  - Accent hue 30–45 with C > 0.1 (about `#D97757`, `#C96442`, `#CC785C`).
  - Display serif from the reflex list.
- *Why:* "look one", and Anthropic's own palette. On a user's brief it reads as a default.
- *Elite:* use it only when the brief asks for it. Otherwise derive from the subject.

**C11 Near-black + one acid accent + mono labels.** (M)
- *Detect:* background L < 0.15, a single accent with C > 0.2 and hue in the lime/green (120–150) or vermilion (25–40) range, and a mono font on labels.
- *Why:* "look two" without the glow. The dev-tool costume.
- *Elite:* choose dark or light from the use scene, and an accent from the brand.

**C12 Tinted near-black as fake black everywhere.** (L)
- *Detect:* `#0B0B0B|#0A0A0A|#111111?|#050505|zinc-950|neutral-950` as both background and text.
- *Why:* the taste-skill fix for "no pure black" became its own default.
- *Elite:* black is a brand decision. Tint it toward the anchor hue and record why.

**C13 Pure #000 / #fff and zero-chroma greys.** (L)
- *Detect:* `/#(000|000000|fff|ffffff)\b/i` as a background, or `oklch\([\d.]+ 0 /`, or the `gray-` palette with no tint.
- *Why:* flat and synthetic. Low effort.
- *Elite:* tinted neutrals (chroma 0.005–0.01 toward the anchor), unless you are deliberately in the modern-minimal paper school.

**C14 Category-reflex palette.** (M)
- *Detect:* map the declared domain to its expected palette and flag a match:

  | Domain | Expected palette |
  |---|---|
  | fintech | navy + gold, or blue |
  | health | white + teal |
  | crypto | neon on black |
  | eco | green |
  | AI | purple |
  | security | dark + green |
  | kids | primaries |

  Flag when the anchor hue is within ±20° of the reflex and the theme matches.
- *Why:* training-data reflex (impeccable).
- *Elite:* write the scene sentence and pick the strategy from it. If you keep the category colour, do it on purpose and differentiate on another axis.

**C15 Grid-paper / dot-pattern / stripe backgrounds.** (M)
- *Detect:*
  - `/linear-gradient\(to (right|bottom),[^)]*1px[^)]*\)/` with `background-size:\s*\d+px\s+\d+px`.
  - `/\bbg-\[linear-gradient\(to_right/`
  - `bg-grid`, `bg-dot` utilities, or `GridPattern`, `DotPattern` or `BackgroundBeams` imports.
  - `repeating-linear-gradient` stripes.
- *Why:* the "codex grid background" (impeccable). Engineering texture as costume.
- *Elite:* texture only from a brand asset or a material reference, at very low contrast, and not on every page.

**C16 Grey text on coloured backgrounds; low-contrast muted text.** (M)
- *Detect:* computed contrast below 4.5:1 for body, or `text-(gray|zinc|slate)-(400|500)` on `bg-(gray|zinc|slate)-(800|900|950)`, or grey text on a saturated fill.
- *Why:* default muted tokens applied without checking. `zinc-400` on `zinc-900` is a noted tell.
- *Elite:* tint secondary text from the background hue (Refactoring UI). Verify APCA/WCAG against the computed background.

**C17 Multiple accents / rainbow feature icons.** (M)
- *Detect:* icon tiles each in a different `bg-{hue}-100 text-{hue}-600` pair (≥ 3 distinct hues in sibling tiles).
- *Why:* colour as decoration, not meaning.
- *Elite:* one accent. Semantic colours only for state.

**C18 Shadow on everything / one generic shadow.** (M)
- *Detect:* `shadow-(sm|md|lg|xl|2xl)` on ≥ 60% of block elements, or the same `rgba(0,0,0,0.1)` shadow on every card.
- *Why:* the SaaS-card kit (Anthropic look 4).
- *Elite:* reserve shadows for real elevation (popovers, sheets). Use a shadow scale tinted to the background.

**C19 Hairline border + wide diffuse shadow on every card.** (M)
- *Detect:* `/\bborder\b[^"'`]*\bborder-(gray|slate|zinc|neutral)-(100|200)\b[^"'`]*\bshadow-(lg|xl|2xl|\[0_\d+px_\d{2,}px)/`
- *Why:* the "gpt-thin-border-wide-shadow" (impeccable).
- *Elite:* pick one of border or shadow, by the meaning of the surface.

**C20 Random dark section in a light page.** (L)
- *Detect:* exactly one section whose background L < 0.3 inside a page whose other sections are at L > 0.9, with no structural reason (CTA band).
- *Why:* copy-pasted block energy. Usually "Ready to get started?".
- *Elite:* commit to a theme. Use a colour field change that comes from the palette strategy.

**C21 Gradient border cards.** (M)
- *Detect:* `/\bbg-gradient-to-\w+\b[^"'`]*\bp-(px|\[1px\]|\[2px\]|0\.5)\b/` wrapping an inner rounded box, or `BorderBeam`/`ShineBorder` imports.
- *Why:* component-library flourish.
- *Elite:* remove it. A hairline in a palette colour if a boundary is needed.

### 5.3 Typography

**T01 Inter (or Roboto, Open Sans, Poppins, Lato, Montserrat) as the only family.** (M, L on OPERATE)
- *Detect:*
  - `/font-family:[^;]*\b(Inter|Roboto|Open Sans|Poppins|Lato|Montserrat|Arial|Helvetica)\b/`
  - `next/font/google` importing `Inter`
  - `fonts.googleapis.com/css2?family=Inter`
  - Tailwind `font-sans` with no config override.
  - One family for both display and body.
- *Why:* nobody chose type. Permitted for product UI (impeccable) but not as a brand voice.
- *Elite:* a typeface chosen by voice words and provenance. A deliberate single family is fine if its personality carries.

**T02 Reflex "premium" fonts.** (M, 2026)
- *Detect:* display font in `{Geist, Satoshi, Outfit, Cabinet Grotesk, Clash Display, Plus Jakarta Sans, Space Grotesk, General Sans, Instrument Serif, Fraunces, Playfair Display, DM Serif Display, Newsreader, Cormorant}`.
- *Why:* the taste-skill and anti-slop recommendations became the new monoculture.
- *Elite:* run the reflex-reject procedure. The fit must be argued in words tied to the brief.

**T03 Single italic or coloured word in the headline.** (H)
- *Detect:* `h1, h2` containing exactly one `em|i|span` child with `font-style:italic`, a different colour, or a gradient, covering 1–3 words. Regex on JSX: `/<h[12][^>]*>[^<]{3,}<(em|i|span)[^>]*>[^<]{2,30}<\/(em|i|span)>/`
- *Why:* "trying to look editorial" (Anthropic, hallmark).
- *Elite:* emphasis by structure, or none. If emphasis carries meaning, make it obvious and consistent.

**T04 Tracked all-caps eyebrow above headings.** (H if ≥ 2)
- *Detect:* `/\buppercase\b[^"'`]*\btracking-(wide|wider|widest|\[0?\.\d+em\])\b[^"'`]*\btext-(xs|sm|\[1[0-2]px\])\b/` immediately preceding an `h1`/`h2`, count ≥ 2.
- *Why:* template chrome. It erases hierarchy rather than adding it.
- *Elite:* off by default. Use it only for real ordinal or category metadata.

**T05 Numbered section labels 01 / 02 / 03 for non-sequences.** (H)
- *Detect:* text `/^\s*(0[1-9]|[1-9])\s*([\/·—.-]|\s{2,})\s*[A-Z]/` in small text before headings, ≥ 3 occurrences, where the sections are not steps.
- *Why:* fake editorial structure (Anthropic: numbering only if the content is a sequence).
- *Elite:* number real sequences only.

**T06 `A · B · C` meta strings and `WORD — fragment` labels.** (M)
- *Detect:* text `/\b\w+\s·\s\w+\s·\s\w+/` in small type, or `/^[A-Z]{3,}\s—\s/`.
- *Why:* template chrome (Anthropic look 5).
- *Elite:* write a real sentence, or nothing.

**T07 Mono as "technical" costume.** (M)
- *Detect:* `font-mono` on labels, eyebrows or badges where the content is not code or data: `/\bfont-mono\b[^"'`]*\b(uppercase|text-xs)\b/`. Bracket-framed labels `[ SYSTEM ]`, `// features`, `<Section/>`.
- *Why:* costume for "developer-ish".
- *Elite:* mono for code, keys and tabular data only.

**T08 Oversized boilerplate H1.** (M)
- *Detect:* `/\btext-(5xl|6xl)\b[^"'`]*\b(md|sm|lg):text-(6xl|7xl|8xl)\b[^"'`]*\bfont-(bold|extrabold)\b[^"'`]*\btracking-tight(er)?\b/`, or a display above 6rem on a non-poster page, or an H1 over 3 lines on desktop.
- *Why:* scale substituting for hierarchy. The H1 often wraps 4–6 lines in a narrow container.
- *Elite:* size from the type scale and the measure. 2–3 lines. Hierarchy from weight, position and contrast.

**T09 Flat hierarchy / no scale.** (M)
- *Detect:* computed font sizes of sequential heading levels with a ratio below 1.2, or more than 8 distinct font sizes on a page, or sizes off any modular scale.
- *Why:* nobody defined a scale.
- *Elite:* a defined modular scale (at least a 1.25 step) with named roles.

**T10 Too many weights.** (L)
- *Detect:* distinct `font-(thin|extralight|light|normal|medium|semibold|bold|extrabold|black)` count ≥ 5, or weights below 400 for body.
- *Why:* weight used randomly instead of systematically.
- *Elite:* 2–3 weights, each with a role.

**T11 Wide letter-spacing on body or lowercase.** (L)
- *Detect:* `tracking-(wide|wider|widest)` or `letter-spacing > 0.02em` on text ≥ 16px or on lowercase.
- *Why:* misapplied label styling.
- *Elite:* tracking specific to size: negative at display, about 0 for body, slightly positive only on small caps.

**T12 Extreme negative tracking on large type.** (L)
- *Detect:* `tracking-tighter` with letter-spacing below -0.05em, or glyph collisions.
- *Why:* "tight = premium" overcorrection.
- *Elite:* about -0.01 to -0.03em, tuned per face and size.

**T13 Orphans and ragged headings.** (L)
- *Detect:* computed `text-wrap` not `balance` on h1–h3, and the last line of the heading is a single word.
- *Why:* nobody looked at the render.
- *Elite:* `text-wrap: balance` on headings, `pretty` on paragraphs, plus a manual check.

**T14 Measure too long or too short.** (M)
- *Detect:* computed paragraph width in `ch` above 80 or below 40 for body copy, or no `max-w-prose|max-w-\[\d+ch\]`.
- *Why:* basic reading comfort ignored.
- *Elite:* 45–75ch. Serif body slightly longer, with more leading.

**T15 Title Case On Every Header and button.** (L)
- *Detect:* headings and button labels where more than 80% of words of 4+ letters are capitalised.
- *Why:* default generator casing.
- *Elite:* sentence case, consistently (or a deliberate house style).

**T16 Straight quotes, `...`, hyphen instead of en dash.** (L)
- *Detect:* text matching `/"[^"]+"|'\w|\.\.\.|\d+\s?-\s?\d+/` in visible copy.
- *Why:* no typographic care (Vercel).
- *Elite:* curly quotes, `…`, `–` for ranges, `&nbsp;` before units.

**T17 Proportional figures in data.** (M, OPERATE)
- *Detect:* tables, prices or metrics without `tabular-nums` / `font-variant-numeric: tabular-nums`, and numeric columns not right-aligned.
- *Why:* digits jitter and columns don't align.
- *Elite:* `tabular-nums` everywhere numbers stack. Right-align numeric columns.

**T18 Display font used in UI labels and buttons.** (M, OPERATE)
- *Detect:* the display family is applied to `button, label, th, input`.
- *Why:* brand register leaking into product UI (impeccable).
- *Elite:* display for display, a UI face for controls.

### 5.4 Components and chrome

**K01 Pill badge above the hero headline ("New ✨", "Introducing v2", "Now in beta").** (H)
- *Detect:*
  - A `rounded-full` element with `px-3|px-4`, `py-1|py-0.5`, `text-xs|text-sm` and `border` that precedes the `h1`.
  - Text `/\b(new|introducing|announcing|now (in beta|available|live)|v\d|backed by)\b|✨|🎉|🚀/i`.
  - Often with `ArrowRight|ChevronRight`.
- *Why:* the single most templated hero element.
- *Elite:* cut it. A real announcement goes in a dismissible bar, or in the headline itself.

**K02 Icon in a rounded tinted square above every feature heading.** (H)
- *Detect:* `/\b(h|w|size)-(8|10|12|14)\b[^"'`]*\brounded-(md|lg|xl|2xl|full)\b[^"'`]*\bbg-[a-z]+-(50|100|500\/10|500\/20|primary\/10)\b/` containing an `svg`, repeated ≥ 3 times.
- *Why:* the starter-template look (impeccable `icon-tile-stack`).
- *Elite:* drop the tile. Put the icon inline with the heading at text size, or remove it.

**K03 Coloured side-stripe on rounded cards / callouts.** (H)
- *Detect:* `/\bborder-l-(2|4|8|\[\d+px\])\b/` (or `border-r-`) with `border-[a-z]+-(400|500|600)` and `rounded-`. CSS: `/border-(left|inline-start):\s*([2-9]|\d{2,})px\s+solid/`
- *Why:* 2018-SaaS-AI. "Never intentional" (impeccable).
- *Elite:* a full hairline, a background tint, a leading icon or label, or nothing.

**K04 Fake logo strip ("Trusted by…").** (H if the logos are placeholders)
- *Detect:*
  - Text `/trusted by|used by|loved by|backed by|as seen (in|on)|join(ed)? (\d|thousands)/i` next to a row of `grayscale opacity-(40|50|60)` images or SVG text marks.
  - Logo names in `{Acme, Globex, Umbrella, Initech, Stark, Wayne, Hooli, Vandelay, Pied Piper}`.
  - Or generic SVG wordmarks.
  - Plus `animate-(marquee|scroll|infinite-scroll)` = marquee.
- *Why:* fabricated social proof. The marquee is a separate impeccable rule.
- *Elite:* real customers with permission, shown still, or cut it.

**K05 Fake testimonial cards.** (H)
- *Detect:*
  - Five-star rows: `/(★\s*){5}|(<Star\b[^>]*\/>\s*){5}|fill-yellow-400/` repeated.
  - Names from the placeholder list (`John Doe, Jane Smith, Sarah Johnson, Michael Chen, Emily Davis, Alex Rivera, David Kim`).
  - Titles `/(CEO|Founder|CTO|Head of \w+) (at|@) (TechCorp|StartupXYZ|Acme|\w+ Inc\.?)/`.
  - Avatars from `i.pravatar.cc|randomuser.me|ui-avatars.com|unsplash.com/photo-.*face`.
- *Why:* invented proof destroys trust instantly.
- *Elite:* real quotes with real names and specific claims, or none.

**K06 Fake stats row ("10k+ users", "99.9% uptime", "24/7", "4.9/5").** (H)
- *Detect:* visible text `/\b\d{1,3}(,\d{3})*(\.\d+)?\s?[kKmMbB]?\+\s*(users|customers|teams|developers|companies|downloads|businesses)\b/i`, `/\b99\.9+%/`, `/\b24\/7\b/`, `/\b\d\.\d\/5\b/`, `/\b10x\b/i`, `/\b\d+%\s+(faster|more|increase|boost)\b/i`, especially as 3–4 `text-3xl font-bold` + `text-sm` pairs.
- *Why:* the hero-metric template plus fabrication.
- *Elite:* only numbers the user supplied, with a source. Otherwise show the product.

**K07 Avatar stack "Join 2,000+ happy customers".** (M)
- *Detect:* `/\b-space-x-(2|3|4)\b/` on rounded-full imgs next to text `/join\s+[\d,]+\+?/i`.
- *Why:* growth-hack template.
- *Elite:* cut it, or use real, verifiable proof.

**K08 Two CTAs: filled "Get Started" + ghost "Learn More".** (H)
- *Detect:* sibling buttons with text `/^(get started|start (for )?free|try (it )?(for )?free|sign up( free)?|book a demo|request a demo)$/i` and `/^(learn more|see how it works|watch demo|view demo|explore)$/i`, often with `<ArrowRight className="ml-2 h-4 w-4"/>`.
- *Why:* CTAs that name no outcome.
- *Elite:* one primary action named for the outcome it buys ("Import your first invoice"). The secondary is a text link.

**K09 Arrow appended to every link and button (`→`, `ArrowRight`, `↗`).** (M)
- *Detect:* count of `→|↗|ArrowRight|ArrowUpRight|ChevronRight` inside `a|button` ≥ 4.
- *Why:* template chrome (Anthropic).
- *Elite:* arrows only where direction or navigation is the meaning.

**K10 Button-in-button trailing icon circle.** (M, 2026)
- *Detect:* `rounded-full` button containing a child `rounded-full w-(6|7|8) h-(6|7|8)` wrapping an arrow.
- *Why:* taste-skill prescription, now a tell.
- *Elite:* a plain button.

**K11 Three pricing towers with a "Most Popular" middle tier scaled up.** (M)
- *Detect:* 3 sibling cards with prices `/\$\d+\s*\/\s*(mo|month)/`, the middle one with `scale-105|ring-2|border-primary`, and a badge `/most popular|recommended|best value/i`. Check-icon lists in every tier.
- *Why:* template pricing.
- *Elite:* a comparison that matches how buyers actually decide (a usage calculator, a feature matrix, a single plan).

**K12 FAQ accordion before the footer.** (L)
- *Detect:* `Accordion` component or `details/summary` × ≥ 5 under a heading `/faq|frequently asked/i` as the penultimate section.
- *Why:* the template's last section.
- *Elite:* answer objections inline where they arise, or link to searchable docs.

**K13 "Ready to get started?" gradient CTA band.** (H)
- *Detect:* text `/^(ready to (get started|transform|take|level up|supercharge)|start your (journey|free trial) today|join (thousands|\d))/i` in a full-width coloured or gradient section near the end.
- *Why:* the template outro.
- *Elite:* end with the most persuasive specific thing, or a single quiet action.

**K14 The AI nav.** (M)
- *Detect:* `header` sticky at top-0 with `border-b`, wordmark left, 4–5 links matching `/^(features|pricing|docs|blog|about|resources|company|solutions)$/i`, and a button right.
- *Why:* genre-blind chrome (hallmark).
- *Elite:* a nav that tells you what kind of site you are on. Name items for their contents.

**K15 The AI footer.** (M)
- *Detect:* `footer` with 4 link columns headed `/^(product|company|resources|legal|support)$/i`, a social icon row, and `/©\s*(20\d\d)\s*[\w\s.]+\.\s*all rights reserved\.?/i` (often with a stale year).
- *Why:* sitemap theatre.
- *Elite:* close the page in the brand's voice. Only the links that exist.

**K16 Redrawn chrome: fake browser bar, traffic-light dots, phone frame, terminal window.** (M)
- *Detect:* three sibling `w-3 h-3 rounded-full` elements with `bg-(red|yellow|green)-(400|500)`, or `#ff5f57|#febc2e|#28c840`, or a fake URL pill.
- *Why:* costume around a screenshot (hallmark #47).
- *Elite:* show the real product crop at real size, or a real device frame asset.

**K17 "How it works" 1-2-3 in circles.** (M)
- *Detect:* 3 siblings each with `rounded-full` numerals `1|2|3` plus h3 + p, often with a dashed connector line.
- *Why:* filler process section.
- *Elite:* show the actual flow (screens, a short video, an annotated sequence), only if it is truly a sequence.

**K18 Checkmark feature lists everywhere.** (L)
- *Detect:* `CheckCircle2?|Check|BadgeCheck` + `text-green-(500|600)` repeated in ≥ 2 sections.
- *Why:* generic benefit bullets.
- *Elite:* specific claims, written as sentences, or a comparison table.

**K19 Sun/moon theme toggle as a hero-level feature.** (L)
- *Detect:* a `Sun`/`Moon` icon button in the nav on a marketing page.
- *Why:* default kit item.
- *Elite:* follow the system preference. Put a setting where it belongs.

**K20 Component-library "magic" effects.** (H)
- *Detect:* imports matching `/from ["'](@\/components\/(magicui|aceternity|ui\/(aurora-background|spotlight|meteors|background-beams|sparkles|lamp|grid-pattern|dot-pattern|marquee|shimmer-button|border-beam|shine-border|animated-gradient-text|number-ticker|globe|orbiting-circles|retro-grid|ripple|particles|bento-grid|text-reveal|typing-animation|word-rotate|flip-words|wavy-background|vortex|hero-highlight|3d-card)))["']/`
- *Why:* copy-paste spectacle libraries used as design.
- *Elite:* bespoke motion tied to the content, or none.

**K21 Emoji used as icons, bullets or section headings.** (H)
- *Detect:* `/[\u{1F300}-\u{1FAFF}\u{2600}-\u{27BF}\u{2B50}]/u` inside `h1–h4, li, button, [class*=icon], [class*=feature]`, especially `✨🚀⚡🔥🎯✅💡🛡️📈🤖`.
- *Why:* "emoji as design" (all sources).
- *Elite:* one icon family drawn to the type, or no icon.

**K22 Hover-only affordances.** (M)
- *Detect:* `group-hover:(opacity-100|visible|block|flex)` revealing actions with no `focus-within:`/`focus-visible:` equivalent. Tooltip-only info.
- *Why:* touch and keyboard users lose functions.
- *Elite:* visible affordances, plus focus parity.

**K23 Modal as the first thought.** (M)
- *Detect:* ≥ 3 `Dialog` or `Modal` components triggered by secondary actions (edit, settings, details).
- *Why:* laziness (impeccable).
- *Elite:* inline editing, side panels, progressive disclosure.

**K24 Carousel with dots for 3 testimonials or features.** (L)
- *Detect:* `Carousel|swiper|embla` with ≤ 5 slides and auto-rotate, without pause on hover or focus.
- *Why:* hides content, and WCAG 2.2.2 when it auto-rotates.
- *Elite:* show everything, or one strong item.

### 5.5 Imagery and icons

**I01 Lucide cliché icons above the fold.** (M)
- *Detect:* `import { ... } from "lucide-react"` including ≥ 3 of `Sparkles, Rocket, Zap, ShieldCheck, Shield, Bot, Brain, Wand2, Stars, TrendingUp, Globe, Lock, Cpu, Layers`.
- *Why:* the default icon vocabulary of generators (rocket = launch, shield = security).
- *Elite:* fewer icons. Choose less literal metaphors, or custom marks matched to the type.

**I02 Mixed icon libraries / inconsistent stroke widths.** (M)
- *Detect:* imports from ≥ 2 of `lucide-react, @heroicons, react-icons, @phosphor-icons, @tabler/icons, @mui/icons-material, @fortawesome`, or SVG `stroke-width` values with ≥ 2 distinct values.
- *Why:* icons are typography. Mixing them reads as assembly.
- *Elite:* one family, one stroke, one size scale.

**I03 Gray placeholder block or generic stock hero.** (H)
- *Detect:* `img` src matching `/picsum\.photos|placehold(\.co|er\.com)|via\.placeholder|dummyimage|unsplash\.com\/photo-|images\.unsplash\.com/`, or an empty `div` with `bg-(gray|slate|zinc)-(100|200|800)` and an aspect ratio but no content where the hero image should be.
- *Why:* nothing real to show.
- *Elite:* the real product, or licensed and directed photography. Otherwise a typographic hero.

**I04 Zero imagery on a brief that implies images.** (M, brand)
- *Detect:* brief domain in `{restaurant, hotel, travel, fashion, food, real estate, venue, photography}` and no raster image above the fold.
- *Why:* colour blocks where a photo belongs (impeccable).
- *Elite:* art-directed photography.

**I05 Shape-assembled SVG illustrations / CSS-drawn people and products.** (M)
- *Detect:* inline SVG with ≥ 10 primitive shapes (`circle|rect|ellipse|path` with short `d`) forming a figure, or decorative `div`s with `rounded-full` arrangements.
- *Why:* clip-art standing in for art direction.
- *Elite:* commission or license an asset, or ship none.

**I06 Wavy SVG section dividers / blob clip-paths.** (M)
- *Detect:* `<path d="M0,\d+L48,` (the getwaves.io signature), `/clip-path:\s*(ellipse|polygon\([^)]{60,}\))/`, or organic blob SVGs between sections.
- *Why:* decoration filling empty space.
- *Elite:* better content. A structural device from the system.

**I07 AI-image tells in hero art.** (M)
- *Detect:*
  - Visual or vision-model check: glossy 3D blobs, iridescent orbs, purple-teal render lighting, isometric floating devices, waxy faces, garbled text in the image.
  - File-name heuristics: `/(midjourney|dalle|sdxl|generated|ai-)/i`.
- *Why:* generic synthetic imagery is the new corporate stock.
- *Elite:* real photography, or a coherent illustration system with a stated art direction.

**I08 Inconsistent image treatment.** (L)
- *Detect:* sibling images with different aspect ratios, radii, filters or colour grades. Computed `aspect-ratio` variance within a grid.
- *Why:* images collected, not directed.
- *Elite:* one crop system, one grade, fixed media frames.

### 5.6 Copy and content

**W01 Buzzword vocabulary.** (H when density is above 2 per 100 words)
- *Detect, visible text:* `/\b(unlock(ing)?|unleash(ing)?|elevat(e|ed|ing)|empower(s|ing)?|supercharg(e|ed|ing)|streamlin(e|ed|ing)|revolutioni[sz](e|ing)|seamless(ly)?|effortless(ly)?|cutting[- ]edge|next[- ]gen(eration)?|game[- ]chang(er|ing)|world[- ]class|best[- ]in[- ]class|enterprise[- ]grade|robust|leverag(e|ing)|harness(ing)?|transform(ative|ing)?|reimagin(e|ed)|redefin(e|ed|ing)|delve|tapestry|elevated|unparalleled|state[- ]of[- ]the[- ]art|powerful|intuitive|innovative|holistic|synerg(y|ies)|future[- ]proof|mission[- ]critical|industry[- ]leading)\b/gi`
- *Why:* words that describe nothing.
- *Elite:* say what the product does, with nouns and numbers from the brief.

**W02 Generic hero formulas.** (H)
- *Detect:* `/^(welcome to \w+|unlock the (power|potential) of|your all[- ]in[- ]one|the (future|next generation) of|(build|ship|create) (faster|better|smarter)|the (only|last) \w+ you('ll)? (ever )?need|meet your new|say goodbye to|take your \w+ to the next level)/i`
- *Why:* launch theatre.
- *Elite:* a headline only this company could write.

**W03 "Built for X" / "Designed for teams like yours".** (H)
- *Detect:* `/\b(built|designed|made|crafted|engineered) (for|by) (the way you work|teams( like yours)?|builders|creators|developers|the modern \w+|modern \w+|you|everyone)\b/i`
- *Why:* performs a positioning instead of stating one.
- *Elite:* name the user, the job and the difference.

**W04 Triadic slogans / one-word fragments.** (H)
- *Detect:* `/^\s*([A-Z][a-z]+\.\s*){3}$/` ("Fast. Simple. Secure."), `/\b(\w+), (\w+),? and (\w+)\.$/` in headings ≥ 2 times, or 3 or more consecutive sentences of ≤ 4 words.
- *Why:* "Short. Punchy. Fragments." (gstack). Rule-of-three cadence.
- *Elite:* write like a person explaining something.

**W05 Aphoristic negation cadence.** (H when ≥ 2)
- *Detect:* `/\b(not (just )?(a|an|another) [\w\s-]{2,30}\.\s+(a|an|the) )|(\bno [\w-]+\.\s+no [\w-]+\.)|(\bless [\w-]+\.\s+more [\w-]+\.)|(\bit's not [\w\s]+,\s+it's )/i`
- *Why:* "X. No Y." ChatGPT-era rhetoric (impeccable `aphoristic-cadence`).
- *Elite:* plain claims.

**W06 Happy talk and intros that restate the heading.** (M)
- *Detect:* a paragraph after a heading sharing ≥ 60% of its content words with the heading, or paragraphs starting `/^(at \w+, we|we believe|in today's (fast-paced|digital|ever-changing) world|whether you're)/i`. Report the happy-talk ratio.
- *Why:* filler (gstack, impeccable).
- *Elite:* delete it. If deleting 30% improves the page, keep deleting.

**W07 Placeholder identities.** (H)
- *Detect:* `/\b(john|jane) (doe|smith)\b|\bacme\b|\b(nexus|smartflow|flowbit|quantumly|novacore|techcorp|startupxyz|globex|initech)\b|lorem ipsum|example\.com|\(555\)|123 main st|1234567|hello@company\.com/i`
- *Why:* nobody wrote the content.
- *Elite:* real content, or clearly marked TODOs that cannot ship.

**W08 Too-round or too-perfect numbers.** (M)
- *Detect:* `/\b(99\.99?|100|50|10)%|\$(99|100|1,?000)\.00\b|\b(10|50|100)[kK]\+/`
- *Why:* fabrication tell (taste).
- *Elite:* real data. Never invent; label placeholders.

**W09 Em-dash saturation.** (M)
- *Detect:* count of `—` (plus spaced ` - ` used as a dash) per 1,000 visible words > 4.
- *Why:* LLM prose signature.
- *Elite:* vary punctuation. Commas, colons, full stops.

**W10 Exclamation success, "Oops!" errors, apologetic tone.** (L)
- *Detect:* `/\b(success|done|saved|awesome|great|yay)!|\boops\b|\buh[- ]oh\b|\bsomething went wrong\b(?![^.]*\b(because|try)\b)/i`
- *Why:* generic microcopy.
- *Elite:* what happened, why, how to fix. Confident and specific.

**W11 Vague CTAs and labels ("Submit", "Continue", "Click here", "Learn more").** (M)
- *Detect:* `button|a` text `/^(submit|continue|ok|click here|learn more|read more|get started|go)$/i`
- *Why:* no outcome named.
- *Elite:* name the action and outcome. Keep one name through the flow.

**W12 Copy that survives a competitor swap.** (H, needs an LLM)
- *Detect:* replace the brand name with a competitor's. If ≥ 70% of headline and subhead sentences remain true, flag. Also flag if the headline contains no noun from the brief or product vocabulary.
- *Why:* the essence of slop: interchangeable.
- *Elite:* specific, falsifiable, proprietary claims.

**W13 Fake dates and identical blog metadata.** (L)
- *Detect:* ≥ 3 cards with the same date, or dates from a fixed year list, or "5 min read" on every card.
- *Why:* generated filler.
- *Elite:* real feed, or no feed.

**W14 Stale or generic legal footer text.** (L)
- *Detect:* `© 2023|© 2024` on a page built in 2026, `/your company( name)?|company, inc/i`.
- *Why:* untouched template.
- *Elite:* real entity, current year.

**W15 "…theater" and meta-commentary copy.** (L)
- *Detect:* `/\b(theater|theatre|no fluff|no bs|zero friction|just works|built different|the \w+ that gets out of your way)\b/i`
- *Why:* new 2025–26 LLM idioms (impeccable `theater-slop-phrase`).
- *Elite:* describe the product.

### 5.7 Motion

**M01 Fade-up on every section.** (H when ≥ 4)
- *Detect:* `data-aos="fade-up"` count ≥ 3, or `whileInView` with `initial={{ opacity: 0, y: (20|30|40|50) }}` on ≥ 4 elements, or `animate-fade-in-up|animate-slide-up` ≥ 4, or IntersectionObserver reveal classes on all sections.
- *Why:* the page never settles. The generic default (Anthropic).
- *Elite:* one orchestrated moment. Everything else is simply there.

**M02 Content hidden at rest.** (H)
- *Detect:* rendered: elements with computed `opacity: 0` or `visibility: hidden` inside the viewport after 3s with no interaction, or reveals that fail when JS is disabled.
- *Why:* broken pages for no-JS users, slow devices and screenshots (impeccable `content-hidden-at-rest`).
- *Elite:* animate from a visible default. Progressive enhancement.

**M03 Uniform `hover:scale-105` / lift + shadow on every card.** (H)
- *Detect:* `/\bhover:scale-(105|110)\b/` count ≥ 3 on non-button elements, or `hover:-translate-y-(1|2)` + `hover:shadow-(lg|xl|2xl)` on ≥ 3 cards, or `group-hover:scale-105` on every image.
- *Why:* hover that carries no information.
- *Elite:* hover only where it signals an affordance. Subtle, one property.

**M04 Stacked hover effects.** (M)
- *Detect:* a single element with ≥ 3 `hover:` utilities from different families (translate, scale, shadow, rotate, colour).
- *Why:* overdesign (hallmark).
- *Elite:* one property per state.

**M05 `transition-all` / `transition: all`.** (M)
- *Detect:* `/\btransition-all\b|transition:\s*all\b/`
- *Why:* careless and janky (Vercel, Emil).
- *Elite:* list the properties. Composite-only.

**M06 Bounce and elastic easing on UI.** (M)
- *Detect:* `/cubic-bezier\(\s*0?\.\d+\s*,\s*-?[\d.]+\s*,\s*0?\.\d+\s*,\s*1\.[1-9]/`, `animate-bounce` on non-loading elements, `type:\s*["']spring["'][^}]*bounce:\s*0\.[3-9]`, or `stiffness:\s*[3-9]\d{2}` with low damping.
- *Why:* dated. Overshoot on state changes feels toy-like.
- *Elite:* strong ease-out, critically damped springs. Overshoot only for physical gestures.

**M07 Perpetual ambient motion.** (M)
- *Detect:* `animate-(pulse|ping|spin|float|shimmer|marquee)` on decorative elements, `repeat: Infinity` on non-loading elements, pulsing status dots, typewriter loops, blinking cursors (`animate-blink`, `border-r-2` + caret keyframes).
- *Why:* "alive" theatre (taste prescribes it). It distracts, costs CPU and fails vestibular users.
- *Elite:* motion responds to the user or to state. Loops only for loading.

**M08 Number tickers / count-up stats.** (M)
- *Detect:* `NumberTicker|CountUp|react-countup|useCountUp` or rAF counting from 0 in stats.
- *Why:* draws attention to (often fake) numbers.
- *Elite:* static, sourced numbers.

**M09 Animating layout properties; missing reduced-motion.** (M)
- *Detect:* keyframes or transitions on `width|height|top|left|margin|padding`, or no `@media (prefers-reduced-motion` or `motion-reduce:` anywhere while animations exist.
- *Why:* jank plus an accessibility failure.
- *Elite:* `transform`/`opacity` (or `grid-template-rows` for collapse). A full reduced-motion fallback.

**M10 Slow UI motion / ease-in entrances / `scale(0)` pops.** (L)
- *Detect:* UI transition durations above 400ms (`duration-(500|700|1000)` on buttons, menus or popovers), `ease-in` on entrances, `scale-0`/`scale(0)` initial states.
- *Why:* sluggish and unphysical (Emil).
- *Elite:* under 300ms for UI, ease-out, start from about 0.95.

**M11 Scroll-jacking and pinned horizontal galleries by default.** (L)
- *Detect:* GSAP `ScrollTrigger` with `pin: true` plus horizontal `x:` scrub, Lenis/Locomotive on a content page, or `scroll-snap` on the whole document.
- *Why:* gpt-taste's mandated "Desire" section. Disorienting.
- *Elite:* at most one authored scroll moment, with reduced-motion parity.

**M12 Custom cursor / cursor follower.** (L)
- *Detect:* `cursor:\s*none` plus a fixed element following `mousemove`.
- *Why:* gimmick, and an accessibility cost.
- *Elite:* the native cursor.

### 5.8 Detail, craft and states

**D01 Uniform bubbly radius on everything.** (M)
- *Detect:* the same `rounded-(xl|2xl|3xl|full)` on cards, buttons, inputs, images and badges (one radius covers more than 80% of rounded elements), or `rounded-[2rem]`/`rounded-[2.5rem]` cards (taste).
- *Why:* no hierarchy of shape.
- *Elite:* a radius scale by element size and role.

**D02 Radius chaos / inner radius not matching outer.** (M)
- *Detect:* distinct radius values ≥ 5 on one page, or a nested rounded element whose `innerRadius != outerRadius - padding` (±2px).
- *Why:* nobody defined a shape system.
- *Elite:* 2–3 radii, with nested radius = outer − gap.

**D03 Spacing off-scale / arbitrary values.** (M)
- *Detect:* `/\b[pm][trblxy]?-\[\d+(\.\d+)?px\]/` or `gap-\[\d+px\]` count ≥ 5, or computed spacing not a multiple of 4.
- *Why:* nudged until it looked okay.
- *Elite:* a named 4px-base scale.

**D04 Same padding everywhere.** (L)
- *Detect:* one padding value accounts for more than 70% of all padding declarations.
- *Why:* monotony (impeccable `monotonous-spacing`).
- *Elite:* proximity rhythm: related items close, groups far.

**D05 Missing interaction states.** (H)
- *Detect:*
  - Interactive elements lacking any `hover:`, `focus-visible:`, `active:` or `disabled:` styles.
  - `/\b(outline-none|focus:outline-none)\b/` with no `focus-visible:(ring|outline)` replacement.
  - CSS `outline:\s*(none|0)` with no `:focus-visible` rule.
- *Why:* only the happy static state was designed.
- *Elite:* all 8 states: default, hover, focus-visible, active, disabled, loading, error, selected. The focus ring appears instantly.

**D06 Missing empty, loading and error states.** (H, OPERATE)
- *Detect:*
  - No component or branch for `isLoading|isEmpty|error` in data views.
  - Only a centred spinner (`animate-spin`) for loading.
  - Lists rendered with `.map` and no length check.
  - "No data" plain text.
- *Why:* the happy path only (gstack, taste).
- *Elite:* layout-matched skeletons. Empty state = what this is, why it is empty, how to start. Errors inline with a fix.

**D07 `h-screen` / `100vh` hero.** (L)
- *Detect:* `/\bh-screen\b|height:\s*100vh/`
- *Why:* mobile viewport jump. Scaffold default.
- *Elite:* content height, or `min-height: 100dvh` when full-height is intended.

**D08 z-index spam.** (L)
- *Detect:* `/\bz-\[(999|9999|99999)\]|z-index:\s*9{3,}/`, or `z-50` count ≥ 5.
- *Why:* stacking by brute force.
- *Elite:* a z-index token scale.

**D09 Dead links and buttons.** (M)
- *Detect:* `href="#"` count ≥ 3, `onClick={() => {}}`, or buttons with no handler or type.
- *Why:* facade.
- *Elite:* real destinations, or visibly disabled.

**D10 Unthemed browser surfaces.** (M)
- *Detect:* no `::selection`, `caret-color`, `accent-color`, `color-scheme`, scrollbar styling or `<meta name="theme-color">`.
- *Why:* "reads as assembled, not designed" (gstack).
- *Elite:* theme them from the palette.

**D11 Two-line buttons and nav labels at some viewport.** (M)
- *Detect:* rendered at 320–1920: clickable text with line count > 1.
- *Why:* nobody tested responsive.
- *Elite:* `white-space: nowrap` plus a layout that adapts, or shorter labels.

**D12 Input and button height mismatch; border-width shift on focus.** (M)
- *Detect:* computed height of an `input` ≠ the adjacent `button` in the same row, or `focus:border-2`.
- *Why:* form-tuning slop (hallmark #39).
- *Elite:* one control height token (44px floor). Focus via outline or box-shadow.

**D13 Placeholder as the only label.** (M)
- *Detect:* `input[placeholder]` without an associated `label` or `aria-label`.
- *Why:* a11y and UX failure, a common generator shortcut.
- *Elite:* visible labels above inputs.

**D14 Touch targets under 24/44px; viewport zoom disabled.** (M)
- *Detect:* computed interactive size below 24×24 (WCAG 2.2 2.5.8), below 44 recommended, or `user-scalable=no|maximum-scale=1`.
- *Why:* untested on devices.
- *Elite:* target size tokens. Never disable zoom.

**D15 Contrast failures from flipped surfaces (ink on ink).** (H)
- *Detect:* computed text/background contrast below 4.5:1 (body) or 3:1 (large/UI), especially a button text colour within 5% L of its fill, or a dark section that did not flip its text colour.
- *Why:* tokens swapped without checking.
- *Elite:* paired `--x` / `--on-x` tokens, verified by APCA/WCAG in CI.

**D16 Unbalanced optical alignment.** (L)
- *Detect:* visual: play icons not optically centred, icon+text baselines off. DOM: icon `vertical-align` default within text.
- *Why:* mathematical rather than optical centring.
- *Elite:* 1–2px optical corrections, done deliberately.

**D17 Missing favicon, OG image, meta description, 404.** (L)
- *Detect:* no `link[rel=icon]`, `meta[property="og:image"]` or `meta[name=description]`, or the default Next/Vite favicon hash.
- *Why:* strategic omissions (redesign-existing-projects).
- *Elite:* branded basics.

### 5.9 Product and dashboard slop (OPERATE surfaces)

**P01 KPI card row with "+12.5% from last month".** (H)
- *Detect:* text `/[+−-]\d{1,2}(\.\d)?%\s+(from|vs\.?|since) last (month|week|period)/i` in ≥ 3 sibling cards, each with a small icon top-right.
- *Why:* the shadcn dashboard example, copied verbatim.
- *Elite:* the metrics this user acts on, with context (target, trend, threshold), not decoration.

**P02 Default chart palettes.** (H)
- *Detect:* `#8884d8|#82ca9d|#ffc658` (Recharts docs defaults), Chart.js default `rgba(54, 162, 235|rgba(255, 99, 132`, `hsl(var(--chart-1))` untouched shadcn chart tokens, or rainbow categorical colours for ordered data.
- *Why:* no data-viz design.
- *Elite:* a palette derived from the system, colour-blind safe, meaning-coded.

**P03 Sparklines, progress rings and avatars as filler.** (M)
- *Detect:* ≥ 3 decorative mini-charts with random data (`Math.random` in chart data), or avatar groups on every row.
- *Why:* fake density (gstack).
- *Elite:* real data, or an honest empty state.

**P04 Cards as the only layout primitive in the app.** (M)
- *Detect:* in OPERATE routes, more than 70% of content blocks are `Card` components.
- *Why:* "App UI made of stacked cards is not layout" (gstack).
- *Elite:* panes, tables, split views, toolbars.

**P05 Tables without alignment or density control.** (M)
- *Detect:* `td` with numeric content not `text-right` and not `tabular-nums`, no sticky header on long tables, no row hover/selection states.
- *Why:* template tables.
- *Elite:* right-aligned numerics, density options, keyboard selection.

**P06 Generic left sidebar on every app regardless of navigation depth.** (L)
- *Detect:* sidebar present with ≤ 4 destinations.
- *Why:* chrome without need.
- *Elite:* top nav or command palette for shallow apps.

**P07 State not in the URL.** (M)
- *Detect:* tabs, filters and pagination held in `useState` only (no `searchParams`/`nuqs`/router query).
- *Why:* no deep links, broken back button (Vercel).
- *Elite:* URL-backed state.

**P08 Toasts for visible successes; no undo for destructive actions.** (L)
- *Detect:* `toast.success` after actions whose result is visible in place. Delete actions with neither a confirm nor an undo window.
- *Why:* noise plus danger (hallmark #16, Vercel).
- *Elite:* silent success, toasts for failures and invisible effects, undo windows.

### 5.10 Code-level and provenance fingerprints (report separately as "template provenance")

**X01 Untouched shadcn tokens.**
- *Detect:* `globals.css` contains the default `--primary: 222.2 47.4% 11.2%`, `--radius: 0.5rem` with the slate/zinc base unchanged, or v4 defaults `--primary: oklch(0.205 0 0)` and `--chart-1: oklch(0.646 0.222 41.116)`.
- *Why:* the kit was installed and not designed (multiple sources).
- *Elite:* re-token from the brand.

**X02 Generator scaffold artefacts.**
- *Detect:* `cdn.gpteng.co`, `lovable-tagger`, `data-lov-id`, `CameraPlainVariable` (Lovable). `v0.dev`/`v0-` comments. `bolt.new`. `<meta name="generator" content="...">`. Default README text. Vite or Next default favicons.
- *Why:* provenance, not taste. Useful context.
- *Elite:* not applicable. Report, don't moralise.

**X03 Tailwind UI and docs boilerplate strings.**
- *Detect:* exact strings `max-w-7xl mx-auto px-4 sm:px-6 lg:px-8`, `text-4xl font-bold tracking-tight text-gray-900 sm:text-6xl`, `mt-6 text-lg leading-8 text-gray-600`, `rounded-md bg-indigo-600 px-3.5 py-2.5 text-sm font-semibold text-white shadow-sm hover:bg-indigo-500`.
- *Why:* copied hero from the docs.
- *Elite:* project tokens and components.

**X04 Hard-coded colour literals outside tokens.**
- *Detect:* `#[0-9a-f]{3,8}|rgb\(|hsl\(|oklch\(` in component files (not the token file), or Tailwind arbitrary colours `\[(#|rgb)`.
- *Why:* mid-render improvisation (hallmark #48).
- *Elite:* all colours from tokens.

**X05 Dark-mode Tailwind boilerplate.**
- *Detect:* `bg-gray-900` page plus `bg-gray-800` cards plus `border-gray-700` plus `text-gray-400` body.
- *Why:* default dark kit with untested contrast.
- *Elite:* a surface ladder from tokens, with elevation by lightness.

**X06 Framer Motion boilerplate.**
- *Detect:* `initial={{ opacity: 0, y: 20 }} animate={{ opacity: 1, y: 0 }} transition={{ duration: 0.5 }}` repeated (exact or near) ≥ 3 times, or `delay: index * 0.1` on every list.
- *Why:* M01 at code level.
- *Elite:* motion tokens and one choreography.

**X07 Div soup, missing landmarks, missing alt.**
- *Detect:* no `main|nav|header|footer` landmarks, `alt=""` or `alt="image"` on meaningful images, `div onClick` for navigation.
- *Why:* generator markup.
- *Elite:* semantic HTML.

**X08 Import hallucinations and unused dependencies.**
- *Detect:* imports not present in `package.json`, or icon names that don't exist in the installed version.
- *Why:* code written without checking the project.
- *Elite:* verify before importing.

**X09 Picsum and Unsplash seeds as final assets.**
- *Detect:* `picsum.photos/seed/` or `source.unsplash.com` in production code.
- *Why:* placeholder shipped.
- *Elite:* real assets or explicit TODO frames that fail CI.

**X10 Same component on every page with a colour swap only.**
- *Detect:* cross-file: ≥ 3 pages share the same section component sequence (a structural hash of section types).
- *Why:* the templating fingerprint (hallmark gate 8).
- *Elite:* a macrostructure chosen per page purpose.

### 5.11 Co-occurrence signatures (instant verdicts)

These clusters are near-certain on sight. A detector should score a cluster higher than the sum of its parts.

| Signature | Components |
|---|---|
| **Classic 2023 SaaS** | C01 + C03 + K01 + L01 + K06 + L03 + K02 + K08 + K13 |
| **Dark AI tool** | C11 + C05 + C06 + C07 + C15 + T07 + I01 + K20 |
| **2025–26 "premium" taste-slop** | T02 (Geist, Satoshi or Instrument Serif) + C09 glass pill nav + T04 eyebrow pills + L04 bento + D01 `rounded-[2rem]` + M01 blur fade-up + M03 hover-scale + K10 button-in-button + L05 `py-32` everywhere |
| **Editorial default** | C10 + T03 + T05 + T06 + hairline rules + zero radius on a non-editorial brief |
| **shadcn dashboard** | X01 + P01 + P02 + L14 + P04 + D06 missing states |

---

