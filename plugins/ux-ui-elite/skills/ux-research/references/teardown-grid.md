# Teardown grid and positioning map

## Per-site grid

Fill one block per site in `research/category-teardown.md`. Pull numbers from `page_audit.py` (metrics.json) so they are measured, not guessed.

| Field | What to record |
|---|---|
| Site, URL, date, tag | `example.com`, the date, V |
| Register | persuade, operate, read, experience |
| Headline claim | The exact words. Is it specific or generic? Would it fit a rival? |
| Primary action | Label, colour, position, how many competing actions on the first screen |
| Leverage point | What wins the squint test |
| Type | Families, number of sizes, base size, display treatment |
| Colour | Dominant hue (OKLCH hue family), accent use, dark or light, gradient use |
| Density | Compact, regular, comfortable. Words on the first screen |
| Imagery | Real product, photography, illustration, 3D, AI imagery, none |
| Proof | Named customers, numbers with sources, reviews, none, fake-looking |
| Motion | None, functional, decorative fade-ups, signature |
| Voice | Three adjectives. Any slop phrases |
| Slop tells | From slop_scan on the saved HTML and from the screenshot |
| Accessibility | page_audit P0 and P1 counts |
| Performance | LCP and CLS from page_audit |
| Best thing | One thing it does better than anyone, and the principle behind it |

## The cliché list

After the grid, list what at least half the sites do. Typical entries: the same hero structure, the same hue family, stock photos of smiling teams, three feature cards with icon tiles, a logo strip, "Get started" plus "Learn more", a dark theme for a developer product, the same free font. The design must not land on these by default.

## Positioning map

1. Choose two axes that matter for this brief and its tone pairs. Good pairs: calm to loud, dense to airy, warm to clinical, classic to new, playful to serious, crafted to systematic.
2. Place each site with its screenshot thumbnail. Two people should place a site within one step of each other. If not, the axis is too vague.
3. Mark the crowded corner.
4. Mark two or three open positions that fit the brand, the users and the tone pairs. An empty corner is only useful if the users would value it.
5. Measure where you can: OKLCH hue and chroma of the dominant colour, type family overlap, first-screen word count, number of distinct sizes.

## Swipe file entry

```
Pattern: Inline total in the booking button
Source: <url>, <date>, V
Screenshot: research/shots/<file>.png
Why it works: removes mental maths at the moment of decision (evaluative ease)
Use for us: the checkout primary button on mobile
Do not copy: their colour and layout
```
