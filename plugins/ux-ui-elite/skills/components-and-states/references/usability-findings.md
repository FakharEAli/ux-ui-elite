# Usability findings: forms, errors, empty states, loading, Core Web Vitals

Source: R3 section 3.

## 3. Usability research findings with numbers

### 3.1 Checkout and forms (Baymard). V [Baymard cart abandonment](https://baymard.com/lists/cart-abandonment-rate)

The page was dated 28 Oct 2026. Data comes from 50 studies, 2006 to 2025.

| Metric | Value |
|---|---|
| Average documented cart abandonment | **70.22%** (range 55 to 84%) |
| Average US checkout | **23.48 form elements** by default (**14.88 fields**) |
| Ideal checkout | **12 to 14 elements** (**7 to 8 fields**) |
| Conversion lift from a better checkout design | **35.26%** |

Abandonment reasons, excluding the 42% who were "just browsing":

| Reason | Share |
|---|---|
| Extra costs too high | 40% |
| Delivery too slow | 20% |
| Didn't trust the site with card details | 19% |
| Forced account creation | 18% |
| Checkout too long or complicated | 17% |
| Website errors or crashes | 17% |
| Returns policy unsatisfactory | 13% |
| Couldn't see the total up front | 12% |
| Card declined | 10% |
| Not enough payment methods | 9% |

**Plugin rules:**
- Show the full cost early.
- Offer guest checkout.
- Keep default fields to 8 or fewer. Combine name fields and hide "Address line 2" behind a link.
- Show trust signals next to card fields.

