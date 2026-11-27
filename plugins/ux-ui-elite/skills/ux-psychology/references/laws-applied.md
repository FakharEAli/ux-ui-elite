# Laws and effects, applied

Source: R3 UX science research, sections 1 and 2, with URLs and V, L, U tags.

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

