# R1a: UI/UX video research, batch A (15 videos)

**Sources.** I pulled full auto-caption transcripts with yt-dlp (VTT), stripped the timing, and saved them as plain text locally (raw transcripts are not redistributed). All 15 succeeded.
- The `youtube-transcript` MCP tool returned `[object Object]` and was unusable.
- Several downloads hit HTTP 429 rate limits and needed retries.
- UzWeVdQMWqo only has `en-IN` captions, an auto-translation of a Hindi talk.
- truRwcI7-kg is an auto-translated Urdu lecture.

**How it was read.**
- I read the 11 short videos in full myself.
- The four long courses (3m0TXas0Vjw, 6h15m; truRwcI7-kg, 3h08m; PASsk7lxTrc, 1h27m; II-6dDzc-80, 32m) were read in full by sub-agents, which returned exhaustive extraction notes. Those notes are folded in below.

**Caveat.** Captions miss values that are shown only on screen. For example, Kole Jain's exact font-size and line-height values are visible on screen but not spoken. Where a number is absent, the speaker never said it.

Notation: `[Vn]` means video n in the list below. "Agree: k" means k of the 15 videos teach the rule.

---

## Per-video extraction

### V1. Every UI/UX Concept Explained in Under 10 Minutes
- Kole Jain, 9:23, https://www.youtube.com/watch?v=EcbgbKtOELY
- **Thesis:** Twelve fundamentals (signifiers, hierarchy, grids and white space, type, colour, dark mode, shadows, icons, buttons, feedback, micro-interactions, overlays) separate a "spreadsheet" from a design.

**Rules**
- **Signifiers.** The UI should explain itself without instructions.
  - A container around items groups them.
  - A container around one item signals selection.
  - Greyed text signals inactive or disabled.
  - Other signifiers: press states, active-nav highlights, hover states, tooltips.
- **Hierarchy tools are size, position and colour.** Hierarchy comes from contrast, the difference between small and big or colourful and not.
  - Card recipe (Uber-style):
    - Image at the top, for a pop of colour and easy scanning.
    - The most important item large and bold at the top.
    - Time and date below and much smaller.
    - Price top-right, right-aligned, in the accent blue, because it differs from everything else.
    - Location smaller and below. Use icons and alignment to show "from A to B" instead of writing "from" and "to".
  - The rule: most important near the top, bigger and more colourful means more important, and use images wherever possible. "Not an exact science": several layouts can be correct.
- **Grids are guidelines, not law.**
  - Custom landing pages often ignore the 12 columns.
  - Grids are useful for structured or repeating content (galleries, blogs) and for responsiveness: 12 columns desktop, 8 tablet, 4 mobile.
- **White space matters more than grids.** "Let things breathe."
- **Spacing.**
  - Simple hero recipe: 32px between every item.
  - Then group related items closer (announcement bar with headline; headline with subtext). Grouping is a form of hierarchy.
- **4pt grid.** Every value is a multiple of 4. Not because it looks better, but because it can always be halved, which gives consistency.
- **Typefaces.** You will almost never need more than one. Pick one good sans serif and stick to it. Don't spend time here.
- **Display-type "hack":** letter-spacing about −2% to −3% and line-height about 110–120% on large text. It instantly reads as pro.
- **Size count.**
  - Landing pages and websites: no more than about 6 font sizes, over a wide range.
  - Dashboards: a narrow range, normally nothing above 24px, because information density is higher.
- **Research and inspiration from real shipped products** (Mobbin, the sponsor).
- **Colour.**
  - Start with one primary (brand) colour.
  - Lighten it for backgrounds and darken it for text. That gives subtle colour and is halfway to a colour ramp.
  - Large companies use ramps for chips, states and charts.
- **"Let the colour find you."** Semantic colour carries meaning: blue for trust, red for danger or urgency, yellow for warning, green for success. Examples: an announcement bar, an input focus state, a green "new" chip.
  - The rule: colour has a purpose, it is not decoration.
- **Dark mode.**
  - Light borders give too much contrast, so lower them.
  - There are no shadows in dark mode. Create depth by making the card lighter than the background.
  - Bright chips should be desaturated and darkened, with the chip text flipped, to keep hierarchy.
  - Dark backgrounds can be deep purples, reds or greens, not only navy or grey.
- **Shadows (light mode).**
  - Most shadows are too strong. Lower the opacity and raise the blur.
  - Strength depends on elevation: cards need less, popovers (content above other content) need more.
  - Inner plus outer shadows can make raised, tactile buttons.
  - "If the shadow is the first thing you notice… you're not using it right."
- **Icons.**
  - Most icons are too large. Set the icon size equal to the text's line-height (e.g. 24px), then tighten the text.
- **Ghost buttons.**
  - Sidebar links are buttons with no background until hover.
  - Pair a primary and a ghost secondary CTA side by side.
- **Button padding:** horizontal padding about 2× the vertical (width padding equals double the height padding).
- **Feedback rule:** every user action gets a response.
  - Buttons need at least 4 states: default, hover, active/pressed, disabled. Often also loading, with a spinner.
  - Inputs need focus, error (red border plus message) and optionally warning states.
  - Also: spinners while fetching, success messages on completion, micro-animations on scroll or swipe.
- **Micro-interactions** are stepped-up feedback. A copy button that changes on hover and press still doesn't confirm the copy; a chip sliding up does.
- **Text over images.**
  - Don't use a flat full-screen overlay; it kills the image.
  - Use a linear gradient from transparent to a readable dark tone behind the text.
  - Optionally add a progressive blur over the gradient for a modern look.

**Named:** Mobbin, Uber, the 4-point grid.

**Amateur signs**
- A card that looks like a spreadsheet, with no hierarchy.
- Loose large headings with default tracking and leading.
- Several fonts.
- Decorative colour.
- Harsh shadows.
- Oversized icons.
- Light borders in dark mode.
- Missing states.
- Flat overlays over photos.

**Pro signs**
- Contrast-driven hierarchy.
- Tight display type.
- One font.
- A colour ramp from a single primary.
- Semantic colours.
- Elevation-based shadows.
- Full state coverage.
- Confirming micro-interactions.
- Gradient plus progressive-blur overlays.

### V2. These Mobile mistakes drop conversion
- Malewicz (Michal Malewicz), 9:46, https://www.youtube.com/watch?v=P2_8dTsno1s
- **Thesis:** A converting mobile hero needs three things: a clearly stated problem, a visible low-friction solution, and low cognitive load. Generic "AI slop" signals such as sparkle, rocket, shield and bolt icons destroy differentiation.

