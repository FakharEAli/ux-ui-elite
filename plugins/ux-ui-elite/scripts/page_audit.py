#!/usr/bin/env python3
"""Measure a live page the way a senior UI reviewer would, with numbers.

Renders a URL or local HTML file at 375, 768 and 1440 px (Chromium via
Playwright), saves full-page and first-screen screenshots, and measures:

  Typography   distinct families, sizes, weights, body size, line length in
               characters, line height, type scale regularity
  Colour       distinct text colours, WCAG 2.2 and APCA contrast for every
               visible text run against its effective background
  Spacing      distinct margin, padding and gap values, share on a 4 px grid
  Shape        distinct border radii and box shadows
  Targets      controls under 24 x 24 (WCAG 2.5.8) and under 44 x 44 on phones
  Semantics    lang, title, one h1, heading order, main landmark, alt text,
               unnamed links and buttons, inputs without labels, zoom lock
  Focus        whether keyboard focus is visible on the first 25 controls
  Layout       horizontal overflow, first-screen word count, competing
               filled buttons on the first screen
  Performance  LCP, CLS, DOM size, requests, images without dimensions
  Motion       prefers-reduced-motion rules versus animated element count
  Slop DOM     gradient text, backdrop blur, glow shadows, emoji in UI

Usage:
  page_audit.py <url or file.html> --out-dir audit/ [--widths 375,768,1440]
                [--dark] [--no-focus] [--timeout 45000]

Writes audit/metrics.json, audit/findings.md and audit/shots/*.png.
Needs Playwright with Chromium: run setup_env.sh once, then call through run.sh.
Severity: P0 blocks use or is a legal risk, P1 hurts many users, P2 polish and
consistency, P3 nit. The script measures. A person still judges.
"""
from __future__ import annotations

import argparse
import json
import os
import pathlib
import statistics
import sys
from collections import Counter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import colorlib as cl

