# Audit report structure

## Sections, in this order

1. **Cover**: surface, URL, date, auditor, the screens covered, widths tested, the context used (users, primary task, goal) with any `[ASSUMPTION]` markers.
2. **Verdict**: score, band, two sentences, the 30k question answered, caps that applied.
3. **Scorecard**: the 12 dimensions from `score.py` with evidence and top fix.
4. **Top ten changes**: ranked by impact over effort. Each with before, after, why, effort.
5. **Quick wins**: changes under a day.
6. **What to protect**: equity that works and must survive any redesign.
7. **Findings**: the full table, grouped by severity.
8. **Screens**: annotated screenshots at 375 and 1440.
9. **Measurements**: page_audit snapshots, slop index and signatures, contrast failures, Core Web Vitals.
10. **Method and limits**: what was tested, what was not (logged-in areas, real users, assistive tech), and the confidence of each part.

## Finding row

| Field | Example |
|---|---|
| ID | F-07 |
| Severity | P1 |
| Dimension | Accessibility |
| Screen and width | Checkout, 375 |
| Finding | Card number field has no visible label, placeholder only |
| Evidence | `qa/audit/pages/checkout/shots/375-full.png`, selector `#card`, page_audit forms finding |
| Why it matters | WCAG 1.3.1 and 3.3.2. The hint vanishes on input. Baymard and NN/g show placeholder-as-label raises errors |
| Fix | Add `<label for="card">Card number</label>` above the field. Move the format hint below the label |
| Effort | S |

## Severity

- **P0**: blocks a core task, a legal or safety risk, broken on mobile, data loss. Caps the score at 5.0.
- **P1**: hurts many users or the main metric: contrast failures on text, missing labels, no focus, confusing primary flow, misleading pricing.
- **P2**: polish and consistency: off-scale spacing, too many sizes, weak empty states, generic copy.
- **P3**: nits: one-off radius, a widow, an icon a pixel off.

## Tone

Exact and specific. Each finding is a fact plus a fix. Praise is specific too, so the team knows what to keep. No sarcasm. Brutal means unsoftened, not unkind.
