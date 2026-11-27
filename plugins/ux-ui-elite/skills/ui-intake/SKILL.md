---
name: ui-intake
description: >-
  Pre-qualify any UI or UX job before design starts: asks the qualifying questions in rounds
  (product, users, primary task, brand, platform, content, constraints, references, success
  metric, decider), then writes the design brief, the taste profile and the open questions.
  Use when the user says "design me a dashboard", "build a landing page for", "I need an app
  UI", "redesign our site", "start a new UI project", or gives a vague design request with
  no brief. Not for auditing an existing UI (use ui-audit) or a one-line style fix.
argument-hint: "[what to design, or a project folder]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, AskUserQuestion, WebFetch
---

# UI intake: the brief before the pixels

Elite studios spend the first days on the problem, not the screen. GOV.UK starts from user needs, Work and Co cut Virgin America's site down to the few use cases that drove the business, and Linear designed the global chrome before any view. Generic AI output starts from a template because it skips this step. This skill makes the brief impossible to skip: it asks, records, and refuses to guess on facts that change the design.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` and `${CLAUDE_PLUGIN_ROOT}/references/project-layout.md`.
2. If the user named a folder with `ui-project.json`, read it and the existing `brief/` first. Only ask what is missing.
3. If the user gave a URL of an existing product, look at it first (WebFetch, or `agent-browser --session intake open <url>` then `snapshot -i`, close after). Questions about an existing product are sharper than blank ones.
4. Load `references/question-bank.md`. It has every question, why it matters, and what default to suggest.

## Method

1. **Classify the job** in one line: surface type (marketing site, landing page, web app, dashboard, mobile app, e-commerce, form flow, internal tool, design system), new or redesign, and the stake (launch, conversion, retention, trust, internal efficiency).
2. **Ask round 1, the five blockers**, with AskUserQuestion when available (4 questions max per call, offer sensible options plus Other). Never more than one round without showing progress.
   - Who is the primary user, and what are they trying to get done (the job)?
   - What is the one action this surface must drive (the success metric)?
   - What brand assets exist (logo, colours, fonts, voice, guidelines), and are they fixed or open?
   - Which platforms and breakpoints matter most (phone first, desktop app, both)?
3. **Ask round 2, shape**, only after round 1 is answered:
   - Content reality: what real copy, data, images exist? Who writes the rest?
   - Rivals and references: three rivals, three products they admire (any category), and three they never want to look like. Ask why for each.
   - Constraints: tech stack, design system already in use, deadline, accessibility or legal duties (EU EAA, ADA, Section 508), languages and right-to-left, dark mode.
   - Tone: pick three adjectives and one "not" for each (calm not sleepy, bold not loud).
4. **Ask round 3, decision**, only for projects bigger than one screen: who decides, against which written criteria, and how many directions they want to see (default one to three).
5. **Fill gaps honestly.** Anything still unknown goes into `brief/open-questions.md`. Mark the affected choice `[ASSUMPTION: ...]`. Never invent a user, a metric or a brand colour.
6. **Write the brief** from `templates/design-brief.md` into `brief/design-brief.md`. It must include: the problem in one sentence, primary user and job, top three tasks ranked, the success metric, what must stay (equity), what must change, constraints, the three tone pairs, and the written decision criteria.
7. **Write the taste profile** in `brief/taste-profile.md`: for each reference and anti-reference, what exactly the user likes or rejects (type, density, colour, motion, voice), in their words. This is how later skills avoid the generic middle.
8. **Create the project folder** if none exists: the `.ux-ui-elite` marker (empty file) and `ui-project.json` with `phase: "G1"`, the platforms and the decider.
9. **Play the brief back** in five lines and ask for a yes. Gate G1 passes only on the user's yes.

## Gate (G1)

- Primary user, job and top three tasks are written in the user's words.
- One success metric is named and is measurable.
- Brand assets are listed as fixed, flexible or missing.
- Platforms and the smallest target screen are named.
- References and anti-references each have a reason.
- Decider and decision criteria are written (or marked not needed for a single screen).
- Open questions are listed. Nothing guessed is presented as fact.
- The user said yes to the playback.

## Acceptance tests

- `brief/design-brief.md` exists and has no empty required section (grep for `TODO` and `[ ]` returns nothing in required fields).
- Every `[ASSUMPTION` marker also appears in `open-questions.md`.
- The brief names a measurable metric (a number, a rate or a time), not "better UX".
- `ui-project.json` parses and has `name`, `created` in YYYY-MM-DD, `phase`, `platforms`.

## Common mistakes

- Asking twenty questions at once. Ask the blockers first, then shape, then decision.
- Accepting "modern and clean" as a tone. Push for three adjective pairs with a "not".
- Treating a reference as a style to copy. Record what the user likes about it and why.
- Skipping content. Real content changes layout more than any style choice.
- Starting design because the user seems in a hurry. A five-minute brief saves days of redesign. If the user insists, write the brief from what they said, mark the gaps, and say so.

## Output

- `brief/design-brief.md`, `brief/taste-profile.md`, `brief/open-questions.md`
- `.ux-ui-elite`, `ui-project.json`

## References

- `references/question-bank.md`: every intake question by surface type, why it matters, default options.
- `templates/design-brief.md`: the brief template (at `${CLAUDE_PLUGIN_ROOT}/templates/design-brief.md`).
- `${CLAUDE_PLUGIN_ROOT}/references/project-layout.md`: folders and gates.
