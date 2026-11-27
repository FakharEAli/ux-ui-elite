---
name: design-system-tokens
description: >-
  Build or audit a design system: DTCG design tokens in three tiers (primitive, semantic,
  component) for colour, type, space, radius, elevation, motion and breakpoints, output as
  CSS variables and a Tailwind or framework theme, a component inventory with states, usage
  docs with reasons, and governance (lint, coverage, contribution). Use when the user asks
  "create a design system", "set up design tokens", "make our UI consistent", "Tailwind
  theme from our brand", "document our components", or a project reaches gate G5. Not for a
  one-screen mockup.
argument-hint: "[project folder or existing tokens / tailwind config]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Design system and tokens: few inputs, many coherent outputs

Elite systems generate a lot from a little. Linear's themes come from three inputs. Polaris reached about 90 percent coverage, so a single library update changed 86 percent of the admin. Carbon builds everything on an 8 px unit and a 2x grid. A system is the reason a product stays elite after the first release. Without it, every new screen drifts.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and `${CLAUDE_PLUGIN_ROOT}/references/project-layout.md`.
2. Find what exists: grep the codebase for colours, font sizes, spacing values, radii, shadows and z-index. An existing Tailwind config, CSS variables or a component library sets the starting point.
3. Generated foundations come from the other skills: colour (`palette.py`), type (`type_scale.py`), space, radius and elevation (layout-and-spacing), motion (motion-and-interaction).

## Method

1. **Audit what exists** (for redesigns). Count distinct values in code:
   `grep -rhoE "#[0-9a-fA-F]{6}\b" src | sort | uniq -c | sort -rn | head -40`
   and the same for `font-size`, `rounded-`, `shadow-`, `p-`, `gap-`. Run `page_audit.py` on three key screens. Write the counts in `system/audit-of-current.md`. This becomes the case for the system.
2. **Three token tiers.**
   - Primitive: the raw scales (`brand-1..12`, `neutral-1..12`, `space-1..n`, `text-xs..6xl`, `radius-1..4`, `dur-fast`).
   - Semantic: roles that components use (`color-text`, `color-surface-raised`, `color-border`, `color-primary`, `space-inset-md`, `radius-control`, `shadow-overlay`, `ease-enter`).
   - Component (only when a component truly needs its own): `button-height-md`, `input-border-color-focus`.
   Components reference semantic tokens only. Primitives are never used directly in components.
3. **Format.** Source of truth in DTCG JSON (`$value`, `$type`, aliases with `{path}`). Build to CSS custom properties (`system/tokens.css`), and to the stack's theme: a Tailwind `@theme` block (v4) or `theme.extend` (v3) that maps utilities to the variables, so `bg-primary` means `var(--color-primary)`. Themes (dark, high contrast, brands) switch semantic values, never component code.
4. **Components.** Inventory from components-and-states. For each: anatomy, props or variants (keep few), states, do and do not with real content, accessibility notes (keyboard, ARIA pattern), and the reason it exists.
5. **Docs with reasons.** `system/README.md`: principles (three to five, each a choice someone could disagree with), how to use tokens, when to add a component, and why each foundation is set the way it is.
6. **Governance.** Add a lint step: no raw hex, no off-scale spacing, no raw font sizes in components (`slop_scan.py` arbitrary-px and the grep checks). A coverage check: share of components from the system on key screens. A contribution rule: who approves new tokens or components, and how deprecations happen.
7. **Mark the project.** Create the `.ux-ui-elite` marker in the project root so the slop hook checks every front-end file written from now on.

## Gate (part of G5)

- DTCG source exists, builds to CSS variables and the framework theme.
- Every semantic colour pair passes `contrast.py`.
- Components reference semantic tokens only.
- Docs explain the reason for each foundation.

## Acceptance tests

- `python3 -m json.tool system/tokens.json > /dev/null` exits 0.
- `grep -rE "#[0-9a-fA-F]{6}\b" src/components` returns nothing.
- `slop_scan.py src/` Slop Index under 15.
- Switching `data-theme="dark"` on the root changes the theme with no component edits.

## Common mistakes

- Hundreds of tokens nobody understands. Start with the scales and 20 to 40 semantic roles.
- Naming tokens by value (`blue-button`) instead of role (`color-primary`).
- A component for every screen variant. Fewer components with good props.
- A system documented once and never updated. Document while building.

## Output

- `system/tokens.json`, `system/tokens.css`, framework theme file, `system/components.md`, `system/README.md`, `system/audit-of-current.md`.

## References

- `${CLAUDE_PLUGIN_ROOT}/references/research/R2-agencies-case-studies.md`: Linear, Polaris, Carbon, Airbnb DLS, Material 3, Geist case studies.
- `${CLAUDE_PLUGIN_ROOT}/scripts/palette.py`, `type_scale.py`, `contrast.py`.
