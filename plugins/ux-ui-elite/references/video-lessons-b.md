# Video lessons: cross-video synthesis (batch B)

# Cross-video synthesis

Base: the 13 videos with spoken content. "[n]" is the number of videos that teach the rule; the numbers in brackets after it are video numbers.

## Visual hierarchy
1. **Decide the one most important thing first and make it dominate**, through scale, contrast, position and isolation. Push back whatever competes. [6] (5, 6, 7, 11, 12, 13)
2. **Emphasise by de-emphasising.** Lower the contrast or lightness of competing secondary elements before you enlarge the primary one. Escalation order: contrast, then weight, then size. [4] (3, 9 "design judo", 12, 13)
3. **People scan rather than read.** The design must make sense as a whole within seconds, so test by zooming out or squinting. [4] (6, 7, 12, 13)
4. **The hierarchy tools are** proximity, size, weight, colour and contrast, and alignment. [5] (3, 6, 7, 12, 13)
5. **Design the reading order:** headline, then support, then CTA. Visual weight works like gravity, and medium elements create pauses. [3] (3, 6, 13)
6. **Visual hierarchy is not semantic hierarchy.** Style by importance and context, not by H1/H2 level. [2] (12, 13)
7. **Reuse one visual motif to link related parts** (the same pulsing dot on the control and on the chart). [1] (5)
8. **Pace the layout** (punch, slow, pulse, release), and use one deliberate disruption to re-engage attention. [1] (6)

## Typography
1. **Use few sizes:** 3 to 4 sizes and about 2 weights, with hierarchy built from weight and colour. [3] (5: 4 sizes and 2 weights; 12: about 3 sizes, base ±2px; 3: most sizes went down in the demo)
   - Disagreement: video 7 uses a full Major Third scale (×1.25) from 16px, while video 12 says a full modular scale "won't help you much" and prefers base ±2px.
   - Resolution: a modular scale for marketing and landing pages, a compressed scale for product and dashboard UI. Video 11 agrees that dashboard text is smaller with tighter size steps.
2. **Base size of 16px for web, 14px for dense UI, set in rem.** [4] (7, 11, 12, 13)
3. **Line height drops as size rises:**
   - Body text about 1.5.
   - Large headings 1.2 to 1.3.
   - H1 can go to about 1.0, as long as descenders don't collide.
   - [5] (3, 7, 9, 12, 13)
4. **Tracking follows legibility logic:**
   - Tighten large headings, about -1% and more as the size grows.
   - Leave body text at the default.
   - Add +3 to 4% (or "wide tracking") to small all-caps labels.
   - Why: fonts are drawn for body-size sentence case.
   - [3] (7, 8, 9)
5. **Line height doubles as the vertical spacing between text elements.** [2] (12, 13)
6. **Font choice carries the brand and must not be the category default.**
   - Avoid overused free fonts (find alternatives at fontshare.com and uncut.wtf).
   - Map the font to the brand's adjectives, or find one font that spans two traits.
   - Choose type that is "ownable" against the competitor set.
   - [4] (7, 8, 9, 10)
7. **Assign fonts by role:** a serif for authority in headings, a sans for clarity in body and CTAs, wide-tracked caps for small titles, a script or display face for personality only. [2] (8, 10)
8. **Mine the font's best features:** alternate weights, italics, uppercase, special characters such as the em dash. [1] (9)
9. **Monospaced or tabular numerals for big or changing numbers**, with room planned for growth. [2] (5, 12)
10. **No centre-aligned paragraphs or small text.** [1] (13)
- Tension: video 10 pushes expressive multi-family systems, while videos 5 and 12 push minimal sizes and weights. Resolution: they apply to different layers. Expressiveness belongs in display and brand moments; restraint belongs in functional UI.

## Colour
1. **60-30-10 as the starting allocation:** 60% neutral, 30% secondary, 10% accent for CTAs and key items. [4] (3, 5, 7, 13 implied by "2 colours for personality")
   - Caveat: it is a starting point, not a law. Content-led apps (YouTube, Instagram) and productivity apps (Gmail) are mostly neutral with accents. [1] (3)