COLLECT_JS = r"""
() => {
  const vw = window.innerWidth, vh = window.innerHeight;
  const out = {vw, vh, texts: [], fonts: {}, sizes: {}, weights: {}, radii: {}, shadows: {}, spacing: {},
    textColors: {}, targets: [], headings: [], images: [], inputs: [], unnamed: [], landmarks: {},
    slop: {gradientText: 0, backdrop: 0, glow: 0, emoji: 0, bgGradients: 0}, words_above_fold: 0, primaries_above_fold: 0};
  const visible = el => { const s = getComputedStyle(el); if (s.visibility === 'hidden' || s.display === 'none' || +s.opacity === 0) return false;
    const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  const effBg = el => { let e = el; const layers = [];
    while (e && e.nodeType === 1) { const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none' && !layers.length) layers.push('IMAGE');
      const c = s.backgroundColor;
      if (c && c !== 'rgba(0, 0, 0, 0)' && c !== 'transparent') { layers.push(c);
        const m = c.match(/rgba?\(([^)]+)\)/); if (m) { const p = m[1].split(',').map(x => +x); if (p.length < 4 || p[3] >= 0.99) break; } }
      e = e.parentElement; }
    return layers; };
  const bump = (o, k) => { o[k] = (o[k] || 0) + 1; };
  const srOnly = el => { const r = el.getBoundingClientRect(); const s = getComputedStyle(el);
    return (r.width <= 2 && r.height <= 2) || /rect\(0|inset\(50%/.test(s.clip + s.clipPath) || +s.opacity === 0; };
  const skipControl = el => !!el.closest('details:not([open]) > :not(summary), [aria-hidden="true"], [inert]') ||
    el.tabIndex < 0 && el.tagName !== 'A' || /honeypot|^b_|bot-field|hp_/i.test((el.name || '') + ' ' + (el.id || '')) ||
    el.getBoundingClientRect().left < -900;
  const emojiRe = /[\u{1F300}-\u{1FAFF}\u{2728}\u{2705}\u{26A1}\u{2B50}]/u;
  let n = 0;
  for (const el of document.querySelectorAll('body *')) {
    if (++n > 6000) break;
    if (!visible(el)) continue;
    const s = getComputedStyle(el); const r = el.getBoundingClientRect(); const tag = el.tagName.toLowerCase(); const role = el.getAttribute('role');
    if (s.backdropFilter && s.backdropFilter !== 'none') out.slop.backdrop++;
    if (s.webkitBackgroundClip === 'text' || s.backgroundClip === 'text') out.slop.gradientText++;
    if (s.boxShadow && /0px 0px (\d{2,})px/.test(s.boxShadow)) out.slop.glow++;
    if (s.backgroundImage && /gradient/.test(s.backgroundImage) && r.width * r.height > 40000) out.slop.bgGradients++;
    if (s.borderRadius && s.borderRadius !== '0px') bump(out.radii, s.borderRadius.split(' ')[0]);
    if (s.boxShadow && s.boxShadow !== 'none') bump(out.shadows, s.boxShadow.slice(0, 80));
    for (const p of ['marginTop','marginBottom','paddingTop','paddingBottom','paddingLeft','paddingRight','rowGap','columnGap']) {
      const v = s[p]; if (v && v !== '0px' && v !== 'normal' && v.endsWith('px')) bump(out.spacing, v); }
    const own = [...el.childNodes].filter(c => c.nodeType === 3 && c.textContent.trim().length > 1).map(c => c.textContent.trim()).join(' ');
    if (own) {
      const fam = s.fontFamily.split(',')[0].replace(/["']/g, '').trim();
      bump(out.fonts, fam); bump(out.sizes, s.fontSize); bump(out.weights, s.fontWeight); bump(out.textColors, s.color);
      const fs = parseFloat(s.fontSize); const lh = s.lineHeight === 'normal' ? fs * 1.2 : parseFloat(s.lineHeight);
      const lines = Math.max(1, Math.round(r.height / lh));
      out.texts.push({tag, text: own.slice(0, 80), chars: own.length, size: fs, weight: +s.fontWeight || 400, lh: +(lh / fs).toFixed(2),
        color: s.color, bg: effBg(el), w: Math.round(r.width), y: Math.round(r.top + scrollY), lines,
        cpl: lines > 1 ? Math.round(own.length / lines) : null, align: s.textAlign, fam});
      if (r.top < vh && !el.closest('[aria-hidden="true"], figure, picture, [role="img"]')) out.words_above_fold += own.split(/\s+/).length;
      if (emojiRe.test(own) && /^(h[1-6]|button|a|li|span|p|strong)$/.test(tag)) out.slop.emoji++;
    }
    const interactive = (tag === 'a' && el.hasAttribute('href')) || tag === 'button' || (tag === 'input' && el.type !== 'hidden') ||
      tag === 'select' || tag === 'textarea' || ['button','link','checkbox','tab','switch','menuitem'].includes(role);
    if (interactive && !skipControl(el)) {
      const name = (el.getAttribute('aria-label') || el.innerText || el.value || el.getAttribute('title') || (el.querySelector('img[alt]') || {}).alt || '').trim();
      const par = el.parentElement;
      const inline = tag === 'a' && s.display === 'inline' && (!!el.closest('p,li,td,dd') ||
        (par && (par.innerText || '').trim().length > (el.innerText || '').trim().length + 15));
      out.targets.push({tag, name: name.slice(0, 60), w: Math.round(r.width), h: Math.round(r.height), inline, y: Math.round(r.top + scrollY)});
      if (!name && !el.getAttribute('aria-labelledby') && !(tag === 'input' && el.labels && el.labels.length)) out.unnamed.push(el.outerHTML.slice(0, 120));
      const bgc = s.backgroundColor;
      if ((tag === 'button' || tag === 'a') && bgc && bgc !== 'rgba(0, 0, 0, 0)' && r.top < vh && r.bottom > 0 && r.width > 60 && r.height > 28) out.primaries_above_fold++;
    }
    if (/^h[1-6]$/.test(tag)) out.headings.push({level: +tag[1], text: el.innerText.trim().slice(0, 80), size: parseFloat(s.fontSize)});
    if (tag === 'img') out.images.push({alt: el.getAttribute('alt'), src: (el.currentSrc || el.src || '').slice(-60), w: Math.round(r.width), h: Math.round(r.height),
      dims: (el.hasAttribute('width') && el.hasAttribute('height')) || s.aspectRatio !== 'auto'});
    if (((tag === 'input' && !['hidden','submit','button','checkbox','radio','image','reset'].includes(el.type)) || tag === 'textarea' || tag === 'select') && !skipControl(el)) {
      const labs = el.labels ? [...el.labels] : [];
      const lab = labs.length || el.getAttribute('aria-label') || el.getAttribute('aria-labelledby');
      const visibleLabel = labs.some(l => !srOnly(l) && (l.innerText || '').trim().length > 0);
      const ph = el.getAttribute('placeholder');
      const phColor = ph ? getComputedStyle(el, '::placeholder').color : null;
      const bgs = effBg(el);
      out.inputs.push({type: el.type || tag, name: el.name || el.id || '', label: !!lab, visibleLabel, placeholder: ph, phColor,
        bg: bgs, autocomplete: el.getAttribute('autocomplete'), fontSize: parseFloat(s.fontSize)});
    }
    if (['header','nav','main','footer','aside'].includes(tag) || ['banner','navigation','main','contentinfo'].includes(role)) bump(out.landmarks, role || tag);
  }
  out.lang = document.documentElement.getAttribute('lang');
  out.title = document.title;
  out.viewport = (document.querySelector('meta[name=viewport]') || {}).content || null;
  out.scrollW = document.documentElement.scrollWidth; out.docH = document.documentElement.scrollHeight;
  out.domNodes = document.getElementsByTagName('*').length;
  let rm = false;
  for (const sh of document.styleSheets) { try { for (const rule of sh.cssRules) { if (rule.media && /prefers-reduced-motion/.test(rule.media.mediaText)) { rm = true; break; } } } catch (e) {} if (rm) break; }
  out.reducedMotionRule = rm;
  out.animatedEls = [...document.querySelectorAll('body *')].slice(0, 4000).filter(e => { const s = getComputedStyle(e);
    return s.animationName !== 'none' || (s.transitionDuration && s.transitionDuration !== '0s'); }).length;
  return out;
}
"""

