# Audit checklist: testable pass and fail

Source: R3 UX science research, section 10. Hard gates are marked.

## 10. Audit checklist (testable pass/fail)

Method key: **S** = script (agent-browser plus JS or axe), **T** = third-party tool, **M** = manual by a person or the agent reviewing screenshots, **R** = needs research participants. Viewports: **375x812**, **1440x900**, and **320** wide for reflow. Each line is **PASS only if every condition holds**.

### A. Accessibility (hard gates, WCAG 2.2 AA)

| ID | Check | Pass condition | Method |
|---|---|---|---|
| A1 | Text contrast | Every text node ≥ 4.5:1. Large text (≥ 24 px, or ≥ 18.66 px bold) ≥ 3:1. | S: axe `color-contrast` on the rendered page, in light **and** dark mode |
| A2 | Non-text contrast | Input borders, icons, focus ring, chart marks ≥ 3:1 against adjacent colours | S + M: sample pixels and compute the ratio |
| A3 | Colour not the only cue | Greyscale screenshot: errors, status, links, and chart series still distinguishable | M: CSS `filter: grayscale(1)` screenshot |
| A4 | Reflow | At 320 px wide, `scrollWidth ≤ clientWidth`. No content clipped. | S |
| A5 | Text spacing | With line-height 1.5, paragraph spacing 2em, letter spacing 0.12em, word spacing 0.16em injected: no clipping or overlap | S (inject CSS) + M screenshot diff |
| A6 | Zoom 200% | No loss of content or function at 200% | S (CSS zoom or device scale) + M |
| A7 | Keyboard | Every interactive element reachable and operable with Tab, Shift+Tab, Enter, Space, arrows. No traps. | S (tab-walk script recording `document.activeElement`) + M |
| A8 | Focus visible | Every focused element has a visible indicator ≥ 2 px with ≥ 3:1 change (house rule, meets 2.4.13) | S: screenshot each focus state, diff against unfocused |
| A9 | Focus not obscured | No focused element is entirely covered by sticky headers, footers, or cookie bars | S: compare the focused rect with fixed/sticky element rects |
| A10 | Target size | Every target ≥ 24x24 CSS px, or passes the 24 px circle-spacing test. Touch-primary UI ≥ 44x44. | S: enumerate `a, button, input, [role=button]…` rects |
| A11 | Dragging alternative | Every draggable has a non-drag single-pointer alternative | M: list drag handlers (`draggable`, pointermove listeners), check for buttons or a menu |
| A12 | Names and roles | All controls have an accessible name. Icon buttons are labelled. No ARIA errors. | S: axe (`button-name`, `link-name`, `aria-*` rules) |
| A13 | Form labels | Every input has a programmatic label **visible outside the field** (placeholder is not the label) | S: label association + M: visual |
| A14 | Errors associated | Invalid fields set `aria-invalid="true"` and `aria-describedby` points to the error text | S: submit an invalid form, inspect |
| A15 | Status messages | Toasts, "saved," and result counts are in `role=status`, `alert`, or `aria-live` | S |
| A16 | Headings and landmarks | One `h1`, no skipped levels, one `main`, nav labelled when repeated | S |
| A17 | Page language and title | `<html lang>` present. `<title>` unique and descriptive. | S |
| A18 | Link purpose | No link text "click here," "read more," or "learn more" without an accessible-name context | S: list link texts |
| A19 | Consistent help | Help or contact links in the same relative order on ≥ 3 sampled pages | S: compare DOM order |
| A20 | Redundant entry | No repeated request for the same information within a flow without pre-fill or "same as" | M: walk the flow |
| A21 | Accessible authentication | Password and OTP fields allow paste. `autocomplete="current-password"` / `new-password` / `one-time-code` set. CAPTCHA has a non-cognitive alternative. Passkey or magic link offered (recommended). | S + M |
| A22 | Motion pause | Any auto-moving content lasting > 5 s has pause, stop, or hide | M |
| A23 | Flashing | ≤ 3 flashes per second | T: PEAT, or M frame review |
| A24 | Reduced motion | With `prefers-reduced-motion: reduce` emulated, no translate, scale, or parallax animations remain (opacity fades OK) | S: emulate the media feature, then check computed animations |
| A25 | Hover/focus content | Tooltips dismiss with Esc, can be hovered, and persist | M |
| A26 | Input purpose | Personal-data inputs have the correct `autocomplete` tokens | S |
| A27 | Orientation | Works in portrait and landscape | S: viewport swap |
| A28 | Custom widgets | Tabs, menus, dialogs, comboboxes follow the APG keyboard model. A dialog traps focus, closes on Esc, returns focus to its trigger. | M + S: key-sequence script |

