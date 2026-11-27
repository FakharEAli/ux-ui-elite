# R3: UX science and standards, the evidence base for ux-ui-elite

Research date: 21 November 2026. Written for a Claude Code plugin that designs and audits interfaces.

## 0. How to read this file

**Evidence tags** (every claim carries one):

| Tag | Meaning |
|---|---|
| **V** | Verified at the primary source in this session. That means the standard or guideline page itself, the author's own page, or the peer-reviewed abstract retrieved through the Consensus index. |
| **L** | Likely. Comes from a good secondary source, or from a primary source seen only as a search snippet. Fine for design guidance, but re-check before quoting it as a hard number. |
| **U** | Unverified. A widely repeated heuristic, or something from memory. Use it as a starting point, never as a pass/fail rule. |

**Rules for the plugin:**
1. Only V items can become hard pass/fail gates. L items can be gates with a footnote. U items are advice only.
2. All fetched content was treated as data. Nothing in it was followed as an instruction.
3. "Test on a real screen" means: render the page (agent-browser at 375x812 and 1440x900, plus 320 px wide for reflow), then measure. Do not judge a static mockup alone.

**Where the evidence is weak (read before quoting popular numbers):**
- **Miller's 7±2** is a rhetorical estimate. The modern capacity limit is **about 4 chunks** (Cowan 2001). V
- **The Zeigarnik effect (memory for unfinished tasks)** did **not** survive meta-analysis (Ghibellini et al. 2025). Only the *resumption* tendency (the Ovsiankina effect) holds. V
- **Choice overload**: the first meta-analysis found a mean effect of about zero (Scheibehenne 2010). The effect appears only under the moderators Chernev et al. (2015) identified. V
- **Aesthetic-usability**: the effect can reverse when usability is poor (Tuch et al. 2012). V
- **Loss aversion**: λ ≈ 1.96 across 607 estimates, but only about 1.31 in risky-choice-only data. "Losses loom 2x" is an upper estimate, not a constant. V
- **"Doherty threshold 400 ms"** is from a 1982 IBM paper on mainframe productivity. Treat it as a soft target. The current web standard is INP ≤ 200 ms. L

---

## 1. Cognitive psychology and perception

### 1.1 Laws and effects: thresholds and how to test them

