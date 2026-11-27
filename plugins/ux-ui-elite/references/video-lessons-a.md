# Video lessons: cross-video synthesis (batch A)


The master list below is de-duplicated. "Agree: k" counts the videos that teach the rule (out of 15). Values in brackets are the concrete numbers given.

### 1. Visual hierarchy
- **Rank content by user importance before styling, then express that rank with size, weight, position, colour and contrast.** Hierarchy is created by difference, not by size alone. Agree: 9 (V1, V2, V3, V5, V6, V8, V9, V12, V13).
- **The most important item goes top-left and is biggest and boldest.** Price and key value get the accent colour (top-right on cards). Agree: 4 (V1, V5, V9, V10).
- **Emphasise values over labels.** Small muted labels, large values ("591" over "Sales"). Agree: 2 (V9, V1).
- **An H1 must be dramatically larger than the sub and the nav.** A sub the same size as the H1 is a failure. Agree: 3 (V2, V6, V4).
- **One primary CTA per view.** Filled in brand colour, nothing competing. Secondary is a ghost or outline. Cancel is an outline, confirm is filled. Agree: 5 (V1, V5, V6, V4, V2).
- **Group by proximity.** Headline and sub tight, then more space before the CTA. Never space everything equally. Agree: 4 (V1, V5, V6, V3).
- **Use images and icons as scanning aids** wherever possible. Agree: 4 (V1, V12, V15, V9).
- **Remove redundant elements** (swipe-able arrows, duplicate messages, unnecessary strokes). Agree: 3 (V12, V2, V10).

### 2. Typography
- **One typeface is enough.** One sans for UI; optionally a separate display or logo face. Agree: 3 (V1, V6, V4). Nuance: V3 and V4 pair two faces (display plus UI); nobody recommends more than two.
- **Tighten display type:** letter-spacing about −2 to −3%, line-height about 110–120%. Agree: 2 (V1, V6, which tightens H1 line-height below default).
- **Use a ratio-based type scale, about 1.25** [16/20/25/31/39/49/61], and only those sizes. Agree: 3 (V3, V4, V10).
- **Size count:** at most about 6 sizes on marketing sites. Dashboards rarely go above 24px. Agree: 1 (V1).
- **Reference sizes given:**
  - Body 16–20 (V3: 18; V5: 20; V6: 16 feature body).
  - Small 14 (V3).
  - Desktop nav 18–20 (V5, V6). 14 is too small (V5).
  - Feature titles 24–28 (V6).
  - Section H2 48 (V5).
  - Hero 90–118+ (V5, V4).
- **Sub-headline:** Regular weight, at most about 3 lines, off-white or grey rather than pure white or black. Agree: 3 (V6, V5, V2).
- **Never centre more than 3 lines.** Agree: 1 (V2).
- **Never use pure black text. Use dark grey.** Agree: 2 (V5; V6 avoids pure white on dark).
- **Use real copy, not lorem ipsum.** Content is "50% of the design". Agree: 3 (V3, V13, V10).
- **Plain language in headlines:** state the benefit, no jargon or clichés. Agree: 1 (V2), but strongly argued.

### 3. Colour
- **Start from one primary brand colour.** Derive tints for backgrounds and shades for text, building a ramp. Keep a small palette [about 4 roles: primary, secondary/accent, grey, black/white]. Agree: 5 (V1, V3, V4, V5, V6).
- **The accent is sparing and purposeful.** Use colour for meaning, not decoration. Agree: 4 (V1, V5, V6, V4).
- **Semantic colours:** blue for trust or info, red for danger or error, yellow for warning, green for success. Agree: 3 (V1, V3, V14).
- **Put every colour into styles or variables. Never re-type hex codes.** Use modes for theming and dark mode. Agree: 5 (V5, V6, V12, V4, V14).
- **Derive the accent from the background hue (same family) for cohesion.** Agree: 1 (V6).
- **Gradients:** only within one hue family, or none. Two-hue gradients look amateur. Agree: 2 (V12, V1). Disagreement: V4 uses multi-hue mesh and neon gradients plus noise as a maximalist style.
- **Contrast:**
  - At least 4.5:1 for small text. 3.7:1 fails. Black on white is 21:1 and you don't need the maximum.
  - Check with Stark.
  - Agree: 3 (V11, V6, V3).
- **Text on photos:** a transparent-to-dark gradient (optionally with progressive blur), not a flat full overlay. Overlays alone often still fail contrast. Agree: 3 (V1, V8, V4, which uses a low-opacity black overlay).

### 4. Depth, shadows, effects, dark mode
- **Shadows should be soft:**
  - Low opacity, large blur, often Y 0 with spread.
  - Figma defaults are too harsh.
  - "If you notice the shadow first, it's wrong."
  - Agree: 6 (V1, V4, V7, V9, V12, V6).
