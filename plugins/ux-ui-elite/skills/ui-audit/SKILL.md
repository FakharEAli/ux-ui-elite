---
name: ui-audit
description: >-
  Audit and score any existing interface (live URL, local build, screenshots or code) like a
  top studio would: measured evidence (page_audit, slop_scan, contrast), a heuristic and
  flow review, psychology and trust review, the 12-dimension UX UI Elite rubric with hard caps,
  P0 to P3 findings with evidence and fixes, the top ten changes, what to protect, and a
  client-ready HTML report. Use when the user says "audit this website", "review our UI",
  "score this design", "UX audit", "what is wrong with this page", "how good is this
  interface", "give me a report on this app". Not for building new screens.
argument-hint: "[url, folder, or screenshots] [focus: full | a11y | conversion | slop]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash, WebFetch, Skill, Agent
---

# UI audit: brutal, measured, fair

An audit is only useful if it is specific, sourced and ranked. "The design feels dated" helps nobody. "Body text is 14 px on phones at 4.1:1 contrast, so it fails WCAG 1.4.3 and is hard to read outdoors. Set 16 px in the step 11 neutral" does. This skill measures first, judges second, and never inflates a score: a team once scored its own work 7.8 when an independent reviewer gave 6.2. Be the 6.2 when the work is a 6.2.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`, `${CLAUDE_PLUGIN_ROOT}/references/rubric.md` and `${CLAUDE_PLUGIN_ROOT}/references/audit-checklist.md`.
2. Ask (or infer and state) the context: who the users are, the primary task, the business goal, the platform. An audit without context judges taste, not fitness. If the user gives none, write the inferred context at the top of the report as `[ASSUMPTION]`.
3. Set up the tools once: `bash "${CLAUDE_PLUGIN_ROOT}/scripts/setup_env.sh"` (skips if a venv exists).
4. Work in an audit folder: `audits/<site>-<YYYY-MM-DD>/` unless a project folder exists (then `qa/`).

## Method

1. **Map the surface.** List the key pages or screens (home, the core task screen, pricing or checkout, a form, an empty or error state if reachable). Audit at least three, the core task screen first. Classify each register (persuade, operate, read, experience). Find URLs from the main navigation, the footer, `/sitemap.xml`, and the primary buttons on the home and pricing pages (sign-up links often live only on pricing or in a script-rendered menu, so click through with agent-browser if the HTML has none).
   **Safety on sites you do not own:** never create an account, place an order, send a message or submit a real form. Only test with an empty submit and an obviously invalid value, and stop before any step that would create data.
2. **Measure each screen.**
   `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <url> --out-dir <audit>/pages/<name> --widths 375,768,1440`
   For source code, also run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" <src> --json > <audit>/slop.json --md <audit>/slop.md`. For a live site without source, save each page's HTML (`curl -sL <url> -o <audit>/html/<name>.html`) and scan each page on its own. Report the highest and the median index. Scanning all pages together sums distinct rules and reads higher. Use the highest single-page scan as the `--slop` input for scoring.
   Keep the theme the same across tools: page_audit renders light unless you pass `--dark`, while agent-browser follows the system theme. Audit dark mode as its own pass with `--dark` when the product has one.
3. **Look properly.** Read every screenshot at actual size, then at 25 percent (the squint test). Use `agent-browser --session <site>-audit` to try the core flow: hover, focus, tab order, an empty submit, a wrong input, back button, resize. Close the session at the end.
4. **Interpret, do not just report.** Judge each measured finding in context. Low contrast inside a decorative product screenshot is lower severity than low contrast in body text. A dense font scale is fine in a data tool. Say when a script result is a false positive and why.
5. **Heuristic and flow review.** Walk the core task against Nielsen's ten heuristics and the flow checks in the audit checklist (sections C and D). Note each violation with the heuristic number, the screen and the evidence.
6. **Psychology, trust and ethics.** Check the decision points with `ux-ui-elite:ux-psychology`: friction, uncertainty, missing reassurance, real versus fake proof, and the deceptive pattern list. Any deceptive pattern caps the score at 4.0.
7. **Distinctiveness.** Run the swap test against two rivals and the no-logo test. Check the slop signatures. Name the clichés present.
8. **Findings.** Write each as a row: ID, severity (P0 blocks a task or is a legal risk, P1 hurts many users or the main metric, P2 polish and consistency, P3 nit), dimension, screen and width, what is wrong, evidence (screenshot path, selector, number, quote), why it matters (principle or source), the fix (specific values or code), and effort (S, M, L).
9. **Score.** `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/score.py" template > <audit>/scores.json`, fill each dimension with a score, evidence and the top fix against the rubric anchors, then:
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/score.py" score <audit>/scores.json --page-audit <audit>/pages/home/metrics.json --page-audit <audit>/pages/pricing/metrics.json --page-audit <audit>/pages/signup/metrics.json --slop <audit>/slop.json --md <audit>/scorecard.md --quiet`
   Pass every screen's metrics. The caps apply automatically. If you confirmed by eye that a page_audit finding is a false positive (focus drawn on a parent, a honeypot field, text inside a decorative mockup), add a unique part of its message to `false_positives` in scores.json and say why in the report. The scorecard shows the raw band next to the capped band, so a reader sees both the craft level and what caps it.
10. **Synthesis.** The verdict in two sentences, the band, the 30k question (would a top studio sign this off), the top ten changes ranked by impact over effort, quick wins (under a day), and what to protect (equity that works and must survive any redesign).
11. **Report.** Fill `${CLAUDE_PLUGIN_ROOT}/templates/audit-report.html` into `<audit>/report.html` with the scorecard, screenshots (relative paths), findings table and the top ten. Also write `<audit>/report.md`. Ask before publishing or sharing anything.
12. **Independent check** (required for client-facing audits, optional for internal ones): ask the design-critic agent to review the scores in a fresh context. Take the lower score where you differ by more than a point, and say so.

## Acceptance tests

- Every finding has evidence and a fix with specific values.
- Every score has one line of evidence that quotes the screen or a measurement.
- `scorecard.md` exists and shows the caps that applied.
- At least three screens audited at 375 and 1440, the core task screen included.
- The browser session is closed.

## Common mistakes

- Auditing only the home page.
- Listing 80 nits with no ranking. The top ten is the product.
- Scoring taste. Score against the users, the task and the rubric anchors.
- Being kind. The user asked for brutal. Be exact and fair, never rude.
- Repeating a script result without looking (false positives exist).

## Output

- `<audit>/report.html`, `report.md`, `scorecard.md`, `scores.json`, `findings.csv` (optional), `pages/*/shots/`, `slop.md`.

## References

- `${CLAUDE_PLUGIN_ROOT}/references/rubric.md`: the 12 dimensions, anchors, caps, bands.
- `${CLAUDE_PLUGIN_ROOT}/references/audit-checklist.md`: 97 testable checks.
- `references/report-structure.md`: report sections and the finding row format.
- `${CLAUDE_PLUGIN_ROOT}/templates/audit-report.html`: the client report template.