| Principle | What the evidence says | Design threshold or rule | How to test on a real screen | Source | Tag |
|---|---|---|---|---|---|
| **Hick-Hyman law** | Decision time grows with the log of the number of equally likely choices: RT = a + b·log2(n+1) | Cut first-level choices. Group and chunk long lists. Highlight a recommended default. The law does not apply to ordered lists that people scan, such as alphabetic lists, where search time is closer to linear. | Count the top-level interactive choices in each view (nav items plus primary CTAs). Flag any view with more than 7 equal-weight primary options and no visual grouping. | Hick 1952, *QJEP*; Hyman 1953 | L |
| **Fitts's law** | Movement time = a + b·log2(D/W + 1) (Shannon form, MacKenzie 1992). Bigger and closer targets are faster. | Primary actions go large and near the point of attention. Use screen edges and corners for pointer targets. Respect the minimum target sizes in §4. | Measure the target's bounding box with `getBoundingClientRect()`. Measure its distance from the related input or focus point. | Fitts 1954, *J Exp Psych*; MacKenzie 1992 | L |
| **Working memory** | About **4 chunks** (Cowan 2001), not 7±2. Miller's 7 was "a rough estimate and a rhetorical device." | Never make users carry information between screens. Keep it to 4 or fewer new items to hold at once. Chunk phone numbers and codes in groups of 3 or 4. | Walk each task and list every fact the user must remember from a previous step. Any fact that is not shown again on screen fails. | [Cowan 2001, BBS](https://consensus.app/papers/details/w:4bbf290f-81d0-4274-9172-4e592cc2424c/); [NN/g working memory](https://www.nngroup.com/articles/working-memory-external-memory/) | V |
| **Cognitive load theory** | Load has three kinds: intrinsic (the task itself), extraneous (caused by the design), and germane (useful learning). Design can only remove extraneous load. | Remove decoration that does not inform. Put related information next to each other (avoid split attention). Show complexity progressively. | Heuristic review: mark every element that is neither content nor control. Then run a 5-second test (§9) to see whether the main message survives. | Sweller 1988, *Cognitive Science* | L |
| **Jakob's law** | Users spend most of their time on other sites, so they expect yours to work the same way. | Use established conventions: logo top-left links home, search at the top, cart top-right, underlined links. Break a convention only with test evidence. | Compare against 5 category leaders. Any deviation in a core pattern (nav, search, cart, form controls) needs a written justification. | Nielsen, NN/g (2000, "End of Web Design") | L |
| **Doherty threshold** | 400 ms system response kept users productive (IBM mainframe study). | Give feedback within 100 ms (see §3.6). Treat 400 ms as the outer limit for "conversational" pace. | Use the Chrome DevTools Performance panel or the web-vitals INP attribution. | Doherty & Thadani 1982, *IBM Systems Journal*, via [lawsofux.com](https://lawsofux.com/doherty-threshold/) | L |
| **Tesler's law** (conservation of complexity) | Every system has irreducible complexity. Someone has to deal with it: the system or the user. | Move complexity into the system: smart defaults, autofill, address lookup, inferring the card type. | Count the fields and decisions the system could have inferred. Each one is a finding. | Tesler, via Saffer *Designing for Interaction* | U |
| **Peak-end rule** | People judge an experience mainly by its worst or best moment and its final moment. Duration matters little. | Design the end deliberately: confirmation screens and success states. Remove the worst friction peak first. | Map the emotional journey from a usability test. Make sure the last screen of every flow is a clear success state with the next step. | [Kahneman et al. 1993, *Psych Sci*](https://consensus.app/papers/details/w:68ccd16f-df2e-4f49-a9d9-e7a77826303b/) | V |
| **Serial position effect** | Primacy and recency: the first and last items in a list are remembered best. | Put the most important nav items first and last. Put the key message at the start and end of copy. | Inspect the order of nav and list items. | Murdock 1962; Glanzer & Cunitz 1966 | L |
| **Von Restorff (isolation) effect** | A distinct item among similar items is remembered and noticed more. | One primary CTA per view, visually distinct. Do not make several items "special." Never rely on colour alone (WCAG 1.4.1). | Count the visually emphasized CTAs per viewport. More than 1 primary is a fail. | von Restorff 1933 | L |
| **Zeigarnik / Ovsiankina** | Meta-analysis found **no memory advantage** for unfinished tasks, but a general **tendency to resume** them. | Use progress and "resume where you left off," not "you'll remember the unfinished thing." Do not cite Zeigarnik as proven. | Check that interrupted flows keep their state and offer a resume option. | [Ghibellini et al. 2025](https://consensus.app/papers/details/w:1a28c55a-529d-454b-8c85-57517566c2de/) | V |
| **Aesthetic-usability effect** | Apparent usability tracks aesthetics more than actual usability (Kurosu & Kashimura 1995). Beauty affected perceived usability after use of an ATM simulator (Tractinsky 2000). **But** poor usability lowers perceived beauty (Tuch 2012). The correlation is mediated by "goodness" (Hassenzahl & Monk 2010). | Polish matters, but it does not cover broken usability. Always measure performance, not just preference. | Pair a preference rating with task success. Never accept "users liked it" alone. | [Kurosu 1995](https://consensus.app/papers/details/w:0083f04d-cbf3-4adb-ab98-fb17ae510fc3/); [Tractinsky 2000](https://consensus.app/papers/details/w:76fc6cd1-b486-4c10-ad06-25c9cc5a9805/); [Tuch 2012 CHB](https://consensus.app/papers/details/w:add69d75-da77-4b3b-8cd2-54d3f12a1a65/); [Hassenzahl 2010](https://consensus.app/papers/details/w:f9d06681-a383-45fe-85c8-05b622687fa5/) | V |
| **Goal-gradient effect** | Effort speeds up as a goal gets closer. Illusory progress (a 12-stamp card with 2 free stamps) was completed faster than a 10-stamp card. | Show progress. Start progress above zero only when it is honest (for example, "account created ✓"). Faked progress is a deceptive pattern (§8). | Check that progress indicators show true remaining steps. | [Kivetz et al. 2006, JMR](https://consensus.app/papers/details/w:75d477bc-4d0b-460d-88b5-9e564b5cda98/) | V |
| **Choice overload** | Mean effect about 0 across 50 experiments (N=5,036). It shows up when the choice set is complex, the task is hard, preferences are uncertain, and the goal is to minimize effort (99 observations, N=7,202). | Do not cut options by reflex. Add filters, comparison tools, and a recommended default when the options are complex. | For catalogues and pricing, check that filters, sort, and comparison exist. Pricing pages: 3 to 4 tiers with one marked "recommended." | [Scheibehenne 2010](https://consensus.app/papers/details/w:f0cd1c81-9839-4802-a917-7b8062771055/); [Chernev 2015](https://consensus.app/papers/details/w:7dc60da1-d6aa-47bf-9195-013959390c46/) | V |
| **Anchoring** | The first number seen biases later estimates. | Show reference prices only if they are real. Fake "was" prices are illegal in the EU (Omnibus Directive, lowest price in the previous 30 days). | Verify that every struck-through price has a real price history. | Tversky & Kahneman 1974, *Science* | L |
| **Social proof** | People follow the behaviour of similar others. In the hotel towel study, a "most guests reuse" message beat an environmental appeal. | Use real, attributable, current proof (review counts, named customers). Fake proof is a deceptive pattern. | Every testimonial or "X people bought" claim must trace to data. | Goldstein, Cialdini & Griskevicius 2008, *JCR* | L |
| **Loss aversion** | Meta-analysis: mean λ = **1.955** (607 estimates, 150 articles). Risky-choice-only meta-analysis: λ = **1.31**. | Loss framing persuades, so use it only for true losses ("your draft will be deleted"). Never invent losses. | Copy review: every loss-framed message must describe a real consequence. | [Brown et al. 2024, JEL](https://consensus.app/papers/details/w:a957bb69-b043-4883-a070-2dd698188e5e/); [Walasek et al. 2024](https://consensus.app/papers/details/w:4d204e55-e4a5-4968-b8b6-f127d2c630e5/) | V |
| **Mere exposure** | Repeated exposure raises liking (Zajonc 1968). The meta-analysis effect is modest (Bornstein 1989). | Keep brand and UI patterns consistent across touchpoints. Familiarity builds liking. | Check token and component consistency across pages. | Zajonc 1968; Bornstein 1989, *Psych Bull* | L |
| **Processing fluency** | Easy-to-process stimuli are judged truer, more likeable, and more beautiful. | High contrast, legible type, prototypical layouts, plain language. | Readability score (for example, Flesch-Kincaid grade ≤ 8 for consumer copy) plus the contrast checks in §4. | Reber, Schwarz & Winkielman 2004, *PSPR* | L |
| **First impressions in 50 ms** | Visual appeal is judged in **50 ms**, and those ratings correlate highly with 500 ms ratings. | The first viewport must look ordered and credible at a glance. | 5-second test, or a 50 ms flash test with a tool such as Lyssna. | [Lindgaard et al. 2006, BIT](https://consensus.app/papers/details/w:399e7e25-06a5-42bb-ae22-566bd1683533/) | V |
| **Visual complexity and prototypicality** | Both affect aesthetic ratings within **50 ms**. Complexity has an effect even at **17 ms**. **Low complexity plus high prototypicality** = most appealing (119 screenshots). | Look like your category (prototypical) and stay simple. Novelty costs first-impression appeal. | Compare the hero with category leaders. Estimate complexity by counting distinct blocks, colours, and font sizes above the fold (heuristic: ≤ 3 type sizes, ≤ 3 hues plus neutrals). | [Tuch et al. 2012, IJHCS](https://consensus.app/papers/details/w:64c01ca4-5200-48e1-966f-12b6054e7f73/) | V |

### 1.2 Gestalt principles (perceptual grouping)

| Principle | Rule for UI | Test | Tag |
|---|---|---|---|
| Proximity | Space within a group is smaller than space between groups. Label-to-input gap < input-to-next-field gap. | Measure gaps in DevTools. The intra-group gap must be < 0.5× the inter-group gap (heuristic). | L (Wertheimer 1923; NN/g "Proximity principle") |
| Similarity | Same function = same look. Links look alike. Buttons of the same rank look alike. | Make an inventory of button and link styles. Each rank should have exactly 1 style. | L |
| Common region | Cards and borders group content. | Check that related controls share a container. | L (Palmer 1992) |
| Continuity / alignment | Align on a grid so the eye follows lines. | Overlay a grid and count off-grid elements. | L |
| Closure, figure/ground | Make sure overlays and modals separate clearly from the background (a scrim). | Check that the modal has a scrim and a clear edge. | L |
| Common fate | Elements that move together are seen as a group. Use this in motion choreography. | Review the animation. | L |
| Uniform connectedness | Connected elements (lines, shared background) group more strongly than proximity alone. | Check steppers and connected flows. | L (Palmer & Rock 1994) |

### 1.3 Pre-attentive attributes

Some features are detected in under about 200 to 250 ms without serial search: colour hue, intensity, orientation, size, shape, motion, enclosure, and position. Use **one** pre-attentive channel for the single most important signal on a view (errors, status, primary CTA). Conjunctions of two features are not pre-attentive. L (Healey & Enns 2012, *IEEE TVCG*; Treisman & Gelade 1980).
- **Test:** squint or blur the screenshot (Gaussian blur at about 6 px). The primary signal must still be the most salient blob.

### 1.4 Eye-tracking and scanning patterns (NN/g)

| Pattern | When it happens | Design response | Tag |
|---|---|---|---|
| **F-pattern** | Wall of text, user wants efficiency, low motivation. "Rarely a perfect F." Mirrors in right-to-left languages. | Put key points in the first 2 paragraphs. Use distinct headings that start with information-carrying words. Bold key terms. Use bullets. | V [NN/g F-pattern](https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/) (reviewed Aug 2026) |
| **Layer-cake** | User scans headings and skips the body. This is the *desired* pattern for scannable pages. | Write headings that work as a summary on their own. | V (same) |
| **Spotted** | Looking for a specific link, number, or word. | Make numbers, links, and key words visually distinct. | V |
| **Marking** | Eyes stay fixed while the page scrolls (common on mobile). | Keep the key content column stable. | V |
| **Bypassing** | List items that start with the same words get skipped. | Start list items with distinct words. | V |
| **Commitment** | Reads everything, only when highly motivated. Do not design for it. | n/a | V |
| **Z-pattern** | Sparse layouts such as landing heroes: top-left → top-right → diagonal → bottom-right. | Logo top-left, CTA at the end of the Z. A weaker, practitioner-level claim. | U |

### 1.5 Attention failures

| Phenomenon | Evidence | Design response | Tag |
|---|---|---|---|
| **Banner blindness** | Users ignore ad-like *placement* (top banner, right rail), ad-like *styling* (boxes, contrasting backgrounds, animation, text in images), and content *near* ads. In one study the right rail got about **33x less attention** than its size warranted. | Never put critical content in ad-like slots or styling. Keep content and ads in separate areas. | V [NN/g 2018](https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/) |
| **Inattentional blindness** | People miss fully visible unexpected objects when their attention is engaged. Noticing depends on similarity to what they are attending to. Nearly 30% missed a unique red cross that was visible for 5 s. | Show critical alerts where the user is already looking (next to the field or action), not in a far corner. | V [Simons & Chabris 1999](https://consensus.app/papers/details/w:bc4d8f66-c5e4-4040-ba02-6df75379eecd/); [Most et al. 2001](https://consensus.app/papers/details/w:f9d2d2c7-d7bc-45d5-b3da-7e25c31908d1/) |
| **Change blindness** | Large changes go unnoticed across a visual interruption: a page reload, a flicker, or a change outside the viewport. | Animate state changes in place. After async updates, move focus or announce the change (`aria-live`). Show "Saved" next to the control. | L (Rensink, O'Regan & Clark 1997, *Psych Sci*) |

---

## 2. Heuristics and principles

### 2.1 Nielsen's 10 usability heuristics (NN/g, last reviewed 30 Jan 2024)

Source: [NN/g ten heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/). V (names). The violation examples are this report's own.

| # | Heuristic | Typical violation to flag | Screen test |
|---|---|---|---|
| 1 | Visibility of system status | No feedback after a click. No progress during an upload. No "saved" state. | Click every action. Something visible must change within 100 ms. |
| 2 | Match between system and the real world | Error codes, jargon ("Entity"), unnatural date formats. | Copy review for jargon. Check the reading level. |
| 3 | User control and freedom | No undo. A modal with no close button. A wizard with no Back. | Try Esc, Back, and Undo in every flow. |
| 4 | Consistency and standards | Two button styles for the same action. Non-standard icons. | Inventory components. Compare with platform conventions (Jakob's law). |
| 5 | Error prevention | Free text where a picker would do. No confirmation before destructive actions. | Try invalid input. Delete something. |
| 6 | Recognition rather than recall | A code from the previous step that the user must remember. Icon-only nav with no labels. | Working-memory walk (§1.1). |
| 7 | Flexibility and efficiency of use | No keyboard shortcuts in a pro tool. No bulk actions. | Check accelerators for frequent tasks. |
| 8 | Aesthetic and minimalist design | Decorative clutter competing with the CTA. | Blur test, 5-second test. |
| 9 | Help users recognize, diagnose, and recover from errors | "Something went wrong." Input cleared on error. | Trigger every error state (§3.4). |
| 10 | Help and documentation | No contextual help on complex fields. | Find help from each complex step. |

### 2.2 Norman's principles (*The Design of Everyday Things*, revised 2013). L

| Principle | Meaning | Audit question |
|---|---|---|
| Affordance | A relationship between object and user: what actions are possible. | Can the user tell what can be done? |
| Signifier | The perceivable cue that shows the affordance: underline, button shape, cursor. | Does every clickable thing *look* clickable? Flat text-only buttons and links without underline fail. |
| Mapping | The relationship between controls and their effects. | Are controls next to what they affect, in a matching spatial order? |
| Feedback | Immediate, informative result of an action. | Is there a visible response to every input within 100 ms? |
| Constraints | Limiting possible actions: physical, logical, semantic, cultural. | Are invalid states prevented (disabled dates, input masks)? |
| Conceptual model | The user's mental model of how the system works. | Does the UI expose the model? For example, "draft vs published" is visible. |

### 2.3 Shneiderman's Eight Golden Rules. V [UMD](https://www.cs.umd.edu/users/ben/goldenrules.html)

1. Strive for consistency.
2. Seek universal usability.
3. Offer informative feedback.
4. Design dialogs to yield closure.
5. Prevent errors.
6. Permit easy reversal of actions.
7. Keep users in control.
8. Reduce short-term memory load.

### 2.4 ISO 9241-110:2020 interaction principles. L

The 2nd edition was published May 2020 and confirmed in 2025 ([ISO 75258](https://www.iso.org/standard/75258.html)). Its seven principles:
1. Suitability for the user's tasks
2. Self-descriptiveness
3. Conformity with user expectations
4. Learnability
5. Controllability
6. Use-error robustness
7. User engagement

The 2006 edition used "error tolerance" and "suitability for individualisation." Check clause 4 for the exact wording before you cite it.

---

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

## 8. Ethics: deceptive patterns and ethical persuasion

### 8.1 Taxonomies

- **Brignull (deceptive.design) types.** V [deceptive.design/types](https://www.deceptive.design/types)

| Type | Definition |
|---|---|
| Sneaking | Key information hidden or delayed to pull users into a transaction |
| Forced action | An unwanted extra step required to do what the user intended |
| Hard to cancel | Easy to sign up, hard to leave |
| Preselection | A default chosen in advance to steer the decision |
| Obstruction | Barriers to finishing a task or reaching information |
| Hidden subscription | Enrolment in recurring payments without clear disclosure or consent |
| Hidden costs | Fees that appear at checkout after a low headline price |
| Trick wording | Confusing language that makes users act against their intent |
| Visual interference | Information hidden or disguised where users expect clarity |
| Fake social proof | Invented reviews, testimonials, or activity |
| Fake urgency | A false time limit |
| Nagging | Repeated interruptions pushing an action |
| Fake scarcity | A false claim of limited supply or popularity |
| Disguised ads | Ads styled as interface elements or content |
| Confirmshaming | Guilt used to push an option |
| Comparison prevention | Pricing made hard to compare |
| Addictive design | Exploiting psychological vulnerabilities to drive compulsive use |
| Currency confusion | Real money converted into virtual currency to obscure spend |

- **Mathur et al. 2019**: crawled ~53K product pages on ~11K shopping sites. Found **1,818** dark pattern instances: **15 types, 7 categories**, **183** sites with outright deceptive practices, **22** third parties selling dark patterns "as a turnkey solution." Their categories: sneaking, urgency, misdirection, social proof, scarcity, obstruction, forced action. V [ACM HCI](https://consensus.app/papers/details/w:254d1abd-a59c-4037-afe7-1f77246ba3ce/)
- **Mathur, Kshirsagar & Mayer 2021** ("What makes a dark pattern... dark?", CHI): attributes are asymmetric, covert, deceptive, information-hiding, restrictive, and disparate treatment. L

### 8.2 Law and enforcement

| Instrument | What it says | Tag |
|---|---|---|
| **EU Digital Services Act, Art. 25(1)** | Online platforms "shall not design, organise or operate their online interfaces in a way that deceives or manipulates" users, or that "materially distorts or impairs" free and informed decisions. Art. 25(3) guidance targets: (a) giving more prominence to certain choices, (b) repeatedly asking for a choice already made, (c) making cancelling harder than subscribing. Recital 67 adds non-neutral presentation of choices and making cancellation "significantly more cumbersome than signing up." Art. 25(2) carves out practices already covered by the UCPD and GDPR. | V [EUR-Lex 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng) |
| **FTC v. Amazon (Prime)** | Settled Sept 2025 for **$2.5 B**: a $1 B civil penalty and $1.5 B in refunds to about 35 M customers. The complaint alleged dark patterns in enrolment and a cancellation flow nicknamed "Iliad." Charged under the FTC Act and ROSCA. Amazon must offer a clear decline option and a simple cancellation. | L (Fortune, Jurist, Sept 2025) |
| **FTC v. Epic Games** | **$245 M** in refunds (finalized March 2023) for dark patterns that caused unwanted in-game purchases, part of $520 M total with a $275 M COPPA penalty. The order bans charging through dark patterns or without affirmative consent. | L (FTC press releases via search; PBS) |
| FTC staff report "Bringing Dark Patterns to Light" (Sept 2022) | US enforcement framing | L |
| FTC "Click-to-Cancel" rule (2024) | Reportedly vacated by the 8th Circuit in July 2025. ROSCA still applies. Verify the current status before citing. | U |

### 8.3 Plugin behaviour

1. **Flag and refuse to generate** any pattern in the 18 Brignull types, the Mathur categories, or DSA Art. 25(3). Examples:
   - a pre-ticked marketing consent box
   - a countdown timer that resets
   - "No thanks, I hate saving money" (confirmshaming)
   - cancellation that takes more steps than sign-up
   - fees revealed only at the last step
   - fake "12 people are viewing this"
   - a "Reject" button lower in hierarchy than "Accept" on consent prompts
2. **Symmetry test:** count the clicks to subscribe vs cancel, and to accept vs reject. They must be equal, with equal visual prominence.
3. **Ethical persuasion is allowed when it is true, user-aligned, and reversible:**
   - real social proof
   - honest scarcity (real stock levels)
   - progress indicators
   - smart defaults that serve the user
   - reminders the user opted into
4. **Fogg Behavior Model:** **B = MAP**. Behavior happens when Motivation, Ability, and a Prompt come together at the same time. If a behavior doesn't happen, at least one is missing. Ethical use: raise *Ability* (simplify) and time *Prompts* to the user's own goals. Don't manufacture motivation through fear or shame. V [behaviormodel.org](https://behaviormodel.org/)
5. **Hooked model** (Eyal 2014): trigger → action → variable reward → investment. Critique: variable-reward loops match "addictive design" and attention-extraction concerns, and the model optimizes habit formation, not user benefit. Eyal's own "manipulation matrix" asks whether the maker would use the product and whether it materially improves users' lives. The plugin should refuse variable-reward loops aimed at compulsive use, especially for minors. L (Eyal *Hooked*, 2014; deceptive.design "addictive design")

---

## 9. UX metrics and research methods

| Method or metric | Key numbers | How to run it | Tag |
|---|---|---|---|
| **SUS** | 10 items, 5 points each. Odd items: response − 1. Even items: 5 − response. Sum × 2.5 = 0–100. **Average 68** (about 500 studies). **A > 80.3** (top 10%), **F < 51** (bottom 15%). 74 is about the 70th percentile. | Give it after the test. n ≥ 12 for stable means. Report with a confidence interval. | V [MeasuringU](https://measuringu.com/sus/) |
| **UMUX-Lite** | 2 items, 7 points (capabilities meet requirements, easy to use). Reliability .82/.83. Raw scores run slightly below SUS (about 3.5 points) and can be regression-adjusted, but the adjustment underestimates at high usability (Lah et al. 2020). | Use for in-product pulse surveys. Commonly cited conversion: SUS ≈ 0.65 × UMUX-Lite + 22.9 (U). | L (Lewis, Utesch & Maher 2013, CHI) |
| **SEQ** | Single Ease Question, 7 points, asked after each task. **Average about 5.5** (5.3–5.6) across 400+ tasks and 10,000+ users. | Ask after each task. Tasks below 5.0 = problem tasks. | V [MeasuringU](https://measuringu.com/seq10/) |
| **Task success** | Binary completion. Benchmark average about **78%** completion across tasks (Sauro 2011). | Define the success criteria before the test. Report a binomial confidence interval (adjusted Wald). | L (MeasuringU) |
| **Time on task** | Skewed: report the **geometric mean** or median, successful attempts only. | Time from task start to success | L (Sauro & Lewis, *Quantifying the User Experience*) |
| **HEART** | Happiness, Engagement, Adoption, Retention, Task success. Use with **Goals → Signals → Metrics**. Not every category fits every product (for example, Engagement in enterprise tools). | Workshop for each feature: one goal, one signal, one metric for each relevant letter. | L [Rodden, Hutchinson & Fu 2010](https://research.google.com/pubs/archive/36299.pdf) |
| **5-second test** | Show the page for 5 s, then ask "What is this page for? What do you remember? Who is it for?" Grounded in the 50 ms judgment research (§1.1). | ≥ 20 participants online. Pass if ≥ 80% state the core purpose correctly (heuristic threshold). | L (method) / U (80% bar) |
| **First-click testing** | When the first click is correct, success is about **87%**. When it is wrong, about **46%** (Bailey & Wolfson). | Static screenshot plus task prompt. Record where people click and how long it takes. Pass if ≥ 80% click the correct region (heuristic). | L (Bailey et al., via Springer and practitioner sources) |
| **5-user rule** | Problems found = N[1 − (1 − L)^n], with L = 31%, so **5 users find about 84–85%** of problems. Applies to qualitative, iterative testing of *one* user group. Use 3–4 per group when there are 2 groups, 3 per group for 3 or more. **Quantitative studies need 20**, **card sorting 15**. | Run several small rounds rather than one big one. | V [NN/g](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) |
| **Limits of 5 users** | L varies widely by product and task. Rare, severe problems need more users. Benchmarks need confidence intervals (n ≥ 20, often 40+). Eye-tracking heatmaps need about 39 users (NN/g Pernice & Nielsen). | | L (Faulkner 2003; Sauro) / U (39) |
| **Heuristic evaluation severity** | 0 = not a problem. 1 = cosmetic. 2 = minor (low priority). 3 = major (high priority). 4 = catastrophe (fix before release). Factors: **frequency, impact, persistence**, with market impact assessed separately. 3 to 5 evaluators. | Each evaluator rates on their own, then the ratings are averaged. | V [NN/g](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/) |
| **Card sorting** | Open (users create the groups) or closed. About **15 participants** (NN/g; Tullis & Wood 2004 found 15–20 gives about 0.90 correlation). | Use a similarity matrix and dendrogram. | V (15, NN/g) / L |
| **Tree testing** | Text-only hierarchy, task-based. Measures success, directness, and first click. About 50+ participants is a typical guideline. Run after card sorting to validate the IA. | Treejack-style tool. Pass if task success ≥ about 70% and directness is high (heuristic). | L / U (thresholds) |

---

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

## 11. Source list

**Standards and guidelines (V):**
- W3C WCAG 2.2 (REC, 12 Dec 2024): https://www.w3.org/TR/WCAG22/
- W3C WCAG 3.0 (WD, 10 Sep 2026): https://www.w3.org/TR/wcag-3.0/
- W3C Understanding 2.3.3: https://www.w3.org/WAI/WCAG22/Understanding/animation-from-interactions.html
- W3C APG patterns: https://www.w3.org/WAI/ARIA/apg/patterns/
- W3C COGA (Note, 29 Apr 2021): https://www.w3.org/TR/coga-usable/
- APCA in a Nutshell: https://git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html
- Apple HIG: Accessibility, Typography, Motion, Dark Mode: https://developer.apple.com/design/human-interface-guidelines/accessibility (data read from the HIG JSON endpoints)
- Material 3: Designing (targets, landmarks): https://m3.material.io/foundations/designing/structure
- Material 3: Easing and duration: https://m3.material.io/styles/motion/easing-and-duration/tokens-specs
- GOV.UK Design System, question pages: https://design-system.service.gov.uk/patterns/question-pages/
- web.dev Web Vitals: https://web.dev/articles/vitals
- web.dev RAIL: https://web.dev/articles/rail
- web.dev animations guide: https://web.dev/articles/animations-guide
- EU DSA (Reg. 2022/2065), Art. 25 and Recital 67: https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng

**Research and practitioner sources (V unless marked):**
- NN/g:
  - ten heuristics: https://www.nngroup.com/articles/ten-usability-heuristics/
  - response times: https://www.nngroup.com/articles/response-times-3-important-limits/
  - how little users read: https://www.nngroup.com/articles/how-little-do-users-read/
  - F-pattern: https://www.nngroup.com/articles/f-shaped-pattern-reading-web-content/
  - severity ratings: https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/
  - 5 users: https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/
  - placeholders: https://www.nngroup.com/articles/form-design-placeholders/
  - error messages: https://www.nngroup.com/articles/error-message-guidelines/
  - skeleton screens: https://www.nngroup.com/articles/skeleton-screens/
  - touch targets: https://www.nngroup.com/articles/touch-target-size/
  - animation duration: https://www.nngroup.com/articles/animation-duration/
  - banner blindness: https://www.nngroup.com/articles/banner-blindness-old-and-new-findings/
  - working memory: https://www.nngroup.com/articles/working-memory-external-memory/
- Baymard cart abandonment: https://baymard.com/lists/cart-abandonment-rate
- Baymard line length (L): https://baymard.com/blog/line-length-readability
- MeasuringU:
  - SUS: https://measuringu.com/sus/
  - SEQ: https://measuringu.com/seq10/
- Shneiderman golden rules: https://www.cs.umd.edu/users/ben/goldenrules.html
- Fogg Behavior Model: https://behaviormodel.org/
- deceptive.design types: https://www.deceptive.design/types
- Ottosson, OKLab: https://bottosson.github.io/posts/oklab/
- Radix Colors scale: https://www.radix-ui.com/colors/docs/palette-composition/understanding-the-scale
- Stripe, accessible colour systems: https://stripe.com/blog/accessible-color-systems
- Laws of UX, Doherty threshold (L for the 1982 original): https://lawsofux.com/doherty-threshold/
- Inline validation (L): https://alistapart.com/article/inline-validation-in-web-forms/
- HEART (L): https://research.google.com/pubs/archive/36299.pdf
- Birch 2012, colour vision deficiency (L): https://pubmed.ncbi.nlm.nih.gov/22472762/
- ISO 9241-110:2020 (L): https://www.iso.org/standard/75258.html

**Peer-reviewed papers via the Consensus index (abstracts verified, V):**
- Lindgaard 2006
- Tuch 2012 (IJHCS and CHB)
- Cowan 2001
- Tractinsky 2000
- Kurosu & Kashimura 1995
- Hassenzahl & Monk 2010
- Kahneman 1993
- Kivetz 2006
- Scheibehenne 2010
- Chernev 2015
- Brown 2024
- Walasek 2024
- Ghibellini 2025
- Simons & Chabris 1999
- Most 2001
- Mathur 2019

The links are given inline in §1 and §8.