- **Tint the shadow with the background or element hue.** Never grey or black on colour. Agree: 2 (V9, V5).
- **Shadow strength scales with elevation:** cards low, popovers high. Agree: 1 (V1).
- **Dark mode:**
  - Depth comes from lighter surfaces, not shadows.
  - Borders and strokes are low-contrast.
  - Chips are desaturated.
  - No pure-white lines; dividers fade out with gradients.
  - Backgrounds can be deep tinted hues, not only grey or navy.
  - Agree: 2 (V1, V6).
- **Ground cut-out subjects** with blurred or radial contact shadows. Agree: 2 (V6, V4).
- **Less effect is usually better.** Strip gradients, glows and strokes. Agree: 3 (V12, V1, V7).

### 5. Spacing and layout
- **Use a base unit: the 4pt system (V1, V14) or 8pt (V7).** All spacing values are multiples of the base. Agree: 3.
  - Nuance: V1 prefers 4 because it halves cleanly.
- **Generous white space.** Beginners pack too tight; on mobile add more vertical space than you think. Agree: 4 (V1, V12, V5, V2).
- **Spacing tokens given:**
  - 32 between hero items (V1).
  - 16 and 32 tokens (V5).
  - Item gaps 20–24 (V7, V5).
  - Section padding 70–150 (V5).
  - Mobile margins 10–24px (V4, V7).
- **Column grids for structured content:**
  - 12 columns desktop, 8 tablet, 4 mobile (V1); 6 on iPad (V7).
  - Gutters 20–30.
  - Side margins 45–135 on desktop.
  - Agree: 7 (V1, V4, V5, V6, V7, V12, V14).
  - **Disagreement:**
    - Hold the grid strictly: V5 says content must not break it; V14 says always use one.
    - Treat it as a guideline: V1 says custom landing pages often ignore it; V6 often uses a single column with logo-aligned margins; V12 accepts slight breaks if balanced.
- **Desktop frame sizes:** 1440 (V5) or 1920×1080 (V4, V6). Desktop-first is preferred by V6.
- **Align everything meticulously.** Edges line up with the logo's left edge and one shared right edge. Agree: 3 (V4, V6, V5).
- **Use auto layout (flexbox) for everything:** padding and gap, Hug or Fill, one direction per wrapper, inside out. Agree: 6 (V4, V5, V6, V7, V12, V14).

### 6. Components and design systems
- **Build everything reusable as components with variants.** Default, hover, pressed/active, disabled, plus loading. Properties: boolean, text, instance swap. Agree: 7 (V1, V4, V5, V6, V7, V12, V14).
- **Button states:** at least 4 (default, hover, active, disabled), plus loading. Inputs: focus, error (red border plus message), warning. Agree: 4 (V1, V5, V12, V14).
- **Button sizing:**
  - Horizontal padding about 2× vertical (V1).
  - Examples: 40 left/right (V7, V5); pill 25×15 (V5).
  - A button that feels off needs more horizontal padding (V5).
  - Check a 44px height on a real device (V14).
- **One consistent corner radius per element class.**
  - 10px for small components (V12).
  - 15 for cards and search (V4, V6).
  - Never mixed.
  - Agree: 3.
- **Corner shape signals personality:** sharp for bold brands, rounded for soft ones, pill at maximum radius. Agree: 1 (V4).
- **Icons:**
  - One family, consistent stroke, fill and corner (Phosphor, Feather, Flaticon by stroke).
  - Icon size equals the text line-height (24).
  - Agree: 6 (V1, V3, V6, V12, V2, V4).
  - Pro nuance: different styles are OK in separate functional zones (V12).
- **Icon labels:** well-known icons can go unlabeled; obscure ones need tooltips or labels. Agree: 1 (V12).
- **The design system is a shared language, sized to the team.** One per project, never mixed. Break it only on purpose. Custom components still use system tokens. Agree: 3 (V10, V14, V7).
- **Use existing UI kits and open systems** (Material, iOS, GitLab Pajamas) instead of redrawing standard parts. Agree: 3 (V5, V14, V7).

### 7. Navigation
- **Conventional placement:** logo left, nav right, top horizontal nav on marketing sites. Sidebars are for dashboards. Agree: 4 (V11, V6, V10, V5).
- **The active state must be obvious; hover and focus states are mandatory.** Agree: 4 (V11, V1, V5, V12).
- **Style the logo differently from the links, and primary nav differently from secondary and dropdown items.** Agree: 1 (V11).
- **Explicit Home link.** Agree: 1 (V11).
- **No hamburger on desktop.** On tablet show links if they fit. On mobile use a hamburger, optionally with a couple of visible links. Agree: 2 (V11, V10).
- **Large tap targets with spacing.** Agree: 3 (V11, V5, V15).
- **Prefer "load more" to infinite scroll.** Agree: 1 (V10).

