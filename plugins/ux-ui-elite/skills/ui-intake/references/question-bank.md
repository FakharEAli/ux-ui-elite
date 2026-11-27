# Intake question bank

Ask in rounds. Round 1 is the blockers. Do not start design until round 1 is answered or the gaps are written down as assumptions.

## Round 1: blockers (every job)

| Question | Why it matters | Offer these options |
|---|---|---|
| Who is the primary user, and what job are they hiring this for? | Density, tone, IA and every default depend on it. A trader and a first-time benefits claimant need opposite UIs. | Name a role and a situation. Ask for a second user only if they are truly different. |
| What one action must this surface drive? How will you measure it? | Sets the single primary action per view and the success metric for testing. | Sign up, book, buy, start trial, contact sales, complete a task in under N s, cut support tickets. |
| What brand assets exist and which are fixed? | Decides whether to build colour and type from scratch or extend. | Full guidelines, logo and colours only, nothing yet. Fixed, flexible, or open to change. |
| Which platforms, and the smallest screen that matters? | Phone-first changes hierarchy, targets and navigation. | Responsive web, desktop web app, iOS, Android, both apps, kiosk, TV. |

## Round 2: shape

| Question | Why it matters |
|---|---|
| What real content exists today (copy, data, product shots, photos)? Who writes the rest? | Real content changes layout more than style. Lorem ipsum hides every hard problem. |
| Three rivals. Three products you admire from any category. Three you never want to look like. Why each? | Builds the taste profile and the category cliché list. The "why" is the useful part. |
| Tech stack and existing design system? | React with shadcn, Tailwind, native app, Webflow, Framer, WordPress. Decides how tokens are delivered. |
| Accessibility or legal duties? | Public sector, European Accessibility Act (in force June 2025), ADA, Section 508, banking and health rules. |
| Languages, right to left, long strings (German), currency and date formats? | Changes widths, type choice and layout direction. |
| Dark mode required, optional or not wanted? | It is a second theme to design, not an inversion. |
| Three tone adjectives, each with a "not" (confident not arrogant). | Turns vague taste into testable criteria. |
| Deadline, and what must ship first? | Sets scope. One screen at elite quality beats ten average ones. |

## Round 3: decision (projects bigger than one screen)

| Question | Why it matters |
|---|---|
| Who makes the final call? | One decider avoids design by committee. |
| What written criteria will they judge by? | Turn the tone pairs and the metric into 4 to 6 criteria before any design is shown. |
| How many directions do they want to see? | Default: one to three complete routes on real screens. |

## Extra questions per surface

**Marketing site or landing page**
- Traffic source (ads, search, outbound, referral) and the visitor's awareness level (problem aware, solution aware, product aware).
- The top three objections a buyer has, and where the proof for each lives (named customers, numbers, reviews).
- Pricing shown or hidden, and why.

**Web app or SaaS**
- Top five tasks by frequency, and the one that drives retention.
- Power users or occasional users? Keyboard shortcuts expected?
- Roles and permissions. Multi-account or workspace switching.
- Data volumes: typical and worst-case rows, longest names, empty accounts.

**Dashboard or analytics**
- What decision does the person make after looking at it? A dashboard without a decision is a poster.
- Which three numbers matter most, and what is "good" for each?
- Real-time, daily or monthly? Compared over time, against target, or against peers?

**Mobile app**
- iOS, Android or both? Native, React Native, Flutter?
- One-handed use? Offline? Notifications?
- Gestures users of the category expect.

**E-commerce**
- Catalogue size, variants, the hardest product to show.
- When are delivery, returns and the total cost shown?
- Guest checkout? Payment methods?

**Forms and public services**
- Who might struggle: low literacy, low vision, stress, a second language?
- Can it be one question per page? What can be prefilled or skipped?

**Design system**
- Which products and platforms consume it? Who maintains it?
- What exists in code? Token format (CSS variables, Tailwind config, DTCG JSON)?

## Defaults to offer when the user has no view

- Platform: responsive web, phone first, 375 px smallest, check 320.
- Directions: three internal, one to three shown.
- Accessibility: WCAG 2.2 AA plus APCA Lc 75 for body text.
- Dark mode: only when users ask for it or work at night.
- Tone pairs, pick three: calm not dull, sharp not cold, warm not cute, bold not loud, precise not fussy, playful not silly, premium not snobbish, friendly not childish.
