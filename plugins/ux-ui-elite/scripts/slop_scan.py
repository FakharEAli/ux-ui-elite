#!/usr/bin/env python3
"""Scan front-end source and copy for "AI slop" and template tells.

Reads HTML, CSS, SCSS, JS, JSX, TS, TSX, Vue, Svelte, Astro, MDX and Markdown.
Each rule has an id, a category, a weight, a detector (regex or counter) and a
fix written the way an elite designer would do it. Counter rules fire only when
a pattern repeats past a threshold, because one gradient is a choice and twenty
are a default.

Usage:
  slop_scan.py <files or dirs> [--json] [--md report.md] [--fail-at 35]
               [--exclude node_modules,dist,.next] [--rules]   (list all rules)

Scan each page or component on its own and report the highest and the median
index. Scanning many files together sums distinct rules and reads higher.

Output: hits with line numbers, a Slop Index 0 to 100 (0 is clean, under 15 is
the elite target), and the top fixes. Exit code 1 when the index is at or above
--fail-at. The index is a smell detector, not a verdict. A human crit decides.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colorlib as cl

EXTS = {".html", ".htm", ".css", ".scss", ".sass", ".less", ".js", ".jsx", ".ts", ".tsx", ".vue",
        ".svelte", ".astro", ".mdx", ".md", ".liquid", ".njk", ".hbs", ".php", ".erb"}
CODE_EXTS = EXTS - {".md"}
I = re.IGNORECASE
CODE_ONLY = {"a11y", "detail", "motion", "effects", "layout"}

# (id, category, weight, regex, flags, message, fix)
LINE_RULES = [
    ("purple-gradient", "colour", 6,
     r"\b(?:from|via|to)-(?:indigo|violet|purple|fuchsia)-[3-7]00\b", 0,
     "Indigo, violet or purple Tailwind gradient stop. The most common AI default.",
     "Take colour from the brand. With no brand colour yet, run palette.py from a real brand hue and use flat fills."),
    ("default-indigo-primary", "colour", 3,
     r"\b(?:bg|text|border|ring)-indigo-(?:500|600|700)\b", 0,
     "Tailwind indigo used as the primary colour. Reads as an unbranded starter.",
     "Map the primary role to a token (var(--color-primary)) built from the brand colour."),
    ("neon-glow", "colour", 4,
     r"shadow-\[0_0_\d+px|box-shadow:\s*0\s+0\s+\d{2,}px\s+(?:#|rgb|hsl)|drop-shadow-\[0_0_", I,
     "Neon glow shadow. A dark-mode AI cliché that hurts legibility.",
     "Show elevation with surface lightness and one hairline border. Keep glow for a true live state."),
    ("aurora-blob", "effects", 5,
     r"blur-(?:3xl|\[\d{2,3}px\])|filter:\s*blur\(\s*(?:[6-9]\d|\d{3,})px\)", I,
     "Large blurred colour blobs behind the hero (aurora, mesh glow).",
     "Delete the blob. Let real content, a product shot or one owned graphic device carry the hero."),
    ("gradient-text", "type", 6,
     r"bg-clip-text|-webkit-background-clip:\s*text|background-clip:\s*text", I,
     "Gradient-filled headline text.",
     "Set the headline in solid ink. Make it strong with size, weight, measure and the words."),
    ("glass-panel", "effects", 2,
     r"\bbackdrop-blur(?:-\w+)?\b|backdrop-filter:\s*blur", I,
     "Glassmorphism. Fine once on a sticky nav, slop when it is the house style.",
     "Use opaque surfaces from the neutral scale. Keep blur for one overlay that truly floats over content."),
    ("emoji-ui", "components", 4,
     r"(?:<(?:h[1-6]|button|a|li|span|p|strong)[^>]*>|['\">])\s*[\U0001F300-\U0001FAFF\u2728\u2705\u26A1\u2B50]", 0,
     "Emoji used as UI icons or headline decoration (sparkles, rocket, lightning, check).",
     "Use one icon set drawn to the type's stroke weight, or no icon. Words first."),
    ("new-pill-badge", "components", 4,
     r"rounded-full[^>]*>\s*(?:<[^>]+>\s*)*(?:\u2728\s*)?(?:New|Introducing|Announcing|Now in beta|Just launched)\b[^<]{0,48}<", 0,
     "Pill badge above the hero headline (New, Introducing, Announcing).",
     "Keep it only for real news with a link. Otherwise start with the headline."),
    ("icon-tile", "components", 3,
     r"rounded-(?:lg|xl|2xl|full)[^\"']*\bbg-[a-z]+-(?:50|100|500/10|500/20)\b[^\"']*\bp-[23]\b|\bbg-[a-z]+-(?:50|100)\b[^\"']*rounded-(?:lg|xl|2xl)[^\"']*\bp-[23]\b", 0,
     "Icon in a tinted rounded square. The default feature-card ornament.",
     "Drop the tile. Use a numbered list, a real screenshot crop, or a diagram that explains the feature."),
    ("hover-scale", "motion", 2,
     r"hover:scale-1(?:05|10)\b|hover:-translate-y-[12]\b|transform:\s*scale\(1\.(?:0[5-9]|1)\)", 0,
     "Hover lift or scale on cards.",
     "Show affordance on the thing you click: label colour, underline, cursor. Keep cards still."),
    ("transition-all", "motion", 1,
     r"\btransition-all\b|transition:\s*all\b", I,
     "transition-all animates layout and colour together and costs paint.",
     "Transition only the properties that change, usually opacity, transform and colour, 120 to 200 ms."),
    ("fade-up-everything", "motion", 1,
     r"initial=\{\{\s*opacity:\s*0,\s*y:\s*\d+|whileInView|animate-fade-in-up|data-aos=|\bfadeInUp\b", 0,
     "Scroll-triggered fade-up on sections.",
     "Remove reveal animation from content. Spend motion where it explains change: state, order, cause and effect."),
    ("outline-none", "a11y", 5,
     r"^(?!.*(?:focus-visible|focus:|focus-within|ring-offset|shadow-\[0_0_0_|tabindex=\"-1\"))(?!\s*<(?:div|span|section|ul|ol|li|nav|main|header|footer|aside|form|dialog|p|h[1-6])\b(?![^>]*tabindex=\"0\")).*(?:\b(?:focus:)?outline-none\b|:focus\s*\{[^}]*outline:\s*(?:none|0)\b)", I,
     "Focus outline removed.",
     "Keep a visible focus ring: 2px solid in the focus token, 2px offset, on :focus-visible."),
    ("zoom-disabled", "a11y", 8,
     r"user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b", I,
     "Pinch zoom disabled in the viewport meta.",
     "Remove user-scalable and maximum-scale. Low-vision users need zoom."),
    ("img-no-alt", "a11y", 4,
     r"<img(?![^>]*\balt=)[^>]*>", I,
     "Image without an alt attribute.",
     "Add alt text that says what the image shows in context, or alt=\"\" for decoration."),
    ("div-button", "a11y", 4,
     r"<(?:div|span)\b[^>]*\bon[Cc]lick=", 0,
     "Clickable div or span. Not reachable by keyboard and not announced as a control.",
     "Use <button type=\"button\"> or <a href>. Style the real element."),
    ("placeholder-lorem", "content", 6,
     r"lorem ipsum|dolor sit amet", I,
     "Lorem ipsum left in the build.",
     "Design with real content. If copy is missing, write a real draft or mark [COPY: what goes here]."),
    ("fake-people", "content", 5,
     r"\b(?:John|Jane) (?:Doe|Smith)\b|\bSarah (?:Johnson|Chen)\b|\bAlex (?:Johnson|Chen|Rivera)\b|\bMichael (?:Chen|Brown)\b|\bEmily (?:Davis|Chen)\b|CEO (?:at|of) (?:TechCorp|Acme|Company)", I,
     "Placeholder people in testimonials or team sections.",
     "Use real, permissioned quotes with full name and role, or remove the section. Mark [NEEDS PROOF]."),
    ("fake-logos", "content", 5,
     r"\b(?:Acme(?: ?Corp)?|Globex|Initech|Umbrella Corp|Hooli|Stark Industries|Wayne Enterprises|Logoipsum)\b", I,
     "Fake client logo names.",
     "Show only real customers with permission. A small honest proof beats a fake logo wall."),
    ("fake-stats", "content", 4,
     r"(?:\b\d{1,3}(?:,\d{3})+\+?|\b\d+[kKmM]\+)\s*(?:happy |active )?(?:users|customers|teams|companies|developers|downloads|businesses)|\b(?:99\.9%|4\.9/5|5/5 stars)|\b10x (?:faster|more|better)", I,
     "Round social-proof numbers that look invented (10,000+ users, 99.9%, 4.9/5, 10x).",
     "Use a sourced number with a date, or remove it. Mark [NEEDS PROOF]."),
    ("slop-copy", "copy", 3,
     r"\b(?:unlock|elevate|seamless(?:ly)?|empower(?:s|ing)?|revolutioni[sz]e|supercharge|effortless(?:ly)?|unleash|game[- ]chang(?:er|ing)|cutting[- ]edge|next[- ]gen(?:eration)?|harness the power|to the next level|in today'?s fast[- ]paced|say goodbye to|reimagin(?:e|ed|ing)|transform(?:s)? the way|streamline|robust|delve|tapestry|world[- ]class|best[- ]in[- ]class|blazing(?:ly)? fast|lightning[- ]fast|all[- ]in[- ]one|everything you need|powerful yet simple|built for the (?:modern|future))\b", I,
     "Generic AI marketing phrase.",
     "Say the specific thing the product does, for whom, with a concrete noun and a number if you have one."),
    ("em-dash-copy", "copy", 1, "\u2014", 0,
     "Em dash in interface copy. A strong AI-writing tell for many readers.",
     "Split into two sentences, or use a comma or colon."),
    ("triad-slogan", "copy", 2,
     r">\s*[A-Z][a-z]+\.\s+[A-Z][a-z]+\.\s+[A-Z][a-z]+\.\s*<", 0,
     "Three one-word sentences as a slogan (Fast. Simple. Secure.).",
     "Write one sentence with a real claim the reader can check."),
    ("sparkle-ai", "copy", 2,
     r"\bAI[- ]powered\b|\bpowered by AI\b|\bmagically\b|\blike magic\b", I,
     "AI-powered or magic as the selling point.",
     "Name the job it does and the time it saves. The tech is not the benefit."),
    ("bento-default", "layout", 1,
     r"\b(?:col-span-2\s+row-span-2|row-span-2\s+col-span-2)\b", 0,
     "Bento grid cell. Fine when content has real hierarchy, slop when it is the template.",
     "Use the grid only if items differ in importance. Otherwise a list or a table is clearer."),
    ("side-stripe-card", "components", 3,
     r"\bborder-l-(?:2|4|8)\b[^\"']*\brounded|\brounded[^\"']*\bborder-l-(?:2|4|8)\b|border-left:\s*(?:[2-9]|\d{2})px\s+solid", I,
     "Coloured side stripe on a rounded card. A stock callout look.",
     "Use a heading, an icon with meaning, or a tinted surface from the scale. Or no container at all."),
    ("spectacle-import", "provenance", 4,
     r"components/(?:magicui|aceternity|ui/(?:aurora|spotlight|meteors|background-beams|border-beam|number-ticker|marquee|shimmer|sparkles))|from ['\"]@?(?:magicui|aceternity)", I,
     "Spectacle component library import (aurora, spotlight, meteors, beams, number ticker, marquee).",
     "Remove effects that do not explain the product. Build one owned visual device instead."),
    ("shadcn-default-theme", "provenance", 3,
     r"--primary:\s*(?:222\.2 47\.4% 11\.2%|oklch\(0\.205 0 0\))|--radius:\s*0\.5rem", 0,
     "Untouched shadcn default theme values.",
     "Generate tokens from the brand (palette.py) and set a radius scale on purpose."),
    ("chart-default-colours", "provenance", 3,
     r"#8884d8|#82ca9d|#ffc658", I,
     "Recharts default series colours.",
     "Use the data colour scale from the system, with equal lightness and colour-blind checks."),
    ("kpi-boilerplate", "content", 3,
     r"[+-]\d{1,2}(?:\.\d)?% from last (?:month|week)", I,
     "Boilerplate KPI delta copy (+12.5% from last month).",
     "Show the number that drives a decision, with its target and period, from real data."),
    ("get-started-learn-more", "copy", 2,
     r">\s*Get started\s*<.{0,400}>\s*Learn more\s*<|>\s*Learn more\s*<.{0,400}>\s*Get started\s*<", I | re.DOTALL,
     "The Get started plus Learn more button pair.",
     "Name the real next step for this user (Book a table, See pricing for 10 seats)."),
    ("fake-avatars", "content", 4,
     r"pravatar\.cc|randomuser\.me|i\.pravatar|ui-avatars\.com|robohash\.org", I,
     "Placeholder avatar service in testimonials or team sections.",
     "Real, permissioned photos, or initials in a neutral tile. Never fake faces."),
    ("eyebrow-pill", "components", 2,
     r"rounded-full\s+(?:border\s+)?px-3\s+py-1\s+text-(?:xs|sm)", 0,
     "Eyebrow pill above a heading. The 2025 premium-template signature.",
     "Use a plain small label in the type scale, or nothing."),
    ("huge-radius", "detail", 2,
     r"rounded-\[(?:[2-9]rem|\d{2,}px)\]", 0,
     "Very large arbitrary radius (rounded-[2rem] and up).",
     "Tie radius to element size from the radius scale."),
    ("template-slogan", "copy", 3,
     r"\bWelcome to [A-Z]|\bUnlock the power of\b|\bYour all-in-one\b|\bBuilt for the way you\b|\bNot just (?:an? )?\w+\. (?:An?|The) \w+", 0,
     "Template slogan formula (Welcome to, Unlock the power of, Not just X. A Y.).",
     "Write the specific claim only this product can make."),
    ("trusted-by-strip", "content", 2,
     r">\s*(?:Trusted by|Loved by|Used by)\s+(?:teams|companies|thousands|the world|leading|over)", I,
     "Trusted-by strip heading.",
     "Show named, permissioned customers with one concrete result each, or skip the strip."),
    ("full-screen-centered-hero", "layout", 2,
     r"\b(?:min-h-screen|h-screen|min-h-\[100dvh\])\b[^\"']*\b(?:items-center|text-center|justify-center)\b", 0,
     "Full-screen centred hero.",
     "Size the hero to its content and show the product or the first useful thing above the fold."),
    ("pulse-decoration", "motion", 1,
     r"\banimate-(?:pulse|ping|bounce)\b|typewriter|animate-\[shimmer", I,
     "Looping decorative animation (pulse, ping, bounce, typewriter, shimmer).",
     "Loop only real live states (recording, syncing). Static otherwise."),
    ("trend-font-default", "type", 1,
     r"\b(?:Geist|Satoshi|Outfit|Instrument Serif|Plus Jakarta Sans|Manrope|Space Grotesk|Poppins|Montserrat)\b", 0,
     "A trend or overused face (Geist, Satoshi, Outfit, Instrument Serif, Poppins and similar). Fine if chosen for a reason.",
     "Choose type from the brand voice and the rival grid. Write the reason in system/type.md."),
    ("arbitrary-px", "detail", 1,
     r"\b(?:p|m|px|py|pt|pb|pl|pr|mx|my|mt|mb|ml|mr|gap|space-[xy])-\[(?:\d*[13579]|\d+\.\d+)px\]", 0,
     "Off-grid arbitrary spacing value.",
     "Use the spacing scale (4 px base). One-off values make the rhythm drift."),
    ("important", "detail", 1, r"!important\b", 0,
     "!important override.", "Fix the cascade or the token instead of forcing it."),
]

# (id, category, weight, regex, flags, threshold, message, fix)
COUNT_RULES = [
    ("card-shadow-everywhere", "effects", 4, r"\bshadow-(?:lg|xl|2xl)\b|box-shadow:\s*0\s+(?:1\d|[2-9]\d)px", I, 8,
     "Large drop shadows on many elements. Everything floats so nothing does.",
     "Keep one elevation for true overlays. Separate sections with space and a hairline."),
    ("rounded-2xl-everywhere", "detail", 2, r"\brounded-(?:2xl|3xl)\b", 0, 10,
     "Very round corners on most boxes.", "Set a radius scale (for example 4, 8, 12) and tie radius to element size."),
    ("lucide-default", "components", 2, r"from ['\"]lucide-react['\"]|<(?:Sparkles|Zap|Rocket|Shield|ArrowRight)\b", 0, 12,
     "Heavy use of the default Lucide set and its cliché icons (Sparkles, Zap, Rocket, Shield).",
     "Use icons only where they speed recognition. One set, one stroke, sized to the cap height."),
    ("centered-everything", "layout", 2, r"\btext-center\b|text-align:\s*center", I, 12,
     "Almost all text centered.", "Left-align body text and most headings. Center only short single-line moments."),
    ("three-cards", "layout", 2, r"\b(?:md|lg):grid-cols-3\b|grid-template-columns:\s*repeat\(3", I, 3,
     "Repeated three-column card grids.", "Fit each section's structure to its message. Not every idea is three equal boxes."),
    ("gradient-bg", "colour", 3, r"\bbg-gradient-to-[trbl]{1,2}\b|linear-gradient\(|radial-gradient\(", I, 5,
     "Many gradient backgrounds.", "Use flat colour from the palette. Keep a gradient only where it depicts light or depth."),
    ("font-weight-sprawl", "type", 1, r"\bfont-(?:thin|extralight|light|normal|medium|semibold|bold|extrabold|black)\b", 0, 60,
     "Many weight declarations. Check the system uses 2 or 3 weights.", "Limit to regular, medium or semibold, and bold."),
]

HEX_IN_GRADIENT = re.compile(r"(?:linear|radial|conic)-gradient\(([^;]*?)\)\s*[;}\"']", I)
COLOR_TOKEN = re.compile(r"#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|rgba?\([^)]*\)|oklch\([^)]*\)|hsla?\([^)]*\)")
FONT_FAMILY = re.compile(r"font-family:\s*([^;}{]+)", I)
DEFAULT_FONTS = {"inter", "inter var", "intervariable", "system-ui", "-apple-system", "arial", "helvetica",
                 "helvetica neue", "sans-serif", "ui-sans-serif", "roboto", "blinkmacsystemfont", "segoe ui"}


# Clusters that are near-certain on sight. Each adds a bonus on top of its parts (R4 section 5.11).
SIGNATURES = [
    ("classic-saas-template", {"purple-gradient", "gradient-text", "icon-tile", "three-cards", "fake-stats", "new-pill-badge", "trusted-by-strip", "get-started-learn-more", "fake-people"}, 4, 10),
    ("dark-ai-tool", {"neon-glow", "aurora-blob", "glass-panel", "gradient-text", "purple-gradient-css", "emoji-ui", "sparkle-ai"}, 3, 8),
    ("premium-taste-slop", {"trend-font-default", "glass-panel", "eyebrow-pill", "bento-default", "huge-radius", "fade-up-everything", "hover-scale"}, 4, 10),
    ("shadcn-dashboard", {"shadcn-default-theme", "chart-default-colours", "kpi-boilerplate", "lucide-default", "card-shadow-everywhere"}, 3, 8),
]


def load_waivers(paths, extra):
    """Waivers live in ui-decisions.json in the project root: {"waivers": [{"rule": "glass-panel", "reason": "..."}]}."""
    waived = {r: "waived on the command line" for r in extra if r}
    for p in paths:
        d = os.path.abspath(p if os.path.isdir(p) else os.path.dirname(p))
        for _ in range(12):
            f = os.path.join(d, "ui-decisions.json")
            if os.path.isfile(f):
                try:
                    with open(f) as fh:
                        for w in json.load(fh).get("waivers", []):
                            waived[w["rule"]] = w.get("reason", "no reason given")
                except (ValueError, KeyError, OSError):
                    pass
                break
            parent = os.path.dirname(d)
            if parent == d:
                break
            d = parent
    return waived


def iter_files(paths, exclude):
    for p in paths:
        if os.path.isfile(p):
            yield p
            continue
        for root, dirs, files in os.walk(p):
            dirs[:] = [d for d in dirs if d not in exclude and not d.startswith(".")]
            for f in files:
                if os.path.splitext(f)[1].lower() in EXTS and not f.endswith((".min.js", ".min.css")):
                    yield os.path.join(root, f)


COPY_CATS = {"copy", "content"}
HTML_EXTS = {".html", ".htm", ".php", ".erb", ".liquid", ".njk", ".hbs"}


def visible_text(html: str) -> str:
    """Approximate the readable text of an HTML page: drop scripts, styles, JSON and tags."""
    t = re.sub(r"<(script|style|noscript|template|svg)\b[^>]*>.*?</\1>", " ", html, flags=re.DOTALL | re.IGNORECASE)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.DOTALL)
    t = re.sub(r"<(?:h[1-6]|p|li|div|section|button|a|td|th|br|span)\b[^>]*>", "\n>", t, flags=re.IGNORECASE)
    t = re.sub(r"<[^>]+>", "<", t)
    return t


def scan_text(path, text):
    ext = os.path.splitext(path)[1].lower()
    is_code = ext in CODE_EXTS
    copy_text = visible_text(text) if ext in HTML_EXTS else None
    hits = []
    lines = []
    for ln in text.splitlines():
        # Minified HTML, CSS and JS arrive as one huge line. Split them at tag, rule and
        # statement boundaries so every part is checked (line numbers become approximate).
        if len(ln) > 2000:
            lines.extend(re.split(r"(?<=>)(?=<)|(?<=[;}])", ln))
        else:
            lines.append(ln)
    copy_lines = copy_text.splitlines() if copy_text is not None else None
    markup_lines = None
    if ext in HTML_EXTS:
        # Class-name rules read only the markup. Compiled CSS and JS bundles inside <style> and
        # <script> define every utility class, which would otherwise read as usage.
        markup = re.sub(r"<(script|style)\b[^>]*>.*?</\1>", " ", text, flags=re.DOTALL | re.IGNORECASE)
        markup_lines = [seg for ln in markup.splitlines() for seg in (re.split(r"(?<=>)(?=<)", ln) if len(ln) > 2000 else [ln])]
    for rid, cat, w, rx, fl, msg, fix in LINE_RULES:
        if cat in CODE_ONLY and not is_code:
            continue
        pat = re.compile(rx, fl)
        css_syntax = (":\\s" in rx) or ("gradient\\(" in rx) or ("!important" in rx) or ("user-scalable" in rx)
        if copy_lines is not None and cat in COPY_CATS and rid not in ("fake-avatars", "fake-logos"):
            src = copy_lines
        elif markup_lines is not None and not css_syntax:
            src = markup_lines
        else:
            src = lines
        for n, line in enumerate(src, 1):
            m = pat.search(line[:6000])
            if m:
                a0 = max(0, m.start() - 60)
                snippet = line[a0:m.end() + 60].strip()
                hits.append({"rule": rid, "cat": cat, "w": w, "line": n, "text": snippet[:180], "match": m.group(0)[:80], "msg": msg, "fix": fix})
    if is_code:
        for rid, cat, w, rx, fl, thr, msg, fix in COUNT_RULES:
            c = len(re.findall(rx, text, fl))
            if c >= thr:
                hits.append({"rule": rid, "cat": cat, "w": w + min(4, c // thr - 1), "line": 0,
                             "text": f"{c} occurrences (threshold {thr})", "msg": msg, "fix": fix})
        for m in HEX_IN_GRADIENT.finditer(text):
            cols = [cl.parse_css_color(h) for h in COLOR_TOKEN.findall(m.group(1))]
            if any(c is not None and cl.is_ai_purple(c) for c in cols):
                hits.append({"rule": "purple-gradient-css", "cat": "colour", "w": 6,
                             "line": text[:m.start()].count("\n") + 1, "text": m.group(0)[:160],
                             "msg": "CSS gradient through the AI-default violet band.",
                             "fix": "Use brand-derived flat colour. Gradients only where they depict real light."})
    return hits


def fonts_used(texts):
    fams = Counter()
    for t in texts:
        for decl in FONT_FAMILY.findall(t):
            first = decl.split(",")[0].strip().strip("'\"")
            if first and not first.startswith("var("):
                fams[first] += 1
        for m in re.finditer(r"next/font/google['\"];?|from ['\"]@fontsource/([\w-]+)", t):
            if m.group(1):
                fams[m.group(1)] += 1
        for m in re.finditer(r"fonts\.googleapis\.com/css2?\?family=([A-Za-z+]+)", t):
            fams[m.group(1).replace("+", " ")] += 1
    return fams


def slop_index(all_hits, n_files):
    per_rule = defaultdict(list)
    for h in all_hits:
        per_rule[h["rule"]].append(h["w"])
    # Each rule counts its weight once plus a small amount for repeats, capped at 3x,
    # so one noisy rule cannot max the score on its own.
    scored = {r: min(3 * max(ws), max(ws) + 0.5 * (len(ws) - 1)) for r, ws in per_rule.items()}
    raw = sum(scored.values()) * 0.9 + len(scored) * 2.5
    sigs = []
    for name, members, need, bonus in SIGNATURES:
        hit = members & set(scored)
        if len(hit) >= need:
            sigs.append({"signature": name, "matched": sorted(hit)})
            raw += bonus
    return min(100, round(raw / max(1.0, n_files ** 0.3))), scored, sigs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="*")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--md")
    ap.add_argument("--fail-at", type=int, default=35)
    ap.add_argument("--exclude", default="node_modules,dist,build,.next,.nuxt,out,coverage,vendor,.git")
    ap.add_argument("--rules", action="store_true")
    ap.add_argument("--waive", help="comma list of rule ids to skip (prefer ui-decisions.json with reasons)")
    a = ap.parse_args()
    if a.rules:
        for r in LINE_RULES:
            print(f"{r[0]:26} {r[1]:11} w{r[2]}  {r[5]}")
        for r in COUNT_RULES:
            print(f"{r[0]:26} {r[1]:11} w{r[2]}  (repeats >= {r[5]}) {r[6]}")
        return
    if not a.paths:
        ap.error("give files or folders")
    all_hits, files, texts = [], [], []
    for f in iter_files(a.paths, set(a.exclude.split(","))):
        try:
            with open(f, encoding="utf-8", errors="ignore") as fh:
                t = fh.read()
        except OSError:
            continue
        files.append(f)
        texts.append(t)
        for h in scan_text(f, t):
            h["file"] = f
            all_hits.append(h)
    fams = fonts_used(texts)
    if fams and {k.lower() for k in fams} <= DEFAULT_FONTS:
        all_hits.append({"rule": "default-font-only", "cat": "type", "w": 3, "line": 0, "file": "(all)",
                         "text": ", ".join(fams), "msg": "Only default sans fonts in use (Inter, Roboto or system).",
                         "fix": "Choose type for the brand voice: a distinct display face, or a well-set system face with a real scale and rhythm."})
    waived = load_waivers(a.paths, (a.waive or "").split(","))
    kept = [h for h in all_hits if h["rule"] not in waived]
    waived_hits = len(all_hits) - len(kept)
    all_hits = kept
    idx, scored, sigs = slop_index(all_hits, max(1, len(files)))
    if idx < 15:
        verdict = "clean"
    elif idx < 35:
        verdict = "some template tells"
    elif idx < 60:
        verdict = "reads as template or AI default"
    else:
        verdict = "heavy AI slop"
    cats = Counter(h["cat"] for h in all_hits)
    info = {h["rule"]: (h["msg"], h["fix"]) for h in all_hits}
    top = [{"rule": r, "weight": round(w, 1), "count": sum(1 for h in all_hits if h["rule"] == r),
            "msg": info[r][0], "fix": info[r][1]} for r, w in sorted(scored.items(), key=lambda kv: -kv[1])[:12]]
    result = {"files_scanned": len(files), "slop_index": idx, "verdict": verdict, "by_category": dict(cats),
              "fonts": dict(fams), "signatures": sigs, "waived": waived, "waived_hits": waived_hits,
              "top_rules": top, "hits": all_hits}
    if a.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"Slop Index {idx}/100 ({verdict}) across {len(files)} files. Hits by category: {dict(cats)}")
        for s in sigs:
            print(f"! Signature '{s['signature']}': {', '.join(s['matched'])}")
        if waived:
            print(f"Waived rules ({waived_hits} hits skipped): {', '.join(f'{k} ({v})' for k, v in waived.items())}")
        for t in top:
            print(f"- {t['rule']} x{t['count']}: {t['msg']}\n    fix: {t['fix']}")
    if a.md:
        md = ["# Slop scan", "",
              f"**Slop Index {idx}/100: {verdict}.** {len(files)} files scanned. 0 is clean. Under 15 is the elite target.", "",
              ]
        md += [f"**Signature match: {s['signature']}** ({', '.join(s['matched'])}). This cluster reads as a template on sight." for s in sigs]
        md += [f"Waived: {k} ({v})" for k, v in waived.items()]
        md += ["", "## Top issues", ""]
        md += [f"- **{t['rule']}** x{t['count']}. {t['msg']} Fix: {t['fix']}" for t in top]
        md += ["", "## All hits", "", "| File | Line | Rule | Snippet |", "|---|---|---|---|"]
        for h in all_hits[:400]:
            snip = h["text"].replace("|", "\\|").replace("`", "'")[:100]
            md.append(f"| {h['file']} | {h['line']} | {h['rule']} | `{snip}` |")
        with open(a.md, "w") as fh:
            fh.write("\n".join(md) + "\n")
    sys.exit(1 if idx >= a.fail_at else 0)


if __name__ == "__main__":
    main()
