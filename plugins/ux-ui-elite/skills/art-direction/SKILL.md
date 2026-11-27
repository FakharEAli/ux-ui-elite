---
name: art-direction
description: >-
  Find the visual idea that makes an interface unmistakable: classify each surface (persuade,
  operate, read, experience), write the scene sentence and the concept, predict the obvious
  default and move away from it on at least three axes, explore three or more routes, apply
  one to three to real screens, and run the swap and no-logo tests. Use when the user says
  "give it a look", "make it premium", "it looks generic", "make it stand out", "create
  design directions", "moodboard", "what style should we use", or a project reaches gate G4.
  Not for fixing spacing or contrast bugs (use layout-and-spacing, colour-system).
argument-hint: "[project folder or the surface to direct]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebFetch, Skill
---

# Art direction: an idea, not a theme

Generic UI is the average of everything a model or a designer has seen. Elite UI starts from a specific idea grounded in the real subject, the real users and the brand, then expresses it through a few owned choices. Locomotive uses two typefaces and four styles with one signature transition. Virgin America (Work and Co) replaced photography with an illustration system for speed and voice. The test is simple: remove the logo, and you still know whose product it is.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, the brief, the taste profile and `research/category-teardown.md` (the cliché list and the open positions). If research is missing, run `ux-ui-elite:ux-research` first.
2. Read `references/direction-method.md` (registers, scene sentence, axes, route template) and `${CLAUDE_PLUGIN_ROOT}/references/slop-catalogue.md` (what not to land on).
3. Brand assets marked fixed in the brief are kept. Direction works around them.

## Method

1. **Classify the register** of every surface or section: PERSUADE (marketing, landing, pricing), OPERATE (app screens, dashboards, settings), READ (docs, articles, help), EXPERIENCE (brand storytelling, launches, portfolios). Operate surfaces earn familiarity and density. Persuade and experience surfaces earn expression. Read surfaces earn calm and a perfect measure.
2. **Scene sentence.** Write one sentence about the real user in a real place and moment ("A site manager checking tomorrow's deliveries on a cracked phone in the van at 6 am"). Colour, contrast, density and type size follow from the scene, not from the category (dark because it is a developer tool is a reflex, not a reason).
3. **Concept.** The idea in under eight words that someone could disagree with ("A logbook, not a dashboard", "Quiet until something is wrong"). Then three to five design principles, each a choice with a cost ("Numbers before charts: we lose some visual flair").
4. **Predict the obvious.** Before designing, write the default answer you would give to any similar brief: hero form, nav form, layout macrostructure, palette strategy, type voice, imagery, motion. Save it in `direction/obvious.md`. The real routes must differ from it on at least three of those axes. Check the result against the cliché list too.
5. **Explore wide.** Make at least three routes that differ in idea, not just colour. Each route picks a position on the axes in the reference (restrained to drenched colour, quiet to loud type, dense to airy, flat to tactile, static to kinetic, classic to new). Vary at least two axes between any two routes.
6. **Owned devices.** Each route names one to three owned devices: a typographic move, a colour use, a graphic or data device, an interaction signature. Not effects for their own sake. Each device has a reason tied to the concept.
7. **Real application.** Apply each shown route to the same two or three real screens with real content and the hardest state (an empty account, a long table, an error), at 375 and 1440. A route shown only as a hero is not a route. Build as HTML (`direction/routes/route-a/index.html`) with tokens from colour-system and typography-system.
8. **Tests per route.**
   - Swap test: put a rival's logo on our screens and ours on theirs (screenshots from research). If nothing feels wrong, the route is not distinct.
   - No-logo test: remove the logo. Can someone who saw the brand once still name it?
   - Slop scan: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" direction/routes/` under 15.
   - Squint test at 25 percent zoom: one leverage point per screen.
9. **Show few, show complete.** Present one to three routes to the decider against the written criteria in the brief, each with the concept, the principles, the devices, the screens and the test results. Record the choice and the reasons in `direction/decision.md`.

## Gate (G4)

- Register classified per surface.
- Scene sentence and concept written. The concept could be disagreed with.
- `direction/obvious.md` exists and each route differs from it on three or more axes.
- At least three routes explored, one to three shown, each on real screens with a hard state.
- Swap and no-logo tests recorded. Slop Index under 15.
- The decider chose against the written criteria.

## Acceptance tests

- `slop_scan.py direction/routes` exits 0 at `--fail-at 15`.
- Each route folder has screens at 375 and 1440 (`ls direction/routes/*/shots`).
- `direction/decision.md` names the decider and the criteria.

## Common mistakes

- Routes that are the same layout in three colours.
- A mood board of award sites with no idea behind it.
- Expression on operate surfaces (a data table with parallax).
- Effects as identity: glass, glow, grain, 3D blobs. These are the current clichés, not ideas.
- Copying the elite reference's look (Linear's dark gradients, Stripe's waves). Borrow their process.

## Output

- `direction/obvious.md`, `direction/concept.md`, `direction/routes/`, `direction/decision.md`, `direction/elite-bar.md` (with elite-references).

## References

- `references/direction-method.md`: registers, scene sentences, the axes, route template, presentation format.
- `${CLAUDE_PLUGIN_ROOT}/references/slop-catalogue.md`: the 147 tells to stay away from.
- `${CLAUDE_PLUGIN_ROOT}/skills/elite-references/SKILL.md`: benchmarks per surface.