PERF_INIT = r"""
window.__lcp = 0; window.__cls = 0;
try {
  new PerformanceObserver(l => { for (const e of l.getEntries()) window.__lcp = e.startTime; }).observe({type: 'largest-contentful-paint', buffered: true});
  new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) window.__cls += e.value; }).observe({type: 'layout-shift', buffered: true});
} catch (e) {}
"""

FOCUS_JS = r"""
(max) => {
  const res = [];
  const els = [...document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,[tabindex]:not([tabindex="-1"])')]
    .filter(e => { const r = e.getBoundingClientRect(); const s = getComputedStyle(e);
      return r.width > 2 && r.height > 2 && +s.opacity > 0 && !e.closest('details:not([open]), [aria-hidden="true"], [inert]') && r.left > -900; }).slice(0, max);
  for (const el of els) {
    const b = getComputedStyle(el);
    const before = {s: b.boxShadow, bg: b.backgroundColor, bc: b.borderColor, td: b.textDecorationLine, c: b.color};
    el.focus({preventScroll: true});
    const a = getComputedStyle(el);
    const changed = (a.outlineStyle !== 'none' && parseFloat(a.outlineWidth) >= 1) || a.boxShadow !== before.s || a.backgroundColor !== before.bg ||
      a.borderColor !== before.bc || a.textDecorationLine !== before.td || a.color !== before.c;
    res.push({tag: el.tagName.toLowerCase(), name: (el.innerText || el.getAttribute('aria-label') || '').trim().slice(0, 40), visible: changed});
    el.blur();
  }
  return res;
}
"""


def px(v):
    try:
        return float(str(v).replace("px", ""))
    except ValueError:
        return None


def contrast_for(t):
    fg = cl.parse_css_color(t["color"])
    if fg is None:
        return None
    if t["bg"][:1] == ["IMAGE"]:
        return {"unknown": "text over image or gradient"}
    base = (255.0, 255.0, 255.0)
    for layer in reversed([b for b in t["bg"] if b != "IMAGE"]):
        c = cl.parse_css_color(layer)
        if c is not None:
            base = cl.flatten(c, base)
    fgf = cl.flatten(fg, base)
    return {"wcag": round(cl.wcag_ratio(fgf, base), 2), "lc": round(cl.apca_lc(fgf, base), 1),
            "bg_hex": cl.to_hex(base), "fg_hex": cl.to_hex(fgf)}


