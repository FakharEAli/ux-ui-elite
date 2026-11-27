---
description: "Build or audit a design system: OKLCH colour, fluid type, space, radius, elevation and motion tokens with contrast checks"
argument-hint: "<brand hex or tokens file or repo> [stack: tailwind|css|react-native]"
---

Build the design system for: $ARGUMENTS

1. If there is no brief, ask the four blockers from `ux-ui-elite:ui-intake` (users, primary action, brand assets, platforms) plus the stack.
2. Dispatch `ux-ui-elite:design-system-engineer` with the inputs. It audits existing values (for a repo), runs palette.py and type_scale.py, writes space, radius, elevation and motion tokens (with `ux-ui-elite:motion-designer` for motion), builds DTCG JSON, CSS variables and the framework theme, and writes the component inventory and docs with reasons.
3. `contrast.py --css system/tokens.css` must exit 0 before the system is handed over.
4. Create the `.ux-ui-elite` marker so the slop hook checks new front-end files.
5. Show the palette preview (`system/palette.html`), the type scale table and the contrast results.
