#!/usr/bin/env python3
"""Score a UI audit against the UX UI Elite rubric and apply the hard caps.

Usage:
  score.py template > scores.json        (blank scores file to fill in)
  score.py rubric                        (print the 12 dimensions and weights)
  score.py score scores.json [--page-audit a/metrics.json --page-audit b/metrics.json] [--slop audit/slop.json] [--md scorecard.md]

scores.json holds, per dimension, a 0 to 10 score, one line of evidence and the top fix:
  {"surface": "example.com home", "date": "2026-11-21",
   "dimensions": {"clarity": {"score": 7, "evidence": "...", "top_fix": "..."}, ...},
   "dark_patterns": [], "open_p0": 0, "body_contrast_fail": false, "focus_invisible": false}
Mark a dimension that does not apply with "na": true and a reason in evidence.
List page_audit findings you checked by eye and found to be false positives in
"false_positives" (a part of the finding message). They then do not trigger caps.

Caps (the final score can never be higher than the lowest cap that applies):
  a deceptive pattern is present        4.0
  any open P0 finding                   5.0
  Slop Index 60 or more                 5.5
  text fails WCAG 2.2 AA contrast       6.0
  keyboard focus not visible            6.5
  Slop Index 35 to 59                   7.0

Bands: 9.5+ award level (top 0.1 percent), 9.0+ elite (top 1 percent),
8.0+ strong professional, 7.0+ competent but generic, 5.5+ template or below
par, under 5.5 amateur or broken.
"""
from __future__ import annotations

import argparse
import json
import sys

DIMENSIONS = [
    ("clarity", "Clarity and hierarchy", 12, "The first screen says what this is, for whom, and what to do next. One primary action per view. The eye path is designed."),
    ("usability", "Usability and flows", 12, "Core tasks succeed with no dead ends. Nielsen's heuristics hold. Errors are prevented and recoverable."),
    ("typography", "Typography", 10, "A real scale, 1 or 2 families, 2 or 3 weights, a 45 to 75 character measure, right leading and tracking, tabular numbers."),
    ("colour", "Colour", 7, "Neutral-led palette with colour carrying meaning. Perceptual scales. Semantic states. Dark mode designed, not inverted."),
    ("layout", "Layout, spacing and rhythm", 9, "A grid, a 4 or 8 px spacing scale, proximity that shows grouping, density fitted to the task, alignment that holds."),
    ("components", "Components and states", 8, "Every state exists: hover, focus, active, disabled, loading, empty, error, success. Consistent behaviour across the system."),
    ("content", "Content and microcopy", 8, "Specific, verb-led, sentence case. Real content. Labels name outcomes. Errors say what happened and how to fix it."),
    ("accessibility", "Accessibility", 10, "WCAG 2.2 AA: contrast, visible focus, targets 24 px or more, keyboard, labels, semantics, reduced motion, zoom and reflow."),
    ("distinctiveness", "Distinctiveness and craft (anti-slop)", 9, "It could only be this brand. No template or AI-default tells. Detail polish that survives zoom: optical alignment, icon fit, radius logic."),
    ("motion", "Interaction and motion", 5, "Feedback within 100 ms. Motion explains change, 150 to 300 ms, ease-out, interruptible, none on frequent actions."),
    ("performance", "Performance and perceived speed", 5, "LCP 2.5 s or less, INP 200 ms or less, CLS 0.1 or less. Skeletons match layout. Optimistic updates where safe."),
    ("trust", "Trust, ethics and persuasion", 5, "Real proof only. Clear prices and terms. No deceptive patterns. Persuasion that helps people decide, never tricks them."),
]

BANDS = [(9.5, "Award level (top 0.1 percent)"), (9.0, "Elite (top 1 percent)"), (8.0, "Strong professional"),
         (7.0, "Competent but generic"), (5.5, "Template or below par"), (0.0, "Amateur or broken")]


def template():
    return {"surface": "", "date": "", "auditor": "",
            "dimensions": {k: {"score": None, "evidence": "", "top_fix": ""} for k, *_ in DIMENSIONS},
            "dark_patterns": [], "open_p0": 0, "body_contrast_fail": False, "focus_invisible": False,
            "false_positives": [], "notes": ""}


def band(x):
    for lim, name in BANDS:
        if x >= lim:
            return name
    return BANDS[-1][1]


