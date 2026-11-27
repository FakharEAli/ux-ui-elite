#!/usr/bin/env python3
"""Build a perceptual OKLCH colour system from one or more brand colours.

For each input colour it makes a 12-step scale with even perceived lightness
(step 9 keeps the brand colour itself), a neutral scale tinted with the brand
hue, light and dark themes mapped to semantic roles, and a contrast report
(WCAG 2.2 ratio and APCA Lc) for every role pair that carries text or UI.

Usage:
  palette.py --brand "#0b6e4f" [--accent "#f2a541"] [--neutral-chroma 0.012]
             [--name acme] [--out-dir tokens/] [--format all|css|json|md]

Writes tokens.css (custom properties, light and dark), tokens.json (DTCG
format), palette.md (swatch table and checks) and palette.html (preview).
Warns when the brand colour sits in the default AI-slop violet band.
Exit code 1 if any role pair fails contrast.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colorlib as cl

LIGHT_L = [0.993, 0.982, 0.958, 0.932, 0.905, 0.872, 0.80, 0.64, None, None, 0.47, 0.27]
DARK_L = [0.165, 0.195, 0.235, 0.27, 0.305, 0.35, 0.43, 0.58, None, None, 0.80, 0.94]
C_MUL = [0.08, 0.16, 0.30, 0.42, 0.52, 0.62, 0.74, 0.88, 1.0, 1.0, 0.95, 0.55]
ROLES = {
    1: "app background", 2: "subtle background", 3: "component background",
    4: "component hover", 5: "component active or selected", 6: "subtle border",
    7: "border, focus ring base", 8: "strong border", 9: "solid fill (brand)",
    10: "solid fill hover", 11: "low-contrast text", 12: "high-contrast text",
}


def _parse(h: str):
    c = cl.parse_css_color(h)
    if c is None:
        raise SystemExit(f"Not a colour: {h}")
    return c


def _text_ok(bg_hex: str) -> bool:
    bg = _parse(bg_hex)
    for ink in ((255.0, 255.0, 255.0), (17.0, 17.0, 17.0)):
        if cl.wcag_ratio(ink, bg) >= 4.5 and abs(cl.apca_lc(ink, bg)) >= 60:
            return True
    return False


def _readable_solid(L0: float, C0: float, H: float, dark: bool) -> float:
    """Nearest lightness to the brand where white or ink label text passes WCAG 4.5 and APCA Lc 60.
    Dark mode only searches upward from L 0.62 so the fill stays bright on a dark page."""
    start = max(L0, 0.62) if dark else L0
    for k in range(60):
        for cand in ((start + k * 0.005,) if dark else (start - k * 0.005, start + k * 0.005)):
            if 0.2 <= cand <= 0.95 and _text_ok(cl.oklch_to_hex(cand, C0, H)):
                return cand
    return start


def scale(hex_in: str, dark: bool = False, chroma_override: float | None = None):
    L0, C0, H = cl.hex_to_oklch(hex_in)
    targets = DARK_L if dark else LIGHT_L
    if chroma_override is not None:
        # Neutral scale: step 9 is placeholder and icon grey, not a brand fill.
        solid = 0.66 if dark else 0.56
    else:
        solid = _readable_solid(L0, C0, H, dark)
    out = []
    for i in range(12):
        if i == 8:
            L = solid
        elif i == 9:
            L = solid - 0.05 if solid > 0.5 else solid + 0.05
        else:
            L = targets[i]
        if chroma_override is not None:
            C = chroma_override * (0.6 + 0.4 * C_MUL[i])
        else:
            C = C0 * C_MUL[i]
        out.append(cl.oklch_to_hex(L, C, H))
    return out


def on_color(bg_hex: str) -> str:
    bg = _parse(bg_hex)
    white, ink = (255.0, 255.0, 255.0), (17.0, 17.0, 17.0)
    return "#ffffff" if cl.wcag_ratio(white, bg) >= cl.wcag_ratio(ink, bg) else "#111111"


def pair_report(name, fg_hex, bg_hex, need_ratio, need_lc):
    fg, bg = _parse(fg_hex), _parse(bg_hex)
    r = cl.wcag_ratio(fg, bg)
    lc = cl.apca_lc(fg, bg)
    return {"pair": name, "fg": fg_hex, "bg": bg_hex, "wcag": round(r, 2), "need_wcag": need_ratio,
            "apca_lc": round(lc, 1), "need_lc": need_lc, "pass": r >= need_ratio and abs(lc) >= need_lc}


def roles(s, dark):
    n, b = s["neutral"], s["brand"]
    r = {
        "bg": n[0], "bg-subtle": n[1], "surface": n[2] if dark else n[1],
        "surface-raised": n[3] if dark else "#ffffff",
        "border-subtle": n[5], "border": n[6], "border-strong": n[7],
        "text": n[11], "text-muted": n[10], "text-faint": n[8],
        "primary": b[8], "primary-hover": b[9], "on-primary": on_color(b[8]),
        "primary-subtle": b[2], "primary-text": b[10], "focus-ring": b[8] if dark else b[7],
    }
    for nm in ("danger", "warning", "success"):
        r[nm] = s[nm][8]
        r[f"{nm}-text"] = s[nm][10]
        r[f"{nm}-subtle"] = s[nm][2]
    if "accent" in s:
        r["accent"] = s["accent"][8]
        r["on-accent"] = on_color(s["accent"][8])
        r["accent-text"] = s["accent"][10]
    return r


def build(args):
    L, C, H = cl.hex_to_oklch(args.brand)
    warnings = []
    if cl.is_ai_purple(_parse(args.brand)):
        warnings.append("Brand colour sits in the indigo-violet band that most AI and template UIs default to. "
                        "Keep it only if it is a real brand asset. Then make type, layout and a second owned colour do the work of being distinct.")
    if C < 0.04:
        warnings.append("Brand colour is almost neutral. Emphasis will need an accent colour or strong type contrast.")
    themes = {}
    for mode in ("light", "dark"):
        d = mode == "dark"
        s = {"brand": scale(args.brand, d), "neutral": scale(args.brand, d, chroma_override=args.neutral_chroma)}
        if args.accent:
            s["accent"] = scale(args.accent, d)
        for nm, hx in (("danger", "#d92d20"), ("warning", "#c27c00"), ("success", "#1f8a4c")):
            s[nm] = scale(hx, d)
        themes[mode] = s
    role_map = {m: roles(themes[m], m == "dark") for m in themes}
    checks = []
    for m, r in role_map.items():
        checks += [
            pair_report(f"{m}: text on bg", r["text"], r["bg"], 4.5, 75),
            pair_report(f"{m}: text-muted on bg", r["text-muted"], r["bg"], 4.5, 60),
            pair_report(f"{m}: text on surface-raised", r["text"], r["surface-raised"], 4.5, 75),
            pair_report(f"{m}: on-primary on primary", r["on-primary"], r["primary"], 4.5, 60),
            pair_report(f"{m}: primary-text on bg", r["primary-text"], r["bg"], 4.5, 60),
            pair_report(f"{m}: border-strong on bg (input edges, 3:1)", r["border-strong"], r["bg"], 3.0, 30),
            pair_report(f"{m}: focus-ring on bg", r["focus-ring"], r["bg"], 3.0, 30),
            pair_report(f"{m}: danger-text on bg", r["danger-text"], r["bg"], 4.5, 60),
            pair_report(f"{m}: text-faint on bg (placeholder only)", r["text-faint"], r["bg"], 3.0, 30),
        ]
    return {"name": args.name, "brand": args.brand, "brand_oklch": [round(L, 3), round(C, 3), round(H, 1)],
            "brand_hue_family": cl.hue_family(H, C), "warnings": warnings, "scales": themes,
            "roles": role_map, "checks": checks}


def to_css(p):
    lines = [f"/* {p['name']} colour tokens. Generated by ux-ui-elite palette.py. Edit the source, not this file. */"]
    for mode, sel in (("light", ":root"), ("dark", ":root[data-theme='dark']")):
        lines.append(f"{sel} {{")
        lines.append(f"  color-scheme: {mode};")
        for scale_name, steps in p["scales"][mode].items():
            for i, hx in enumerate(steps, 1):
                lines.append(f"  --{scale_name}-{i}: {hx};")
        for role, hx in p["roles"][mode].items():
            lines.append(f"  --color-{role}: {hx};")
        lines.append("}")
    lines.append("@media (prefers-color-scheme: dark) {")
    lines.append("  :root:not([data-theme='light']) {")
    lines.append("    color-scheme: dark;")
    for scale_name, steps in p["scales"]["dark"].items():
        for i, hx in enumerate(steps, 1):
            lines.append(f"    --{scale_name}-{i}: {hx};")
    for role, hx in p["roles"]["dark"].items():
        lines.append(f"    --color-{role}: {hx};")
    lines.append("  }")
    lines.append("}")
    return "\n".join(lines) + "\n"


def to_dtcg(p):
    out = {"color": {}}
    for mode in ("light", "dark"):
        grp = out["color"].setdefault(mode, {})
        for scale_name, steps in p["scales"][mode].items():
            grp[scale_name] = {str(i): {"$type": "color", "$value": hx, "$description": ROLES[i]}
                               for i, hx in enumerate(steps, 1)}
        grp["role"] = {role: {"$type": "color", "$value": hx} for role, hx in p["roles"][mode].items()}
    return out


def to_md(p):
    L, C, H = p["brand_oklch"]
    md = [f"# Colour system: {p['name']}", "",
          f"Brand colour `{p['brand']}` is OKLCH({L} {C} {H}), hue family **{p['brand_hue_family']}**.", ""]
    for w in p["warnings"]:
        md.append(f"> WARNING: {w}")
    names = list(p["scales"]["light"].keys())
    md += ["", "## Scales (light)", "", "| Step | Role | " + " | ".join(names) + " |", "|---|---|" + "---|" * len(names)]
    for i in range(12):
        md.append(f"| {i + 1} | {ROLES[i + 1]} | " + " | ".join(f"`{p['scales']['light'][n][i]}`" for n in names) + " |")
    md += ["", "## Contrast checks (WCAG 2.2 ratio and APCA Lc)", "",
           "| Pair | FG | BG | WCAG | Need | Lc | Need | Result |", "|---|---|---|---|---|---|---|---|"]
    for c in p["checks"]:
        md.append(f"| {c['pair']} | `{c['fg']}` | `{c['bg']}` | {c['wcag']} | {c['need_wcag']} | {c['apca_lc']} | {c['need_lc']} | {'PASS' if c['pass'] else 'FAIL'} |")
    fails = [c for c in p["checks"] if not c["pass"]]
    md += ["", f"**{len(fails)} failing pairs.** Fix every FAIL before the palette carries text or controls." if fails else "**All role pairs pass.**", "",
           "## Usage rules", "",
           "- Step 9 is the only step that should look like the brand. Use it for one primary action per view.",
           "- Neutrals carry 80 to 90 percent of the surface. Brand colour is a signal, not wallpaper.",
           "- Text uses steps 11 and 12 only. Never set body text in step 9.",
           "- Borders use steps 6 to 8. Input edges need step 8 to meet the 3:1 non-text rule.",
           "- Dark mode is its own scale, not an inversion. Raised surfaces get lighter, shadows do little."]
    return "\n".join(md) + "\n"


def to_html(p):
    rows = []
    for mode in ("light", "dark"):
        rows.append(f"<h2>{mode}</h2>")
        for nm, steps in p["scales"][mode].items():
            cells = "".join(f'<div class="sw" style="background:{h}" title="{nm}-{i} {h}"><span style="color:{on_color(h)}">{i}</span></div>'
                            for i, h in enumerate(steps, 1))
            rows.append(f'<div class="row"><b>{nm}</b>{cells}</div>')
    return ("<!doctype html><meta charset=utf-8><title>palette</title><style>body{font:14px system-ui;margin:24px}"
            ".row{display:flex;align-items:center;gap:4px;margin:4px 0}.row b{width:80px}"
            ".sw{width:56px;height:40px;display:grid;place-items:center;border-radius:4px}</style>" + "".join(rows))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--brand", required=True)
    ap.add_argument("--accent")
    ap.add_argument("--neutral-chroma", type=float, default=0.012)
    ap.add_argument("--name", default="product")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--format", default="all", choices=["all", "css", "json", "md"])
    args = ap.parse_args()
    p = build(args)
    os.makedirs(args.out_dir, exist_ok=True)
    if args.format in ("all", "css"):
        with open(os.path.join(args.out_dir, "tokens.css"), "w") as f:
            f.write(to_css(p))
    if args.format in ("all", "json"):
        with open(os.path.join(args.out_dir, "tokens.json"), "w") as f:
            json.dump(to_dtcg(p), f, indent=2)
    if args.format in ("all", "md"):
        with open(os.path.join(args.out_dir, "palette.md"), "w") as f:
            f.write(to_md(p))
    if args.format == "all":
        with open(os.path.join(args.out_dir, "palette.html"), "w") as f:
            f.write(to_html(p))
    fails = [c for c in p["checks"] if not c["pass"]]
    print(json.dumps({"brand_oklch": p["brand_oklch"], "hue_family": p["brand_hue_family"],
                      "warnings": p["warnings"], "failing_pairs": [c["pair"] for c in fails],
                      "out_dir": os.path.abspath(args.out_dir)}, indent=2))
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
