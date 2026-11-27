---
description: "Scan code or a page for AI slop and template tells, get a Slop Index and the elite fix for each"
argument-hint: "<files, folder or url> [--fix]"
allowed-tools: Read, Glob, Grep, Bash, Edit, Skill
---

Run the slop check on: $ARGUMENTS

1. Load `ux-ui-elite:anti-slop`.
2. For files or folders: `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" <paths> --md slop-report.md`. For a URL: save the HTML with `curl -sL <url> -o /tmp/ui-elite-page.html`, scan it, and also run `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <url> --out-dir slop-audit --widths 375,1440 --no-focus` for the rendered DOM signals.
3. Report: the Slop Index and verdict, any cluster signature, the top rules with the elite alternative for each, and the restraint counts from the page audit.
4. If the user passed `--fix` or says yes, apply the replacements (never just deletions) in the code, then re-scan until the index is under 15. Record intended exceptions in `ui-decisions.json` with reasons.
