# Motion science

Source: R3 section 7.

## 7. Motion and interaction

| Topic | Evidence and threshold | Test | Tag |
|---|---|---|---|
| **Duration** | **100 to 500 ms** overall. About **100 ms** for simple feedback (toggles). **200 to 300 ms** for larger changes (modals). Up to 400 ms for large moves on large screens. **≥ 500 ms "feels like a drag."** Entering takes slightly longer than exiting (about 300 ms in vs 200 to 250 ms out). The more often an animation plays, the shorter and subtler it should be. | Script: read `transition-duration` / `animation-duration`. Flag UI transitions > 500 ms (ambient or hero animations excepted). | V [NN/g](https://www.nngroup.com/articles/animation-duration/) |
| **Material 3 tokens** | short1–4 = 50, 100, 150, 200 ms. medium1–4 = 250–400 ms. long1–4 = 450–600 ms. extra-long1–4 = 700–1000 ms (ambient only). Examples: selection control 200 ms standard, FAB to sheet 400 ms emphasized, card to full screen 500 ms. | Map durations to tokens | V [M3](https://m3.material.io/styles/motion/easing-and-duration/tokens-specs) |
| **Easing** | **Ease-out (decelerate) for entering. Ease-in (accelerate) for exiting.** Avoid linear (NN/g). M3 CSS: standard `cubic-bezier(0.2,0,0,1)`, standard-decelerate `(0,0,0,1)`, standard-accelerate `(0.3,0,1,1)`, emphasized-decelerate `(0.05,0.7,0.1,1)`, emphasized-accelerate `(0.3,0,0.8,0.15)`. | Check the computed timing functions on enter and exit | V |
| **Spring physics** | M3 Expressive moved components to a **spring-based motion physics system**. The easing and duration system is "no longer maintained" but still used for transitions. Springs are defined by stiffness and damping, keep velocity when interrupted, and suit gestures. Apple asks for "realistic feedback motion that follows people's gestures." | Interrupt animations mid-way (drag back). Motion should reverse smoothly, not jump. | V (M3 note; Apple HIG motion) |
| **Purpose of motion** | Apple: add motion purposefully, **make it optional**, don't rely on it to communicate, avoid it on **frequent** interactions, **let people cancel** motion. NN/g: motion should give feedback, prevent disorientation, and build mental models. | Every animation must map to a purpose: feedback, orientation, continuity, or attention. Delete the rest. | V [Apple HIG motion](https://developer.apple.com/design/human-interface-guidelines/motion); NN/g |
| **Vestibular safety** | Honour `prefers-reduced-motion`: replace movement, parallax, zoom, and scroll-jacking with fades or nothing. Avoid parallax and large-area motion. ≤ 3 flashes per second. Pause control for anything moving > 5 s. | Emulate reduced motion in DevTools (Rendering → `prefers-reduced-motion`). No translate or scale animations > a few px should remain. | V (W3C C39, 2.2.2, 2.3.1) |
| **Performance** | Animate only **`transform` and `opacity`** (compositor-only). Avoid animating `top`, `left`, `width`, `height` (layout) or `box-shadow` (paint). Use `will-change` sparingly. Frame budget about **10 ms** (16.7 ms at 60 fps). | DevTools Performance panel: no long frames, no layout or paint during the animation. Script: flag `transition` on layout properties. | V [web.dev animations](https://web.dev/articles/animations-guide); [RAIL](https://web.dev/articles/rail) |
| **Latency perception** | 0–16 ms smooth. 0–100 ms immediate. 100–1000 ms natural. > 1 s focus lost. > 10 s abandonment (RAIL). Direct-manipulation feedback (dragging, inking) needs much lower latency, around 10 ms or less, to feel attached (Ng et al. 2012). | INP ≤ 200 ms. Drag follows the pointer with no visible lag. | V (RAIL) / L (Ng et al. 2012, UIST) |

---