def ratio_regularity(sizes):
    s = sorted({round(x) for x in sizes if x >= 10})
    if len(s) < 3:
        return None
    ratios = [b / a for a, b in zip(s, s[1:], strict=False)]
    return round(statistics.pstdev(ratios), 3), [round(r, 3) for r in ratios]


def analyse(m, width, is_main_width):
    F = []

    def add(sev, area, msg, evidence="", fix=""):
        F.append({"sev": sev, "area": area, "width": width, "msg": msg, "evidence": evidence, "fix": fix})

    fams = Counter(m["fonts"])
    if len(fams) > 3:
        add("P2", "type", f"{len(fams)} font families in use.", ", ".join(f"{k} ({v})" for k, v in fams.most_common(6)),
            "Use 1 or 2 families: one for text, an optional display or mono face with a clear job.")
    sizes = [s for s in (px(k) for k in m["sizes"]) if s]
    n_sizes = len({round(s) for s in sizes})
    fluid_type = sum(1 for s in sizes if abs(s - round(s)) > 0.01) > 0.4 * max(1, len(sizes))
    if n_sizes > 10 and fluid_type:
        add("P3", "type", f"{n_sizes} rendered sizes, mostly fluid values. Check the scale in the CSS tokens, not the render.", "", "Confirm 6 to 9 named steps in the type tokens.")
    elif n_sizes > 10:
        add("P2", "type", f"{n_sizes} distinct font sizes. No visible scale.",
            ", ".join(sorted(m["sizes"], key=lambda k: px(k) or 0)), "Snap every size to a modular scale of 6 to 9 steps (type_scale.py).")
    if len(m["weights"]) > 4:
        add("P3", "type", f"{len(m['weights'])} font weights.", ", ".join(sorted(m["weights"])),
            "Use 2 or 3 weights. Hierarchy comes from size and space first.")
    body = [t for t in m["texts"] if t["tag"] in ("p", "li", "dd", "blockquote") and t["chars"] > 60]
    if body:
        bsize = statistics.median(t["size"] for t in body)
        if bsize < 16 and width < 768:
            add("P1", "type", f"Body text is {bsize}px on a phone.", "", "Set mobile body to 16px minimum (17 to 18 for long reading).")
        elif bsize < 14:
            add("P1", "type", f"Body text is {bsize}px.", "", "14px is the floor even for dense product UI.")
        cpls = [t["cpl"] for t in body if t["cpl"]]
        if cpls:
            mcpl = statistics.median(cpls)
            if mcpl > 85:
                add("P2", "type", f"Body lines run about {round(mcpl)} characters.", "", "Cap the measure at 60 to 75 characters (max-width: 66ch).")
            elif mcpl < 35 and width >= 768:
                add("P3", "type", f"Body lines are short, about {round(mcpl)} characters.", "", "Widen to 45 to 75 characters unless this is a sidebar.")
        mlh = statistics.median(t["lh"] for t in body)
        if mlh < 1.35:
            add("P2", "type", f"Body line height is {mlh}.", "", "Use 1.45 to 1.6 for body text.")
        if any(t["align"] == "justify" for t in body):
            add("P2", "type", "Justified paragraphs.", "", "Left-align. Justified text makes rivers on the web.")
        centered = sum(1 for t in body if t["align"] == "center" and t["lines"] >= 3)
        if centered >= 2:
            add("P2", "type", f"{centered} paragraphs of three or more lines are centered.", "", "Left-align anything over two lines.")
    reg = ratio_regularity(sizes)
    if reg and reg[0] > 0.12 and not fluid_type:
        add("P3", "type", "Size steps are irregular.", f"step ratios {reg[1][:10]}", "Use one ratio across the scale.")

    fails, weak, unknown = [], [], 0
    for t in m["texts"]:
        c = contrast_for(t)
        if not c:
            continue
        if "unknown" in c:
            unknown += 1
            continue
        need = 3.0 if cl.wcag_is_large(t["size"], t["weight"]) else 4.5
        if c["wcag"] < need:
            fails.append((t, c, need))
        elif abs(c["lc"]) < cl.apca_min_for(t["size"], t["weight"]) and t["chars"] > 40:
            weak.append((t, c))
    if fails:
        ex = "; ".join(f"'{t['text'][:30]}' {c['fg_hex']} on {c['bg_hex']} = {c['wcag']}:1 (need {n})" for t, c, n in fails[:6])
        add("P0" if len(fails) > 5 else "P1", "colour", f"{len(fails)} text runs fail WCAG 2.2 AA contrast (1.4.3).", ex,
            "Darken text to the step 11 or 12 token, or change the background. Recheck with contrast.py.")
    if weak:
        add("P2", "colour", f"{len(weak)} longer text runs pass WCAG but are weak in APCA for their size.",
            "; ".join(f"'{t['text'][:30]}' Lc {c['lc']}" for t, c in weak[:5]), "Raise reading text to Lc 75 or more at 16px.")
    if unknown:
        add("P3", "colour", f"{unknown} text runs sit on images or gradients, so contrast cannot be computed.", "",
            "Check them by eye on the screenshot. Add a solid scrim or move the text off the image.")
    if len(m["textColors"]) > 10:
        add("P2", "colour", f"{len(m['textColors'])} distinct text colours.", "", "Text should use 2 to 4 tokens: primary, muted, link, state.")

    spacing_all = {px(k): v for k, v in m["spacing"].items() if px(k)}
    # Fluid values (clamp, vw) come out fractional. Judge the grid only on whole-pixel values.
    spacing = {k: v for k, v in spacing_all.items() if abs(k - round(k)) < 0.01}
    fluid_share = 1 - (sum(spacing.values()) / (sum(spacing_all.values()) or 1))
    total = sum(spacing.values()) or 1
    share = sum(v for k, v in spacing.items() if round(k) % 4 == 0 or round(k) in (1, 2)) / total
    if fluid_share > 0.5:
        add("P3", "spacing", f"{round(fluid_share * 100)} percent of spacing is fluid, so the 4 px grid check covers only fixed values.", "", "Check rhythm by eye on the screenshots.")
    if share < 0.8 and total > 30:
        add("P2", "spacing", f"Only {round(share * 100)} percent of spacing values sit on a 4px grid.", f"{len(spacing)} distinct values",
            "Snap spacing to a 4px base scale: 4 8 12 16 24 32 48 64 96.")
    if len(spacing) > 24:
        add("P3", "spacing", f"{len(spacing)} distinct spacing values.", "", "A tight system uses 8 to 12 spacing steps.")
    radii = [k for k in m["radii"] if k != "0px"]
    if len(radii) > 5:
        add("P3", "shape", f"{len(radii)} distinct corner radii.", ", ".join(sorted(radii, key=lambda r: px(r) or 0)),
            "Use a radius scale of 2 to 4 values, scaled to element size.")
    if len(m["shadows"]) > 4:
        add("P3", "shape", f"{len(m['shadows'])} distinct box shadows.", "", "Define 2 or 3 elevation tokens. Most surfaces need none.")

    small24 = [t for t in m["targets"] if not t["inline"] and (t["w"] < 24 or t["h"] < 24)]
    small44 = [t for t in m["targets"] if not t["inline"] and (t["w"] < 44 or t["h"] < 44)]
    if small24:
        add("P1", "targets", f"{len(small24)} controls are under 24 x 24 px (WCAG 2.5.8).",
            "; ".join(f"{t['tag']} '{t['name'][:24]}' {t['w']}x{t['h']}" for t in small24[:6]), "Give controls a 24px minimum box, 44px on touch.")
    if width < 768 and len(small44) > 3:
        add("P2", "targets", f"{len(small44)} controls are under 44 x 44 px on a phone.", "", "Pad tap targets to 44 x 44 pt (Apple) or 48 x 48 dp (Material).")
    if m["unnamed"]:
        add("P1", "a11y", f"{len(m['unnamed'])} links, buttons or fields have no accessible name.", m["unnamed"][0][:120],
            "Add visible text, or aria-label on icon-only controls.")
    if m["scrollW"] > width + 2 or m["vw"] > width + 2:
        add("P0" if width <= 400 else "P1", "layout", f"Horizontal scroll at {width}px (content is {max(m['scrollW'], m['vw'])}px wide).", "",
            "Find the overflowing element (fixed widths, long words, wide tables) and let it wrap or scroll inside its own box.")
    if m["primaries_above_fold"] > 2:
        add("P2", "hierarchy", f"{m['primaries_above_fold']} filled buttons compete on the first screen.", "",
            "One primary action per view. Make the rest secondary or text links.")
    if width >= 1200 and m["words_above_fold"] > 120:
        add("P3", "hierarchy", f"{m['words_above_fold']} words on the first screen.", "",
            "The first screen should say one thing: a headline, one line of support, one action.")
    if is_main_width:
        if not m["lang"]:
            add("P1", "a11y", "No lang attribute on <html>.", "", "Add lang=\"en\" (or the page language).")
        if not m["title"]:
            add("P1", "a11y", "No page title.", "", "Add a unique, specific <title>.")
        h1 = [h for h in m["headings"] if h["level"] == 1]
        if len(h1) != 1:
            add("P2", "a11y", f"{len(h1)} h1 elements.", "", "Use exactly one h1 that names the page.")
        prev = 0
        for h in m["headings"]:
            if prev and h["level"] > prev + 1:
                add("P3", "a11y", f"Heading level jumps from h{prev} to h{h['level']}.", h["text"][:60], "Keep heading levels in order.")
                break
            prev = h["level"]
        noalt = [i for i in m["images"] if i["alt"] is None]
        if noalt:
            add("P1", "a11y", f"{len(noalt)} images have no alt attribute.", noalt[0]["src"], "Add alt text, or alt=\"\" for decoration.")
        nolab = [i for i in m["inputs"] if not i["label"]]
        if nolab:
            add("P1", "forms", f"{len(nolab)} form fields have no label.", str([i["name"] or i["type"] for i in nolab[:4]]),
                "Give every field a visible label above it. Placeholder text is not a label.")
        phlab = [i for i in m["inputs"] if i["label"] and not i.get("visibleLabel") and i.get("placeholder")]
        if phlab:
            add("P1", "forms", f"{len(phlab)} fields show only a placeholder as their visible label (the real label is hidden).",
                str([i["name"] or i["type"] for i in phlab[:4]]),
                "Show the label above the field. The placeholder vanishes on input and fails memory and contrast.")
        weak_ph = []
        for i in m["inputs"]:
            if i.get("phColor"):
                c = contrast_for({"color": i["phColor"], "bg": i.get("bg") or []})
                if c and "wcag" in c and c["wcag"] < 4.5:
                    weak_ph.append(f"{i['name'] or i['type']} {c['wcag']}:1")
        if weak_ph:
            add("P2", "forms", f"{len(weak_ph)} placeholders are under 4.5:1.", "; ".join(weak_ph[:4]),
                "If placeholder text carries meaning it needs 4.5:1. Better: move the hint below the label.")
        AC = {"email": "email", "tel": "tel"}
        noac = [i for i in m["inputs"] if not i.get("autocomplete") and (i["type"] in AC or
                any(k in (i.get("name") or "").lower() for k in ("name", "email", "phone", "address", "postcode", "zip", "city", "company", "organization")))]
        if noac:
            add("P2", "forms", f"{len(noac)} personal-data fields have no autocomplete attribute (WCAG 1.3.5).",
                str([i["name"] or i["type"] for i in noac[:5]]), "Add autocomplete tokens: name, email, tel, organization, street-address, postal-code.")

        if "main" not in m["landmarks"]:
            add("P2", "a11y", "No <main> landmark.", "", "Wrap the primary content in <main>.")
        if not m["reducedMotionRule"] and m["animatedEls"] > 10:
            add("P2", "motion", f"{m['animatedEls']} animated or transitioning elements and no prefers-reduced-motion rule.", "",
                "Add @media (prefers-reduced-motion: reduce) to stop non-essential motion.")
        vp = (m.get("viewport") or "").replace(" ", "")
        if "user-scalable=no" in vp or "maximum-scale=1" in vp:
            add("P1", "a11y", "Zoom is disabled in the viewport meta.", vp, "Remove user-scalable=no and maximum-scale.")
        nodim = [i for i in m["images"] if not i["dims"] and i["w"] > 100]
        if nodim:
            add("P3", "performance", f"{len(nodim)} large images without width and height.", nodim[0]["src"],
                "Set width and height or aspect-ratio to stop layout shift.")
        if m["domNodes"] > 1800:
            add("P3", "performance", f"{m['domNodes']} DOM nodes.", "", "Over 1500 nodes slows style and layout. Trim wrappers.")
    s = m["slop"]
    if s["gradientText"]:
        add("P2", "slop", f"{s['gradientText']} gradient-filled text elements.", "", "Set headlines in solid ink.")
    if s["backdrop"] > 2:
        add("P3", "slop", f"{s['backdrop']} backdrop-blur surfaces (glassmorphism).", "", "Use opaque surfaces. Keep blur for one floating layer.")
    if s["glow"] > 2:
        add("P3", "slop", f"{s['glow']} glow shadows.", "", "Show elevation through surface lightness.")
    if s["emoji"] > 1:
        add("P2", "slop", f"{s['emoji']} emoji used as UI decoration.", "", "Use a consistent icon set, or none.")
    if s["bgGradients"] > 4:
        add("P3", "slop", f"{s['bgGradients']} large gradient backgrounds.", "", "Prefer flat palette colour.")
    p = m.get("perf") or {}
    if p.get("lcp", 0) > 2500:
        add("P1" if p["lcp"] > 4000 else "P2", "performance", f"LCP {round(p['lcp'])} ms (good is 2500 or less).", "",
            "Size and preload the hero image, cut render-blocking scripts and fonts.")
    if p.get("cls", 0) > 0.1:
        add("P1" if p["cls"] > 0.25 else "P2", "performance", f"CLS {round(p['cls'], 3)} (good is 0.1 or less).", "",
            "Reserve space for images, embeds and fonts (width, height, aspect-ratio, size-adjust).")
    return F


