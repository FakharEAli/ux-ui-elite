# The UX UI Elite rubric

Twelve dimensions, weighted to 100. Score each 0 to 10 with one line of evidence that quotes the screen, file or measurement. `score.py` computes the weighted total and applies the caps. The anchors below exist so two critics score the same screen within one point of each other.

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/score.py" rubric` to print the weights.

## How to score

1. Measure first (`page_audit.py`, `slop_scan.py`, `contrast.py`). Read the screenshots at actual size, then at 25 percent zoom (the squint test).
2. Score each dimension against the anchors. Pick the anchor the work fully meets, not the one it nearly meets.
3. One line of evidence per score. "Feels clean" is not evidence. "Body 16/1.5 on a 1.2 scale, 64ch measure, one family, two weights" is.
4. If your gut and the number differ by more than a point, take the lower one and say why.
5. Ask the 30k question for the whole surface: would a top studio (Work and Co, Locomotive, Linear's own team) sign this off? Yes or no, with one reason.

## Caps

| Condition | Cap |
|---|---|
| A deceptive pattern is present | 4.0 |
| Any open P0 (blocks a task, legal or safety risk, broken on mobile) | 5.0 |
| Slop Index 60 or more | 5.5 |
| Text fails WCAG 2.2 AA contrast | 6.0 |
| Keyboard focus not visible | 6.5 |
| Slop Index 35 to 59 | 7.0 |

## Bands

| Score | Band | What it means |
|---|---|---|
| 9.5 to 10 | Award level (top 0.1 percent) | Site of the Day or Linear-grade craft. Every detail survives zoom. Distinct with the logo removed. |
| 9.0 to 9.4 | Elite (top 1 percent) | Nothing to fix that a user would notice. Minor polish only. |
| 8.0 to 8.9 | Strong professional | Solid, consistent, accessible. Lacks a distinct idea or the last 10 percent of polish. |
| 7.0 to 7.9 | Competent but generic | Works. Reads as a well-used template or a common design system with light theming. |
| 5.5 to 6.9 | Template or below par | Visible inconsistency, weak hierarchy, slop tells, or accessibility gaps. |
| under 5.5 | Amateur or broken | Tasks fail, contrast fails, mobile breaks, or it is heavy AI slop. |

## Anchors per dimension

### 1. Clarity and hierarchy (12)
- **3**: You cannot tell what this is or what to do in 5 seconds. Several things shout. Three or more filled buttons compete.
- **6**: The headline says what it is, but the eye path wanders. Secondary content competes with the primary action.
- **8**: One leverage point dominates through size, contrast, position and isolation. One primary action. The 5-second test passes.
- **9.5**: The hierarchy is obvious at thumbnail size. Every screen answers who, what and why next. Emphasis comes from de-emphasising the rest, not from adding.

### 2. Usability and flows (12)
- **3**: A core task fails or dead-ends. Errors erase input. Navigation hides the main task.
- **6**: Tasks complete with friction: extra steps, unclear labels, a confirmation for everything, lost state on refresh.
- **8**: Core tasks are fast and forgiving. Nielsen's ten hold. Undo beats confirm. URL holds state. Back works.
- **9.5**: The flow anticipates the next question (totals shown, objections answered in place). Expert paths exist (shortcuts, bulk actions) without hurting novices.

### 3. Typography (10)
- **3**: Many sizes and weights with no scale. Body under 15 px or lines over 100 characters. Centered paragraphs.
- **6**: A readable default sans with a loose scale. Leading and tracking untouched. Proportional numbers in tables.
- **8**: A real scale (6 to 9 steps), 1 or 2 families with roles, 2 or 3 weights, 45 to 75 character measure, leading tightens as size grows, tabular numbers, balanced headline wraps.
- **9.5**: Type is the identity. Display cut, optical sizes, tracking tuned per size, real quotes and ellipses, no widows. You can recognise the brand from the type alone.

### 4. Colour (7)
- **3**: Default palette or AI purple gradients. Colour as decoration. Text fails contrast.
- **6**: A brand colour on neutrals, but too many accents, untuned greys, or dark mode by inversion.
- **8**: Neutral-led, perceptual scales (OKLCH or similar), colour reserved for meaning and the one primary action, semantic states, every pair passes.
- **9.5**: An ownable colour use that is part of the brand memory. Dark mode is a designed theme with elevation by lightness. Data colours are distinguishable for colour-blind users.

### 5. Layout, spacing and rhythm (9)
- **3**: Random spacing, misaligned edges, overflow on mobile.
- **6**: Mostly consistent but uniform spacing, so groups do not read as groups. Generic section rhythm.
- **8**: A grid and a 4 or 8 px scale. Tight within groups, loose between. Edges align across sections. Density fits the task.
- **9.5**: Composition has intent and pace (dense, calm, release). One deliberate break of the grid that earns attention. Optical alignment everywhere.

### 6. Components and states (8)
- **3**: Only default states. No focus, loading, empty or error states. div buttons.
- **6**: Hover and disabled exist. Empty and error states are generic. Loading is a lone spinner. Buttons reflow while loading.
- **8**: Every state designed and distinct: hover, focus-visible, active, disabled, loading, empty, error, success. Skeletons match layout. Components behave the same everywhere.
- **9.5**: Lists, tables and forms are the most refined parts. Inline editing, optimistic updates with undo, keyboard support, and edge cases (long names, zero data, thousands of rows) all designed.

### 7. Content and microcopy (8)
- **3**: Lorem ipsum, slop phrases, Title Case Everywhere, "Submit".
- **6**: Clear but generic. Vague headlines. Errors say "Something went wrong".
- **8**: Specific, verb-led, sentence case. Headlines make a checkable claim. Errors say what happened and how to fix it. Real data in every view.
- **9.5**: The voice is distinct and useful. Copy answers the user's objection at the point of doubt. Every word earns its place. Numbers are specific and sourced.

### 8. Accessibility (10)
- **3**: Contrast fails on body text, no focus, zoom disabled, fields without labels.
- **6**: Contrast mostly passes. Focus exists but is faint. Some targets under 24 px. Headings out of order.
- **8**: WCAG 2.2 AA met: 4.5:1 and 3:1, visible focus 2 px at 3:1, targets 24 px or more, labels, landmarks, keyboard and screen reader pass on core flows, reduced motion honoured, reflow at 320 px.
- **9.5**: Accessibility shapes the design: APCA Lc 75 or more on body text, 44 px touch targets, skip links, live regions for async updates, cognitive load kept low, tested with assistive tech.

### 9. Distinctiveness and craft, anti-slop (9)
- **3**: Heavy AI slop: purple gradients, gradient text, glass cards, emoji icon tiles, blob backgrounds, fake logos. Swap test fails.
- **6**: Clean but generic. Could be any startup on the same stack. A few template tells.
- **8**: A clear idea in the UI itself: an owned type choice, colour use or graphic device. No template tells. Detail polish holds at 200 percent zoom.
- **9.5**: Unmistakable with the logo removed. A signature interaction or system that rivals would be embarrassed to copy. Nested radii, icon alignment and optical spacing are perfect.

### 10. Interaction and motion (5)
- **3**: Fade-up on everything, transition: all, slow ease-in-out on frequent actions, no reduced-motion support.
- **6**: Feedback exists but timing is generic and some motion is decorative.
- **8**: Feedback in 100 ms. Transitions 150 to 300 ms, ease-out on enter, from their physical source, interruptible. No motion on keyboard or high-frequency actions. Reduced motion becomes a fade.
- **9.5**: One signature motion idea used consistently. Springs for direct manipulation. Motion explains cause and effect and makes the product feel faster.

### 11. Performance and perceived speed (5)
- **3**: LCP over 4 s, layout shifts over 0.25, heavy hero video on mobile.
- **6**: LCP 2.5 to 4 s, some shift, spinners for everything.
- **8**: LCP 2.5 s or less, CLS 0.1 or less, INP 200 ms or less, sized images, preloaded fonts with fallback metrics, skeletons that match layout.
- **9.5**: Instant-feeling: optimistic UI, prefetching, local-first where it fits. First content under 1 s on a mid phone.

### 12. Trust, ethics and persuasion (5)
- **3**: Any deceptive pattern (it also caps the total at 4.0). Fake proof. Hidden costs.
- **6**: Honest but thin. Proof is vague. Prices or terms take effort to find.
- **8**: Real, specific proof with names and numbers. Clear totals and terms before commitment. Cancel is as easy as subscribe.
- **9.5**: Persuasion helps the user decide: objections answered in place, honest comparison, the reassurance shown where doubt happens ("Free cancellation before 26 March").