def score(data, page_audit=None, slop=None):
    dims = data["dimensions"]
    missing = [k for k, *_ in DIMENSIONS if dims.get(k, {}).get("score") is None and not dims.get(k, {}).get("na")]
    if missing:
        raise SystemExit(f"Missing scores for: {', '.join(missing)}. Score every dimension, or mark it \"na\": true with a reason.")
    total_w, acc, rows = 0, 0.0, []
    for k, name, w, _desc in DIMENSIONS:
        d = dims[k]
        if d.get("na"):
            rows.append((name, "n/a", w, d.get("evidence", ""), d.get("top_fix", "")))
            continue
        s = float(d["score"])
        if not 0 <= s <= 10:
            raise SystemExit(f"{k} score must be 0 to 10")
        acc += s * w
        total_w += w
        rows.append((name, s, w, d.get("evidence", ""), d.get("top_fix", "")))
    raw = acc / total_w if total_w else 0.0
    p0 = int(data.get("open_p0", 0))
    body_fail = bool(data.get("body_contrast_fail"))
    focus_bad = bool(data.get("focus_invisible"))
    # Findings the auditor checked by eye and confirmed as false positives, by message text.
    fp = [s.lower() for s in data.get("false_positives", [])]
    if page_audit:
        fs = [f for f in page_audit.get("findings", []) if not any(x in f["msg"].lower() for x in fp)]
        p0 = max(p0, sum(1 for f in fs if f["sev"] == "P0"))
        body_fail = body_fail or any(f["area"] == "colour" and "fail WCAG" in f["msg"] for f in fs)
        focus_bad = focus_bad or any("no visible focus" in f["msg"] for f in fs)
    caps = []
    if data.get("dark_patterns"):
        caps.append((4.0, f"deceptive pattern(s): {', '.join(data['dark_patterns'])}"))
    if p0:
        caps.append((5.0, f"{p0} open P0 finding(s)"))
    if slop:
        si = slop.get("slop_index", 0)
        if si >= 60:
            caps.append((5.5, f"Slop Index {si}"))
        elif si >= 35:
            caps.append((7.0, f"Slop Index {si}"))
    if body_fail:
        caps.append((6.0, "text fails WCAG 2.2 AA contrast"))
    if focus_bad:
        caps.append((6.5, "keyboard focus not visible on some controls"))
    cap = min([c for c, _ in caps], default=10.0)
    final = round(min(raw, cap), 1)
    return {"surface": data.get("surface", ""), "raw": round(raw, 2), "raw_band": band(raw), "final": final, "band": band(final),
            "caps": caps, "rows": rows, "gap_to_elite": round(max(0.0, 9.0 - final), 1)}


def to_md(r):
    head = f"**Score {r['final']} / 10, {r['band']}.** Raw weighted score {r['raw']} ({r['raw_band']} before caps)."
    if r["gap_to_elite"]:
        head += f" Gap to elite (9.0): {r['gap_to_elite']}."
    md = [f"# UX UI Elite scorecard: {r['surface']}", "", head, ""]
    if r["caps"]:
        md += ["**Caps applied:**", ""] + [f"- {c} because {why}" for c, why in r["caps"]] + [""]
    md += ["| Dimension | Weight | Score | Evidence | Top fix |", "|---|---|---|---|---|"]
    md += [f"| {name} | {w} | {s} | {ev} | {fix} |" for name, s, w, ev, fix in r["rows"]]
    md += ["", "Bands: 9.5+ award level, 9.0+ elite, 8.0+ strong professional, 7.0+ competent but generic, "
           "5.5+ template or below par, under 5.5 amateur or broken."]
    return "\n".join(md) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("template")
    sub.add_parser("rubric")
    sp = sub.add_parser("score")
    sp.add_argument("file")
    sp.add_argument("--page-audit", action="append", default=[], help="repeat for each screen's metrics.json")
    sp.add_argument("--quiet", action="store_true", help="with --md, print only the one-line result")
    sp.add_argument("--slop")
    sp.add_argument("--md")
    a = ap.parse_args()
    if a.cmd == "template":
        print(json.dumps(template(), indent=2))
        return
    if a.cmd == "rubric":
        for k, name, w, desc in DIMENSIONS:
            print(f"{k:16} {w:3}  {name}: {desc}")
        return
    with open(a.file) as fh:
        data = json.load(fh)
    pa = None
    if a.page_audit:
        pa = {"findings": []}
        for f in a.page_audit:
            with open(f) as fh:
                pa["findings"] += json.load(fh).get("findings", [])
    sl = None
    if a.slop:
        with open(a.slop) as fh:
            sl = json.load(fh)
    r = score(data, pa, sl)
    md = to_md(r)
    if a.md:
        with open(a.md, "w") as fh:
            fh.write(md)
    if a.md and a.quiet:
        print(f"{r['final']}/10 {r['band']} (raw {r['raw']}, {r['raw_band']}). Wrote {a.md}")
    else:
        sys.stdout.write(md)


if __name__ == "__main__":
    main()
