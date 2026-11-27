---
name: motion-and-interaction
description: >-
  Design interaction feedback and motion that explains change: response timing, durations
  by distance and size, easing (ease-out enter, ease-in exit, springs for direct
  manipulation), origin-aware transitions, interruptibility, frequency rules, reduced-motion
  fallbacks, performance (transform and opacity only), and motion tokens. Use when the user
  asks "add animations", "make it feel smooth", "micro-interactions", "the transitions feel
  cheap", "animate this modal", "add hover effects", or a project reaches gate G5. Not for
  video or motion graphics production.
argument-hint: "[component, screen or project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Motion and interaction: motion is information

Motion should explain what changed, where something came from and what will happen next. Emil Kowalski's rule set and Rauno Freiberg's "Invisible Details" are the craft benchmarks: under 300 ms, ease-out, from the physical source, interruptible, and no animation on keyboard or high-frequency actions. The AI default is the opposite: every section fades up on scroll, `transition: all 0.3s`, and cards that scale on hover.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and `references/motion-science.md` (sourced thresholds).
2. Know the product's frequency profile: what users do hundreds of times a day must not animate.

## Method

1. **Feedback first.** Every action gets a visible response within 100 ms (pressed state, optimistic change, progress). If the result takes longer than 400 ms to 1 s, show progress in place.
2. **Motion tokens.** Define durations and easings as tokens:
   - `--dur-instant: 0ms` (keyboard and high-frequency actions)
   - `--dur-fast: 120ms` (hover, press, small toggles, tooltips)
   - `--dur-base: 200ms` (menus, popovers, small panels)
   - `--dur-slow: 300ms` (dialogs, sheets, page-level changes)
   - Never over 500 ms for UI. Larger distance and size take a little longer.
   - `--ease-out: cubic-bezier(0.2, 0, 0, 1)` for entering, `--ease-in: cubic-bezier(0.4, 0, 1, 1)` for exiting, `--ease-in-out: cubic-bezier(0.65, 0, 0.35, 1)` for moves on screen. Springs (stiffness and damping, no fixed duration) for drag, swipe and anything the finger controls.
3. **Origin and direction.** Popovers grow from their trigger (`transform-origin` at the trigger). Toasts enter from their edge. Sheets from their side. Navigation forward slides one way, back the other. Do not scale from zero: start at 0.95 to 0.98 with opacity.
4. **Frequency rules.** No animation for the command palette, list navigation by keyboard, typing, tab switching in tools used all day. Hover effects on the label or icon, not lifting whole cards.
5. **Interruptible.** Closing a menu while it opens reverses from where it is. Use CSS transitions (they retarget) or springs, not keyframes, for state changes.
6. **Content is not decoration.** No scroll-reveal on body content by default. Reserve scroll-linked motion for brand storytelling pages where it carries meaning, and keep text readable without it.
7. **One signature idea** per product (a particular spring, a letter shuffle on headlines, a progress gesture), used consistently. Not ten effects.
8. **Performance.** Animate only `transform` and `opacity` (and `filter` sparingly). Never `transition: all`. Avoid animating layout (width, height, top, left). Use `will-change` only during the animation. Test on a mid-range phone at 60 fps.
9. **Reduced motion.** Under `@media (prefers-reduced-motion: reduce)` replace movement with a short fade or an instant change. Never just remove feedback. No parallax, no auto-playing carousels, no flashing over 3 times a second, and a pause control for anything that moves for more than 5 s.
10. **Write the spec** in `system/motion.md`: tokens, which components animate and how, what never animates, and the reduced-motion behaviour.

## Gate (part of G5)

- Motion tokens exist. Components use them.
- A reduced-motion rule exists and is tested.
- No animation on keyboard or high-frequency actions.

## Acceptance tests

- `slop_scan.py` reports no transition-all, hover-scale or fade-up-everything finding (or each is a written, reasoned exception).
- `page_audit.py` reports no "animated elements and no prefers-reduced-motion rule" finding.
- Manual: open and close every overlay quickly twice. Nothing jumps. Toggle the OS reduced-motion setting and repeat.

## Common mistakes

- Ease-in on entering elements (feels sluggish). Use ease-out.
- Long, bouncy springs in serious data tools.
- Animating everything the same way, so nothing stands out.
- Parallax and custom cursors added for a "premium" feel with no idea behind them.

## Output

- `system/motion.md`, motion tokens in `system/tokens.css`.

## References

- `references/motion-science.md`: durations, easing, perception, vestibular safety, with sources.
