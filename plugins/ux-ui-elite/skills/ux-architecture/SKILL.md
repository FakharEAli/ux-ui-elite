---
name: ux-architecture
description: >-
  Structure the experience before styling it: jobs and top tasks, information architecture,
  navigation model, sitemap, key user flows with every error, empty and edge state, and
  grey-box HTML wireframes written with real copy. Use when the user says "plan the user
  flow", "design the IA", "wireframe this", "how should onboarding work", "map the journey",
  "what pages do we need", or a project reaches gate G3. Not for visual style (use
  art-direction) or reviewing a finished UI (use ui-audit).
argument-hint: "[project folder or the product to structure]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# UX architecture: get the structure right while it is cheap to change

A beautiful redesign can lower sales when the journey is wrong. Elite teams design the global structure first (Linear's inverted L chrome), cut to the use cases that drive the goal (Work and Co's 60-second booking for Virgin America), and use one thing per page for low-confidence users (GOV.UK). This skill produces the skeleton every later skill dresses.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, the brief, and `research/category-teardown.md` if they exist.
2. If the primary user, the job or the top tasks are missing, ask. Do not invent a persona.
3. Load `references/flow-patterns.md` for proven patterns (onboarding, checkout, search, settings, data tables, multi-step forms).

## Method

1. **Jobs and tasks.** Write `ux/jobs-and-tasks.md`: the primary job in "When I, I want to, so I can" form, then the top tasks ranked by frequency times importance. Mark the one task that drives the success metric.
2. **Content inventory.** List every piece of content and data each task needs, with real examples and the worst case (longest name, zero items, 10,000 rows).
3. **Information architecture.** Group content by the users' mental model, not the org chart. Name sections with the users' words. For more than about 15 items, plan a card sort (15 participants) and a tree test before committing.
4. **Navigation model.** Choose and justify: top bar, sidebar, tab bar (mobile, 3 to 5 items), hub and spoke, wizard, command palette for experts. Most frequent destinations get one tap. State where search lives and what it searches.
5. **Sitemap** in `ux/sitemap.md`: every screen, its one job, its primary action, and how users arrive (entry points include search engines and deep links, not just the home page).
6. **Key flows.** For the top three tasks, write each flow in `ux/flows.md` as numbered steps with, at every step: what the user sees, the decision they make, the system response, and the error path. Add the empty state, the loading state, the first-time state, the offline or failed state, and the undo path.
7. **Reduce.** For each step ask: can it be removed, merged, defaulted, prefilled or deferred? Every field must justify itself (Baymard: the average checkout has about 15 fields, the best need 7 to 8). Remove mental maths: show totals, not ranges.
8. **Wireframes.** Grey-box HTML in `ux/wireframes/<screen>.html` using `templates/wireframe.html`: real copy, real data, system font, greys only, no styling decisions. One file per key screen at 375 and 1440 widths. Mark the primary action and the reading order with numbered notes.
9. **Test plan.** For each key screen, a five-second question ("What is this page for? What would you do first?") and a first-click task. A right first click predicts task success (about 87 percent versus about 46 percent when wrong).

## Gate (G3)

- Top tasks ranked, with the metric-driving task marked.
- Sitemap complete, each screen with one job and one primary action.
- Three key flows with error, empty, loading, first-time and undo paths.
- Wireframes exist for every key screen at 375 and 1440, with real copy.
- A five-second and first-click test plan exists.

## Acceptance tests

- `grep -ci "lorem" ux/wireframes/*` returns 0.
- Every flow step has an error path or says why none is possible.
- No screen has more than one primary action.
- Mobile navigation has five or fewer top-level items.
- Every form field in the wireframes has a visible label above it.

## Common mistakes

- Designing the home page first. Design the core task screen first. The home page sells what that screen does.
- One persona with a stock photo and a fake quote. Use real jobs and tasks.
- Happy-path-only flows. Most bad UX lives in errors, empties and edge cases.
- Hiding navigation behind a hamburger on desktop. Show the top destinations.
- Asking for everything up front in onboarding. Ask only what the first success needs.

## Output

- `ux/jobs-and-tasks.md`, `ux/sitemap.md`, `ux/flows.md`, `ux/wireframes/`, `ux/test-plan.md`

## References

- `references/flow-patterns.md`: onboarding, sign-up, checkout, search and filter, data tables, settings, multi-step forms, destructive actions, notifications, with rules and sources.
- `${CLAUDE_PLUGIN_ROOT}/templates/wireframe.html`: the grey-box wireframe starter.
- `${CLAUDE_PLUGIN_ROOT}/references/research/R3-ux-science.md` sections 2 and 3: heuristics, forms, errors, empty states, response times.