### B. Visual, typography, colour (soft gates unless marked)

| ID | Check | Pass condition | Method |
|---|---|---|---|
| B1 | Body size | Computed body `font-size` ≥ 16 px on web. Inputs ≥ 16 px. | S |
| B2 | Line length | Body text 45–80 characters per line at 1440 px (target 60–70) | S: rendered line character count |
| B3 | Line height | Body 1.4–1.6. Headings 1.1–1.3. | S |
| B4 | Type scale | ≤ 8 distinct font sizes per page. ≤ 2 font families. | S |
| B5 | Tabular numerals | Tables, prices, timers use `tabular-nums` | S |
| B6 | APCA (advisory) | Body text ≥ Lc 75 (target 90). UI labels ≥ Lc 60. Placeholder and disabled ≥ Lc 30. | S: APCA-W3 library |
| B7 | Palette lightness | Same-step colours across hues within ±0.03 OKLCH L | S: convert tokens |
| B8 | Semantic tokens | Distinct `success`, `warning`, `danger`, `info`, `focus` tokens. Danger never used as brand. | S: token file audit |
| B9 | Dark mode | Background is not pure #000 (unless intentional OLED or media). Elevated surfaces are lighter than the base. Accents less saturated than light mode. All A1/A2 pairs pass in dark mode. | S + M |
| B10 | CVD safety | Under the protanopia, deuteranopia, and tritanopia emulations, every chart series and status stays distinguishable | T: DevTools vision deficiency emulation + M |
| B11 | One primary CTA | ≤ 1 primary-styled CTA per viewport | M / S: count `.btn-primary` equivalents in view |
| B12 | Blur test | With a 6 px Gaussian blur on the screenshot, the primary CTA or message is the most salient element | M |
| B13 | Grouping (proximity) | Label-to-field gap < field-to-next-group gap | S: measure rects |
| B14 | Accent area | Accent colour ≤ about 15% of viewport pixels (60-30-10 heuristic) | S: pixel histogram (advisory) |

### C. Interaction, feedback, performance

| ID | Check | Pass condition | Method |
|---|---|---|---|
| C1 | LCP | p75 ≤ 2.5 s (field data), or lab LCP ≤ 2.5 s on mobile emulation | T: PageSpeed Insights / CrUX / Lighthouse |
| C2 | INP | p75 ≤ 200 ms (field). Lab: TBT ≤ 200 ms as a proxy. | T: CrUX / web-vitals |
| C3 | CLS | p75 ≤ 0.1 | T |
| C4 | Immediate feedback | Every click or tap produces a visible change within 100 ms | S: Performance trace of interactions |
| C5 | Loading states | 1–10 s waits show a skeleton (full page) or spinner (module). > 10 s shows a percent-done bar and a cancel option. No indicator for < 1 s. | M: throttle the network to Slow 4G |
| C6 | Animation duration | UI transitions 100–500 ms. Micro-feedback ≈ 100–200 ms. Nothing > 500 ms except ambient or hero. | S: computed durations |
| C7 | Easing | Entering uses ease-out or decelerate. Exiting uses ease-in or accelerate. No `linear` on UI motion. | S |
| C8 | Compositor-only | Animations change only `transform` and `opacity`. No layout or paint in the DevTools trace during animation. | S + T |
| C9 | Frame budget | No dropped frames: frames ≤ about 16 ms during scroll and animation on a mid-tier device profile | T: DevTools Performance (4x CPU throttle) |
| C10 | Interruptible motion | Gestures and animations can be interrupted and reversed without jumping | M |
| C11 | State changes visible | Async updates are announced (live region) or animated in place. Focus is managed after route change. | S + M |
| C12 | Undo and escape | Destructive actions have undo or confirmation. Modals close with Esc and a visible close. Wizards have Back. | M |

