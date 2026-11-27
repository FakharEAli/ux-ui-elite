# Direction method

## Registers

| Register | Surfaces | Earns | Rules lean |
|---|---|---|---|
| PERSUADE | Home, landing, pricing, campaign | Expression, a strong idea, proof | Brand-led, one leverage point per screen, honest persuasion |
| OPERATE | App screens, dashboards, settings, admin | Familiarity, density, speed | Conventions, states, keyboard, calm colour, no decorative motion |
| READ | Docs, articles, help, legal | Calm, a perfect measure, navigation | Typography first, 66ch, clear headings, search |
| EXPERIENCE | Launches, storytelling, portfolios, campaigns | Spectacle with a purpose | Motion and 3D allowed, still accessible and fast, content readable without effects |
| HYBRID | A product page with a live demo | Classify each section | Apply each section's rules |

## Scene sentence

Write who, where, when and in what state, and what they need in that moment.
- Weak: "Busy professionals who want efficiency."
- Strong: "A night-shift nurse checking the next medication round on a shared tablet under dim ward lighting, with gloves on."
The scene decides contrast (dim light, outdoor glare), target size (gloves, one hand), density (glance or study), type size, motion (calm), and whether dark mode helps.

## The obvious answer (write it first)

| Axis | Obvious answer for this brief | Our route |
|---|---|---|
| Hero form | centred headline, two buttons, product shot below | |
| Navigation form | logo left, links centre, button right | |
| Macrostructure | hero, logos, three features, testimonials, pricing, FAQ, CTA | |
| Palette strategy | white with indigo accent, or near-black with violet glow | |
| Type voice | Inter or Geist, bold headline | |
| Imagery | stock or 3D render, gradient blobs | |
| Motion | fade-up on scroll, hover-scale cards | |

Each route must differ on at least three axes for a reason tied to the concept.

## The axes for routes

- Colour commitment: restrained (neutral plus one accent, accent under about 10 percent of area), committed (brand colour carries large areas), drenched (one hue everywhere, tints and shades), full palette (several hues with roles).
- Type voice: quiet to loud, classic to new, humanist to geometric, serif-led to sans-led.
- Density: dense to airy.
- Surface: flat to tactile (texture, materials, depth).
- Motion: static to kinetic.
- Imagery: product-led, photography-led, illustration-led, type-only, data-led.

Any two routes vary on at least two axes.

## Owned devices (ideas that are not effects)

- A typographic move: oversized numerals for a data product, a serif italic for every human quote, headlines set in the product's own UI font at display size.
- A colour use: the brand colour only ever marks "your" data, everything else neutral.
- A graphic device drawn from the subject: a ruler grid for a construction tool, a ledger line for accounting, a route line for logistics.
- A data device: a signature chart form, a status language.
- An interaction signature: a particular spring, a progress gesture, a sound.

Each device gets one sentence linking it to the concept.

## Route template (direction/routes/route-x/README.md)

```
Route X: <name>
Concept: <under eight words>
Principles: <three to five, each with its cost>
Register map: <surface: register>
Axes: colour <>, type <>, density <>, surface <>, motion <>, imagery <>
Differs from obvious on: <axes>
Owned devices: <one to three, with reasons>
Tokens: <link to tokens and type files>
Screens: <files at 375 and 1440, including the hard state>
Tests: swap <pass/fail>, no-logo <pass/fail>, slop index <n>, squint <leverage point>
Risks: <what might fail and how we would test it>
```

## Presenting

1. Restate the objective and the decision criteria.
2. For each route: the concept, two or three real screens, the hard state, the owned devices, the test results.
3. Show the obvious answer too, so the decider sees what was avoided.
4. Recommend one route against the criteria and say what to keep from the others.
5. Record the decision, who made it and why in `direction/decision.md`.
