# Layout rules

## Spacing scale (4 px base)

| Token | px | Typical use |
|---|---|---|
| space-0.5 | 2 | hairline offsets, icon nudges |
| space-1 | 4 | icon to label, tight inline |
| space-2 | 8 | inside a control, between label and field |
| space-3 | 12 | between related fields, list item padding |
| space-4 | 16 | card padding on mobile, phone side margin |
| space-5 | 20 | phone side margin (alternative) |
| space-6 | 24 | card padding desktop, between groups |
| space-8 | 32 | between components in a section |
| space-10 | 40 | section inner spacing on mobile |
| space-12 | 48 | between sub-sections |
| space-16 | 64 | between sections on mobile |
| space-20 | 80 | between sections desktop (product) |
| space-24 | 96 | between sections desktop (marketing) |
| space-32 | 128 | hero and major breaks |

Rule of grouping: the space inside a group is about half the space between groups. Space above a heading is larger than below it, so the heading belongs to what follows.

## Grids and breakpoints

| Width | Columns | Margin | Gutter |
|---|---|---|---|
| 320 to 599 | 4 | 16 to 20 | 16 |
| 600 to 1023 | 8 | 24 to 32 | 16 to 24 |
| 1024 to 1439 | 12 | 32 to 48 | 24 |
| 1440 and up | 12 | auto, content max 1200 to 1280 | 24 to 32 |

Breakpoints come from the content, not devices. Add one where the layout breaks. Check 320 (WCAG reflow), 375, 768, 1024, 1440 and a wide screen at 1920 or more (content must not stretch).

Reading width: 66ch for text. Forms: one column, fields 320 to 480 px wide, labels above.

## Density

| Density | Row height | Text | Use |
|---|---|---|---|
| Compact | 28 to 36 px | 13 to 14 px | Data tools, trading, logs, admin tables for experts |
| Regular | 40 to 48 px | 14 to 16 px | Most apps |
| Comfortable | 48 to 56 px | 16 to 18 px | Public services, onboarding, marketing, touch first |

Touch products keep 44 px targets in any density. A compact table can have 32 px rows if row actions have 44 px hit areas on touch.

## Radius and elevation

- Radius scale of 2 to 4 values, tied to size: small controls 4 to 6, cards 8 to 12, sheets and dialogs 12 to 16. Pills radius = height / 2.
- Nested radius: inner = outer minus padding.
- Elevation tokens: none (most surfaces), raised (menus, popovers), overlay (dialogs), toast. Soft, low-opacity, larger blur, tinted with the surface hue. If you notice the shadow first, it is wrong.
- Dark mode elevation: lighter surface steps, not darker shadows.

## Composition patterns that are not the template

- Asymmetric split: a narrow text column against a large product view.
- A real product screenshot or live component as the hero, cropped to the part that matters.
- Numbered sequence for "how it works" instead of three icon cards.
- A comparison table instead of feature cards when buyers compare.
- Editorial long-form with pull quotes and a strong measure for content-led brands.
- Index or list layouts (rows with metadata) for catalogues and case studies.
- One deliberate break per page: full-bleed image, oversized numeral, a pinned element.

## Optical alignment checklist

- Text aligns to the cap height of adjacent icons, not the icon's box.
- Circular and triangular icons sit 1 to 2 px off mathematical centre.
- Large quotation marks hang outside the text edge.
- Numbers right-aligned in tables with tabular figures.
- Buttons with icons: the icon side gets slightly less padding.
- All-caps labels get extra tracking and sit optically centred in their box.
