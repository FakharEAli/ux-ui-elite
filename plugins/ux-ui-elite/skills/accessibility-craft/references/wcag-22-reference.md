# Accessibility reference: WCAG 2.2 AA, APCA, ARIA patterns, platform targets

Source: R3 UX science research, section 4.

## 4. Accessibility

### 4.1 Status of the standards

- **WCAG 2.2** is a W3C Recommendation, **12 Dec 2024** version. It removes 4.1.1 Parsing (obsolete). V [W3C](https://www.w3.org/TR/WCAG22/)
- **WCAG 3.0** is a Working Draft dated **10 Sep 2026**. It says "the contrast algorithm used in WCAG 3 is yet to be determined" and uses placeholder thresholds. **WCAG 3 is not normative for conformance. APCA is not a WCAG requirement.** V [W3C](https://www.w3.org/TR/wcag-3.0/)
- The plugin gates on **WCAG 2.2 AA** and reports APCA as advisory.

### 4.2 WCAG 2.2 AA checklist (A + AA success criteria)

Tags: **V** for the criteria and numbers checked in this session (contrast, reflow, text spacing, hover, flashes, pause, focus not obscured, dragging, target size, consistent help, redundant entry, authentication). **L** for criteria taken from the standard without re-reading their text this session.

| SC | Level | Requirement (short) | Test method |
|---|---|---|---|
| 1.1.1 Non-text content | A | Text alternative for images, icons, controls. Decorative images use `alt=""`. | axe-core plus manual review that the alt text means something |
| 1.2.1–1.2.5 Media | A/AA | Captions (prerecorded and live AA), audio description (AA) | Manual |
| 1.3.1 Info and relationships | A | Semantics in markup: headings, lists, tables, labels, landmarks | axe plus the accessibility tree (agent-browser snapshot) |
| 1.3.2 Meaningful sequence | A | DOM order matches reading order | Tab through, or read the page with CSS turned off |
| 1.3.3 Sensory characteristics | A | Instructions don't rely only on shape, position, or sound | Copy review |
| 1.3.4 Orientation | AA | Not locked to portrait or landscape | Rotate the device or emulator |
| 1.3.5 Identify input purpose | AA | `autocomplete` tokens on personal-data fields | Script: check that inputs carry `autocomplete` |
| 1.4.1 Use of colour | A | Colour is not the only visual means | Greyscale screenshot |
| 1.4.2 Audio control | A | Auto-playing audio over 3 s can be paused or muted | Manual |
| **1.4.3 Contrast (minimum)** | AA | **4.5:1** for text. **3:1** for large text (≥ **18 pt / 24 px**, or **14 pt / 18.66 px bold**). V | Script: compute WCAG luminance ratios on rendered colours (axe color-contrast) |
| 1.4.4 Resize text | AA | 200% zoom with no loss of content | Browser zoom to 200% |
| 1.4.5 Images of text | AA | Use real text | Manual |
| **1.4.10 Reflow** | AA | No 2-D scrolling at **320 CSS px** wide (vertical content) or **256 CSS px** high. V | Set the viewport to 320 px. `document.documentElement.scrollWidth <= 320` |
| **1.4.11 Non-text contrast** | AA | **3:1** for UI component boundaries, states, focus indicators, and meaningful graphics. V | Script plus manual (input borders, icons, chart lines) |
| **1.4.12 Text spacing** | AA | No loss of content when line-height = **1.5x**, paragraph spacing = **2x**, letter spacing = **0.12x**, word spacing = **0.16x**. V | Inject the text-spacing bookmarklet CSS, then look for clipping or overlap |
| **1.4.13 Content on hover or focus** | AA | Dismissible (Esc), hoverable, persistent. V | Hover tooltips, press Esc, move the pointer onto the tooltip |
| 2.1.1 Keyboard | A | All functions work from the keyboard | Tab, Shift+Tab, Enter, Space, arrow keys |
| 2.1.2 No keyboard trap | A | Focus can always leave | Tab through modals and embeds |
| 2.1.4 Character key shortcuts | A | Single-key shortcuts can be turned off or remapped | Manual |
| 2.2.1 Timing adjustable | A | Turn off, adjust, or extend time limits (≥ 20 s warning) | Manual |
| **2.2.2 Pause, stop, hide** | A | Auto-moving content lasting **> 5 s** can be paused. V | Carousels and marquees must have a pause control |
| **2.3.1 Three flashes** | A | ≤ **3 flashes per second**. V | PEAT tool, or manual frame review |
| 2.4.1 Bypass blocks | A | Skip link or landmarks | First Tab shows "Skip to content" |
| 2.4.2 Page titled | A | A descriptive `<title>` | Script |
| 2.4.3 Focus order | A | Logical order | Tab through |
| 2.4.4 Link purpose (in context) | A | No bare "click here" | Script: list link texts |
| 2.4.5 Multiple ways | AA | Search, sitemap, or nav | Manual |
| 2.4.6 Headings and labels | AA | Descriptive | Manual |
| 2.4.7 Focus visible | AA | A visible focus indicator | Tab through and screenshot |
| **2.4.11 Focus not obscured (minimum)** | AA *(new)* | A focused element is not *entirely* hidden by author content such as sticky headers or cookie bars. V | Tab through with sticky elements present. Check the focused element's rect against overlay rects. |
| 2.5.1 Pointer gestures | A | Multipoint or path gestures have a single-pointer alternative | Manual |
| 2.5.2 Pointer cancellation | A | Actions fire on up-event, or can be aborted | Manual |
| 2.5.3 Label in name | A | The accessible name contains the visible label | Script: compare `innerText` with the accessible name |
| 2.5.4 Motion actuation | A | Shake or tilt has a UI alternative and can be turned off | Manual |
| **2.5.7 Dragging movements** | AA *(new)* | Every drag function can be done with a single pointer *without dragging*, unless dragging is essential. V | Find every draggable item (sortable lists, sliders, maps, kanban). Each needs buttons, a menu, or tap-to-move. |
| **2.5.8 Target size (minimum)** | AA *(new)* | Targets ≥ **24 x 24 CSS px**, or spaced so that a **24 px diameter circle** centred on each does not intersect another target. Exceptions: equivalent control, inline text, user-agent default, essential. V | Script: measure every interactive rect. For undersized ones, run the circle-overlap test. |
| 3.1.1 Language of page | A | `<html lang>` | Script |
| 3.1.2 Language of parts | AA | `lang` on foreign-language passages | Manual |
| 3.2.1 / 3.2.2 On focus / on input | A | No unexpected context change | Manual |
| 3.2.3 Consistent navigation | AA | Same relative order across pages | Compare pages |
| 3.2.4 Consistent identification | AA | Same function, same label | Manual |
| **3.2.6 Consistent help** | A *(new)* | Help mechanisms (human contact details, contact mechanism, self-help, chatbot) stay in the **same relative order** across pages. V | Compare the DOM order of help links across ≥ 3 pages |
| 3.3.1 Error identification | A | Errors identified in text | Submit invalid input |
| 3.3.2 Labels or instructions | A | Visible labels | Manual (see placeholders, §3.3) |
| 3.3.3 Error suggestion | AA | Suggest a fix | Manual |
| 3.3.4 Error prevention (legal, financial, data) | AA | Reversible, checked, or confirmed | Manual |
| **3.3.7 Redundant entry** | A *(new)* | Information already entered in the same process is auto-populated or selectable, unless re-entry is essential, needed for security, or the data is no longer valid. V | Walk multi-step flows. A repeated address or email field must be pre-filled, or have a "same as" option. |
| **3.3.8 Accessible authentication (minimum)** | AA *(new)* | No cognitive function test (remembering a password, solving a puzzle, transcribing a code) unless there is an **alternative**, a **mechanism** to help, **object recognition**, or **personal content**. In practice: allow paste and password managers, support passkeys or magic links, no text CAPTCHA without an alternative. V | Script: password and OTP inputs must not block paste (`onpaste` returning false). `autocomplete="current-password"` / `"one-time-code"` present. Manual: CAPTCHA has an alternative. |
| 4.1.2 Name, role, value | A | Custom widgets expose name, role, and state | Accessibility tree check, APG patterns (§4.5) |
| 4.1.3 Status messages | AA | Status announced without a focus move (`role="status"`, `aria-live`) | Screen reader, or a DOM check for live regions on toasts and "saved" messages |

**New in 2.2 but AAA (advisory only):**
- 2.4.12 Focus not obscured (enhanced): no part of the focused element hidden
- **2.4.13 Focus appearance**: indicator area ≥ a **2 CSS px thick perimeter** of the unfocused component, with ≥ **3:1** contrast between the focused and unfocused states
- 3.3.9 Accessible authentication (enhanced): no object-recognition or personal-content exceptions

V [WCAG 2.2](https://www.w3.org/TR/WCAG22/)

**Recommended house rule** (stronger than AA): meet 2.4.13 anyway. Use a 2 px solid outline with a 2 px offset at ≥ 3:1 against the adjacent colours.

### 4.3 Contrast: WCAG 2 vs APCA

- WCAG 2 contrast ratio = (L1 + 0.05) / (L2 + 0.05), where L is relative luminance in sRGB. Known flaw: it overstates contrast for dark colour pairs and understates it for some light pairs. L
- **APCA Lc bands** ([APCA in a Nutshell](https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html), "candidate" for WCAG 3, not adopted). V

| Lc | Use |
|---|---|
| **90** | Preferred for body text: 18 px/300, 14 px/400 (and ≥ 12 px/400 for non-body text). Also a suggested *maximum* for big bold text over 36 px. |
| **75** | Minimum for body text columns: 24 px/300, 18 px/400, 16 px/500, 14 px/700. |
| **60** | Minimum for other content text: 24 px/400, 21 px/500, 18 px/600, 16 px/700 (and 48/200, 36/300). Add Lc 15 to use these as body text. |
| **45** | Large headlines (36 px regular, 24 px bold), fine-detail pictograms, outline icons. |
| **30** | Absolute minimum for spot-readable text: placeholders, disabled text, large solid icons. |
| **15** | Absolute minimum for non-text that must be discernible (dividers, thick focus outlines ≥ 5 px). Below this, treat it as invisible. |

The sizes assume an x-height ratio of about 0.52 (Helvetica or Arial).
- **Plugin policy:** pass WCAG 2.2 (hard gate) **and** aim for APCA Lc 75+ on body text and Lc 60+ on UI text (soft gate). APCA is especially useful for dark mode, where WCAG 2 is permissive.

### 4.4 Other accessibility essentials

- **Reduced motion:** honour `prefers-reduced-motion: reduce` (WCAG technique C39). Vestibular reactions include dizziness, nausea, and headaches, sometimes severe enough to need bed rest. SC 2.3.3 (AAA) says interaction-triggered motion can be turned off. The plugin treats this as **required**. V [W3C Understanding 2.3.3](https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html)
  - About 35% of US adults aged 40 or over have shown vestibular dysfunction (Agrawal et al. 2009, *Arch Intern Med*). L
- **Cognitive accessibility.** The COGA "Making Content Usable" W3C Group Note (29 Apr 2021) has **8 objectives**. V [W3C](https://www.w3.org/TR/coga-usable/)
  1. Help users understand what things are and how to use them
  2. Help users find what they need
  3. Use clear and understandable content
  4. Help users avoid mistakes and know how to correct them
  5. Help users focus
  6. Ensure processes do not rely on memory
  7. Provide help and support
  8. Support adaptation and personalization
- **Screen reader patterns:**
  - one `<h1>`, and no skipped heading levels
  - landmarks: `banner`, `navigation` (labelled if there is more than one), `main` (only one), `contentinfo`, `search`, `form`, `region` (labelled), `complementary`. V ([Material 3](https://m3.material.io/foundations/designing/structure), which lists the 8 landmark roles)
  - live regions for async results
  - focus moves into a modal on open and returns to the trigger on close
  - icon buttons need an accessible name
- **WCAG 1.4.8 Visual presentation** (AAA, advisory): ≤ 80 characters per line, line spacing ≥ 1.5, paragraph spacing ≥ 1.5x line spacing, no justified text. L

### 4.5 ARIA Authoring Practices Guide (APG)

The APG has 30 patterns. V [W3C APG](https://www.w3.org/WAI/ARIA/apg/patterns/): Accordion, Alert, Alert and Message Dialogs, Breadcrumb, Button, Carousel, Checkbox, Combobox, Dialog (Modal), Disclosure, Feed, Grid, Landmarks, Link, Listbox, Menu and Menubar, Menu Button, Meter, Radio Group, Slider, Slider (Multi-Thumb), Spinbutton, Switch, Table, Tabs, Toolbar, Tooltip, Tree View, Treegrid, Window Splitter.

**Plugin rules:**
- First rule of ARIA: prefer native HTML (`<button>`, `<dialog>`, `<details>`, `<select>`).
- For custom widgets, implement the APG keyboard model. Key points (L, from the APG pattern pages):
  - **Tabs:** arrow keys move between tabs; Tab moves into the panel; `aria-selected`.
  - **Menu button:** Enter, Space, or Down arrow opens it; Esc closes it and focus returns to the button.
  - **Modal dialog:** traps focus, closes on Esc, has `aria-modal="true"`, and is labelled by its title.
  - **Combobox:** `aria-expanded`, `aria-activedescendant`.
  - **Switch:** `role="switch"` with `aria-checked`.

### 4.6 Platform target sizes

| Platform | Value | Source | Tag |
|---|---|---|---|
| WCAG 2.5.8 (AA) | ≥ **24 x 24 CSS px**, or the spacing circle | W3C | V |
| WCAG 2.5.5 (AAA) | ≥ **44 x 44 CSS px** | W3C | V |
| Apple iOS/iPadOS | Default **44 x 44 pt**, minimum **28 x 28 pt**. macOS 28/20. tvOS 66/56. visionOS 60/28. watchOS 44/28. Padding about **12 pt** around bezelled elements, about **24 pt** around borderless ones. | [Apple HIG Accessibility](https://developer.apple.com/design/human-interface-guidelines/accessibility) (via HIG JSON) | V |
| Material 3 | Touch targets ≥ **48 x 48 dp** (about **9 mm**). Recommended 7 to 10 mm. Pointer targets ≥ **44 x 44 dp**. Space targets ≥ **8 dp** apart. | [M3 Designing](https://m3.material.io/foundations/designing/structure) | V |
| NN/g | ≥ **1 x 1 cm** physical | NN/g | V |

**Plugin default:** 44 x 44 px for touch and 24 x 24 px absolute minimum on pointer-only dense UI, with ≥ 8 px gaps.

**Apple text and contrast** (HIG accessibility). V
- Default and minimum text sizes:

| Platform | Default | Minimum |
|---|---|---|
| iOS/iPadOS | 17 pt | 11 pt |
| macOS | 13 pt | 10 pt |
| tvOS | 29 pt | 23 pt |
| visionOS | 17 pt | 12 pt |
| watchOS | 16 pt | 12 pt |

- Support text enlargement of **≥ 200%** (140% on watchOS).
- Contrast: **4.5:1** for text up to 17 pt, **3:1** for 18 pt and up or bold text.
- Check contrast in both light and dark appearances. Support Increase Contrast.

---

