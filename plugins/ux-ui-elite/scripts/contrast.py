#!/usr/bin/env python3
"""Check text and UI colour pairs against WCAG 2.2 and APCA.

Usage:
  contrast.py --pairs "#111:#fff,#777:#fff" [--size 16 --weight 400]
  contrast.py --pairs "rgba(0,0,0,.6):#f5f5f5" --nontext
  contrast.py --css tokens.css    (checks --color-text*, --color-on-* against bg and surface roles,
                                   with per-role targets: faint 3:1, muted, links and labels Lc 60, body Lc 75)

Exit code 1 if any pair fails. Prints a table, or JSON with --json.
"""
from __future__ import annotations

import argparse
import itertools
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colorlib as cl


def check(fg_s, bg_s, size, weight, nontext, rule=None):
    fg, bg = cl.parse_css_color(fg_s), cl.parse_css_color(bg_s)
    if fg is None or bg is None:
        return {"fg": fg_s, "bg": bg_s, "error": "could not parse"}
    fgf = cl.flatten(fg, bg)
    r = cl.wcag_ratio(fgf, bg)
    lc = cl.apca_lc(fgf, bg)
    if rule:
        need_r, need_lc = rule
    elif nontext:
        need_r, need_lc = 3.0, 30.0
    else:
        need_r = 3.0 if cl.wcag_is_large(size, weight) else 4.5
        need_lc = cl.apca_min_for(size, weight)
    return {"fg": fg_s, "bg": bg_s, "wcag": round(r, 2), "need_wcag": need_r, "wcag_pass": r >= need_r,
            "apca_lc": round(lc, 1), "need_lc": need_lc, "apca_pass": abs(lc) >= need_lc, "band": cl.apca_band(lc)}


def pairs_from_css(path):
    with open(path) as f:
        txt = f.read()
    block = re.search(r":root\s*\{([^}]*)\}", txt)
    vars_ = dict(re.findall(r"--([\w-]+):\s*([^;]+);", block.group(1) if block else txt))
    fgs = [k for k in vars_ if re.match(r"color-(text|on-|primary-text|danger-text)", k)]
    bgs = [k for k in vars_ if re.match(r"color-(bg|surface|primary$|accent$)", k)]
    out = []
    for f_, b in itertools.product(fgs, bgs):
        if f_.startswith("color-on-"):
            if not b.endswith(f_[len("color-on-"):]):
                continue
        elif b in ("color-primary", "color-accent"):
            continue
        out.append((vars_[f_].strip(), vars_[b].strip(), f"{f_} on {b}", ROLE_RULES.get(f_)))
    return out


# Per-role targets in --css mode, matching palette.py. (wcag, apca Lc). Anything not listed is body text.
ROLE_RULES = {
    "color-text-faint": (3.0, 30.0),      # placeholder and disabled only, never the only label
    "color-text-muted": (4.5, 60.0),      # secondary text, 14 to 16 px
    "color-primary-text": (4.5, 60.0),    # links and accents in text
    "color-danger-text": (4.5, 60.0),
    "color-on-primary": (4.5, 60.0),      # button labels, 14 to 16 px medium or semibold
    "color-on-accent": (4.5, 60.0),
}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--pairs", help="comma list fg:bg")
    ap.add_argument("--css")
    ap.add_argument("--size", type=float, default=16)
    ap.add_argument("--weight", type=int, default=400)
    ap.add_argument("--nontext", action="store_true", help="UI component or graphic, needs 3:1")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    items = []
    if a.pairs:
        for p in re.split(r",(?![^()]*\))", a.pairs):
            fg, bg = re.split(r":(?![^()]*\))", p.strip(), maxsplit=1)
            items.append((fg, bg, p.strip(), None))
    if a.css:
        items += pairs_from_css(a.css)
    if not items:
        ap.error("give --pairs or --css")
    res = []
    for fg, bg, label, rule in items:
        r = check(fg, bg, a.size, a.weight, a.nontext, rule)
        r["label"] = label
        res.append(r)
    bad = [r for r in res if "error" in r or not (r["wcag_pass"] and r["apca_pass"])]
    if a.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"{'pair':44} {'WCAG':>6} {'need':>5} {'Lc':>7} {'need':>5}  result")
        for r in res:
            if "error" in r:
                print(f"{r['label']:44} ERROR {r['error']}")
                continue
            if r["wcag_pass"] and r["apca_pass"]:
                verdict = "PASS"
            elif not r["wcag_pass"]:
                verdict = "FAIL wcag"
            else:
                verdict = "WEAK apca"
            print(f"{r['label'][:44]:44} {r['wcag']:6} {r['need_wcag']:5} {r['apca_lc']:7} {r['need_lc']:5}  {verdict}")
        print(f"\n{len(res) - len(bad)}/{len(res)} pass both WCAG 2.2 AA and the APCA reading target.")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