**Rules**
- More than 60% of traffic is mobile. You have about 3 seconds to stop someone leaving.
- **Three conversion requirements:**
  1. The problem the viewer identifies with is clearly stated. No guessing, metaphors or jargon.
  2. A visible low-friction solution, usually in the hero.
  3. Low cognitive load: text clarity and reading grade level, white space, and few animations.
     - Too many animations hurt sales.
- **A dashboard image in the hero is high friction.** It tells people they must learn charts and tables.
- **"Contact us" is one of the worst CTAs.** It is high friction (you have to go and write an email).
- **Download-the-app-only CTAs** don't prompt account creation. A CTA that looks like a cookie banner is weak.
- **Headline copy.**
  - State the benefit, not what the thing is.
  - Repeating the brand name three times without a benefit is meaningless.
  - Generic category clichés ("every payment app says the same thing") don't differentiate.
  - Jargon in a nice designer font still says nothing.
  - Flattery H1s ("for ambitious tech companies") are a cliché.
- **Hierarchy.** If the sub-headline is the same size as the H1, the hierarchy fails.
- **Trust signals.**
  - FDIC membership in the kicker (the eyebrow above the H1) is a good placement.
  - Apps need social proof in the hero: ratings, download counts, a price.
- **Don't repeat the same message in two places.** Use the space to justify why you are the right choice.
- **Visuals must carry meaning.**
  - No lifestyle photos without product context.
  - No generic app screenshots, ugly screenshots or small unreadable graphs.
  - An "overwhelming, competing" visual is unnecessary.
- **Logo.**
  - Generic clip-art logos mean weak branding.
  - A logo detail that reads as "loss" (a descending last bar on a finance logo) sends the wrong message.
  - Good: slanted letters that suggest growth.
  - Don't default to the thick geometric font "every AI-gen startup does".
- **Minimal designer sites.**
  - A 1:1 vertical and horizontal rhythm is common and can look good.
  - Huge empty space used only to look "designer" doesn't convert when the copy is jargon.
  - Broken-looking details (a pixel-chipped arrow) erode trust.
- **Don't centre more than 3 lines of text.** It gets hard to read.
- **Animation.**
  - Photo animations should feel native to the site context. One photo that enlarges to take over the screen felt "weird".
  - An animated headline that disappears under dots after a few seconds hides the message.
  - An animation is fine if it brings life and has a distinctive, non-slop style.
- **Consistent custom icon style is rare and valued.** One hero page was undone by a wall of text below the fold.
- **The four "AI slop" icons, usually on purple with a same-colour border:**
  - Sparkles: means "undefined AI features".
  - Rocket: the pitch-deck cliché since 2011; "rockets go up".
  - Shield: the filler icon when ideas run out.
  - Lightning bolt: "fast" is claimed by everyone, and it can also read as danger.
  - All four are placeholders that signal a generic startup.
- **Data finding:** across his Page Performance dataset there was no correlation between H1 length, reading grade or palette and performance within a category. Don't treat those as levers on their own.

**Named:** Page Performance (his tool), the Malewicz Method newsletter, FDIC, PayPal. Superhound is an example site.

**Amateur signs**
- Jargon or benefit-free H1s.
- Brand-name repetition.
- An H1 and sub at the same size.
- High-friction CTAs ("Contact us").
- Dashboards in the hero.
- Context-free lifestyle stock photos.
- Generic screenshots.
- Clip-art logos.
- The sparkle, rocket, shield and bolt icons in purple tiles with borders.
- Thick generic AI-startup wordmarks.
- Centred paragraphs of more than 3 lines.
- Headlines that animation hides.
- A wall of text below the hero.

**Pro signs**
- A specific, plain-language problem and benefit.
- A visible low-friction CTA.
- Trust signals in the kicker.
- Social proof.
- A distinctive hand-made visual style.
- Consistent custom icons.
- Meaningful, restrained animation.

### V3. World's shortest UI/UX design course
- Juxtopposed, 6:52, https://www.youtube.com/watch?v=wIuVvCuiJhU
- **Thesis:** Product design runs in a fixed order: idea, user flow, wireframes, design system, visual design (six principles), real copy, then optional illustration.

**Rules**
- Start from a main idea, problem or use case.
- **Step 1, user flow.** Map the main journey from landing to the key objective (a user flow diagram).
- **Step 2, wireframes.**
  - Every screen must contribute to the key objective (e.g. store, product, cart, payment, success).
  - Prefer the most visible, simple solution. A sidebar of categories beats a dropdown or a hidden filter ("right in front of everyone's eyes").
  - Borrow proven patterns: the Font Awesome sidebar, the Dribbble grid.
  - Grid cards need a link to the source, a name and an image preview.
- **Step 3, design system.** Reusable colours, fonts, buttons, forms, cards and icons.
  - **Colours** reflect the industry, values or brand.
    - Cover a full set: background, text, primary, secondary, accent, semantic.
    - Each can have variations: shades, gradients, transparent versions.
    - Test palettes on a realistic page (Realtime Colors) for accessibility and looks.
  - **Fonts** carry a vibe (funky, elegant, serious, childish) and drive readability.
    - Test on a real layout.
    - Choose a ratio with Typescale.
    - Sizes used: 18px body, 14px small, 32px title.
  - **Icon types:** flat, skeuomorphic, glyph, duotone, 3D, outlined. Keep one style.
  - Choose a component style (here: outlined and transparent) and apply it consistently.
- **Step 4, six design principles:**
  1. Visual hierarchy (order of importance).
  2. Contrast (distinguishes elements, readability, accessibility).
  3. Balance (spacing, alignment, placement).
  4. Consistency (harmony, no confusion).
  5. Simplicity.
  6. Feedback (a clear reaction to actions).
  - Then test, iterate, prototype and refine.
- **Rely on established conventions.** Users already expect patterns from the dozens of apps they use daily.
- **Write real copy** (UX and marketing) instead of lorem ipsum, even as a draft. It tests the layout and sets realistic expectations.
- **Bonus:** illustrations. Make your own ("much cooler") in Figma, or in Spline for 3D.

**Named:** Balsamiq, InVision Freehand, FigJam, Font Awesome, Dribbble, Behance, Realtime Colors, Google Fonts, Typescale, Space Grotesk, Ubuntu, Spline, Adobe Illustrator.

