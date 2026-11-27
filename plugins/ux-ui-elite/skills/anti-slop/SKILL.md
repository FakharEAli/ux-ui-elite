---
name: anti-slop
description: >-
  Detect and remove AI-generated and template tells from interfaces: runs slop_scan.py on
  source (48 live rules from a catalogue of 147 tells, cluster signatures, a 0 to 100 Slop Index), checks the
  rendered page for DOM tells, explains why each reads as slop, and replaces it with what an
  elite designer would do. Also catches second-generation "premium" slop (glass pill navs,
  eyebrow pills, bento, Geist and Satoshi by default, fade-up and hover-scale everywhere).
  Use when the user says "does this look AI generated", "remove the AI slop", "make it look
  less generic", "it looks like a template", "deslop this", "why does this look cheap".
argument-hint: "[files, folder or url]"
allowed-tools: Read, Write, Edit, Glob, Grep, Bash
---

# Anti-slop: find the default, replace it with a decision

AI slop is not one ugly thing. It is the median of every template: the same purple gradient, the same three cards, the same sparkle emoji, the same "Unlock your potential". Each item alone can be a fine choice. Together, unchosen, they say nobody thought about this product. The cure is not a ban list. It is a decision with a reason for every visible choice. The ban list just finds where decisions are missing.

## Before you start

1. Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md` rule 8 and `${CLAUDE_PLUGIN_ROOT}/references/slop-catalogue.md` (147 tells in 11 groups, each with detection, why it reads as slop, and the elite alternative).
2. If the project has `ui-decisions.json`, read the waivers. A waived rule with a written reason is a decision, not slop.

## Method

1. **Scan the source.**
   `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" <files or folder> --md qa/slop.md --json > qa/slop.json`
   Read the Slop Index, the cluster signatures (classic SaaS template, dark AI tool, premium taste-slop, shadcn dashboard) and the top rules.
2. **Scan the render.** Source scans miss runtime classes and images. Run:
   `bash "${CLAUDE_PLUGIN_ROOT}/scripts/run.sh" page_audit.py <url or file> --out-dir qa/audit`
   and read the slop DOM signals (gradient text, backdrop blur, glow, emoji) and the restraint counts (families, sizes, weights, radii, shadows, text colours).
3. **Look.** Open the screenshots. Check the tells no script can see: stock 3D renders and AI imagery, generic flat illustration people, a layout that is the category default, a hero that shows no product, sameness between sections, copy that could sit on any rival's site.
4. **Run the restraint budget.** Per page: 3 or fewer radii, 3 or fewer shadows, 8 or fewer font sizes, 3 or fewer weights, 1 decorative element per viewport, accent area matching the chosen colour strategy.
5. **Run the swap test.** Could a rival's logo sit on this page with nothing else changing? If yes, the work lacks an idea. Send it back to `ux-ui-elite:art-direction`.
6. **Fix by replacing, not deleting.** For each finding, apply the elite alternative from the catalogue and tie it to the brief. Deleting the gradient and leaving a blank hero is not a fix. The fix is the real product, a real claim, an owned device.
7. **Record intended exceptions** in `ui-decisions.json` at the project root:
   `{"waivers": [{"rule": "glass-panel", "reason": "One sticky nav over a photo grid, tested for contrast"}]}`
   The scanner skips waived rules and lists them in its report.
8. **Re-scan** until the Slop Index is under 15 and no signature matches.

## Gate

- Slop Index under 15 (elite target), never over 35 for anything shown to a client.
- No cluster signature matched.
- Every waiver has a written reason.
- The swap test passes.

## Acceptance tests

- `slop_scan.py <target> --fail-at 15` exits 0.
- `qa/slop.md` exists with the before and after index.
- `page_audit.py` slop DOM signals: gradientText 0, emoji 0 or 1, backdrop 2 or fewer.

## Common mistakes

- Swapping one trend for the next (purple gradients out, glass and grain in).
- Treating the score as the verdict. A clean scan of a generic page is still generic. The swap test decides.
- Removing personality with the slop. Distinct is the goal, not beige.
- Banning a tool instead of a habit. Inter, Tailwind and shadcn are fine when set with intent.

## Output

- `qa/slop.md`, `qa/slop.json`, fixes in the code, `ui-decisions.json` waivers.

## References

- `${CLAUDE_PLUGIN_ROOT}/references/slop-catalogue.md`: the full catalogue with detection rules and alternatives (from R4).
- `${CLAUDE_PLUGIN_ROOT}/references/research/R4-skills-and-slop.md`: the survey of 33 local skills and 18 public sources behind it.
- `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/slop_scan.py" --rules`: every live rule with its weight.