2. **Use 2 to 3 colours, each with a job.** Get variations from tints, shades or opacity of one hue rather than adding hues. [4] (3, 5, 7, 13)
3. **Reserve the strong or brand colour for meaningful items.** When everything screams, nothing gets attention, and a red CTA reads as an error. [2] (3, 5)
4. **Choose an ownable colour.** Map competitors' hues, pick an unclaimed region whose meaning fits the values (dark green for prestige and authority), and it can become a signature like Tiffany blue. [1] (8)
5. **Work in HSL and tune lightness.**
   - Secondary text at about 60% L on black.
   - Light mode from dark mode by L' = 100 - L.
   - [1] (12)
6. **Contrast minimums:** 4.5:1 for small text, 3:1 for large text. Publish accessible colour pairings in the system. [2] (7, 8), supported by the legibility advice in 12 and 13.
7. **Ignore "colour psychology" theory; borrow real palettes** (Chrome CSS Overview) and refine them. [2] (7, 13)
   - Nuance: video 8 does use associative meaning (dark green means prestige), but grounds it in competitor positioning and the client's values, not in generic charts.
8. **Flat colour over gradients by default.** [1] (5)
   - Disagreement: video 13 suggests a subtle gradient for "excitement", while video 10 calls same-y gradients an AI-slop tell.
   - Resolution: no default gradients. Use one only when it is subtle and has a purpose (video 9's prism background was deliberately hard to make, not a preset).

## Spacing and layout
1. **Use a 4/8pt spacing system.** Every value divisible by 4 or 8, never random (11 becomes 12, 25 becomes 24). [5] (3, 5, 7, 13, and 9 implicitly via its 48/24 values)
2. **Spacing encodes relationships:** related items sit closer, and equal distances imply equal relationships. [5] (5, 7, 9, 12, 13)
3. **Start with more space than you think, then reduce.** [1] (13)
4. **Pick one margin and spacing rule per project and keep it.** 16px is a common mobile side margin, and consistent gutters build trust. [2] (3, 6)
5. **Grids:** [4] (3, 6, 7, 11)
   - 12, 8 and 4 columns for desktop, tablet and mobile (7).
   - A 4px grid on mobile (3).
   - 6 columns for fine control, and more columns spanned for more importance (6).
   - Dashboards follow the grid more strictly than landing pages (11).
6. **Align to shared vertical edges and keep repeated patterns identical** (carousel peeks). [2] (3, 6)
7. **Break the grid or pattern only on purpose**, with most elements staying on it (to flag new or featured items, or to create tension). [3] (3, 6, 10)
8. **Design with real content, never lorem ipsum.** [1] (13)
9. **Test transferability:** thumbnail size, light and dark backgrounds, other formats. [2] (6, 8 via applications across many touchpoints)
10. **Tap targets:** keep enough space between chips to avoid mis-taps. Pills can sit closer together than rectangles. [1] (3)
11. **Optical over mathematical.** Align images optically, and check marks for optical balance while zoomed out. [2] (3, 8)

## Components
1. **CTAs:** [3] (2, 5, 13)
   - One primary and one secondary style.
   - The label matches the real action.
   - Light-commitment verbs ("Start" over "Subscribe") and first person ("My free trial").
   - The total in the label ("Reserve EUR 445 total").
   - Numeric reassurance underneath ("Start in 2 taps").
2. **Icons:** one style per purpose, consistent stroke and family, minimal detail. [1] (3)
3. **Lists and tables:** separate list items with space, dividers or colour. Tables need search, filter and sort. [1] (11)
4. **Cards:** generous internal margins. Outline in dark mode, fill in light mode. Shadows can replace borders. [2] (11, 13)
5. **Overlays by complexity:** popover (simple, non-blocking), modal (complex, blocking, followed by a toast), toast (status, warnings, errors), new page (large context, with back or breadcrumb). [1] (11)
6. **Sidebar navigation:** profile at top, icon plus short label, grouped links, rarely used items at the bottom, nested dropdowns, a visible active state. [1] (11)
7. **Charts:** [2] (5, 11)
   - Standard chart types with gridlines, axis numbers, a summary figure and a range selector.
   - Highlight one focus point (a red dot among grey bars).
   - Hover: show values and dim the other series.
8. **Always design empty, warning and error states.** [1] (11)
9. **Materials:** [1] (9)
   - Glass: low fill opacity, background blur, top and bottom sheen, a convex gradient.
   - Metal: a light-to-dark gradient with dark text.
   - Indented dividers.
   - Light comes from the top.
   - Pills: padding equals radius equals half the height.
10. **Corner quality:** use squircle or iOS corner smoothing to avoid the visible "bone" where a curve starts. [1] (8)

## UX flows and conversion
1. **One goal per page or screen.** [2] (7, 11 "do one thing well")
2. **Make the decision easy.** [1] (2), consistent with video 5's "communicate more with less"
   - Every element asks a question, so ask easy ones.
   - Show single prices, not ranges.
   - Remove mental maths (night counts, totals).
3. **Answer the main objection before it is raised** ("free cancellation before X", "we'll remind you on day 5"). [1] (2)
4. **Show the real thing, not decoration** (real game characters, a big real photo). [1] (2)
5. **CTA placement:** in the hero, in the nav, and repeated about every 2 to 3 seconds of scroll. [1] (7)
6. **Trust:** social proof with human faces and simple language, transparency, polish. [3] (4, 7, 13)
7. **Design the journey, not just the look.** A beautiful redesign can lower sales. [2] (5 "treat UI like a movie", 7)
8. **Optimistic UI** for perceived speed. [1] (11)

## Psychology
- Transparency bias, anchoring (against you with ranges, for you with a crossed-out price), evaluative ease, commitment and consistency, specificity as trust, ownership through first-person copy, sensory language. (2)
- Emotional feedback loops (Don Norman), emotions spreading through mascots, polish as a trust signal. (4)
- The brain takes in the whole before the parts (Gestalt). (12, 13)
- The brain dislikes unresolved paths, which is why flow disruption works. Predictable spacing relaxes the brain. (6)
- People want proof that a human was involved. (10)
- Gut reaction as the acceptance test ("this is us"). Distinctive assets: a colour recognised without the logo. (8)

## Motion
1. **Motion and transitions are core product features, not fluff.** They signal trust and quality. [3] (4, 5, 10)
2. **Micro-feedback on repeated actions:** bounce, glow, sparkle, celebrated small wins, animated progress and streaks, mascot reactions. [1] (4)
3. **Tactile data:** charts that react to dragging (glow), 3D card flips that catch the light. [1] (4)
4. **Product UI and dashboards:** restrained, user-focused motion, with chart hover states (value bubble, dim the other bars). [1] (11)
5. **Marketing and brand:** 3D as navigation, scroll-triggered motion, animated type, brand asset tools with an "animate" option. [2] (8, 10)
6. **Treat flows as a "movie"** and design the transitions between screens. [1] (5)
- Gap: no video in this batch gave motion timing or easing values (ms, curves). That needs another source.

## Accessibility
1. Contrast at least 4.5:1 for small text and 3:1 for large text; publish accessible colour pairings. (7, 8)
2. Use rem units so users can scale text. (7, 12, 13)
3. After working zoomed in, check legibility at real size. (12)
4. Space chips so they can be tapped safely. (3)
5. Avoid centred paragraphs. (13)
- Gap: thin coverage. No video covers focus states, keyboard navigation, reduced motion, screen readers or form errors.

## Process
1. **Write explicit design goals first.** [1] (9)
2. **Start from a point of view and the core function.** Strategy and positioning before visuals (8). Core element (heading, input, button) before the header and everything below it (13). [2]
3. **Research the category:** map competitors' colour and type to find ownable positions. [1] (8)
4. **Study real shipped screens (Mobbin, Page Flows) rather than Dribbble** for flows that must convert. [4] (1, 2, 11, 13)
5. **Build tokens and variables** for spacing, type and colour. [3] (7, 12, 13)
6. **Explore wide, then converge.** [4] (8, 9, 13, 3)
   - Many permutations on frames (9).
   - At least 2 directions, each leaning into different values (8).
   - Sketch to commit, in colour-coded rounds (8).
   - Wordmark before the logo mark (8).
   - Abstraction by removing lines from icons (3).
7. **Incubate:** step away and come back. [1] (13)
8. **Test with others and real users, and don't fall in love with the design.** [4] (1, 8, 12, 13)
9. **Make the link from strategy to visuals explicit when presenting.** [1] (8)
10. **Do what the tools make hard,** because defaults produce sameness. [2] (9, 10)
11. **Use AI to speed up, never for taste:** [4] (5, 7, 8, 10)
    - Tightening copy (5).
    - The last 20% of code (7).
    - Discovery interviews, mock-up imagery and asset generators (8).
    - Taste stays human (10).
    - Read past clients' AI mock-ups to what they are responding to (8).
12. **Hand over a living system:** guidelines covering logo, clear space, colour values, type, photography, icons, voice and layout, delivered as an interactive site. [1] (8)

## Critique and audit methods
- **Tim Gabe 5-axis rubric** (5). Score copy, visuals, colour, typography, and spacing and structure as Fail, Half or Full. Concrete checks:
  - Font sizes 4 or fewer, weights 2 or fewer.
  - Any spacing value not divisible by 4 or 8.
  - Brand colour covering more than about 10% of the screen.
  - Repeated words, or labels that don't match their actions.
  - Effects that communicate nothing.
- **LIFT audit** (6):
  - Is there a single leverage point?
  - Is the eye path smooth, and are related items grouped?
  - Is friction kept to defined zones? Too many fonts, colours or focal points?
  - Does it survive thumbnail size and both dark and light backgrounds?
- **"Question" audit** (2): for each element, ask what question it puts to the user and whether that question is easy. Look for hidden totals, price ranges, uncertainty and unanswered objections.
- **AI-slop audit** (10): look for the same gradients, the same cards, a perfect but safe layout, a safe font pairing, a flat hero, stock illustration. Ask whether a human thought this through.
- **Swap or ownability audit** (8): plot the design's colour and type against competitors. If it sits in the crowded region, it is not distinctive.
- **Case-study audit** (1): research, validated problem, own contribution, reasons for decisions, limitations, failures, testing, business impact.
- **Squint or zoom-out test** (12, 13): does the primary element stand out, and does the whole scan in seconds?
- **Real-size test** (12) and **optical-balance check while zoomed out** (8).

## Disagreements and tensions
1. **Modular type scale** (7) vs **base ±2px minimal scale** (12). Resolution: modular for marketing, compressed for product UI.
2. **Gradients:** subtle gradients for excitement (13) vs gradients as an AI-slop tell (10) and flat over gradient (5). Resolution: no default gradients; use one only with a purpose.
3. **Minimal type** (5, 12) vs **expressive multi-family type** (10). Resolution: they belong to different layers, brand moments vs functional UI. Video 8 shows a middle path: one serif and one sans, with clear roles.
4. **Less design** (13 rule 1) vs **material richness and texture** (9, 10). Resolution: richness is earned. Add it after the structure is right, sparingly, and only where it does a job. Kennedy: "subtlety is the name of the game". Satori: friction is seasoning.
5. **Colour psychology:** dismissed (13) vs meaning-based colour choice (8). Resolution: derive meaning from category position and values, not from generic psychology charts.
6. **60-30-10 as a rule** (5, 7) vs **only a starting point that big apps break** (3). Everyone treats it as a default, not a law.

---

## Coverage and gaps
- Spoken transcripts retrieved and saved: 13 of 14.
  - Video 8 (`aj6x7KLSywc`) first failed with YouTube HTTP 429 rate limits, and the MCP transcript tool returned an empty object. It succeeded on a delayed yt-dlp retry using the `en-orig` auto-captions.
- No speech: `YlGPQvQcNb4` (Harpreet Designs Short, 10 seconds). It has no English captions; the MCP tool reported none. The only track is auto-generated from background music, so it was not kept. Its saved file is a placeholder note. Any content is visual only.
- All transcripts are YouTube auto-captions, so expect small mis-hearings in proper nouns. Corrected here where context made them clear: Duolingo, Revolut, Kris Sowersby, Rajdhani, Mobbin, Albert Sans, Wispr Flow, Mark Tilbury.
- Topics this batch does not cover (need other sources): motion timing and easing values, accessibility beyond contrast (focus, keyboard, reduced motion, ARIA), form design and validation, onboarding beyond the paywall and fintech examples, responsive breakpoint rules, and data-table density specs.
