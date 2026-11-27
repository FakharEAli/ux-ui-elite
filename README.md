# UX UI Elite

A full UX and UI design studio as one Claude Code plugin: 19 skills, 11 agents, 7 commands and measuring scripts that design, build, audit and critique interfaces against a very high bar. It measures instead of guessing, refuses deceptive patterns and invented proof, and has an anti-slop gate that catches template and AI-default design.

## What it is built on

- **29 UI/UX video lessons**, transcribed and merged into rules, with how many videos agree on each and where they disagree.
- **33 elite studios and in-house teams** (Locomotive, Immersive Garden, Work and Co, Lusion, Linear, Stripe, Vercel, GOV.UK and more), 14 case studies, and 45 elite versus 45 amateur signals, every claim with a URL and a confidence tag.
- **The science**: perception and decision research, Nielsen and Norman, Baymard and NN/g numbers, WCAG 2.2 and APCA, Core Web Vitals, deceptive pattern law, and a 97-check audit list. Popular claims that do not replicate (Miller's 7 plus or minus 2, the Zeigarnik memory effect, universal choice overload) are excluded on purpose.
- **A survey of 33 design skills and 18 public rule sets**, producing a catalogue of 147 AI-slop tells, including second-generation "premium" slop (glass pill navs, eyebrow pills, fade-up everything, trend fonts by default).

The research is in `research/` and inside the plugin at `plugins/ux-ui-elite/references/research/`.

## Install

```bash
claude plugin marketplace add https://github.com/FakharEAli/ux-ui-elite.git
```

```bash
claude plugin install ux-ui-elite@ux-ui-elite
```

The page auditor needs Playwright with Chromium (about 150 MB, installed into `~/.cache/ux-ui-elite/venv`). After installing the plugin, run once:

```bash
bash ~/.claude/plugins/marketplaces/ux-ui-elite/plugins/ux-ui-elite/scripts/setup_env.sh
```

Requirements: Claude Code, Python 3.10 or newer. Optional: [agent-browser](https://github.com/vercel-labs/agent-browser) for keyboard and flow checks.

## Commands

| Command | What it does |
|---|---|
| `/ux-ui-elite:new-project <what, for whom>` | The whole studio, brief to ship, through gates G1 to G7 |
| `/ux-ui-elite:brief <what>` | Only the qualifying questions and the design brief |
| `/ux-ui-elite:audit <url or path>` | Measured audit, 12-dimension score with hard caps, HTML report |
| `/ux-ui-elite:critique <target>` | Independent, brutal crit with ranked Before, After, Why fixes |
| `/ux-ui-elite:slop-check <files or url>` | Slop Index 0 to 100, cluster signatures, the elite fix for each tell |
| `/ux-ui-elite:design-system <brand hex or repo>` | OKLCH colour, fluid type, space, radius, motion tokens, contrast-checked |
| `/ux-ui-elite:redesign <url or repo>` | Audit, protect what works, redirect, rebuild, re-audit |

Or just ask in plain words ("audit this site", "design a dashboard for...", "does this look AI generated?") and the right skill loads.

## The team

| Agent | Role |
|---|---|
| ui-director | Runs the project, asks the user, dispatches specialists, enforces gates |
| ux-researcher | Rivals, analogues, cliché list, positioning map, test plans |
| ux-architect | Tasks, IA, flows with every state, wireframes, decision design |
| art-director | Registers, scene, concept, obvious-answer check, routes, swap tests |
| design-system-engineer | Tokens (DTCG, CSS, framework theme), components, governance |
| motion-designer | Motion tokens, frequency rules, reduced motion |
| ux-writer | Voice chart, copy deck, errors, empty states, no invented proof |
| ui-designer | Builds production screens in code with a verify loop |
| accessibility-auditor | WCAG 2.2 AA automated and manual passes |
| ui-auditor | Audits existing products with a scored, evidence-backed report |
| design-critic | Independent crit, never the maker, pass at 9.0 |

## Skills

ui-intake, ux-research, elite-references, ux-architecture, ux-psychology, art-direction, typography-system, colour-system, layout-and-spacing, components-and-states, motion-and-interaction, ux-writing, accessibility-craft, design-system-tokens, build-interface, platform-patterns, anti-slop, ui-audit, design-critique.

## Scripts

| Script | Purpose |
|---|---|
| `page_audit.py` | Renders a URL or file at 375, 768, 1440. Measures type, WCAG and APCA contrast, spacing grid, radii, shadows, target sizes, semantics, focus visibility, form labels, placeholder contrast, autocomplete, overflow, LCP, CLS and slop DOM signals |
| `slop_scan.py` | 48 live rules from the 147-tell catalogue, cluster signatures, waivers with reasons, Slop Index 0 to 100 |
| `palette.py` | OKLCH 12-step scales from a brand colour, tinted neutrals, light and dark roles, contrast-checked, DTCG and CSS output |
| `contrast.py` | WCAG 2.2 and APCA checks for pairs or a tokens file |
| `type_scale.py` | Fluid modular type scale with leading, tracking and measure |
| `score.py` | The 12-dimension rubric with hard caps and bands |
| `slop_hook.py` | Optional hook: scans front-end files written inside a project that has a `.ux-ui-elite` marker |

## House rules (short version)

Ask before assuming. Drafts only, never deploys or sends. No invented proof (testimonials, logos, stats). No deceptive patterns. No AI-generated imagery. Real content, no lorem ipsum. WCAG 2.2 AA is the floor. Slop Index under 15 for anything shown. An independent crit, not a self-score, decides if work ships. Full rules: `plugins/ux-ui-elite/references/house-rules.md`.

To keep your own clients out of examples and test data, list their names one per line in `~/.claude/ux-ui-elite/banned-names.txt`. The plugin reads that file and never publishes it.

## Honest status

What is tested:
- Every script runs and is checked against fixtures, eight brand hues for the palette, and live pages.
- The audit path was run end to end on a real public site, and the 25 problems it found in the plugin were fixed.
- The slop detector was checked against five elite sites (`tests/results/calibration.txt`).

What is not proven yet:
- The full design-and-build flow (brief to crit with all 11 agents) has not yet been run on a real project.
- The slop detector is a smell detector, not a verdict. It has known false positives (for example focus styles defined on a parent element). Rule weights are not yet calibrated on a large labelled set of AI-made and studio-made pages.
- The scoring rubric has not been checked against senior human designers for agreement.
- Screen reader, real-device and real-user tests are planned by the plugin but need a person to run them.

Contributions that close these gaps are very welcome, especially labelled pages for calibrating the slop rules.

## Calibration snapshot

| Page | Slop Index | Notes |
|---|---|---|
| sloppy TSX fixture | 100 | classic SaaS template and dark AI tool signatures |
| sloppy HTML fixture | 81 | dark AI tool signature |
| clean fixture | 0 | |
| gov.uk | 5 | one mild false positive |
| linear.app | 7 | a few marketing words |
| rauno.me | 15 | real zoom lock, backdrop blur |
| stripe.com | 23 | em dashes and marketing words in copy |
| vercel.com | 70 | real tells plus focus-rule false positives |

## Credits

The craft rules draw on public work by Vercel (Web Interface Guidelines), Rauno Freiberg, Emil Kowalski, GOV.UK, IBM Carbon, Shopify Polaris, Radix, Stripe, Linear, Nielsen Norman Group, Baymard Institute and the W3C, and on ideas from open design skills surveyed in `research/R4-skills-and-slop.md`, each credited there. Video lessons are summarised, not redistributed.

## License

MIT. See `LICENSE`.
