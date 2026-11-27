---
name: design-critique
description: >-
  Run an independent, brutal and fair design crit on a screen, flow or set of directions:
  states the objective first, measures, scores against the UX UI Elite rubric with caps, runs
  the squint, swap, no-logo and 30k tests, compares to elite benchmarks, and returns ranked
  fixes in a Before, After, Why table. Use when the user says "critique this design", "roast
  my UI", "be brutally honest", "is this good enough", "which direction is better", "rate
  this screen out of 10", or before any work goes to a client. Not a full multi-page audit
  (use ui-audit).
argument-hint: "[screenshot, url, file or direction folder] [objective]"
allowed-tools: Read, Write, Glob, Grep, Bash, WebFetch
---

# Design critique: the 6.2 when it is a 6.2

A crit raises quality. It is not a vote and not a compliment session. Figma's crit format starts with the objective and the feedback wanted, then clarifying questions, then feedback tied to the objective. This skill adds measurement and a hard rubric so the score means something.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/rubric.md` and `references/crit-method.md`.
2. Independence: if you made the work in this conversation, say so and ask for the design-critic agent to run it in a fresh context. A self-crit is labelled as a self-crit and never counts for a gate.
3. Get the objective: who is it for, what must it make them do, what feedback is wanted and not wanted. If missing, ask one question, or state your assumption at the top.

## Method

1. **Restate** the objective and the user in two lines.
2. **First look, five seconds.** What is this, who is it for, what do I do next? Write your answer before reading anything else. If you cannot answer, that is the first finding.
3. **Measure** if there is a URL or file: `page_audit.py` and `slop_scan.py` (commands in the ui-audit skill). For screenshots only, estimate and say so.
4. **Squint test** (25 percent zoom or blur): name the leverage point. Is it the right one?
5. **Walk the rubric.** Score all twelve dimensions with one line of evidence each, using the anchors. Apply the caps.
6. **The four hard questions.**
   - Swap test: does it still work with a rival's logo? (If yes, it lacks an idea.)
   - No-logo test: is it recognisable without the logo?
   - The obvious test: is this what any model would produce for a similar prompt?
   - The 30k question: would Work and Co, Locomotive or Linear's own team sign this off? Yes or no, one reason.
7. **Compare** with the matching benchmark from `ux-ui-elite:elite-references`. Name the specific signals present and missing.
8. **Fixes.** The top five to ten, ranked by impact. Each as Before (what is there, with evidence), After (the exact change: values, copy, layout), Why (the principle, the user effect). Then quick wins.
9. **Comparing directions.** Score each route the same way, then rank them against the written criteria in the brief. Recommend one, say what to steal from the others.
10. **Tone.** Exact, specific, never rude, never vague. Praise only what is genuinely strong and say why, so it is protected.

## Output format

```
Crit: <surface>, <date>
Objective: <who, what action>
First look (5 s): <answer>
Score: <final>/10, <band>. Caps: <list or none>
30k question: <yes/no, reason>
Swap: <pass/fail>. No-logo: <pass/fail>. Obvious: <yes/no>
Scores: <12 lines, dimension: score, evidence>
Top fixes: <table Before | After | Why | Effort>
Protect: <what works and must stay>
```

Write it to `qa/crit/crit-<YYYY-MM-DD>.md` inside a project.

## Acceptance tests

- Every score has evidence. Every fix has exact values or copy.
- The four hard questions are answered.
- The independence line is present (independent or self-crit).

## Common mistakes

- Vague adjectives (clean, modern, busy) without evidence.
- Scoring generously because the work is "nice". Nice and generic is a 7.
- Fix lists with no ranking.
- Critiquing taste outside the objective.

## References

- `references/crit-method.md`: crit formats (standard, silent, pair, round the room), feedback rules, the Figma format, I like, I wish, what if.
- `${CLAUDE_PLUGIN_ROOT}/references/rubric.md`.
