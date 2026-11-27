---
name: ux-psychology
description: >-
  Apply perception and decision science to an interface, honestly: Gestalt grouping,
  pre-attentive attributes, Fitts and Hick, working memory (about 4 items), scanning
  patterns, first-impression research, cognitive load, decision friction, and ethical
  persuasion, with a refusal list for deceptive patterns. Use when the user asks "make this
  convert better", "why do users drop off here", "use psychology in the design", "reduce
  friction", "is this a dark pattern", or wants a decision-flow review. Not for visual
  polish alone (use design-critique).
argument-hint: "[screen, flow or question]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# UX psychology: design for how brains actually work

Every element on a screen asks the user a question. Good design makes each question easy. This skill turns perception and behavioural research into concrete screen decisions, and uses only findings that survive replication. It also refuses deceptive patterns, which are now enforced against (EU Digital Services Act Article 25, large FTC settlements).

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, especially rule 4 (no deceptive patterns).
2. Read `references/laws-applied.md`. It lists each law, its real threshold, how to apply it, how to test it, and the claims you must not repeat.
3. Know the job and the success metric from the brief. Persuasion without a user goal becomes manipulation.

## Method

1. **Map the decision.** For the screen or flow, list each decision the user must make, what they need to know to make it, and what makes them hesitate (cost, risk, effort, uncertainty).
2. **First impression (50 ms).** People judge visual appeal in about 50 ms and register complexity in about 17 ms. Simple, category-typical layouts score highest at first sight. Check the first screen at thumbnail size: one leverage point, low clutter, a familiar structure for the category.
3. **Perception.** Use Gestalt grouping on purpose: proximity first (tight in groups, loose between), similarity for things that behave alike, common region (a box) only when proximity is not enough. Use pre-attentive attributes (size, colour, position, motion) for the one thing that must pop. Use only one at a time.
4. **Attention and scanning.** People read about 20 to 28 percent of the words on a page. Front-load headings and links with the key word. Support the layer-cake scan: headings that make sense alone. Avoid banner blindness: important content must not look like an ad.
5. **Memory.** Working memory holds about four chunks (Cowan). Never ask users to remember something from a previous screen. Show it. Recognition over recall: menus, recent items, autocomplete, defaults.
6. **Effort.** Fitts: make frequent and primary targets large and close to where the pointer or thumb already is. Hick: when options are unfamiliar, fewer options and good defaults speed choice. Grouping and progressive disclosure beat removal when experts need the options.
7. **Decision friction.** Remove uncertainty at the point of doubt: show the total, not a range ("Reserve 445 EUR total"). Answer the main objection in place ("Free cancellation before 26 March"). Use specific numbers over vague claims. Use first person and low-commitment verbs on actions where they fit ("Start my trial").
8. **Motivation (Fogg B = MAP).** Behaviour happens when motivation, ability and a prompt meet. Raise ability first (fewer steps, defaults, prefill). Prompts arrive when the user can act.
9. **Ethical persuasion only.** Social proof must be real and specific. Anchoring with a real previous price is fine, an invented one is not. Urgency only when the deadline is real. Run every persuasive element through `references/deceptive-patterns.md`. If it matches, remove it and offer the honest version.
10. **Peak and end.** People judge an experience by its most intense moment and its end. Design the success moment (clear confirmation, next step, a small delight where it fits) and the failure moments (kind, specific recovery).
11. **Write it down** in `ux/psychology-notes.md`: each decision, the principle applied, and how it will be tested.

## Acceptance tests

- Every persuasion element is listed with its evidence source (real number, real quote) or removed.
- No item matches the deceptive pattern list. Cancel or reject paths take no more steps than subscribe or accept.
- No screen requires remembering information from another screen.
- The primary target on mobile sits in the thumb zone and is at least 44 x 44 pt.
- None of the debunked claims below appears as a rule.

## Do not repeat these claims

- "7 plus or minus 2" as a design rule. Use about 4 chunks.
- The Zeigarnik memory effect. A 2025 meta-analysis found no memory advantage for unfinished tasks. Only the urge to resume holds.
- Choice overload as universal. The average effect is about zero. It appears only with complex options and unclear preferences.
- "Losses hurt exactly twice as much." The meta-analytic average is about 1.96 and lower in risky choice data. Say "losses tend to weigh more".
- Colour psychology charts (blue means trust). Meaning comes from the category and the brand, not universal rules.

## Common mistakes

- Using psychology to push, not to help. If the user would feel tricked when they understood it, it is out.
- Adding urgency badges and countdowns as a default conversion tactic.
- Applying Hick's law to experts. Experts want options, well organised.

## Output

- `ux/psychology-notes.md`, or findings in an audit report.

## References

- `references/laws-applied.md`: laws and effects with thresholds, application, test method, confidence.
- `references/deceptive-patterns.md`: the full refusal list with honest alternatives and legal notes.
- `${CLAUDE_PLUGIN_ROOT}/references/research/R3-ux-science.md` sections 1, 2 and 8: sources.