### 8. UX flows, content and forms
- **Flow first:** map the user's main journey to the key objective before visuals. Every screen must serve it. Agree: 5 (V3, V12, V10, V5, V13).
- **Design from user intent** (search-first for a rental site). Add features only as intent expands. Agree: 1 (V10).
- **Cover every edge state:**
  - Empty, error, no-internet, 404, maintenance, OTP, validation.
  - Skip and "other" options in pickers.
  - Long-content truncation.
  - Agree: 5 (V14, V15, V12, V10, V5).
- **Empty states must teach and drive action:** benefit headline, illustration, tips, CTA. Agree: 2 (V15, V14).
- **Inline validation** that says what is wrong and how to fix it. Block incomplete submits. Agree: 2 (V5, V1).
- **Let the system absorb complexity** (Tesler's law), e.g. auto-detect the card type. Agree: 1 (V5).
- **Match the input control to frequency:**
  - Sliders and wheels for one-time ranges.
  - Text fields and steppers for precise or repeated input.
  - Agree: 1 (V8).
- **Reduce interaction cost:** expose content directly instead of behind promo banners. Agree: 2 (V15, V2).
- **Smart search** with recent, popular and personalised suggestions. Agree: 1 (V8).
- **Personalise by user stage** (new, repeat, super user). Agree: 1 (V8).
- **Post-purchase design:** reassuring headline, humanised courier, visual timeline. Agree: 1 (V8).
- **Progressive disclosure.** Agree: 2 (V10, V5, via Hick's law).
- **Selectable cards instead of plain lists for key choices.** Agree: 2 (V15, V8).
- **Charts:**
  - Readable over pretty: a vertical axis.
  - No rounded bar tops that hide values.
  - Bar count matches the data.
  - Agree: 1 (V12).

### 9. Conversion and copy
- **The hero must state the user's problem plainly** and show a low-friction solution within about 3 seconds. Agree: 2 (V2, V10).
- **Low-friction CTAs** (start or try, not "Contact us" or app-download-only). Agree: 1 (V2).
- **Social proof near the CTA:** avatar stack plus count, ratings, downloads, price, trust badges in the kicker. Agree: 2 (V2, V6).
- **Show the real product.** Inside pages took conversion from 22% to 48% in V9. Hero art should explain what the product does. Don't use generic lifestyle stock, dashboards or random screenshots. Agree: 3 (V9, V6, V2).
- **Unified image style across a set.** Mismatched stock photography is incoherent. Agree: 2 (V8, V6).
- **Test, optimise, test again.** Agree: 2 (V9, V5).

### 10. Psychology and UX laws
- **Jakob's law and conventions:** users expect familiar patterns, so innovate with one signature detail rather than a new layout. Agree: 5 (V3, V5, V10, V11, V14).
- **Fitts's law and the thumb zone:** big, reachable primary actions in the lower-middle of mobile screens. Agree: 3 (V5, V15, V11).
- **Hick's law:** fewer choices; highlight a recommended option. Agree: 1 (V5); V15 and V10 imply it.
- **Doherty threshold:** respond within 400ms, otherwise show progress. Agree: 1 (V5); V12 teaches the same as a practice.
- **Miller (7±2), Pareto (80/20), serial position, similarity, proximity, aesthetic-usability:** V5 only. V13 applies Pareto: core pages used 80% of the time come first.
- **Low cognitive load:** reading grade, white space, few animations. Agree: 2 (V2, V10).

### 11. Motion and micro-interactions
- **Every action gets a response:**
  - Pressed or disabled on tap.
  - Spinner if the wait is long.
  - Confirmation chip after an action.
  - Badge dot on the destination tab.
  - Agree: 5 (V1, V12, V5, V3, V10).
- **Motion must add clarity or function.**
  - Buttons almost always get a small animation.
  - Scroll-jacking: rarely, if ever.
  - Too many animations hurt conversion.
  - Animation must never hide the headline.
  - Agree: 3 (V10, V2, V12).
- **Signature micro-interactions** separate good from great. Agree: 2 (V10, V1).
- **Timings and easing given:**
  - 400ms response threshold (V5).
  - Figma "slow" is 600ms; 800ms for a carousel (V4).
  - 1300ms for a bouncy, overshooting hero rotation (V4).
  - 300ms loop delay (V4).
  - Linear easing for drag carousels (V7).
  - Ease-in-and-back overshoot for button hover (V7).
  - Non-bouncy bezier for sliders (V4).
- **Transition direction follows spatial logic:** push forward, reverse on back. Agree: 2 (V7, V4).
- **Fade with opacity, never hide or show abruptly.** Agree: 1 (V4).

### 12. Accessibility
- **Text contrast at least 4.5:1 for small text,** checked with Stark or devtools. Agree: 3 (V11, V6, V3).
- **Keyboard focus states** must be designed if the browser outline is removed. Agree: 1 (V11).
- **Large touch targets with spacing; consider limited mobility.** Agree: 3 (V11, V15, V5).
- **Contrast guards on dynamic imagery** (a circle behind the icon, gradient overlays). Agree: 3 (V10, V1, V8).
- **Assistive technology awareness:** VoiceOver, Switch Control, voice input. Agree: 1 (V5).
- **Gap:** no video in this batch gives WCAG target sizes (24/44px), large-text 3:1, or reduced-motion guidance. Other batches need to fill this.

### 13. Process and workflow
- **Order:** problem and research, user flow, wireframes (several concepts of the core 80% pages), design system or style guide, hi-fi, prototype, test with users, iterate, handoff. Agree: 6 (V3, V4, V5, V13, V14, V12).
- **Wireframe fidelity:**
  - **Disagreement:** V4 and V5 start lo-fi (2 colours, no images) and get client approval before hi-fi. V13 says seniors lean toward higher-fidelity wireframes with interaction detail.
  - All agree on real content.
- **Research real shipped products, not Dribbble shots.**
  - Mobbin is recommended (V1, V10).
  - Dribbble and Behance are flagged as having no usability (V14), and as the source of unreadable charts (V12).
  - V3 and V5 still cite Dribbble for inspiration. **Disagreement.**
- **Organisation:** name layers, number screens, separate pages, components and variables. Agree: 4 (V4, V7, V14, V6).
- **Annotate interactions and edge cases.** Hand off prototype links, not raw boards. Agree: 4 (V13, V14, V7, V4).
- **Check builds with developers at 100%** on the real device. Agree: 1 (V14).
- **Prefer real product work over showcase landing pages** for skill and portfolio. Agree: 1 (V14). V10 frames this as "not art".

### 14. Critique and audit checklist (consolidated)
1. Is the user's intent and key objective obvious within 3 seconds? Is there one primary CTA, low-friction and unobstructed?
2. Does hierarchy come from contrast (size, weight, colour, position)? Values over labels? H1 far larger than sub and nav?
3. Is spacing intentional: base unit (4 or 8), grouped by proximity, generous, no random gaps?
4. Do typography rules hold? One family; tight display tracking and leading; at most about 6 sizes; no pure black; centred text at most 3 lines.
5. Is colour purposeful? One primary ramp, sparing accent, semantic states, small-text contrast at least 4.5:1, no two-hue gradients.
6. Are shadows soft and tinted, scaled to elevation? In dark mode, is depth from lighter surfaces, with low-contrast strokes?
7. Are components consistent (same radius per class, identical duplicates) with all states (hover, active, disabled, loading, focus, error)?
8. Are icons one family, sized to line-height, with no sparkle, rocket, shield or bolt clichés, and labels or tooltips for obscure ones?
9. Does navigation follow convention (logo left), with active, hover and focus states, a Home link, and no desktop hamburger?
10. Are edge states covered: empty (with a CTA), error, offline, 404, long content, skip or "other"?
11. Does every action get feedback? Does each motion earn its place, with no scroll-jacking and no animation hiding content?
12. Does imagery show the real product in a unified style? Are generic stock photos and dashboards absent from the hero?
13. Is anything redundant (arrows, strokes, repeated messages)? Remove it.
14. Are charts readable (axis, honest bars)?
15. Is the design conventional plus one signature detail? (Is it unmistakably this brand?)

---

## Notable disagreements (summary)
- **Grid strictness:** strict (V5, V14) vs guideline (V1, V6, V12).
- **Wireframe fidelity:** lo-fi first (V4, V5) vs higher-fidelity (V13).
- **Gradients:** avoid or keep to one hue (V12, V1) vs multi-hue mesh with noise as a style (V4).
- **Number of typefaces:** strictly one (V1) vs a display plus UI pair (V3, V4); V6 uses one.
- **Dribbble as inspiration:** useful (V3, V5) vs misleading, prefer real products and Mobbin (V1, V10, V12, V14).
- **Desktop-first** (V6) vs mobile-first (not argued in this batch, but noted as acceptable by V6).
- **Maximalism trend** (V4) vs minimal clarity and low cognitive load (V2, V10, V12).