**GOV.UK question pages.** V [GOV.UK Design System](https://design-system.service.gov.uk/patterns/question-pages/)
- Start with one question per page.
- Use the label or legend as the page heading.
- Always include a Back link, and never break the browser back button.
- Label the button "Continue," not "Next."
- Mark optional fields with "(optional)." Never mark mandatory fields with asterisks.
- Ask for each piece of information only once per journey (this matches WCAG 3.3.7).
- Avoid range sliders.
- Test the form without a progress indicator first.

### 3.2 Reading on the web

- Users read **at most 28%** of the words on an average page visit, and **about 20%** is more realistic. Each additional 100 words adds only **4.4 s** of time on page (45,237 page views). V [NN/g](https://www.nngroup.com/articles/how-little-do-users-read/)
- Rules: front-load content, write layer-cake headings, cut word count by about 50% for web copy. The cut figure is NN/g folklore. U

### 3.3 Placeholder text and labels. V [NN/g placeholders](https://www.nngroup.com/articles/form-design-placeholders/)

Placeholders used as labels cause seven problems:
- they disappear and strain memory
- answers are harder to review
- error recovery is harder
- keyboard users skip past them
- filled fields get overlooked
- they get mistaken for default values
- they mean extra effort

They also typically have low contrast, and some screen readers don't announce them.

**Rule:** use a persistent visible label outside the field. A floating label is an acceptable compromise. A placeholder is only for a format example, and it must not be the only hint.

### 3.4 Inline validation and error messages

- Inline validation in the Etre/Wroblewski 2009 study (n=22, 6 form variants): **+22% success rate**, **−42% completion time**, plus fewer errors and higher satisfaction. Validate after the user leaves a field (on blur), not while they type, and never on an empty field the user just passed. L [A List Apart](https://alistapart.com/article/inline-validation-in-web-forms/). Baymard reports that 31% of sites have no inline validation. L
- **Error message guidelines.** V [NN/g](https://www.nngroup.com/articles/error-message-guidelines/)
  - *Visibility:* place the message near the error source. Use redundant, high-contrast indicators, never colour alone. Match prominence to severity. Don't show errors too early.
  - *Communication:* plain language, the specific problem, a constructive remedy, positive and non-blaming tone, no humour.
  - *Efficiency:* prevent errors, **preserve the user's input**, suggest fixes, teach how the system works.
- **Test:** submit each form empty, then with one invalid value per field. Every error must:
  1. appear next to its field
  2. say what is wrong and how to fix it
  3. be programmatically associated with the field (`aria-describedby`, `aria-invalid="true"`)
  4. keep the other input intact
  5. be summarized at the top on submit, with focus moved there (GOV.UK error summary pattern). L

### 3.5 Empty states (NN/g "Designing empty states in complex applications," 2020). L

An empty state should:
- say why the view is empty
- give the next step, with a CTA
- show what the populated state will look like (starter content or a sample)
- distinguish "no data yet" from "no results for this filter" (offer to clear filters) and from "error" (offer retry)

**Test:** load each list, table, and search with zero items. A blank area is a fail.

### 3.6 Response time, loading, and perceived performance

| Limit | Meaning | Rule | Source | Tag |
|---|---|---|---|---|
| **0.1 s** | Feels instantaneous, like direct manipulation | No indicator needed | [NN/g response times](https://www.nngroup.com/articles/response-times-3-important-limits/) | V |
| **1 s** | Flow of thought stays intact. The user notices the delay. | Over about 1 s, signal that work is happening | same | V |
| **10 s** | Limit of attention | Over 10 s: percent-done indicator and a way to interrupt | same | V |
| RAIL | Visible response ≤ **100 ms**. Handle input in ≤ **50 ms**. Frame budget **10 ms** (16 ms theoretical at 60 fps). Idle work in ≤ 50 ms chunks. First load interactive ≤ 5 s on mid-range mobile over slow 3G. Repeat loads < 2 s. | | [web.dev RAIL](https://web.dev/articles/rail) | V |
| **Skeleton screens** | Under 10 s and full-page loads only. Must be wireframe-like (not just header and footer). | | [NN/g skeleton screens](https://www.nngroup.com/articles/skeleton-screens/) | V |
| **Spinners** | About 2 to 10 s, for a single module | | same | V |
| **Progress bars** | Over 10 s, and for process tasks (uploads, conversions) | | same | V |
| **No indicator** | Under 1 s (an indicator only distracts) | | same | V |

### 3.7 Core Web Vitals. V [web.dev/vitals](https://web.dev/articles/vitals)

| Metric | Good | Needs improvement | Poor |
|---|---|---|---|
| **LCP** | ≤ **2.5 s** | 2.5 to 4.0 s (L) | > 4.0 s (L) |
| **INP** | ≤ **200 ms** | 200 to 500 ms (L) | > 500 ms (L) |
| **CLS** | ≤ **0.1** | 0.1 to 0.25 (L) | > 0.25 (L) |

Assessed at the **75th percentile** of page loads, segmented by mobile and desktop. All three metrics must pass. The "good" values are V. The other bands appear only in web.dev graphics, so they are L (widely documented).
- **Test:** field data from CrUX or PageSpeed Insights. Lab data from Lighthouse or the `web-vitals` JS library. INP is field-only in practice; use Total Blocking Time (TBT) as the lab proxy.

### 3.8 Touch targets and link affordance

- NN/g: physical **1 cm x 1 cm** minimum (Parhi, Karlson & Bederson 2006). Average fingertip is 1.6 to 2 cm. V [NN/g](https://www.nngroup.com/articles/touch-target-size/)
- Platform and WCAG values are in §4.6.
- **Link affordance:** underline links in body text. Colour alone fails WCAG 1.4.1 unless there is 3:1 contrast with the surrounding text *plus* another cue on hover and focus. L (NN/g "Guidelines for visualizing links"; WCAG technique G183)

### 3.9 Scrolling

- Users do scroll, but attention drops below the fold. NN/g's 2018 eye-tracking found about **57%** of viewing time above the fold and **74%** in the first two screenfuls. L (NN/g "Scrolling and attention," 2018)
- **Rule:** the value proposition and primary CTA go in the first viewport at 375x812 and 1440x900. Avoid "false floors": full-bleed sections that look like the end of the page.

---

