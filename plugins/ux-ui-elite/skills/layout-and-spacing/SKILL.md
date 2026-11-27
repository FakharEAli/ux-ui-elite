---
name: layout-and-spacing
description: >-
  Compose screens with intent: grids and breakpoints, a 4 or 8 px spacing scale, proximity
  that shows grouping, density fitted to the task, visual hierarchy and eye path, alignment
  and optical correction, radius and elevation logic, and responsive behaviour from 320 px
  up. Use when the user says "the layout feels off", "fix the spacing", "make it breathe",
  "set up a grid", "it looks cluttered", "improve hierarchy", "make it responsive", or a
  project reaches gate G5. Not for colour or type choices alone.
argument-hint: "[screen, file or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Layout and spacing: space is the cheapest, strongest design tool

Space tells people what belongs together. Every video in the research base agrees on a 4 or 8 px system, tight spacing inside groups and loose between, and one leverage point per screen that dominates through size, contrast, position and isolation. Elite teams also choose density on purpose: Linear raised navigation density for power users, GOV.UK uses one question per page for anxious first-time users.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, the brief (user, density needs, platforms) and the wireframes.
2. Read `references/layout-rules.md` for grids, breakpoints, density tables and composition patterns.

## Method

1. **Spacing scale.** Base 4 px. Steps: 0, 2, 4, 8, 12, 16, 20, 24, 32, 40, 48, 64, 80, 96, 128. Name them as tokens (`--space-1` to `--space-n` or t-shirt sizes). Every margin, padding and gap uses a token.
2. **Proximity before boxes.** Group with space first. Inside a group the gap is about half the gap between groups (for example 8 inside, 24 between items, 64 to 96 between sections). Add a border or a card only when space cannot make the grouping clear.
3. **Grid.** Choose per surface: 4 columns on phone with 16 to 20 px margins, 8 on tablet, 12 on desktop with 24 to 32 px gutters, a max content width (1120 to 1280 px for apps and marketing, 66ch for reading). Dense apps: sidebar plus fluid content. Align every section's left edge to the same columns.
4. **Hierarchy and eye path.** Decide the one leverage point for each screen. Make it win with size, contrast, position and white space. Then de-emphasise everything that competes (lower contrast, smaller, lighter weight). Plan the reading order: headline, support, action. Use the squint test: blur the screenshot or view it at 25 percent. The leverage point must still win.
5. **Density.** Pick a density for each surface from the table in the reference: compact for data tools (rows 28 to 36 px, 13 to 14 px text), regular for apps (40 to 48 px rows, 14 to 16 px text), comfortable for marketing and public services (generous sections, 16 to 18 px text). Keep touch targets 44 px even in compact desktop density when the product is used on touch.
6. **Shape.** A radius scale of two to four values tied to element size (for example 4 for inputs and chips, 8 for cards, 12 to 16 for sheets). Nested radius: inner = outer minus padding. Pills use a radius of half the height. Elevation: two or three shadow tokens for real overlays (menus, dialogs, toasts). Most surfaces need no shadow.
7. **Optical alignment.** Align text to the cap height of icons, nudge play triangles and circular icons off the mathematical centre, hang punctuation in large quotes, align numbers right in tables, keep icon and label baselines true.
8. **Rhythm and pace.** Vary section structure to fit each message instead of repeating centred-heading-plus-three-cards. Allow one deliberate break of the grid per page to earn attention (a full-bleed image, an oversized number). Everything else stays on the grid.
9. **Responsive.** Design 375 first, check 320 (WCAG reflow), then 768 and 1440 and an ultra-wide check at 1920 or more. No horizontal scroll. Content reflows, it does not just shrink. Tables become scrollable within their box or switch to stacked rows with labels.
10. **Measure:**
   `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <url or file> --out-dir qa/audit`
   Fix every spacing, radius, overflow and target finding.

## Gate (part of G5 and G6)

- Spacing, radius and elevation tokens exist and are the only values used.
- 80 percent or more of spacing values on the 4 px grid (page_audit reports it).
- No horizontal scroll at 320, 375 or 768.
- Every screen has one leverage point that survives the squint test.

## Acceptance tests

- `page_audit.py` shows no spacing, layout or shape finding above P3.
- `slop_scan.py` shows no arbitrary-px, three-cards (repeated) or centered-everything finding.
- Screenshot at 25 percent zoom: the primary element is the first thing seen (record in the crit).

## Common mistakes

- Equal spacing everywhere, so nothing groups.
- A card around everything. Space is enough most of the time.
- Full-width text on wide screens.
- Designing at 1440 and squeezing to mobile at the end.
- Centering everything to look balanced. Strong layouts align to a left edge.

## Output

- `system/tokens.css` (space, radius, elevation), `system/layout.md` (grid, breakpoints, density, rules).

## References

- `references/layout-rules.md`: grids by surface, breakpoint set, density table, composition patterns, optical alignment list.