**Amateur signs**
- Hidden navigation for the core task.
- Lorem ipsum.
- Mixed icon styles.
- Inventing new patterns where conventions exist.

**Pro signs**
- Flow-first.
- Every screen serves the objective.
- A complete semantic colour set tested in context.
- A ratio-based type scale.
- Real copy.

### V4. Figma Full Course 2026: Master Figma from Zero to Pro
- Supercreator ("Vish"), 6:15:28, https://www.youtube.com/watch?v=3m0TXas0Vjw
- **Thesis:** Project-based Figma. Style guide (palette and type scale), then mood board, then a column grid, then lo-fi to hi-fi, then components and auto layout, then smart-animate prototypes. About 80% is tool demonstration with little stated theory; some segments are music-only.

**Rules**
- **Design must be functional and aesthetic.** "No point where the user gets stuck."
- **Type scale** (plugin, base 16, ratio about 1.25): 16 / 20 / 25 / 31 / 39 / 49 / 61. Use only these sizes.
- **Fonts:** Inter for UI (semibold headings and menus, medium secondary, bold active chips) plus one display face (Lobster) for the logo.
- **Sizes used (practice):**
  - Style-guide headings: 64.
  - Desktop menu: 32 (large).
  - Capsule nav: 20.
  - Prices: 36.
  - Order-summary title: 15.
  - Hero product name: above 96 with a gradient fill (maximalist).
- **Secondary text** is muted grey at medium weight.
- **Palette of 4:** primary/brand (from the logo), black, white, grey.
  - Show the white swatch with a 1px stroke.
  - Repeat one brand colour on every interactive or brand element (active chip, bottom nav, slider, plus button, logo).
- **Always eyedrop from the palette.** Keep palette, mood board and text on separate pages.
- **Per-product theming in carousels:** each state gets its own background gradient, text colour and button colour, sampled from the product. Use darker buttons and text to hold contrast.
- **Gradients.**
  - Multi-stop linear gradients usually beat radial or angular.
  - Mesh-blob backgrounds: vivid ellipses and blobs, maximum layer blur, plus a low-opacity noise layer to kill banding.
- **Lo-fi wireframes:** 2 colours, no images.
- **Grids.**
  - Figma's default 10px square grid is "not used by most designers". Use column grids.
  - Desktop: 12 columns, 45px side margins (MacBook Pro 16).
  - Demo: 10 columns, 45px margin, 20px gutter.
  - Nike page: 1920×1080, 5 columns, 50px margin.
  - Mobile (iPhone Pro Max): 10 columns, 10px margin, 20px gutter.
  - Toggle the grid often (Shift+G).
- **Be meticulous.** Centre and align every element to its container.
- **Repeat radii exactly.**
  - Style-guide frames: 18.
  - Image cards: radius 15 with a 6px white stroke.
  - Cards: 15. Chips: 10. Search: 15.
- **Button shape follows brand personality.**
  - Rounded suits "aesthetic" brands.
  - Bold or strong brands get sharp corners.
  - Pills use maximum radius.
- **Grounding shadows.**
  - A heavily blurred dark shape under a product or car (contact shadow).
  - Soft card shadows: Y 0, high spread and blur, low opacity.
- **Hero.**
  - Full-bleed photo with a black overlay at reduced opacity, then white medium-weight nav.
  - On a dark hero the header button inverts (white fill, black text).
  - Primary solid CTA plus a secondary play-video CTA.
- **Decorative elements** (fruit around the product) at reduced opacity so they stay secondary.
- **Maximalism** has been the trend since about 2020: huge display type and bold colour.
- **Components.**
  - Make a component for anything reused.
  - Use variants (`state`: default, hover, pressed) plus boolean properties (`with icon`), i.e. "multi-dimensional components".
  - Slash naming (`icon/home`).
- **Organisation.**
  - Name every layer.
  - Number screens 01, 02, …
  - Group early.
- **Auto layout beats constraints.** Constraints-only is "rudimentary".
  - Wrap inside out.
  - One direction per wrapper.
  - Centre plus space-between.
  - Switch children to Fill container level by level.
- **Mobile food-app anatomy:**
  - Logo and tagline left, avatar right.
  - Search (radius 15) with a filter icon.
  - Category chips (active in brand colour).
  - 2-column product cards.
  - Brand-colour bottom nav with a raised centre "+" FAB.
  - Product detail: big image and a slider (5px track, round caps).
  - Order summary: grey labels, a divider before the total, a masked card number ("5105 ****"), and an "Order now" CTA.
- **Motion.**
  - Smart Animate needs matching layer names.
  - Figma's "slow" preset is 600ms; he prefers 800ms for a carousel.
  - A bouncy custom bezier on a rotating can: 800ms felt too fast, so 1300ms.
  - Slider loop-back after a 300ms delay.
  - Non-bouncy bezier for drag sliders.
  - "Push" transitions for detail screens.
  - Entry animations start inside the frame, slightly offset.
- **Carousel technique:** stack all items in a clipped frame and move only the group's position between duplicated frames.
- **Cross-fade via opacity 0%, never by hiding layers.**
- **Prototype completeness:** every toggle works both ways, every detail screen has a back link, and every path is tested in present mode.
- **Process.**
  - Five stages: research and discovery, concept, design and prototype, feedback and iteration, handoff.
  - Six designer qualities: creativity, technical skill, attention to detail, communication, problem solving, empathy.

**Named:**
- Plugins: Iconify, Type Scale, Unsplash, Noise, Anima, Content Reel.
- Tools and sites: Sketchfab, Inter, Lobster.
- Brands: Nike, Mercedes, Ferrari, Zomato.
- Concepts: maximalism vs minimalism, boolean operations, clip content, blend modes (Multiply, Plus Darker for labels on product renders).

**Amateur signs**
- The default 10px grid.
- Eyeballed radii.
- Unnamed layers.
- Mixed-direction auto layouts.
- Children left on Hug.
- Colour banding.
- Abrupt hide/show transitions.
- Dead prototype links.
- Over-fast bouncy motion.
- Soft round buttons on a bold brand.

**Pro signs**
- Column grids with consistent margins.
- A mathematical type scale used exclusively.
- A 4-colour palette with one repeated brand colour.
- Exact repeated radii.
- Contact shadows.
- Noise on gradients.
- Variant-based components.
- Tuned durations and beziers.
- Fully linked flows.

