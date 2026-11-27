---
description: "Audit and score an existing interface (url, local build or code) and write an evidence-backed report"
argument-hint: "<url or path> [full|a11y|conversion|slop] [context: users, task]"
---

Audit this interface: $ARGUMENTS

1. Dispatch the `ux-ui-elite:ui-auditor` agent with the target, the focus (default full) and any context the user gave. If no context was given, the auditor states its inferred users, task and goal as assumptions at the top of the report.
2. The auditor follows `ux-ui-elite:ui-audit`: page_audit.py at 375, 768 and 1440 on at least three screens, slop_scan.py on the source or saved HTML, the flow and heuristic review, psychology and trust, swap and no-logo tests, the 12-dimension rubric scored with score.py and its caps.
3. For a full or a11y focus, also dispatch `ux-ui-elite:accessibility-auditor` in parallel on the core flow.
4. For a client-facing audit, ask `ux-ui-elite:design-critic` for an independent check of the scores. Take the lower score where they differ by more than a point.
5. Output folder: `audits/<site>-<YYYY-MM-DD>/` with report.html, report.md, scorecard.md and screenshots. Show the verdict, score, top ten changes and what to protect in chat. Ask before sharing the report anywhere.
