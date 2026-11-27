"""Colour maths shared by the UX UI Elite scripts.

WCAG 2.x contrast ratio, APCA Lc (0.0.98G-4g constants), sRGB <-> OKLab / OKLCH,
CSS colour parsing (hex, rgb(), rgba(), hsl(), oklch()) and alpha flattening.
No third party packages.
"""
from __future__ import annotations

import math
import re

_NAMED = {
    "black": (0, 0, 0), "white": (255, 255, 255), "red": (255, 0, 0), "green": (0, 128, 0),
    "blue": (0, 0, 255), "gray": (128, 128, 128), "grey": (128, 128, 128),
    "transparent": None,
}


def _alpha(p: str) -> float:
    return float(p[:-1]) / 100 if p.endswith("%") else float(p)


def parse_css_color(s: str):
    """Return (r, g, b, a) with r,g,b in 0..255 floats and a in 0..1, or None."""
    if s is None:
        return None
    s = s.strip().lower()
    if s in _NAMED:
        v = _NAMED[s]
        return None if v is None else (*map(float, v), 1.0)
    if s.startswith("#"):
        h = s[1:]
        if len(h) in (3, 4):
            h = "".join(c * 2 for c in h)
        if len(h) == 6:
            h += "ff"
        if len(h) != 8 or not re.fullmatch(r"[0-9a-f]{8}", h):
            return None
        r, g, b, a = (int(h[i:i + 2], 16) for i in (0, 2, 4, 6))
        return float(r), float(g), float(b), a / 255
    m = re.match(r"rgba?\(([^)]+)\)", s)
    if m:
        parts = [p for p in re.split(r"[ ,/]+", m.group(1).strip()) if p]
        vals = [float(p[:-1]) * 2.55 if p.endswith("%") else float(p) for p in parts[:3]]
        a = _alpha(parts[3]) if len(parts) > 3 else 1.0
        return vals[0], vals[1], vals[2], a
    m = re.match(r"hsla?\(([^)]+)\)", s)
    if m:
        parts = [p for p in re.split(r"[ ,/]+", m.group(1).strip()) if p]
        h = float(parts[0].replace("deg", "")) % 360
        sat = float(parts[1].rstrip("%")) / 100
        lig = float(parts[2].rstrip("%")) / 100
        a = _alpha(parts[3]) if len(parts) > 3 else 1.0
        c = (1 - abs(2 * lig - 1)) * sat
        x = c * (1 - abs((h / 60) % 2 - 1))
        mm = lig - c / 2
        r, g, b = [(c, x, 0), (x, c, 0), (0, c, x), (0, x, c), (x, 0, c), (c, 0, x)][int(h // 60) % 6]
        return (r + mm) * 255, (g + mm) * 255, (b + mm) * 255, a
    m = re.match(r"oklch\(([^)]+)\)", s)
    if m:
        parts = [p for p in re.split(r"[ ,/]+", m.group(1).strip()) if p]
        L = float(parts[0][:-1]) / 100 if parts[0].endswith("%") else float(parts[0])
        C = float(parts[1])
        H = 0.0 if parts[2] == "none" else float(parts[2].replace("deg", ""))
        a = _alpha(parts[3]) if len(parts) > 3 else 1.0
        r, g, b = oklch_to_srgb(L, C, H)
        return r * 255, g * 255, b * 255, a
    return None


def to_hex(rgb) -> str:
    r, g, b = (max(0, min(255, round(v))) for v in rgb[:3])
    return f"#{r:02x}{g:02x}{b:02x}"


def flatten(fg, bg):
    """Composite fg (r,g,b,a) over an opaque bg (r,g,b[,a])."""
    a = fg[3] if len(fg) > 3 else 1.0
    return tuple(fg[i] * a + bg[i] * (1 - a) for i in range(3))


# ---------- WCAG 2.x ----------

def _lin(c: float) -> float:
    c = c / 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def rel_luminance(rgb) -> float:
    r, g, b = rgb[:3]
    return 0.2126 * _lin(r) + 0.7152 * _lin(g) + 0.0722 * _lin(b)


def wcag_ratio(fg, bg) -> float:
    l1, l2 = rel_luminance(fg), rel_luminance(bg)
    hi, lo = max(l1, l2), min(l1, l2)
    return (hi + 0.05) / (lo + 0.05)


def wcag_is_large(size_px: float, weight: int) -> bool:
    """WCAG large text: 24px (18pt) normal, or 18.66px (14pt) bold."""
    return size_px >= 24 or (size_px >= 18.66 and weight >= 700)


# ---------- APCA 0.0.98G-4g ----------

def _apca_y(rgb) -> float:
    r, g, b = ((max(0.0, v) / 255) ** 2.4 for v in rgb[:3])
    y = 0.2126729 * r + 0.7151522 * g + 0.0721750 * b
    if y < 0.022:
        y += (0.022 - y) ** 1.414
    return y


def apca_lc(text, bg) -> float:
    """Signed APCA Lc. Positive is dark text on light, negative is light text on dark."""
    yt, yb = _apca_y(text), _apca_y(bg)
    if abs(yb - yt) < 0.0005:
        return 0.0
    if yb > yt:
        sapc = (yb ** 0.56 - yt ** 0.57) * 1.14
        out = 0.0 if sapc < 0.1 else sapc - 0.027
    else:
        sapc = (yb ** 0.65 - yt ** 0.62) * 1.14
        out = 0.0 if sapc > -0.1 else sapc + 0.027
    return out * 100


def apca_band(lc: float) -> str:
    a = abs(lc)
    if a >= 90:
        return "Lc90+ preferred for body text"
    if a >= 75:
        return "Lc75+ minimum for body text"
    if a >= 60:
        return "Lc60+ content text (16px+ normal or 14px+ bold)"
    if a >= 45:
        return "Lc45+ large text and headlines only (24px+ or 18px+ bold)"
    if a >= 30:
        return "Lc30+ spot text, placeholder, disabled, non-text only"
    if a >= 15:
        return "Lc15+ dividers and decoration only"
    return "below Lc15, not usable"


def apca_min_for(size_px: float, weight: int) -> float:
    """Simplified APCA bronze-level minimum |Lc| for fluent reading by size and weight."""
    bold = weight >= 600
    if size_px >= 36 or (size_px >= 24 and bold):
        return 45
    if size_px >= 24 or (size_px >= 18 and bold):
        return 60
    if size_px >= 16 or (size_px >= 14 and bold):
        return 75
    return 90


# ---------- OKLab / OKLCH ----------

def _srgb_to_linear(c: float) -> float:
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _linear_to_srgb(c: float) -> float:
    return 12.92 * c if c <= 0.0031308 else 1.055 * (c ** (1 / 2.4)) - 0.055


def srgb_to_oklab(r: float, g: float, b: float):
    """r,g,b in 0..1."""
    r, g, b = _srgb_to_linear(r), _srgb_to_linear(g), _srgb_to_linear(b)
    l = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (math.copysign(abs(v) ** (1 / 3), v) for v in (l, m, s))
    return (
        0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
        1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
        0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_,
    )


def oklab_to_linear_srgb(L: float, a: float, b: float):
    l_ = L + 0.3963377774 * a + 0.2158037573 * b
    m_ = L - 0.1055613458 * a - 0.0638541728 * b
    s_ = L - 0.0894841775 * a - 1.2914855480 * b
    l, m, s = l_ ** 3, m_ ** 3, s_ ** 3
    return (
        4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
        -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
        -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s,
    )


def srgb_to_oklch(r: float, g: float, b: float):
    L, a, bb = srgb_to_oklab(r, g, b)
    C = math.hypot(a, bb)
    H = math.degrees(math.atan2(bb, a)) % 360
    return L, C, H


def _in_gamut(lin) -> bool:
    return all(-1e-4 <= v <= 1 + 1e-4 for v in lin)


def oklch_to_srgb(L: float, C: float, H: float, clamp_chroma: bool = True):
    """Return r,g,b in 0..1. Lowers chroma (keeps L and H) until the colour fits sRGB."""
    def conv(c):
        return oklab_to_linear_srgb(L, c * math.cos(math.radians(H)), c * math.sin(math.radians(H)))

    lin = conv(C)
    if clamp_chroma and not _in_gamut(lin):
        lo, hi = 0.0, C
        for _ in range(30):
            mid = (lo + hi) / 2
            if _in_gamut(conv(mid)):
                lo = mid
            else:
                hi = mid
        lin = conv(lo)
    return tuple(max(0.0, min(1.0, _linear_to_srgb(max(0.0, v)))) for v in lin)


def hex_to_oklch(h: str):
    c = parse_css_color(h)
    if c is None:
        raise ValueError(f"not a colour: {h}")
    return srgb_to_oklch(c[0] / 255, c[1] / 255, c[2] / 255)


def oklch_to_hex(L: float, C: float, H: float) -> str:
    r, g, b = oklch_to_srgb(L, C, H)
    return to_hex((r * 255, g * 255, b * 255))


def hue_family(h: float, c: float) -> str:
    """Rough hue family name in OKLCH hue degrees."""
    if c < 0.03:
        return "neutral"
    bands = [(20, "pink-red"), (50, "red-orange"), (80, "orange-amber"), (110, "yellow"),
             (150, "lime-green"), (190, "green-teal"), (230, "cyan"), (262, "blue"),
             (300, "indigo-violet"), (340, "purple-magenta"), (360, "pink-red")]
    for edge, name in bands:
        if h < edge:
            return name
    return "pink-red"


def is_ai_purple(rgb) -> bool:
    """True for the default AI-slop violet/indigo band (Tailwind indigo-violet-purple 400-600)."""
    L, C, H = srgb_to_oklch(rgb[0] / 255, rgb[1] / 255, rgb[2] / 255)
    return 265 <= H <= 315 and C >= 0.12 and 0.45 <= L <= 0.75