### V5. UI/UX Design Full Course for Beginners 2025
- Lets Uncover (instructor Ali Hasan; auto-translated Urdu), 3:08:14, https://www.youtube.com/watch?v=truRwcI7-kg
- **Thesis:** 10 UI principles and 11 UX laws, each tied to a real product, then a Figma workflow (grids, colour theory, auto layout, components, variables), ending in a real-estate landing page.

**Rules**
- **Hierarchy (Amazon).** The image and price are biggest and boldest. Name, reviews and seller are smaller. Focus on the 2–3 things the user needs.
- **Dialog hierarchy.**
  - Prominent title.
  - Secondary text smaller and grey.
  - Cancel as an outline button; the main action filled with the brand colour.
- **Active nav item in full colour; inactive items dulled.** Bold the important items in lists.
- **Never use pure black for text or buttons. Use dark grey.** He repeats this.
- **Clarity (Medium).** Big clear type, generous line spacing, white space. Mix bold, italic and bullets for scannable long text.
- **Type sizes in the build** (Clash Display):
  - Hero: 90–118.
  - Section headings: 48.
  - Item titles and stat numbers: 38.
  - Body: 20.
  - Nav: 18. 14 is "too small" for desktop nav.
  - Title case for headings.
  - Text styles named with their size (`Heading/48`).
- **Colour theory.**
  - Wheel, RGB (screen) vs CMYK (print), warm vs cool.
  - Harmonies: complementary (high impact), split-complementary, analogous, triadic, tetradic, monochromatic (tints, tones, shades).
  - Brand system: Primary, Secondary, Accent, Gray, plus black and white. **The accent is used sparingly** (a CTA arrow, the "+" on stats).
  - Save colours as styles or variables and never re-copy hex codes.
- **Tinted shadows.** A button's shadow uses the button's own colour, not grey.
- **Grids.**
  - Anatomy: columns, rows, gutter, margin.
  - Five types: manuscript, column, baseline, modular, hierarchical.
  - Web standard: 12 columns, stretched, 30px gutter.
  - Desktop frame 1440×1024; slides 1920×1080.
  - Separate grids for tablet and mobile. Content should not break the grid.
- **Spacing used.**
  - Section vertical spacing: 70 / 116 / 120 / 150.
  - Heading-to-body gap: 20.
  - CTA pair gap: 18.
  - Stat blocks: 24.
  - Spacing tokens: 32 (large) and 16 (small).
- **Button padding.**
  - Primary: 40 left/right × 32 top/bottom, radius 30.
  - Pill: 25 × 15, radius 50.
  - If a button feels wrong, add horizontal padding.
- **Components.**
  - Variants: default, hover, disabled.
  - Properties: text, boolean (icon on/off), instance-swap.
  - Variables: colour, number, string, boolean.
  - **Modes** for theming and dark mode.
- **Design system vs style guide.** A large product needs a full system. A small or brand-only project gets a style guide of about 10–20 pages.
- **Use UI kits** (iOS 18: 156 components; Material 3: 245; Simple Design System: 372) instead of redrawing standard parts.
- **10 UI principles, each with an example product:**

  | Principle | Example product |
  |---|---|
  | Simplicity | Google |
  | Consistency (sticky nav) | Facebook |
  | Hierarchy | Amazon |
  | Feedback (ticks and "typing…") | WhatsApp |
  | Accessibility | VoiceOver, Switch Control, Siri/Alexa, mic search |
  | Clarity | Medium |
  | User control | YouTube player |
  | Error prevention and recovery | Inline email validation that says what is wrong and how to fix it, and blocks incomplete submits |
  | Aesthetics | Apple |
  | Scalability | Spotify, collapsing panels into "⋯" |

- **11 UX laws:**
  1. **Aesthetic-usability effect.** Beauty is perceived as usability and hides flaws in testing.
  2. **Doherty threshold.** Respond within 400ms. Use perceived performance (animation, progress bars). A small deliberate delay can make a process feel valuable.
  3. **Fitts's law.** Big, reachable primary CTA; spacing between targets; thumb reach; left- and right-handed use.
  4. **Serial position effect.** Put important items first and last in menus.
  5. **Hick's law.** Fewer choices; split complex tasks; highlight a recommended option (Google 1998 vs 2020).
  6. **Jakob's law.** Copy familiar patterns (Uber and Careem); roll out redesigns gradually and allow opt-out (YouTube).
  7. **Similarity.** Links styled differently from body text; form fields share one style.
  8. **Miller's law.** 7±2; chunk information.
  9. **Pareto.** 80/20; polish the features people actually use.
  10. **Proximity.** Close items read as a group.
  11. **Tesler's law.** The system absorbs complexity, e.g. auto-detect the card type from the number.
- **Process.**
  1. Understand: requirements, goals, user needs, constraints.
  2. Explore: competitors, category trends, Dribbble.
  3. Lo-fi wireframe, client approval, hi-fi, device mockups.
  4. Documentation.
  5. Prototype: interactions, transitions, flows.
  6. Test with real users.
  7. Iterate and deliver.
- **Motion.**
  - Hover-reveal cards with a strong shadow.
  - Entrance animation as a component with two variants, triggered on mouse enter and leave with Smart Animate.
  - Spinner built as a partial-arc ellipse with a round cap.
- **Export at no more than 2×/3×.**
- **Self-critique checklist:**
  - On the grid?
  - Spacing equal and intentional?
  - Active state clear?
  - Any pure black?
  - Does it collapse correctly when resized?

**Named:** the laws above; Newton's colour wheel; Figma (variables, modes, Dev Mode); Unsplash and Flaticon plugins; Dribbble; Clash Display; the products listed.

**Amateur signs**
- Pure black.
- Off-grid content.
- Random spacing.
- Thin button padding.
- Too many choices.
- Cancel and confirm given equal weight.
- Links that look like body text.
- Tiny text with tight leading.
- Vague or late errors.
- No feedback.
- Responses over 400ms with no progress indicator.
- Cramped touch targets.
- Big-bang redesigns.

**Pro signs**
- One focal point.
- Filled primary plus ghost secondary.
- A 4-role colour system with a sparing accent.
- Tinted shadows.
- A 12-column grid.
- Spacing tokens.
- Generous section padding (70–150).
- Components with variants and modes.
- Inline validation.
- System-absorbed complexity.

