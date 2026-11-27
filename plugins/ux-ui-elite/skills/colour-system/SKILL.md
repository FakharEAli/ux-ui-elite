---
name: colour-system
description: >-
  Build or fix an interface colour system in a perceptual space: brand-derived 12-step OKLCH
  scales, tinted neutrals, semantic roles (text, surface, border, primary, focus, states),
  a designed dark theme, and WCAG 2.2 plus APCA checks on every pair (palette.py,
  contrast.py). Use when the user asks "pick a colour palette", "our colours look cheap",
  "add dark mode", "fix contrast", "make colour tokens", "the UI is too purple", or a project
  reaches gate G5. Not for choosing a logo colour from scratch (a brand job).
argument-hint: "[brand hex, tokens file, or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Colour system: neutral chrome, colour that means something

Elite interfaces are mostly neutral. Colour appears where it carries meaning: the one primary action, selection, status, data. Stripe rebuilt its palette in a perceptual space so every hue at a given step has the same visual weight and passes contrast. Linear generates whole themes from three inputs in LCH. The AI default is the opposite: indigo-violet gradients, neon glows on near-black, and five accent colours of equal weight.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and the brief's brand inputs.
2. Read `references/colour-science.md` for sourced thresholds.
3. Get the brand colour as a hex. If there is none, do not invent "a nice blue". Ask, or derive candidates from the art direction and the open positions in the research map.

## Method

1. **Generate the system** from the brand colour (and an accent only if the brand truly has one):
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/palette.py" --brand "#hex" [--accent "#hex"] --name <project> --out-dir system/`
   It writes `tokens.css`, `tokens.json` (DTCG), `palette.md` and `palette.html`. It exits 1 if any role pair fails. Fix every failure before using the palette.
2. **Read the warnings.** If the brand colour is in the AI-default violet band, keep it only if it is a real brand asset, then make type, layout and one owned device carry the distinctiveness.
3. **Allocate.** Neutrals carry about 80 to 90 percent of the surface. Brand step 9 is for the one primary action per view and key moments. 60-30-10 is a starting point, not a law: content-led products (photo, video, documents) stay almost all neutral.
4. **Roles, not colours.** Components use only role tokens (`--color-text`, `--color-surface`, `--color-border`, `--color-primary`, `--color-focus-ring`, state colours). A raw hex in a component is a defect.
5. **States.** Danger, warning, success and info each get a solid, a text and a subtle background. Never use colour alone for meaning: pair it with an icon, a label or a pattern (about 8 percent of men of European ancestry have red-green colour vision deficiency).
6. **Dark theme.** Use the generated dark scale. Raised surfaces get lighter, not shadowed. No pure black backgrounds or pure white text for long reading. Reduce saturation on large dark-mode fills. Check focus rings and borders again on dark.
7. **Check every real pair**, including text on tinted surfaces, links in body text, placeholder text (3:1 minimum and never the only label), disabled states, chart colours on their background, and text on images:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/contrast.py" --css system/tokens.css`
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/contrast.py" --pairs "#fg:#bg,..." --size 14 --weight 600`
   WCAG 2.2 AA is the gate. APCA Lc 75 for body text and Lc 60 for other text is the elite target.
8. **Data colours.** For charts, use a sequential scale from one hue for magnitude, a diverging scale around a meaningful midpoint, and up to 6 to 8 categorical hues of equal lightness. Check each against colour-blind simulation (Chrome DevTools rendering, emulate vision deficiencies).
9. **Write the reasons** in `system/palette.md`: why this hue, what each role is for, what never to do.

## Gate (part of G5)

- `palette.py` and `contrast.py` exit 0.
- Components reference role tokens only.
- Dark theme designed and checked, if in scope.
- No meaning carried by colour alone.

## Acceptance tests

- `slop_scan.py build/` reports no purple-gradient, default-indigo-primary, neon-glow or gradient-bg finding.
- `grep -rE "#[0-9a-fA-F]{3,6}\b" build/ --include=*.{css,tsx,jsx,vue,svelte}` finds hex values only in token files.
- `page_audit.py` reports no contrast failure and 10 or fewer text colours.

## Common mistakes

- Opacity on brand colour for secondary text. Use a tuned neutral step instead.
- A different accent for each feature card. Colour as decoration dilutes the signal.
- Inverting the light theme for dark mode.
- Red for a primary call to action, which reads as an error.
- Picking from colour-psychology charts. Meaning comes from the category and the brand.

## Output

- `system/tokens.css`, `system/tokens.json`, `system/palette.md`, `system/palette.html`

## References

- `references/colour-science.md`: OKLCH, contrast research, colour vision deficiency, dark mode rules, with sources.
- `${CLAUDE_PLUGIN_ROOT}/scripts/palette.py --help` and `contrast.py --help`.
