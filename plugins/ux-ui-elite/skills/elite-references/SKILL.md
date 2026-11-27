---
name: elite-references
description: >-
  The taste library: the world's elite UI and product design studios and in-house teams,
  their case studies, what makes their work elite, award jury criteria, and how to study a
  reference without copying it. Use when the user asks "who are the best UI agencies",
  "show me elite examples", "what does top-tier UI look like", "how would Linear or Work and
  Co do this", "calibrate my taste", or when another skill needs a quality benchmark. Not for
  researching a specific client's rivals (use ux-research).
argument-hint: "[question, studio, or the surface you want benchmarks for]"
allowed-tools: Read, Glob, Grep, WebSearch, WebFetch, Bash
---

# Elite references: calibrate taste against the best

You cannot make top 0.1 percent work if you do not know what it looks like up close. This skill holds the studied evidence: 33 ranked studios and teams, 14 deep case studies, 45 elite signals, 45 amateur signals, and the jury criteria used by Awwwards, CSSDA and the Webbys. Use it to set the bar for a project and to explain why a design is or is not at that bar.

## Before you start

Read `${CLAUDE_PLUGIN_ROOT}/references/house-rules.md`. The full research is in `${CLAUDE_PLUGIN_ROOT}/references/research/R2-agencies-case-studies.md`. Every claim there has a URL and a V, L or U tag. Quote the tag when you use a claim.

## Method

1. **Match the surface to the right benchmark.** Use `references/benchmark-map.md`:
   - Product UI, SaaS, dense tools: Linear, Stripe Dashboard, Vercel (Geist and the Web Interface Guidelines), Raycast, Figma, Things.
   - Public services and forms: GOV.UK Design System, "one thing per page".
   - Design systems: Carbon (2x grid, 8 px unit), Polaris (subtraction, coverage tooling), Airbnb DLS, Material 3 Expressive (research-backed).
   - Marketing and brand-led sites: Locomotive, Immersive Garden, Lusion, Resn, abeto, Obys, Work and Co, Instrument.
   - Interaction craft: Rauno Freiberg ("Invisible Details"), Emil Kowalski (animation rules), Paco Coursey.
2. **Pull the lessons, not the look.** For each benchmark, state the transferable principle (for example: Linear reduced 98 hand-set colour variables to 3 inputs in LCH, so themes stay coherent). Never recommend copying a layout, a typeface pairing or a signature motion.
3. **Set the bar.** For the current project write three to five "elite bar" statements in `direction/elite-bar.md`, each tied to a benchmark and measurable on a screen (for example: navigation rows 32 px with 14 px text, like Linear's density raise, because our users are power users).
4. **Explain gaps.** When asked why a UI is not elite, compare it signal by signal with `references/elite-vs-amateur.md` and name the exact signals present and missing.
5. **Studying a live reference.** Open it with `agent-browser --session refs open <url>`, take a snapshot, look at hover, focus and empty states, resize to 375. Run `page_audit.py` on it to read its real type scale, spacing grid and contrast. Close the session.
6. **Award criteria** for marketing work: Awwwards scores Design 40, Usability 30, Creativity 20, Content 10. CSSDA scores UI, UX and Innovation equally. Use them as a secondary lens, never above usability and accessibility.

## Acceptance tests

- Every benchmark you cite has a URL and a tag from R2.
- `direction/elite-bar.md` statements are measurable on a screen.
- No recommendation says "make it look like X". Each says which principle to apply.

## Common mistakes

- Benchmarking a B2B dashboard against an award-winning WebGL portfolio. Match the surface.
- Treating award sites as usability models. Many win on spectacle and fail accessibility.
- Copying the visible style of Linear (dark, Inter, subtle gradients). That is now its own cliché. Copy its process: few inputs, perceptual colour, density for power users, polish through daily design-engineering pairing.

## Output

- Answers in chat, or `direction/elite-bar.md` inside a project.

## References

- `references/benchmark-map.md`: which benchmark for which surface, with the key lesson each.
- `references/elite-vs-amateur.md`: the 45 elite and 45 amateur signals and the top 20 for audits.
- `${CLAUDE_PLUGIN_ROOT}/references/research/R2-agencies-case-studies.md`: ranked studios, case studies, process, jury criteria, all sourced.