### V6. 2026 Figma Crash Course: Brand & UI/UX Design
- DesignCourse (Gary Simon), 1:26:54, https://www.youtube.com/watch?v=PASsk7lxTrc
- **Thesis:** Build a simple geometric letter mark that hints at the business first. Then let it shape a dark landing page driven by hierarchy, logo-aligned margins, grouped spacing, low-contrast structure and one primary CTA colour, built with components and variables.

**Rules**
- **Logo process.**
  - Do the wordmark first, then the symbol or letter mark.
  - Avoid ornate or decorative display fonts (the "mom and pop shop" look).
  - Don't just type the name in a font. Alter the letterforms so they hint at the business while staying readable.
  - Logo types: wordmark, combination mark, letter mark.
- **Mark construction.**
  - Build from rectangles.
  - Stroke thickness equals internal negative space; gaps are uniform. Measure by duplicating a bar.
  - Constrain cuts to 45°.
  - Look for a double meaning: two mirrored Fs make a dumbbell.
  - Union the shapes, add a corner radius of about 1, then flatten.
  - Test tiny and in black and white.
  - Present a "reconstruction" artboard and a motion idea (a light sweep reveal).
  - Raise the wordmark to ExtraBold so it matches the mark optically.
- **Identity and UI inform each other.** Iterate between them. You don't need a full palette before you start.
- **Frames.**
  - Desktop 1920×1080, desktop-first, because removing elements for smaller screens is easier.
  - The canvas colour must differ from the artboard so the edge stays visible.
- **Grid.**
  - He often uses 1 column with equal 135px margins (on 1920).
  - The left margin aligns to the logo's left edge; all right-edge items share one line.
  - Header logo about 185×26.
- **Navigation.**
  - Marketing sites use a horizontal top nav. Sidebar navs are for dashboards.
  - Nav: Manrope Bold 20, uppercase via the text-case setting.
  - Item spacing "not too close, not too far", set with the auto layout gap.
  - Logo and nav in one auto layout with space-between.
- **Components and variables.**
  - Components are the single source of truth.
  - Wrap text in a frame before componentising, so it can take background and padding on hover.
  - Auto layout is the same as CSS flexbox.
  - Button variants: default, hover (subtle background shift), and no-background (ghost) secondary.
  - Every colour goes into variables (e.g. `card-stroke`).
