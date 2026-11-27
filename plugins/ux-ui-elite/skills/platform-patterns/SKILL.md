---
name: platform-patterns
description: >-
  Apply the right patterns and conventions for the surface and platform: marketing sites and
  landing pages (awareness levels, proof, objections), SaaS apps and dashboards (density,
  tables, KPIs that drive decisions, empty and error states), e-commerce and checkout
  (Baymard), public services and long forms (one thing per page), and native mobile (iOS
  HIG, Material 3, gestures, safe areas, targets). Use when the user asks "how should a
  dashboard be laid out", "landing page structure", "make it feel native on iOS", "checkout
  best practices", "design a mobile app screen", "onboarding flow for SaaS". Not for brand
  styling (use art-direction).
argument-hint: "[surface type and platform]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Platform patterns: conventions first, then a reason to break one

Jakob's law: users spend most of their time on other products, so they expect yours to work the same way. Elite teams use conventions for the plumbing and spend their originality on the idea. This skill gives the proven patterns per surface and platform, and the measurable rules for each.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and the brief (surface, platform, users).
2. Load the reference for the surface: `references/marketing-and-landing.md`, `references/apps-and-dashboards.md`, `references/commerce-and-forms.md`, `references/mobile-native.md`.

## Method

1. **Name the surface and register** (persuade, operate, read, experience) for each screen.
2. **Load its pattern set** from the reference and list which patterns apply.
3. **Marketing and landing (persuade).** Match the page to the visitor's awareness. The first screen says who it is for, what changes for them, and shows the real product. Proof next to the claim it supports. Answer the top three objections where they arise. One primary action repeated at natural decision points. Pricing honest and complete.
4. **Apps and dashboards (operate).** Start from the decision the user makes. Three to five key numbers with target, period and trend context. Tables are first-class: sort, filter, search, density, sticky headers, bulk actions, keyboard. Navigation shows where you are. Every view has empty, loading, error and permission states. Command palette and shortcuts for experts.
5. **Commerce and forms.** Show total cost early (Baymard: extra costs are the top abandonment reason at about 40 percent). Guest checkout. Fewest fields (7 to 8 is achievable). Inline validation on blur. Address autocomplete. Clear delivery and returns. Long public forms: one thing per page, a check-your-answers page, save and return.
6. **Mobile native.** Follow the platform: iOS (Human Interface Guidelines, tab bar with 3 to 5 items, large titles, swipe back, 44 pt targets, SF Pro or the brand face with Dynamic Type) and Android (Material 3, navigation bar, predictive back, 48 dp targets, Roboto Flex or the brand face). Respect safe areas, the keyboard, one-handed reach (primary actions in the lower half), haptics for confirmation, and system dark mode. For React Native or Flutter, still match each platform's navigation and controls.
7. **Pick the deliberate break.** If the concept needs one convention broken, name it, say why, and plan a test that proves it helps.
8. **Write it down** in `ux/patterns.md`: the patterns used per screen and any deliberate break.

## Acceptance tests

- Each screen lists its register and pattern set.
- Dashboards: every number on screen answers a named decision.
- Checkout or forms: field count recorded and justified, total cost visible before the payment step.
- Mobile: targets 44 pt (iOS) or 48 dp (Android), primary action reachable one-handed, safe areas respected in screenshots.

## Common mistakes

- Four KPI cards, a line chart and a table on every dashboard, regardless of the decision.
- A hamburger menu on desktop.
- Web-style navigation in a native app (no swipe back, a custom tab bar that ignores the platform).
- Hiding pricing to "drive demos" for a product people want to self-serve.

## Output

- `ux/patterns.md`, and the patterns applied in wireframes and the build.

## References

- `references/marketing-and-landing.md`, `references/apps-and-dashboards.md`, `references/commerce-and-forms.md`, `references/mobile-native.md`.
