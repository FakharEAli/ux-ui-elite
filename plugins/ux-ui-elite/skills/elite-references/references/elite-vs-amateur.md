# Elite versus amateur signals

Source: R2 agencies and case studies research, section 3. Every row there carries a URL and a V, L or U tag.

### 3a. Recurring patterns behind the elite work

| Pattern | Evidence |
|---|---|
| **Restraint as signature** | Locomotive's two typefaces and four styles with one transition (V). Polaris "designed by subtraction" (L). GDS "Do less" (V). |
| **Perceptual colour maths** | Stripe in CIELAB (V). Linear in LCH with 3 inputs (V). |
| **Neutral chrome, semantic colour** | Polaris moved to black so green and red carry meaning (L). Linear explored with black and white opacities first (V). |
| **Typographic systems over font piles** | Inter plus Inter Display (Linear, V). Geist Sans and Mono (V). Custom type as identity (Locomotive, V). |
| **Single spatial unit** | Carbon's 8px mini unit and 2x rule (V). |
| **Density chosen for the job** | Linear raised navigation density (V). Polaris made text smaller for merchants (L). GDS uses one question per page for low-confidence users (V). Density follows the user, not fashion. |
| **Motion tuned to frequency** | No animation on keyboard actions, under 300ms (Emil, V). A named curve, Snappy (Polaris, L). |
| **Interruptible, physical motion** | Rauno (V), Emil (V), Vercel (V). |
| **All states designed** | Vercel: empty, sparse, dense, error (V). Airbnb: components declare their required elements (V). |
| **Performance as design** | Virgin America: 2 s load, 850kb (V). Awwwards Developer Award includes WPO (L). |
| **Real data in mocks** | Polaris "Mimic real merchants" (L). |
| **Volume of exploration** | Hundreds of Linear screens (V). Polaris told designers to diversify and not fall for one idea (L). |
| **Ruthless prioritisation of the core task** | Virgin's 60-second booking (V). GDS "start with user needs" (V). |
| **Systems that ship redesigns** | Polaris: 86% of the admin changed automatically (L). Airbnb: about 50 screens in hours (V). |
| **Accessibility as a quality bar, not a checkbox** | Stripe (V), GDS "This is for everyone" (V), M3 exceeded tap and contrast standards (V), Linear's contrast slider (V), Cannes 2025 GP for accessible captions (V). |

### 3b. 45 elite signals (each visible on a real screen)

Typography
1. One or two families with a deliberate display cut for headings (for example Inter Display or Geist), and no more than about 4-6 text styles on a screen.
2. Body text 15-17px on desktop and at least 16px for inputs on mobile. Line length about 60-75 characters.
3. Tracking tightens as headings get larger. Display type has slightly negative letter-spacing; small caps or labels have positive tracking.
4. Tabular numbers in tables, prices, timers and anything compared.
5. Curly quotes, real ellipses (…), en dashes in ranges, non-breaking spaces between number and unit.
6. No widows or orphans in headlines (balanced wrapping).
7. Hierarchy comes from weight, size and colour together, not size alone. Secondary text uses a tuned grey from the scale, not opacity on brand colour.

Colour
8. Neutral chrome. Colour shows up only where it means something (status, primary action, selection).
9. Scales built in a perceptual space: at a given step, every hue has the same visual weight.
10. Dark mode is a separate, tuned theme: elevated surfaces get lighter, borders get subtler, text isn't pure #FFF on pure #000.
11. All text passes 4.5:1, large text 3:1. Focus rings pass 3:1 against their surroundings.
12. One accent colour, used sparingly. The primary button is the most saturated thing on the screen.

Space and layout
13. Every gap is a multiple of one base unit (4 or 8px). Spacing varies on purpose: tight inside a group, loose between groups.
14. Optical alignment: icons nudged ±1px, play triangles offset, text cap-height aligned with icons.
15. Type sits on the padding edge. Columns and baselines line up across cards.
16. Density suits the task: data tools are compact (rows of about 28-36px), marketing pages are generous.
17. Lists and tables are the most refined components on the screen, since they repeat most.
18. Nested radii are consistent: inner radius = outer radius − padding.
19. Icons are one family with one stroke weight, and that weight matches the neighbouring text.