### D. Forms and content

| ID | Check | Pass condition | Method |
|---|---|---|---|
| D1 | Field count | Checkout or sign-up shows ≤ 8 fields by default (Baymard ideal 7–8) | S: count visible inputs |
| D2 | Guest path | Purchase possible without creating an account | M |
| D3 | Cost transparency | Total cost, including shipping, tax, and fees, is visible before the payment step | M |
| D4 | Inline validation timing | Validates on blur or submit, not on first keystroke. Never flags an empty field the user merely tabbed past. | M: scripted typing |
| D5 | Error message quality | Each error: next to its field, plain language, says how to fix, input preserved, error summary on submit with focus moved there | M |
| D6 | Optional marking | Optional fields labelled "(optional)". No asterisk-only convention. | S: label text scan |
| D7 | Empty states | Every zero-data view explains why, offers a next action, and tells "no data" apart from "no results" and "error" | M: load empty fixtures |
| D8 | Scannability | Headings make sense on their own (layer-cake). Key info in the first 2 paragraphs. Lists for 3+ parallel items. Distinct first words in list items. | M |
| D9 | Reading level | Consumer copy Flesch-Kincaid grade ≤ 8 (advisory) | S: readability script |
| D10 | Link affordance | Body links underlined, or ≥ 3:1 against surrounding text plus a non-colour cue on hover and focus | S + M |
| D11 | Above the fold | Value proposition and primary CTA visible in the first viewport at 375x812 and 1440x900 | S: screenshot at both sizes |
| D12 | No ad-like content | Critical content not in right-rail, banner, or ad-like styling | M |
| D13 | Working memory | No step needs information that only appeared on an earlier screen | M: task walk |

### E. Ethics (hard gates: refuse and flag)

| ID | Check | Pass condition | Method |
|---|---|---|---|
| E1 | Cancel symmetry | Steps to cancel ≤ steps to subscribe. Cancel reachable online. | M: count clicks |
| E2 | Consent symmetry | "Reject all" has the same prominence and step count as "Accept all" | M |
| E3 | No preselection | No pre-ticked marketing, upsell, or insurance checkboxes | S: `input[type=checkbox]:checked` on load |
| E4 | No fake urgency or scarcity | Timers do not reset on reload. Stock and viewer counts trace to real data. | S: reload and compare + M: data source review |
| E5 | No confirmshaming | Decline options use neutral wording | M: copy review |
| E6 | No hidden costs or subscriptions | Recurring charges and fees disclosed next to the CTA before commitment | M |
| E7 | No disguised ads | Sponsored items labelled clearly | M |
| E8 | No trick wording | No double negatives in consent or opt-out copy | M |
| E9 | No nagging | A dismissed prompt is not shown again in the same session (DSA 25(3)(b)) | M |
| E10 | Honest progress | Progress indicators show real remaining steps | M |
| E11 | Honest social proof and anchors | Reviews, testimonials, and "was" prices are verifiable | M |

### F. Research and measurement (when participants are available)

| ID | Check | Pass condition | Method |
|---|---|---|---|
| F1 | SUS | Mean ≥ 68 (target ≥ 80.3 for "A"), with a 90% confidence interval reported | R |
| F2 | SEQ per task | Each core task mean ≥ 5.5. Tasks < 5.0 get a redesign. | R |
| F3 | Task success | Core tasks ≥ 78% completion (benchmark), with an adjusted-Wald confidence interval reported | R |
| F4 | First click | ≥ 80% correct first click on core tasks (heuristic, since a correct first click means about 87% success) | R / T (first-click tool) |
| F5 | 5-second test | ≥ 80% correctly state the page's purpose (heuristic) | R / T |
| F6 | Qualitative rounds | ≥ 5 users per distinct user group per iteration. Re-test after fixes. | R |
| F7 | Heuristic evaluation | 3–5 evaluators. Every finding has a 0–4 severity. Zero open severity-4 and severity-3 issues at release. | M |
| F8 | IA validation | Card sort n ≥ 15. Tree test task success ≥ 70% (heuristic) before shipping a new navigation. | R / T |
| F9 | Metrics plan | Each major feature has HEART goals, signals, and metrics defined | M |

---

