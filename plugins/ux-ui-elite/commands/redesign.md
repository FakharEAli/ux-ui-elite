---
description: "Redesign an existing interface: audit first, keep what works, then direction, system and rebuild to the elite bar"
argument-hint: "<url or repo path> [scope: page|flow|product]"
---

Redesign: $ARGUMENTS

1. Audit first. Dispatch `ux-ui-elite:ui-auditor` on the current interface to get the baseline score, findings and the "what to protect" list. Save the baseline screenshots, they are the before state.
2. Dispatch `ux-ui-elite:ui-director` with the audit, the scope and the protect list. The director runs a short intake (only what the audit could not answer), then G2 to G7. Equity on the protect list is kept unless the user agrees to change it.
3. Rebuild with `ux-ui-elite:ui-designer` on the existing stack. Change the data, not only the look: test with real worst-case content.
4. Finish with an independent crit and a re-audit with the same scripts and widths, so the before and after scores are comparable. Show both, side by side.
5. Drafts only. No deploy, no push, no merge without the user's yes.
