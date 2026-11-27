---
name: build-interface
description: >-
  Build production-grade, high-fidelity interfaces in code (HTML and CSS, React, Next.js,
  Vue, Svelte, Tailwind, shadcn) from the brief, direction and tokens, with the craft floor
  built in: semantic HTML, tokens only, every state, responsive from 320 px, accessible
  primitives, performance budgets, and a verify loop (slop_scan, page_audit, screenshots)
  before anything is shown. Use when the user says "build this page", "code the UI",
  "make this screen", "turn the design into code", "build a landing page", "create a
  dashboard", "redesign this component". Not for back-end work.
argument-hint: "[screen or component, stack, project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, Skill
---

# Build interface: craft that survives the browser

Most "beautiful" AI-built UIs fail when you resize, tab, zoom, load slowly, or put real data in. Elite teams pair design and engineering daily (Linear), write their craft rules down (Vercel's Web Interface Guidelines, Rauno's Interfaces) and treat performance as design (Virgin America shipped in 2 s at 850 KB). This skill builds with those rules and checks its own work with scripts before the user sees it.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and `references/craft-floor.md` (the build checklist).
2. Inputs: the brief, the chosen direction, the tokens (`system/tokens.css`, `type.css`) and the flows. If the user wants a quick single screen with no project, run a mini-intake first: who is it for, the one action, brand colour and font if any, real copy. Ask those four questions, then build. If they decline, mark assumptions and go.
3. Match the stack in the repo. Read `package.json`, the Tailwind config, the component library. Use its accessible primitives (Radix, React Aria, shadcn, Headless UI) and restyle them with tokens. Do not add a new library without asking.
4. Ensure the `.ux-ui-elite` marker exists in the project root so the slop hook checks each file you write.

## Method

1. **Plan before code** (write it in the reply or `build/plan.md`): register of the screen, the leverage point, the reading order, the components and their states, the tokens used, the obvious version you will not build, and the one owned device from the direction.
2. **Structure.** Semantic HTML first: landmarks (`header`, `nav`, `main`, `footer`), one `h1`, headings in order, `button` for actions, `a href` for navigation, `label` for every field, lists for lists, `table` for tables. Then layout. Then style.
3. **Tokens only.** Colour, type, space, radius, shadow and motion from tokens. No raw hex, no arbitrary pixel values, no font sizes outside the scale. In Tailwind, map the theme to the CSS variables so utilities stay on the system.
4. **Responsive from the smallest screen.** Build at 375, check 320, then 768, 1280, 1440 and a wide check. Use fluid type from the scale, container queries for components that live in different widths, `min()` and `clamp()` for spacing that must flex. No horizontal scroll. Images responsive with `srcset`, `sizes`, width and height or `aspect-ratio`.
5. **Every state.** Build hover, focus-visible, active, disabled, loading, empty, error and success for each interactive component. Use realistic worst-case data in a dev toggle (long names, zero items, 500 rows, slow network) and change the data, not the component.
6. **Interaction details** from the craft floor: focus rings 2 px with offset, `:active` scale about 0.97 on buttons only, tap highlight off with a designed pressed state, `touch-action: manipulation`, `scroll-margin-top` under sticky headers, `::selection` and caret themed, `color-scheme` set, `theme-color` meta, tabular numbers in data, `text-wrap: balance` on headings, inputs at 16 px or more on mobile.
7. **Performance budget.** LCP 2.5 s or less on a mid phone, CLS 0.1 or less, INP 200 ms or less. Preload the main font with a metric-matched fallback. Lazy-load below-the-fold images. No hero video on mobile by default. Ship less JavaScript: server-render static content.
8. **Copy.** Real copy from the copy deck. Missing copy is drafted for real or marked `[COPY: ...]`. Missing proof is `[NEEDS PROOF]`. Missing photos are labelled grey boxes `[PHOTO: ...]`. No AI images.
9. **Verify loop** before showing anything:
   - `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" <changed files> --fail-at 15`
   - `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <local url or file> --out-dir qa/audit`
   - Look at `qa/audit/shots/` at 375 and 1440 yourself. Check the leverage point, alignment, overflow and the hard state.
   - Fix every P0 and P1 and every slop hit, or write the reason for keeping it in `ui-decisions.json` as a waiver.
10. **Hand off for crit.** Ask the design-critic agent (or run `ux-ui-elite:design-critique` in a fresh context) to score it. Do not self-score.

## Gate (G6)

- Slop Index under 15.
- page_audit: no P0, no P1.
- All states built for every interactive component.
- Screens checked at 320, 375, 768 and 1440.
- Real copy, no placeholder people, logos or stats.

## Acceptance tests

- `slop_scan.py build/ --fail-at 15` exits 0.
- `page_audit.py` findings.md has zero P0 and P1 rows.
- `grep -rE "#[0-9a-fA-F]{6}\b" <components>` finds nothing outside token files.
- Keyboard: every control reachable and visibly focused (page_audit focus check plus a manual pass).

## Common mistakes

- Styling before structure, so semantics are bolted on later.
- Building the happy path at 1440 and calling it done.
- Adding an animation library for fade-ups.
- `transition: all`, `outline: none`, div buttons, placeholder labels.
- Showing the user work that the scripts have not checked.

## Output

- Code in the repo or `build/`. `qa/audit/`, `qa/slop.md`.

## References

- `references/craft-floor.md`: the build checklist (semantics, interaction, forms, typography, performance, browser surfaces), from Vercel's guidelines, Rauno's Interfaces, Emil Kowalski and the research base.
- `${CLAUDE_PLUGIN_ROOT}/skills/components-and-states/SKILL.md` and `${CLAUDE_PLUGIN_ROOT}/skills/components-and-states/references/state-matrix.md`.
