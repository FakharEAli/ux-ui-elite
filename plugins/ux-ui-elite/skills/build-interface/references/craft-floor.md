# The craft floor

The minimum every build meets before anyone sees it. Drawn from Vercel's Web Interface Guidelines, Rauno Freiberg's Interfaces, Emil Kowalski's animation rules, the R2 elite signals and the R3 checklist. Check every line. A failed line is a defect.

## Semantics and structure
- [ ] `lang` on `html`, a specific `title`, one `h1`, headings in order.
- [ ] Landmarks: `header`, `nav` with `aria-label`, `main`, `footer`. A skip link to main.
- [ ] `button` for actions, `a href` for navigation. No div or span with onClick.
- [ ] Lists are lists, tables are tables with header cells.
- [ ] Every image has `alt` (empty for decoration), width and height or aspect-ratio.

## Interaction
- [ ] Visible focus on every control: `:focus-visible` ring 2 px, 2 px offset, 3:1.
- [ ] Targets 24 px minimum, 44 px on touch, including icon buttons (pad the hit area).
- [ ] Hover changes only the affordance of the thing you click.
- [ ] `:active` feedback on buttons (scale about 0.97 or a darker fill).
- [ ] Links open in the same tab unless leaving a task. New-tab links say so.
- [ ] Filters, tabs, sort and selection live in the URL. Back and refresh keep state.
- [ ] Esc closes overlays and returns focus. Focus is trapped in modals.
- [ ] `scroll-margin-top` on anchor targets under sticky headers.
- [ ] No hover-only information on touch devices.
- [ ] Destructive actions have undo or a named confirmation.

## Forms
- [ ] A visible label above every field, linked with `for` and `id`.
- [ ] Right `type`, `inputmode` and `autocomplete`. Paste allowed everywhere.
- [ ] Inputs are 16 px or more on mobile (stops iOS zoom).
- [ ] Validation on blur, errors next to fields with text and icon, input kept.
- [ ] Submit shows loading, blocks double submit, keeps its width.
- [ ] Enter submits single-field forms. Cmd or Ctrl plus Enter submits text areas.

## Typography details
- [ ] Sizes from the scale only. Measure 45 to 75ch.
- [ ] `text-wrap: balance` on headings, `pretty` on paragraphs.
- [ ] `font-variant-numeric: tabular-nums` on data.
- [ ] Curly quotes, real ellipsis, non-breaking space before units.
- [ ] Fonts preloaded with a metric-matched fallback (`size-adjust`), `font-display: swap`.

## Colour and theme
- [ ] Role tokens only. No raw hex in components.
- [ ] Every text pair 4.5:1 (3:1 large), non-text 3:1.
- [ ] `color-scheme` set. `meta name="theme-color"` per theme.
- [ ] `::selection` and caret themed. Scrollbars visible only where they scroll.
- [ ] Dark theme checked, not inverted.

## Motion
- [ ] Only transform and opacity animate. No `transition: all`.
- [ ] Durations from tokens, 120 to 300 ms, ease-out to enter.
- [ ] Nothing animates on keyboard or high-frequency actions.
- [ ] Origin-aware popovers. No scale from 0.
- [ ] `prefers-reduced-motion` fallback.
- [ ] Content is visible at rest. Nothing waits for an animation to be readable.

## Layout
- [ ] No horizontal scroll at 320, 375, 768.
- [ ] Content max width on wide screens.
- [ ] Safe areas respected on phones (`env(safe-area-inset-*)`).
- [ ] Spacing from the scale. Groups read as groups.

## Performance
- [ ] LCP 2.5 s or less, CLS 0.1 or less, INP 200 ms or less (page_audit on a throttled run when possible).
- [ ] Hero image sized, compressed (AVIF or WebP), preloaded. Below-the-fold lazy.
- [ ] No autoplay video on mobile by default. No heavy library for a small effect.
- [ ] Static content server-rendered.

## Content
- [ ] Real copy, no lorem ipsum, no placeholder people, logos or stats.
- [ ] `[NEEDS PROOF]`, `[COPY: ...]` and `[PHOTO: ...]` markers listed for the user.
- [ ] slop_scan copy rules pass.
