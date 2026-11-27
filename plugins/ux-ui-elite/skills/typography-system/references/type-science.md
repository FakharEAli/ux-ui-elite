# Typography science

Source: R3 section 5.

## 5. Typography science

| Topic | Evidence and threshold | Test | Tag |
|---|---|---|---|
| **Line length** | Bringhurst: 45 to 75 characters, **66 ideal** for a single column. Baymard: **50 to 75 characters**. WCAG 1.4.8 (AAA): ≤ 80. Evidence for reading *speed* is mixed: Dyson & Haselgrove 2001 and Dyson 2004 found long lines (about 95 to 100 cpl) can be read faster, but comprehension and preference favour moderate lengths. | Script: measure rendered text width ÷ average character width (or count characters in one rendered line) at 1440 px. Fail if > 80 or < 40 for body copy. Use `max-width: 65ch` to 70ch. | L [Baymard](https://baymard.com/blog/line-length-readability); Bringhurst *Elements of Typographic Style*; Dyson 2004 *Visible Language* |
| **Line height** | Body text 1.4 to 1.6 (WCAG 1.4.12 must survive 1.5). Headings 1.1 to 1.25. Long lines need more leading; short mobile lines can use less. | Computed `line-height` ÷ `font-size` | L |
| **Body size** | Web: **16 px minimum**, 16 to 18 px typical for reading, 18 to 21 px for long-form on desktop. iOS: 17 pt default, 11 pt minimum (V, Apple). Material body-large 16 sp (L). Inputs **≥ 16 px** on iOS Safari, which otherwise zooms on focus (L, WebKit behaviour). | Script: computed `font-size` of `p` and `input`. Fail body < 16 px, fail inputs < 16 px. | V/L |
| **x-height** | Perceived size is driven by x-height. At the same px size, a font with a larger x-height (about 0.5 to 0.55 of the em) reads larger. APCA's tables assume 0.52. CSS `font-size-adjust` can normalize fallback fonts. | Inspect the font metrics. Compare the fallback font's x-height to cut layout shift and size drift. | V (APCA assumption) / L |
| **Legibility vs readability** | Legibility = how easily glyphs are told apart (character shapes, ambiguity of Il1 and O0). Readability = how easily text is read (layout, spacing, language). Fix legibility with the typeface choice and readability with the layout. | Glyph test string "Il1 O0 rn m" at UI sizes | L (Tinker 1963; Beier 2012 *Reading Letters*) |
| **Modular scale** | Use one ratio. Mobile about 1.125 to 1.2, desktop about 1.25 to 1.333. Use ≤ 6 to 8 sizes in the whole system. | Script: collect the distinct computed font sizes per page. Flag > 8. | U (Brown, "More meaningful typography," 2011) |
| **Optical sizing** | Variable fonts with an `opsz` axis adapt letterforms to size. Apple's SF uses continuous dynamic optical sizes. CSS `font-optical-sizing: auto`. | Check font-variation settings on display vs caption text | V (Apple HIG typography) / L |
| **Font pairing** | Pair by contrast of role, not similarity. Use one family or superfamily for UI, optionally a second for display or brand. Match x-heights. ≤ 2 families. | Count `font-family` values in use | U |
| **Numerals** | Tabular figures (`font-variant-numeric: tabular-nums`) for tables, prices, timers, and anything that updates, to prevent jitter. Proportional or oldstyle figures for running text. | Script: check the computed `font-variant-numeric` on table cells and counters | L |
| **Dark mode type** | Light text on dark backgrounds looks bolder (irradiation). Reduce weight by about one step, or use a grade axis. Use off-white (not #FFF) on dark grey. Raise line-height slightly. Apple: check contrast in both appearances. | Compare light and dark screenshots. Check that body text weight in dark mode is ≤ the light-mode weight. | U (practitioner consensus) / V (Apple contrast in both modes) |

---

