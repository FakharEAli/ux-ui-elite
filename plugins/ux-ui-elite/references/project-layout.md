# UX UI Elite project layout and phase gates

A UX UI Elite project lives in one folder with a `.ux-ui-elite` marker file (it switches on the slop hook) and a `ui-project.json` state file.

```
<project>/
  .ux-ui-elite                      marker, empty
  ui-project.json                state: name, created (YYYY-MM-DD), phase, gates, decider, platforms
  brief/
    design-brief.md              from ui-intake (templates/design-brief.md)
    open-questions.md            questions nobody could answer yet
    taste-profile.md             likes, dislikes, references, anti-references, with reasons
  research/
    category-teardown.md         rivals and references, every claim with URL and V, L or U
    shots/                       screenshots at 375 and 1440, named <site>-<width>.png
    swipe-file.md                patterns worth stealing, with the reason each works
  ux/
    jobs-and-tasks.md            users, jobs, top tasks ranked
    sitemap.md                   IA, navigation model
    flows.md                     key flows with every state and error path
    wireframes/                  grey-box HTML, real copy, no styling
  direction/
    concept.md                   the idea in under eight words, the design principles
    routes/route-a/ ...          two or three complete directions
    decision.md                  which route, who decided, against which criteria
  system/
    tokens.css tokens.json       colour (palette.py), type (type_scale.py), space, radius, elevation, motion
    palette.md type.md           generated reports with contrast checks
    components.md                inventory with every state
  build/                         the real front-end code or the hi-fi HTML
  qa/
    audit/                       page_audit.py output and screenshots
    slop.json slop.md            slop_scan.py output
    crit/                        design-critic reports
    scorecard.md                 score.py output
```

## The phases and their gates

| Phase | Skill(s) | Gate (all must be true) |
|---|---|---|
| G1 Brief | ui-intake | Primary user, primary task, success metric, platform, brand assets, constraints and the decider are written. Open questions listed. The user said yes to the brief. |
| G2 Research | ux-research, elite-references | At least 5 rivals or analogues captured with screenshots at 375 and 1440. Category clichés listed (what everyone does). Two or three ownable gaps named. |
| G3 Architecture | ux-architecture, ux-psychology | Top tasks ranked. Sitemap and the 3 key flows exist with error, empty and edge states. Grey-box wireframes use real copy. A 5-second and first-click test plan exists. |
| G4 Direction | art-direction | Concept in under eight words that someone could disagree with. Three internal routes, one to three shown, each on real screens. Swap test passes. The decider chose against written criteria. |
| G5 System | typography-system, colour-system, layout-and-spacing, design-system-tokens, motion-and-interaction | Tokens exist and build. Every text and UI pair passes contrast.py. Type scale written. Spacing on a 4 px base. Radius, elevation and motion tokens defined. |
| G6 Build | build-interface, components-and-states, ux-writing, platform-patterns | Every key screen built with all states. Slop Index under 15. page_audit.py has no P0 and no P1. Copy passes the writing rules. |
| G7 Crit and ship | design-critique, ui-audit, accessibility-craft | Independent design-critic score of 9.0 or more with no open P0 or P1. Keyboard and screen reader passes recorded. The user approved. |

A failed gate stops the project. Fix it, re-run the check, then move on.

## ui-project.json

```json
{
  "name": "acme-billing",
  "created": "2026-11-21",
  "phase": "G3",
  "platforms": ["web-app", "responsive"],
  "decider": "Name, role",
  "gates": {"G1": "pass", "G2": "pass", "G3": "open"},
  "notes": ""
}
```