- **Dark UI colour.**
  - Background: a very dark desaturated slate-blue (about #191820).
  - Accent: derived from the background hue, shifted. Same family.
  - Studio backdrop: a linear gradient on a separate fixed-height rectangle (not the frame fill, which stretches), from the background to about #2B2D37.
  - **Ground cut-out subjects** with stacked radial-gradient ellipses (centre dark, edge at background 0% opacity) of different widths, plus a tight one under the feet.
  - Strokes: thin and low-contrast. Connector lines 2px at about 37% opacity. Card strokes only slightly lighter than the background "so it doesn't compete". Card radius about 15.
  - Glass card: an angled linear gradient from the background to a lighter middle and back, with no hard stops; lower the opacity if it is "too hot".
  - No pure-white structural lines on dark.
  - Dividers: a gradient stroke from the stroke colour to the background at 0%, a fading line.
  - A watermark letter mark slightly lighter than the background adds texture.
  - Avatar stacks: negative gap, plus an outside stroke darker than the background as a cut-out ring.
- **Hierarchy** comes from scale, colour/contrast and proximity.
  - Headline: big and beefy, never near nav size. Bold. Multi-line, with line-height tightened below default.
  - Sub: much smaller (20 against a large H1), Regular weight, at most about 3 lines, off-white rather than pure white.
  - Feature titles: 24–28. Feature body: 16. Feature icons: about 30×30, all the same size.
  - One typeface (Manrope) for logo and UI is acceptable.
- **WCAG contrast** checked with the Stark plugin.
- **Hero recipe.**
  - Nav, H1, sub, primary plus secondary CTA, social proof, and a relevant illustration on the opposite side.
  - Flip the subject to face into the page.
- **Proximity.** Group the headline and sub tightly, then leave more space before the CTAs. Not equal spacing. "These aren't rules", but it is the dominant pattern.
- **The primary CTA** is the most prominent element after the H1, in the primary colour. Nothing competes with it.
  - Secondary "Watch video" uses the ghost variant with an icon. Icon on the left.
- **Social proof** under the CTAs: avatar stack plus "29k gymgoers love FormFit" with a heart.
- **Hero art should show what the product does** (pose-tracking dots, an app card with a 79% progress ring). Don't use generic stock.
- **One icon family** (Phosphor).
- **Zoom out often** to judge the composition. Check symmetry by grouping and centring.
- **AI imagery prompt pattern:** subject, action, angle, "studio lighting", "dark slate background to match", framing. Reuse "the same person…" for consistency, then remove the background.

**Named:** Manrope, Phosphor, Unsplash, Brandfetch, Stark, WCAG, Gemini, Midjourney, ChatGPT, CSS flexbox, Coca-Cola and Pepsi (wordmark vs symbol), Hinge Health.

**Amateur signs**
- Decorative logo fonts.
- A plain-typed name as the logo.
- Uneven negative space.
- An H1 the size of the nav.
- Equal spacing between H1, sub and CTA.
- Pure-white dividers on dark.
- Canvas the same colour as the frame.
- A gradient on a stretching fill.
- Mixed icon styles.
- Elements competing with the CTA.
- A sidebar nav on a marketing site.

**Pro signs**
- A geometric letter mark with a double meaning, tested small.
- Logo-aligned margins.
- Grouped proximity.
- An accent from the background hue.
- Low-contrast fading dividers.
- Grounded imagery.
- Product-explaining hero art.
- Variables as the source of truth.

### V7. Figma Masterclass for Beginners (2023 Updated)
- Jesse Showalter, 31:56, https://www.youtube.com/watch?v=II-6dDzc-80
- **Thesis:** Build everything as frames with auto layout and components. Use constraints and an 8px base with column grids, so designs scale, stay consistent through a shared library, and hand off cleanly.

**Rules**
- **Everything goes in a frame.** Anything with a shape (button, card, image holder, icon, table cell) should be a frame, not a grouped rectangle with text.
- **Buttons use auto layout.**
  - Direction, gap, padding (e.g. 40px left/right), centred.
  - The button grows with its label, and reordering the icon needs no respacing.
- **Tidy up repeated items** with consistent gaps (24/24 or 20/20).
- **Components.**
  - The main component propagates to "hundreds or thousands of artboards".
  - Variants with named properties (default, hover), descriptions and links.
  - Hover example: a darker background plus a slight spacing change.
- **Interactive components.** A "while hovering" trigger with Smart Animate reverts on its own. Hover doesn't exist on mobile; design it for web and desktop.
- **Constraints.**
  - Pin left+right plus top to stretch; centre to keep size.
  - Test by resizing phone to tablet.
- **Grids.**
  - 8px base (Material).
  - Column grids on top: 12 for web, 6 for iPad, centred and stretched.
  - Align column margins to the 8px grid (e.g. 24px).
- **Subtle effects.** Lower drop-shadow opacity, add spread and blur. Loud strokes are "atrocious".
- **Export.** Design at 1×; export 1×/2×/3× with naming suffixes.
- **Handoff.**
  - Inspect mode (CSS, iOS, Android).
  - Hand over clickable prototypes split into flows (login, sign-up, checkout).
- **Transition direction must match spatial logic.** Forward push and back push go opposite ways; a wrong back-push "feels funky".
- **Easing.**
  - Drag carousel: Smart Animate with linear easing.
  - Button hover: ease-in-and-back (a slight overshoot).
- **Team library.** Publish a shared library as the single design system; use version history.

**Named:** Figma (Community, FigJam, Team Libraries, Inspect, interactive components), Google Material 8pt grid.

**Amateur signs**
- Grouped rectangle+text buttons.
- Manual spacing.
- No constraints.
- No grid.
- Duplicated artboards to fake hover.
- Loud strokes and shadows.
- Reversed back transitions.
- Flat-file handoff.

**Pro signs**
- Frames and auto layout everywhere.
- Variant components with built-in interactions.
- A shared library.
- 8pt plus column grids.
- Constraints.
- Subtle effects.
- Prototype flows for handoff.

### V8. Top 5 Advanced UX/UI Design Tips, Part 3
- uxpeak, 10:12, https://www.youtube.com/watch?v=Xzh8xjimmp8
- **Thesis:** Advanced UX means adapting to context: user stage, search intent, post-purchase anxiety, category scannability and input frequency.

**Rules**
- **Personalise by user stage** (fitness-app example):
  - New user: welcome, set weekly goals, a few trending programs and simple categories. "Enough to explore, not overwhelming."
  - Repeat user: today's plan with duration and calories, and no onboarding content.
  - Super user: stats first (steps, calories, heart rate), then the plan and personalised diet. The goal shifts to optimising.
  - "Meet people where they are": personalised messages, tailored content, progress tracking.
- **Smart search.**
  - Tapping search is a moment of intent. A blank results screen is a dead end.
  - Show recent searches, popular items and personalised recommendations under the bar.
  - Suggestions must stay unobtrusive; experts just type.
- **Post-purchase and order tracking.** The wait between payment and delivery is full of uncertainty. Design for it.
  - Bad: order number, a plain item list, courier text and a date list ("data dumped").
  - Good:
    - A confident headline ("Your order is on the way").
    - Delivery window and address with icons.
    - A humanised courier (photo, name, call and message buttons).
    - Visual item list.
    - A visual stage timeline.
  - The principle: reduce stress and answer questions before they are asked.
- **Category screens, three versions:**
  1. Plain text list: clean but every line is equal, with no rhythm, hierarchy or cues. The user has to read every label.
  2. The "junior designer" version: full-bleed mismatched photos (bright, moody, magazine) under a dark overlay that still fails contrast. Busy, slow and incoherent.
  3. Pro: colour-coded cards with soft solid backgrounds and clean isolated images in one unified style. Balanced colours give a cohesive, branded rhythm that can be scanned in seconds.
- **Match the input method to frequency and precision.**
  - One-time setup values in a known range (age, height, weight): scroll wheels and sliders, low effort.
  - Frequent, precise entry (logging 350g of food): text fields, steppers, number inputs. Sliders and wheels are too slow and fiddly here.
  - "It's not about which component looks nicer."

**Named:** none beyond their UX/UI Playbook (an ad).

**Amateur signs**
- One generic screen for every user.
- Blank search.
- Data-dump order screens.
- Mismatched stock photos with failing overlays.
- Sliders for precise repeated input.

**Pro signs**
- Stage-adaptive home screens.
- Suggestive search.
- A humanised, visual tracking timeline.
- Stylistically unified category imagery.
- Context-matched inputs.

### V9. Top 5 UX/UI Design Tips, Part 1
- uxpeak, 7:01, https://www.youtube.com/watch?v=8pMUkEbAM7g
- **Thesis:** Differentiate information with size, weight, colour and cues. Emphasise values over labels. Use soft, background-tinted shadows. Test how the product is presented for conversion.

**Rules**
- **Label/value lists rendered identically have no hierarchy.** Use weight, size, colour and icons to direct attention.
- **Rank content by importance before designing.** List every element, rank it for the user, then apply colour, size, position and contrast.
- **Emphasise values, not labels.** In metric cards, "591" should be large and the label "Sales" small. Getting this backwards is a common mistake.
- **Soft shadows.** Harsh, distinct shadows look unprofessional. Use lighter, smoother shadows that blend with the background.
- **Tint the shadow with the background hue.** On a light purple background, use a purple-tinted shadow, not grey. Grey "clashes… feels jarring". Never use pure grey or black shadows on coloured backgrounds.
- **Product presentation drives conversion** (their ebook case):
  - Plain background: baseline.
  - Background showing the key value-proposition points: 22% conversion.
  - Showing actual inside pages (a sneak peek): 48%, more than double. It builds trust and transparency.
  - Keep testing, optimising and testing again.

**Named:** none beyond the uxpeak Playbook.

**Amateur signs**
- Uniform label/value styling.
- Large labels with small values.
- Harsh grey shadows on coloured backgrounds.

**Pro signs**
- Value-first metrics.
- Background-tinted soft shadows.
- Show the real product inside.
- Iterative conversion testing.

### V10. How to think like a GENIUS UI/UX designer
- Kole Jain, 5:31, https://www.youtube.com/watch?v=HE4rLEQpiXY
- **Thesis:** Design from user intent outward. Respect conventions, structure for real content, animate only for clarity, and treat the design system as a shared language you bend on purpose.

**Rules**
- **Web design is a story that guides someone to an action, not art.** Flair (3D, smooth scrolling) can get in the way. Impressing designers is not the goal.
- **Start from user intent.**
  - Rental site: the intent is search, so start with a search bar plus destination, travellers and dates.
  - A header and a background image add nothing functional.
- **Serve secondary intents** (browsing: listings plus filters). Expand functionality only as intent expands.
- **Fonts, colours and icons change aesthetics but barely change function.**
- **Conventions after 30+ years of the web.**
  - Information flows top to bottom and left to right.
  - Nav at the top.
  - CTAs eye-catching and easy to find.
  - Conventions make new sections and responsive layouts easier.
- **Genius is conventions plus a signature.** Respect expectations but make it yours: a distinctive micro-interaction or a unique feature.
- **Content first, in two steps:**
  1. Decide what to show, based on how users interact. Listing cards need location, rating and price; descriptions live on the detail page.
  2. Structure for imperfect content: truncate long names; put a circle behind a save icon so it keeps contrast on bright photos. Otherwise you get unintended consequences.
- **Animation must add clarity or function.**
  - His old portfolio is the anti-example.
  - Good: a menu that animates in when links overflow; a search bar that shrinks and expands on click.
- **Progressive disclosure:** show what is needed and reveal more on demand.
- **Prefer a "load more" button to infinite scroll.** It gives control and lets users reach the footer.
- **Buttons should almost always have a small animation. Scroll-jacking: sparingly, if ever.**
- **Design systems.**
  - Sized to the team: a lean startup needs something light and disposable; Material is massive for many products.
  - Defining the rules (spacing, type scale, interaction patterns) matters more than the visuals, because it gives an architecture for expansion.
  - A system is a shared language, not sameness.
  - "You break it with intention", never by accident.

**Named:** Airbnb (example), Mobbin, Google Material Design.

**Amateur signs**
- Starting from icons and cards instead of intent.
- Decorative hero images that add nothing.
- Pointless animation.
- Designing only for "perfect" content.
- Infinite scroll that hides the footer.
- Scroll-jacking.
- Accidental system breaks.

**Pro signs**
- Intent-led structure.
- Conventions plus one signature detail.
- Truncation and contrast guards.
- Progressive disclosure.
- Purposeful motion.
- An intentional system.

### V11. 11 UX Tips for Successful Navigations
- DesignCourse (Gary Simon), 7:35, https://www.youtube.com/watch?v=D29KL52Srtw
- **Thesis:** Eleven checks for navigation.

**The 11 checks**
1. **Style the logo distinctly from the nav links** so they are told apart instantly.
2. **Show an active state:** colour, bold, background, border or icon, or a combination.
3. **Include an explicit Home link.** Studies show it helps; less savvy users don't know the logo goes home.
4. **Differentiate primary and secondary nav** visually.
5. **Differentiate normal items from dropdown or sub-items** with typographic hierarchy.
6. **Hover states:** colour, bold, underline, icon, or a top or bottom border.
7. **Contrast at least 4.5:1 for small text.** 3.7:1 fails. Black on white is 21:1, but you don't need the maximum. Check with Stark or the browser devtools.
8. **Use hamburgers only when needed.**
   - Never on desktop.
   - Phone: yes.
   - Tablet: show the links if they fit, or combine a hamburger with a few visible key links.
   - Hamburgers add taps.
9. **Stick to known placement.** Logo left and nav right "9 out of 10". No obscure bottom or side placements on websites.
10. **Keyboard focus states.** If developers remove `outline`, the designer must specify a `:focus` style.
11. **Make links big enough, with white space.** Tiny tap targets cause mis-taps on mobile.

**Named:** Stark, WCAG ratios, Chrome and Firefox devtools, Scrimba.

**Amateur signs**
- The logo styled like the links.
- No active, hover or focus states.
- No Home link.
- Flat sub-nav hierarchy.
- 3.7:1 text.
- A desktop hamburger.
- Exotic nav placement.
- Tiny links.

**Pro signs:** all 11 checks satisfied.

### V12. 7 UI/UX mistakes that SCREAM you're a beginner
- Kole Jain, 7:17, https://www.youtube.com/watch?v=AH_ugxmLeUM
- **Thesis:** Eight fixable beginner tells, shown in a recipe-app redesign: flow gaps, effect overuse, cramped spacing, inconsistent components, bad icons, redundant elements, missing feedback, over-designed charts.

**Rules**
- **Plan the flow to catch gaps.**
  - An allergy picker with 6 presets also needs a search for "other" and a Skip option for "none".
  - Sketching boxes on paper finds these early.
  - Commonly missed: nav links, hidden states, hover states, micro-interactions. Also small touches like a filter icon in search and a Save button in the header.
- **Overusing effects.**
  - A two-hue (blue to green) gradient doesn't work. If you need a gradient, keep it within one hue (lighter or darker of the same colour). Usually no gradient is cleaner.
  - Figma's default shadows are too harsh. Change the shadow colour to light grey and raise the blur a lot, or remove it.
  - "Less visual noise equals a better design."
- **Spacing.**
  - Beginner UIs are packed too tight.
  - Use a 3-column grid for one mobile screen and 2 columns for another, and align as closely as possible.
  - Slight grid breaks are fine if the result still feels balanced.
  - On mobile, raise the vertical spacing between stacked content more than you think.
  - Use auto layout with vertical trim off for pixel-exact spacing.
- **Consistency.**
  - Identical components must look identical (two search bars; back and skip buttons the same size, radius and style).
  - One corner radius for all small components: 10px.
  - Use styles for colour, variables for measurements and components for elements.
- **Icons.**
  - Missing icons force reading. Add icons to cards and replace "Save" text with an icon.
  - Icons mismatched in fill, line width or style look bad. Use one library, filtering by stroke width and corner (Flaticon interface icons, SVG). Feather and Phosphor are good plugins.
  - Well-known icons (home, bookmark, user) need no label. Obscure ones need a tooltip, which also helps onboarding.
  - **Pro nuance:** different icon styles are fine if they are in visually separate zones with different jobs (nav vs food vs recipe icons).
- **Redundant elements.**
  - Remove carousel arrows when swipe is native on mobile.
  - Remove decorative arrows and dim secondary buttons.
  - Remove unnecessary strokes, or dim them a lot if contrast is a concern.
- **Interactive feedback.**
  - A tapped button that doesn't respond while the next screen loads feels broken. Grey it out on press and add a spinner if the wait is long.
  - Saving: fill the icon and put a red badge dot on the Saved tab so the user knows where it went.
- **Charts (bonus).**
  - Dribbble charts with no vertical axis, rounded bar tops (you can't see where the bar ends) and 16 bars for 7 days are unreadable.
  - A plain chart with an axis conveys far more.
  - Function over aesthetics.

**Named:** Figma auto layout (vertical trim), Flaticon, Feather Icons, Phosphor Icons, Dribbble.

**Amateur signs:** all of the above, especially:
- Mixed radii.
- Duplicate components drawn differently.
- Two-hue gradients.
- Default shadows.
- Unlabeled obscure icons.
- Redundant arrows and strokes.
- Unresponsive taps.
- Dribbble-style charts.

**Pro signs**
- Consistent 10px radius.
- Styles and variables.
- One icon family per zone.
- Loading and pressed feedback.
- Badge cues.
- Honest charts.

### V13. How Senior Designers Wireframe
- Userfacet, 2:32, https://www.youtube.com/watch?v=66m1adPbHJk
- **Thesis:** Form and function are conceived in the wireframe, so a better wireframe gives a better product.

**Rules**
1. **Iterate several concepts of the core pages first**, the ones used 80% of the time, before the rest. They carry the product's vision and differentiation.
2. **No dummy text.** Real content is "50% of the design". Lorem ipsum hides fit problems.
3. **Lean toward higher-fidelity wireframes.** They carry the interaction detail that gets better stakeholder feedback.
4. **Document interactions** that a static wireframe can't show (scroll behaviour, animation, pop-ups), so stakeholders and developers don't miss them. This saves time and raises ROI.
5. **Implement the IA hierarchy.** Iterate until the important content and functions are prioritised in the flow and never buried.

**Amateur signs**
- Lorem ipsum.
- One concept only.
- Undocumented interactions.
- Key functions buried.

**Pro signs**
- Concept iterations on core pages.
- Real content.
- Interaction notes.

### V14. How to Design Better than 99% of UI UX designers in 2024
- Saurabh Saini, 21:49, https://www.youtube.com/watch?v=UzWeVdQMWqo
- Auto-translated from Hindi; some names are garbled.
- **Thesis:** Pros design real data-driven products inside a design system and cover every fallback state. They check builds with developers at 100%, annotate, prototype, and master their tool.

**Rules**
- **Prefer designing real products** (web apps and mobile apps that take user input and show data) over showcase landing pages.
  - Landing pages let you break rules (3D, scroll animation), which teaches little.
  - Interviewers rate real product work higher, even if it is less pretty.
- **Always build on one design system per project** (style guide, guidelines, docs, component library).
  - Atomic design: atoms (buttons, badges) form molecules, which form organisms.
  - Custom components (e.g. a pricing card) are allowed but must use the system's type, colours, spacing, padding and radius.
  - Never mix several systems in one project (the "khichdi", or hodgepodge).
  - Open-source example: GitLab's Pajamas. Other names are garbled in the captions.
- **Always design fallback and edge states, even if not requested:**
  - Empty states.
  - No-internet.
  - 404.
  - Maintenance mode.
  - Wrong-OTP error with a resend timer.
  - Password errors.
  - Field validation (character limits; digits-only or letters-only).
  - Showing a red border and message on login forms shows you covered every scenario.
- **Understand the developer's perspective.**
  - Ask developers to show each screen live at 100% on the real device or browser. A 20 or 24px icon may render small, and a 44px button may feel too big or too small.
  - Validate once, then reuse the validated patterns.
- **Annotate designs.**
  - Sticky notes per screen explaining intent and special behaviour.
  - Flow arrows drawn outside the frames.
  - Notes on spacing and icon sizes.
  - Annotation plugins exist.
  - Organised files read as seniority.
- **Always share a prototype link, not the raw Figma board.** Stakeholders can't navigate Figma, and this gives fewer rejections.
- **Master the primary tool:** shortcuts, auto layout, variables and tokens, conditional prototyping, Dev Mode, variants, instance swap, multi-edit.
- **Use the 4-point system and a grid layout on every design.** Repeat one pattern throughout a project. Document decisions so you can justify them (this also makes the case study).
- **Inspiration:** Dribbble and Behance have no usability. Prefer real-product references.

**Named:** atomic design, GitLab Pajamas, Figma (variables, Dev Mode, multi-edit), Dribbble, Behance, amazonbusiness.in (example).

**Amateur signs**
- A portfolio of showcase landing pages.
- Mixing design systems.
- Happy-path-only screens.
- Never checking builds.
- Unannotated files.
- Sharing raw boards.

**Pro signs**
- A system-bound custom component.
- A full edge-state inventory.
- 100% device previews with developers.
- Annotations and prototype links.

### V15. Top 5 UX/UI Design Tips, Part 2
- uxpeak, 7:01, https://www.youtube.com/watch?v=gG4urkinFQI
- **Thesis:** Cut interaction cost and add visual richness: cards over lists, content over banners, thumb-zone CTAs, empty states with an action, and visual cues.

**Rules**
- **Selectable cards instead of bland vertical text lists.** Labels, colours and icons or images add context and make choices digestible and memorable.
- **Expose content directly.**
  - A "Discover 100+ recipes" banner adds a tap.
  - **Interaction cost** is the cognitive, physical and time effort needed to reach a goal.
  - Show a curated "Top 10 recommended" list immediately: quick value, less friction, relevance.
- **Thumb zone.**
  - Put primary CTAs, nav and frequent actions within easy one-handed thumb reach (the lower-middle of the screen).
  - CTAs at the top on mobile cause stretching and mis-taps, and hurt users with limited mobility.
- **Empty states.**
  - Bad: "You have no projects", a dead end.
  - Good:
    - A benefit headline ("Start managing your projects and stay organized").
    - An illustration.
    - Actionable tips (invite teammates; set deadlines).
    - A CTA ("Create new project").
- **Visual cues.**
  - Visuals make information faster to grasp.
  - Inbox senders: real photos and company logos beat coloured initial circles, which beat nothing.

**Named:** interaction cost (an NN/g concept, not credited), the uxpeak Playbook.

**Amateur signs**
- Plain lists for primary choices.
- Content hidden behind promo banners.
- Top-of-screen mobile CTAs.
- Dead-end empty states.
- Faceless sender lists.

**Pro signs**
- Rich selectable cards.
- Content on first view.
- Thumb-zone CTAs.
- Action-oriented empty states.
- Identity-rich cues.

---

## Cross-video synthesis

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
