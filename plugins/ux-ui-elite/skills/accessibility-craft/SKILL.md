---
name: accessibility-craft
description: >-
  Make an interface accessible to WCAG 2.2 AA as a design quality, not a checkbox: contrast
  (WCAG and APCA), visible focus, target size, keyboard and screen reader behaviour,
  semantic HTML and ARIA patterns, forms, motion, zoom and reflow, cognitive load, and a
  measured audit with page_audit.py and contrast.py plus manual keyboard and screen reader
  passes. Use when the user asks "is this accessible", "WCAG audit", "fix accessibility",
  "make it work with a screen reader", "keyboard navigation", "European Accessibility Act",
  or a project reaches gate G7. Not a legal opinion.
argument-hint: "[url, file or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, Skill
---

# Accessibility craft: the floor every elite interface stands on

About one in four adults has a disability, and everyone is situationally impaired (sun on a phone, one hand on a train, a slow connection, a migraine). Elite teams treat accessibility as a quality bar: Stripe rebuilt its colour system for contrast, GOV.UK says "this is for everyone", Material 3 exceeded tap and contrast standards in its research. WCAG 2.2 AA is the legal floor in many markets (European Accessibility Act from June 2025, ADA, Section 508).

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` rule 7 and `references/wcag-22-reference.md` (the full AA checklist with the 2.2 additions, APCA bands, ARIA patterns, platform targets).
2. Install the browser tooling once: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/setup_env.sh"` (reuses an existing venv when present).
3. This skill gives a technical audit, not a legal compliance statement. Say so in every report.

## Method

1. **Automated pass.**
   `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <url or file> --out-dir qa/audit`
   This covers contrast per text run, targets under 24 px, unnamed controls, unlabeled fields, missing alt, lang and title, heading order, landmarks, zoom lock, reduced motion, horizontal scroll and focus visibility on the first 25 controls. Automated checks find about a third of real issues. The rest is manual.
2. **Contrast in detail.** Check states the page audit cannot see (hover, focus, disabled, error, placeholder, text on images) with `contrast.py --pairs`. Non-text contrast 3:1 for input borders, icons that carry meaning, focus rings and chart marks.
3. **Keyboard pass** (record in `qa/a11y-manual.md`): Tab through every core flow. Focus is always visible (2 px or more, 3:1), never hidden behind sticky headers (2.4.11), in a logical order. Enter and Space activate. Esc closes overlays and returns focus. Arrow keys inside composite widgets (tabs, menus, listboxes, grids). A skip link to main content. No keyboard traps.
4. **Screen reader pass.** VoiceOver on macOS and iOS at minimum (NVDA on Windows when possible). Check: page title, landmarks, heading outline, every control's name, role and state, form labels and errors announced, live regions for async updates (toasts, validation, loading), images described or hidden, the reading order matches the visual order.
5. **Zoom and reflow.** 200 percent zoom without loss. 400 percent (320 CSS px wide) without horizontal scroll except for data tables and maps. Text spacing override (line height 1.5, paragraph 2x, letter 0.12em, word 0.16em) does not break layout.
6. **Forms and authentication (2.2).** Visible labels, errors identified in text, suggestions given, no re-entering data already given (3.3.7 Redundant Entry), paste and password managers allowed, no cognitive puzzles to log in (3.3.8).
7. **Pointer and touch (2.2).** Targets 24 x 24 px minimum or enough spacing (2.5.8). Every drag action has a single-pointer alternative (2.5.7). 44 px targets on touch products as the house rule.
8. **Motion and time.** Reduced motion honoured. No content flashes more than 3 times a second. Pause, stop or hide for moving content over 5 s. Time limits can be extended.
9. **Cognitive accessibility.** Plain language, consistent navigation and help in the same place (3.2.6), one thing per page for complex public forms, no memory load across screens.
10. **Fix and re-test.** Use native HTML first (`button`, `a`, `label`, `fieldset`, `dialog`, `details`). Use ARIA only when HTML cannot express it, following the ARIA Authoring Practices pattern exactly. Re-run step 1 after fixes.
11. **Report** in `qa/accessibility-report.md`: every issue with the WCAG criterion number, severity (P0 blocks a task for a group of users, P1 serious, P2 moderate, P3 minor), evidence (screenshot or selector), the fix, and the status.

## Gate (part of G7)

- `page_audit.py` has no a11y, colour, targets or forms finding at P0 or P1.
- Keyboard and screen reader passes recorded for each core flow.
- Reflow at 320 px and 200 percent zoom checked.

## Acceptance tests

- `contrast.py --css system/tokens.css` exits 0.
- `slop_scan.py` shows no outline-none, zoom-disabled, img-no-alt or div-button finding.
- The report cites a WCAG criterion for every issue.

## Common mistakes

- An overlay widget or "accessibility toolbar" as the fix. They do not fix the code and often make things worse.
- `aria-label` on everything, or ARIA roles on divs instead of native elements.
- Removing focus outlines because they look ugly. Design a good focus ring instead.
- Testing only with automated tools.
- Colour as the only signal for errors, status or links in body text.

## Output

- `qa/audit/` (measured), `qa/a11y-manual.md`, `qa/accessibility-report.md`

## References

- `references/wcag-22-reference.md`: WCAG 2.2 AA criteria with tests, APCA bands, ARIA patterns, platform target sizes, sources.
- `${CLAUDE_PLUGIN_ROOT}/references/audit-checklist.md`: the full testable checklist, section A is the hard gate.