def run(target, out_dir, widths, dark, do_focus, timeout):
    from playwright.sync_api import sync_playwright
    url = target if "://" in target else pathlib.Path(target).resolve().as_uri()
    shots = pathlib.Path(out_dir, "shots")
    shots.mkdir(parents=True, exist_ok=True)
    report = {"target": target, "widths": {}, "findings": [], "errors": []}
    main_width = max(widths)
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        for w in widths:
            h = 812 if w < 768 else (1024 if w < 1200 else 900)
            ctx = browser.new_context(viewport={"width": w, "height": h}, device_scale_factor=2 if w < 768 else 1,
                                      color_scheme="dark" if dark else "light", is_mobile=w < 768, has_touch=w < 768)
            page = ctx.new_page()
            page.add_init_script(PERF_INIT)
            transfer = {"requests": 0}
            page.on("response", lambda _r, t=transfer: t.update(requests=t["requests"] + 1))
            try:
                page.goto(url, wait_until="networkidle", timeout=timeout)
            except Exception as e:
                report["errors"].append(f"networkidle timeout at {w}px, fell back to load: {str(e)[:120]}")
                page.goto(url, wait_until="load", timeout=timeout)
            page.wait_for_timeout(1200)
            page.screenshot(path=str(shots / f"{w}-first-screen.png"))
            page.evaluate("async () => { for (let y = 0; y < document.body.scrollHeight; y += innerHeight * 0.8) "
                          "{ scrollTo(0, y); await new Promise(r => setTimeout(r, 120)); } scrollTo(0, 0); }")
            page.wait_for_timeout(600)
            try:
                page.screenshot(path=str(shots / f"{w}-full.png"), full_page=True)
            except Exception as e:
                report["errors"].append(f"full screenshot at {w}px failed: {str(e)[:120]}")
            m = page.evaluate(COLLECT_JS)
            m["perf"] = page.evaluate("() => ({lcp: window.__lcp, cls: window.__cls})")
            m["perf"].update(transfer)
            findings = analyse(m, w, w == main_width)
            if do_focus and w == main_width:
                m["focus"] = page.evaluate(FOCUS_JS, 25)
                inv = [f for f in m["focus"] if not f["visible"]]
                if inv:
                    findings.append({"sev": "P1", "area": "a11y", "width": w,
                                     "msg": f"{len(inv)} of {len(m['focus'])} tested controls show no visible focus change on the element itself (WCAG 2.4.7, 2.4.11). Check by keyboard: focus drawn on a parent or label is not detected.",
                                     "evidence": "; ".join(f"{f['tag']} '{f['name']}'" for f in inv[:6]),
                                     "fix": "Add :focus-visible { outline: 2px solid var(--color-focus-ring); outline-offset: 2px }"})
            m["text_count"] = len(m["texts"])
            m["texts"] = m["texts"][:150]
            report["widths"][w] = m
            report["findings"] += findings
            ctx.close()
        browser.close()
    return report


