# Colour science

Source: R3 section 6.

## 6. Colour science

| Topic | Rule | Test | Tag |
|---|---|---|---|
| **Perceptual colour spaces** | Build palettes in **OKLCH / OKLab** (Ottosson 2020). It predicts perceived lightness, chroma, and hue far better than HSL, which makes yellow and cyan look much lighter than blue at the same "L." OKLab is now in CSS Color 4/5, Photoshop gradients, Unity, and Godot. | Convert the palette to OKLCH. Steps at the same scale level should have similar L (±0.03). | V [Ottosson](https://bottosson.github.io/posts/oklab/) |
| **Consistent lightness palettes** | Stripe rebuilt its colours in a perceptual space so that every hue at the same level has the same visual weight and predictable contrast ("at each level, no single colour appears to take priority"). | Pick any two hues at the same step. Their contrast against white should be about equal. | V [Stripe 2019](https://stripe.com/blog/accessible-color-systems) |
| **Radix 12-step scale** | 1–2 app and subtle backgrounds. 3–5 component background, hover, active. 6–8 borders (7 is the interactive border, 8 the strong border and focus ring). 9–10 solid fill and its hover. 11 low-contrast text. 12 high-contrast text. Steps 11 and 12 are guaranteed **APCA Lc 60 / Lc 90** on step 2. | Map every token to a step role. Text must use only 11 or 12. | V [Radix](https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale) |
| **60-30-10** | About 60% dominant neutral, 30% secondary, 10% accent. An interior-design rule of thumb, with no UX research behind it. Useful as a way to constrain the accent area. | Estimate the area: share of accent-coloured pixels in the screenshot should be ≤ about 10–15% | U |
| **Semantic colour** | Separate brand tokens from semantic ones: `success`, `warning`, `danger`, `info`, `focus`, `link`. Never reuse `danger` red for brand. Always pair with an icon or text (WCAG 1.4.1). | Token audit. Greyscale screenshot: is status still clear? | L |
| **Colour vision deficiency** | Red-green deficiency affects about **8% of men and 0.4% of women** of European ancestry, and 4 to 6.5% of Chinese and Japanese men. | Chrome DevTools → Rendering → "Emulate vision deficiencies" (protanopia, deuteranopia, tritanopia, achromatopsia). Charts must not rely on red vs green. | L [Birch 2012, JOSA A](https://pubmed.ncbi.nlm.nih.gov/22472762/) |
| **Dark mode** | Avoid pure black. Material's baseline surface is **#121212**. Show elevation with **lighter** surfaces (Material 2 used a white overlay whose opacity rises with elevation; M3 uses tonal surfaces). **Desaturate** accents (Material uses tone 200 of primary, which meets 4.5:1 on all elevations). Re-check contrast in dark mode; Apple requires checking both appearances. Respect the system setting rather than an app-only toggle (Apple). | Render with `prefers-color-scheme: dark`. Check the background is not #000 (unless OLED or video is intentional), surfaces step up in lightness with elevation, accent chroma is lower than light mode, and all pairs pass. | L (Material) / V (Apple HIG dark mode, accessibility) |

---

