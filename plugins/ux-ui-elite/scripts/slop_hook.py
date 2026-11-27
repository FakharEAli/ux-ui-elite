#!/usr/bin/env python3
"""PostToolUse hook: when a front-end file inside a UX UI Elite project is written,
scan it for AI-slop and accessibility tells and hand the findings back to Claude.

A project opts in with a `.ux-ui-elite` marker file in its root (the new-project and
design-system flows create it). Outside such a project the hook does nothing.
It never blocks. It returns a short note as additional context.
"""
from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

FRONTEND = {".html", ".htm", ".css", ".scss", ".jsx", ".tsx", ".vue", ".svelte", ".astro", ".mdx"}


def project_root(path: str):
    d = os.path.dirname(os.path.abspath(path))
    for _ in range(12):
        if os.path.exists(os.path.join(d, ".ux-ui-elite")):
            return d
        parent = os.path.dirname(d)
        if parent == d:
            return None
        d = parent
    return None


def main():
    try:
        data = json.load(sys.stdin)
    except ValueError:
        return
    path = (data.get("tool_input") or {}).get("file_path") or ""
    if os.path.splitext(path)[1].lower() not in FRONTEND or not os.path.isfile(path):
        return
    if "node_modules" in path or not project_root(path):
        return
    import slop_scan
    with open(path, encoding="utf-8", errors="ignore") as fh:
        text = fh.read()
    hits = [h for h in slop_scan.scan_text(path, text) if h["w"] >= 3]
    if not hits:
        return
    seen, lines = set(), []
    for h in hits:
        if h["rule"] in seen:
            continue
        seen.add(h["rule"])
        where = f"line {h['line']}" if h["line"] else "whole file"
        lines.append(f"- {h['rule']} ({where}): {h['msg']} Fix: {h['fix']}")
        if len(lines) >= 8:
            break
    note = ("UX UI Elite slop check on " + os.path.basename(path) + " found template or accessibility tells. "
            "Fix them before showing this work, or state why each one is intended:\n" + "\n".join(lines))
    sys.stdout.write(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext": note}}))


if __name__ == "__main__":
    main()