def write_md(rep, path):
    order = {"P0": 0, "P1": 1, "P2": 2, "P3": 3}
    fs = sorted(rep["findings"], key=lambda f: (order[f["sev"]], f["area"]))
    c = Counter(f["sev"] for f in fs)
    md = [f"# Page audit: {rep['target']}", "",
          f"Widths: {', '.join(str(w) for w in rep['widths'])}. Findings: P0 {c.get('P0', 0)}, P1 {c.get('P1', 0)}, P2 {c.get('P2', 0)}, P3 {c.get('P3', 0)}.", "",
          "These are measured facts. Look at the screenshots in shots/ before judging. The crit decides the score.", ""]
    for e in rep.get("errors", []):
        md.append(f"> Note: {e}")
    for w, m in rep["widths"].items():
        md += ["", f"## {w}px snapshot", "",
               f"- Fonts: {dict(Counter(m['fonts']).most_common(5))}",
               f"- Sizes: {len(m['sizes'])} distinct. Weights: {sorted(m['weights'])}",
               f"- Text colours: {len(m['textColors'])}. Radii: {len(m['radii'])}. Shadows: {len(m['shadows'])}. Spacing values: {len(m['spacing'])}",
               f"- Controls: {len(m['targets'])}. Headings: {len(m['headings'])}. Images: {len(m['images'])}. DOM nodes: {m['domNodes']}",
               f"- LCP {round(m['perf'].get('lcp') or 0)} ms, CLS {round(m['perf'].get('cls') or 0, 3)}, responses {m['perf'].get('requests')}",
               f"- First-screen words: {m['words_above_fold']}. Filled buttons on the first screen: {m['primaries_above_fold']}",
               f"- Slop DOM signals: {m['slop']}"]
    md += ["", "## Findings", "", "| Sev | Area | Widths | Finding | Evidence | Fix |", "|---|---|---|---|---|---|"]
    merged = {}
    for f in fs:
        key = (f["sev"], f["area"], f["msg"])
        if key in merged:
            merged[key]["widths"].append(str(f["width"]))
        else:
            merged[key] = {**f, "widths": [str(f["width"])]}
    for f in merged.values():
        ev = str(f["evidence"]).replace("|", "/")[:160]
        md.append(f"| {f['sev']} | {f['area']} | {', '.join(f['widths'])} | {f['msg']} | {ev} | {f['fix']} |")
    with open(path, "w") as fh:
        fh.write("\n".join(md) + "\n")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("target")
    ap.add_argument("--out-dir", default="audit")
    ap.add_argument("--widths", default="375,768,1440")
    ap.add_argument("--dark", action="store_true")
    ap.add_argument("--no-focus", action="store_true")
    ap.add_argument("--timeout", type=int, default=45000)
    a = ap.parse_args()
    try:
        import playwright  # noqa: F401
    except ImportError:
        sys.exit('Playwright is missing. Run: bash "${CLAUDE_PLUGIN_ROOT}/scripts/setup_env.sh", then call run.sh page_audit.py ...')
    rep = run(a.target, a.out_dir, [int(x) for x in a.widths.split(",")], a.dark, not a.no_focus, a.timeout)
    with open(os.path.join(a.out_dir, "metrics.json"), "w") as fh:
        json.dump(rep, fh, indent=1, default=str)
    write_md(rep, os.path.join(a.out_dir, "findings.md"))
    print(json.dumps({"out_dir": os.path.abspath(a.out_dir), "findings": dict(Counter(f["sev"] for f in rep["findings"])),
                      "errors": rep["errors"], "shots": sorted(os.listdir(os.path.join(a.out_dir, "shots")))}, indent=2))


if __name__ == "__main__":
    main()