States and behaviour
20. Hover, active, focus-visible, disabled, loading, empty, error and success are all designed and look different from each other.
21. Empty states explain what will appear and offer one clear next action.
22. Skeletons match the final layout exactly, so nothing shifts on load.
23. Loading buttons keep their label width and add a spinner, so there is no reflow.
24. Optimistic UI with undo on destructive or reversible actions, rather than a confirmation dialog for everything.
25. The URL reflects filters, tabs and selection, and Back works.
26. Keyboard: visible focus ring, logical tab order, Esc closes, shortcuts shown in menus and tooltips.
27. Hit targets of at least 24px (44px on touch) even when the icon is smaller.
28. Tooltips: delay on the first, instant for its peers. Inline help preferred over tooltips.

Motion
29. UI transitions of about 150-300ms, ease-out on enter. Springs for direct manipulation.
30. Motion starts from its physical source: a popover grows from its trigger, a toast from its edge.
31. Animations can be interrupted (close mid-open with no jump).
32. No animation on high-frequency or keyboard actions (command palette open, list navigation).
33. Reduced-motion users get a fade, not nothing and not the full movement.
34. One signature motion idea per product (Polaris "Snappy", Locomotive's letter shuffle), used consistently.

Content and copy
35. Labels are verbs that say what happens ("Create issue", not "Submit").
36. Error messages say what happened and how to fix it, in plain words, next to the field.
37. Headlines make a specific claim, using the product's own vocabulary and numbers.
38. Realistic content in every screenshot (real names, varied lengths, messy data), never lorem ipsum.
39. Sentence case throughout, and consistent.

Brand and identity
40. A distinctive asset in the UI itself (a custom typeface, an illustration system, a signature interaction) rather than only a logo in the corner.
41. Imagery is art-directed and consistent (one lighting, crop and grade), or replaced by illustration for performance and voice (Virgin America).
42. The product would still be recognisable with the logo removed.

Performance and polish
43. First content in under about 1-2 s. No layout shift. Images sized, fonts preloaded with fallback metrics.
44. Scrollbars appear only where needed. No horizontal page scroll at 375px. Safe areas respected.
45. Chrome feels native on each platform (window controls, back and forward behaviour, system font sizes).

### 3c. 45 amateur, template or AI-generated signals (each visible on a real screen)

Visual clichés
1. A purple-to-blue (or indigo-violet) gradient hero on a white or near-black background.
2. A gradient on headline text (`background-clip: text`) used as the main expressive device.
3. Glassmorphism cards (backdrop blur plus a white 10% border) on a gradient blob background.
4. Glowing orbs or blurred colour blobs floating behind content for "depth".
5. Every card has the same rounded-2xl radius, the same soft shadow and the same 1px border, with nothing to tell them apart.
6. An emoji or generic Lucide icon in a rounded-square tinted tile at the top of every feature card.
7. Three-column feature grids repeated section after section with identical card anatomy.
8. A "trusted by" logo strip of greyed-out generic logos straight after the hero.
9. A centred hero, then features, then testimonials, then pricing, then FAQ, then CTA, with no reason for that order.
10. A pill badge above the hero headline ("New", "Introducing", a sparkle emoji).
11. Default Tailwind palette values (indigo-500, slate-900) with no tuning.
12. Pure black #000 or pure white text in dark mode. Dark mode made by inverting colours.
13. Drop shadows on everything, or shadows with no consistent light source.
14. Stock 3D renders or abstract AI imagery unrelated to the product.

Typography and copy
15. Inter, Poppins or the system default with no display cut, no tracking adjustments and no hierarchy beyond size.
16. Too many weights and sizes on one screen (8 or more styles), or every heading bold and large.
17. Straight quotes, three dots instead of an ellipsis, hyphens in ranges.
18. Headlines like "Unlock the power of…", "Supercharge your workflow", "Seamless", "Revolutionize", "All-in-one platform", "Built for the future".
19. Title Case On Every Label And Button.
20. Em-dash-heavy, tricolon-heavy copy ("Fast. Simple. Powerful.").
21. Lorem ipsum, or identical-length placeholder names (John Doe, Jane Smith, Acme Inc).
22. Proportional numbers jumping around in tables and counters.
23. Widowed single words on headline second lines.

Layout and space
24. Spacing values that aren't on any scale (13px, 22px, 37px), so visual rhythm is uneven.
25. Equal spacing everywhere, so groups don't read as groups.
26. Content stretched to full width on ultra-wide screens. Line lengths over 100 characters.
27. Icons misaligned with text baselines, or of mixed families and stroke weights.
28. Nested radii that don't match (inner radius larger than or equal to outer).
29. Horizontal scroll or overflowing text at 375px.
30. A dashboard with a sidebar, 4 KPI cards with up and down arrows, a line chart and a table, all as identical cards with no real priority.

States and behaviour
31. Only the default state designed. Hover is just a lower opacity. No focus ring, or the browser default ring removed.
32. A blank screen or a lone spinner instead of an empty state with guidance.
33. Spinners that flash for 50ms, or skeletons that don't match the final layout (layout shift).
34. Confirmation modals for every action and no undo.
35. Buttons that resize or reflow when they show a loading state.
36. `div` and `button` elements used as links, so Cmd-click and middle-click don't work. Filters lost on refresh.
37. Disabled zoom, blocked paste, inputs under 16px that make iOS zoom.

Motion
38. Every element fades up on scroll (staggered "reveal" animations) regardless of content.
39. `transition: all 0.3s` on everything, animating layout properties and causing jank.
40. Long (500ms or more) ease-in-out animations on frequent interactions. Bouncy springs on serious data tools.
41. Parallax or a custom cursor added for "premium" feel with no idea behind it.
42. No reduced-motion handling.

Identity and integrity
43. Colour used as decoration rather than meaning (five accent colours, rainbow status chips of equal weight).
44. Swap test fails: replace the logo with a rival's and nothing else needs changing.
45. Generic illustrations (flat people with oversized limbs, abstract blobs) or mismatched icon packs.

### 3d. The 20 most important signals for an audit rubric

| # | Elite (check for it) | Amateur (flag it) |
|---|---|---|
| 1 | Neutral chrome; colour only where it means something | Purple or blue gradient hero or gradient headline text |
| 2 | Perceptual colour scale with equal weight per step | Default Tailwind palette, no tuning |
| 3 | 1-2 families, a display cut, few styles | Many styles, or Inter or Poppins with no hierarchy craft |
| 4 | Every gap on a 4 or 8px scale; tight inside groups, loose between | Off-scale or uniform spacing |
| 5 | Optical alignment of icons to text, type on the padding edge | Icons misaligned, mixed icon sets |
| 6 | All states designed: hover, focus, loading, empty, error | Only the default state; no focus ring |
| 7 | Skeletons match the layout; no layout shift | Flashing spinners, shifting layout |
| 8 | Motion 150-300ms ease-out, interruptible, from its physical source | Fade-up-on-scroll for everything, `transition: all` |
| 9 | No animation on keyboard or high-frequency actions | Slow animations on frequent actions |
| 10 | Reduced-motion fallback | None |
| 11 | Specific, verb-led microcopy in sentence case | "Unlock / Supercharge / Seamless", Title Case |
| 12 | Realistic data in every view | Lorem ipsum, John Doe |
| 13 | Tabular numbers, curly quotes, real ellipsis | Straight quotes, jumping numbers |
| 14 | Density chosen for the task | One generic density everywhere |
| 15 | List and row components are the most refined | Identical card grids for everything |
| 16 | 4.5:1 text contrast, visible 3:1 focus rings | Low-contrast grey text on tinted backgrounds |
| 17 | URL as state, real links, keyboard operable | div-buttons, filters lost on refresh |
| 18 | Distinctive in-UI asset; passes the no-logo swap test | Glass cards, blob backgrounds, emoji feature tiles |
| 19 | Under 2 s first content, no horizontal scroll at 375px | Heavy hero video, overflow on mobile |
| 20 | Hierarchy: one primary action per view | Several competing primary buttons |

---

