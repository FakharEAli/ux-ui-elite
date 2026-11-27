---
name: typography-system
description: >-
  Choose and set type for an interface like a top studio: typeface selection by brand voice
  and job, a fluid modular scale (type_scale.py), line height, tracking, measure, weights,
  numerals, text wrapping, and the detail rules (real quotes, ellipses, tabular numbers).
  Use when the user asks "pick fonts", "font pairing", "set up a type scale", "the text looks
  off", "make the typography premium", "fix hierarchy", or a project reaches gate G5. Not
  for logo lettering (use a brand skill).
argument-hint: "[project folder, brand voice, or the screen to fix]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebFetch
---

# Typography system: most of the interface is text

Type does more of the work in an interface than any other element. Elite teams use one or two families with clear roles (Linear: Inter and Inter Display, Vercel: Geist Sans and Mono), few styles, tracking tuned by size, and numerals that do not jump. Amateur and AI-default UIs use Inter or Poppins untouched, eight or more styles on one screen, and gradient headlines.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, the brief (tone pairs, brand fonts, languages) and the taste profile.
2. Read `references/type-science.md` (sourced thresholds) and `references/typeface-shortlist.md` (faces by voice, with licence notes).
3. If brand fonts are fixed, work with them. If not, ask whether a paid licence is possible. Never claim a font is free without checking its licence page.

## Method

1. **Decide the roles.** Text face (UI and body), optional display face (headlines and brand moments), optional mono (code, IDs, tabular data). Most products need one family with a display cut. Write one sentence per role on why.
2. **Choose faces against the voice and the category.** Map the three tone pairs to type qualities (humanist warmth, geometric precision, grotesque neutrality, serif authority, slab sturdiness). Check the rival grid from research: avoid the face the category defaults to. Test candidates on real copy at 14, 16 and 48 px, in the brand's longest words and in every language needed.
3. **Check the technical fit.** Variable font or the weights you need, real italics, tabular and lining figures, the glyphs for all languages, optical sizes, good hinting on Windows, file size under about 100 KB per style (subset if needed), `font-display: swap` with a metric-matched fallback (`size-adjust`) to avoid layout shift.
4. **Build the scale.** Product UI and dashboards: ratio 1.125 to 1.2, base 14 to 16 px. Docs and apps: 1.2 to 1.25, base 16. Editorial and marketing: 1.25 to 1.333 on phones growing to 1.333 to 1.5 on desktop, base 16 to 18 px. Run:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/type_scale.py" --base 16 --base-max 18 --ratio 1.2 --ratio-max 1.333 --body "<text face>" --display "<display face>" --out system/type.css --md system/type.md`
   Ship 6 to 9 sizes. Use weight and colour for the rest of the hierarchy.
5. **Set the rules** (the script sets defaults, check them on real screens):
   - Body line height 1.45 to 1.6. Headings 1.1 to 1.3. Display about 1.0 to 1.1 (check descenders do not collide).
   - Tracking: 0 for body. Tighten display about -1 to -3 percent as size grows. Add +3 to 8 percent to small all-caps labels.
   - Measure 45 to 75 characters, 66 ideal (`max-width: 66ch`). Never over 80.
   - Weights: two or three (regular, medium or semibold, bold). Never thin weights for UI text under 24 px.
   - Body text at least 16 px on phones (inputs at 16 px or iOS zooms on focus). 14 px is the floor for dense desktop UI.
   - Left-align body. Center only one or two short lines.
   - `text-wrap: balance` on headings, `text-wrap: pretty` on paragraphs.
   - `font-variant-numeric: tabular-nums` for tables, prices, timers, counters.
6. **Detail pass.** Curly quotes and apostrophes, a real ellipsis (…), en dashes in ranges (9 to 5, or 9–5), non-breaking space between number and unit, no widows in headlines, sentence case for UI, small caps only from the font's real small caps.
7. **Dark mode.** Light text on dark looks heavier. Reduce weight one step or use the font's grade axis, and avoid pure white on pure black.
8. **Write the spec** in `system/type.md`: roles with reasons, the scale table, the rules above, and do and do not examples on real copy.

## Gate (part of G5)

- One or two families, roles written with reasons.
- A scale of 6 to 9 sizes exists as tokens (`system/type.css`).
- Body 16 px or more on phones, measure 45 to 75 characters, leading 1.45 to 1.6.
- Tabular numbers on all numeric columns and changing numbers.
- Licences checked and recorded with the URL.

## Acceptance tests

- `page_audit.py` reports 3 or fewer families, 10 or fewer sizes, and no body-size or measure finding.
- `slop_scan.py` reports no gradient-text and no default-font-only finding (or the default font is a written, reasoned choice with a tuned scale).
- Grep the CSS: no font-size outside the type tokens (`grep -E "font-size:\s*[0-9]" build -r` returns only token definitions).

## Common mistakes

- Picking a face from a popular list. The free favourites (Inter, Poppins, Montserrat, DM Sans, Space Grotesk) are fine tools but signal "default" unless set with real craft.
- Hierarchy by size only. Use weight, colour and space first. Emphasise by de-emphasising the rest.
- Different scales on every page. One scale, used everywhere.
- Letter-spacing body text. Fonts are spaced for body sizes already.
- Light grey body text for elegance. It fails contrast and reading comfort.

## Output

- `system/type.css`, `system/type.md`, font files and licence notes in `system/fonts/`.

## References

- `references/type-science.md`: line length, leading, sizes, legibility research with sources.
- `references/typeface-shortlist.md`: faces by voice and job, foundries, licence notes, overused faces to avoid by default.
