# Deceptive patterns: refuse and replace

Source: R3 UX science research, section 8.

## 8. Ethics: deceptive patterns and ethical persuasion

### 8.1 Taxonomies

- **Brignull (deceptive.design) types.** V [deceptive.design/types](https://www.deceptive.design/types)

| Type | Definition |
|---|---|
| Sneaking | Key information hidden or delayed to pull users into a transaction |
| Forced action | An unwanted extra step required to do what the user intended |
| Hard to cancel | Easy to sign up, hard to leave |
| Preselection | A default chosen in advance to steer the decision |
| Obstruction | Barriers to finishing a task or reaching information |
| Hidden subscription | Enrolment in recurring payments without clear disclosure or consent |
| Hidden costs | Fees that appear at checkout after a low headline price |
| Trick wording | Confusing language that makes users act against their intent |
| Visual interference | Information hidden or disguised where users expect clarity |
| Fake social proof | Invented reviews, testimonials, or activity |
| Fake urgency | A false time limit |
| Nagging | Repeated interruptions pushing an action |
| Fake scarcity | A false claim of limited supply or popularity |
| Disguised ads | Ads styled as interface elements or content |
| Confirmshaming | Guilt used to push an option |
| Comparison prevention | Pricing made hard to compare |
| Addictive design | Exploiting psychological vulnerabilities to drive compulsive use |
| Currency confusion | Real money converted into virtual currency to obscure spend |

- **Mathur et al. 2019**: crawled ~53K product pages on ~11K shopping sites. Found **1,818** dark pattern instances: **15 types, 7 categories**, **183** sites with outright deceptive practices, **22** third parties selling dark patterns "as a turnkey solution." Their categories: sneaking, urgency, misdirection, social proof, scarcity, obstruction, forced action. V [ACM HCI](https://consensus.app/papers/details/w:254d1abd-a59c-4037-afe7-1f77246ba3ce/)
- **Mathur, Kshirsagar & Mayer 2021** ("What makes a dark pattern... dark?", CHI): attributes are asymmetric, covert, deceptive, information-hiding, restrictive, and disparate treatment. L

### 8.2 Law and enforcement

| Instrument | What it says | Tag |
|---|---|---|
| **EU Digital Services Act, Art. 25(1)** | Online platforms "shall not design, organise or operate their online interfaces in a way that deceives or manipulates" users, or that "materially distorts or impairs" free and informed decisions. Art. 25(3) guidance targets: (a) giving more prominence to certain choices, (b) repeatedly asking for a choice already made, (c) making cancelling harder than subscribing. Recital 67 adds non-neutral presentation of choices and making cancellation "significantly more cumbersome than signing up." Art. 25(2) carves out practices already covered by the UCPD and GDPR. | V [EUR-Lex 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065/oj/eng) |
| **FTC v. Amazon (Prime)** | Settled Sept 2025 for **$2.5 B**: a $1 B civil penalty and $1.5 B in refunds to about 35 M customers. The complaint alleged dark patterns in enrolment and a cancellation flow nicknamed "Iliad." Charged under the FTC Act and ROSCA. Amazon must offer a clear decline option and a simple cancellation. | L (Fortune, Jurist, Sept 2025) |
| **FTC v. Epic Games** | **$245 M** in refunds (finalized March 2023) for dark patterns that caused unwanted in-game purchases, part of $520 M total with a $275 M COPPA penalty. The order bans charging through dark patterns or without affirmative consent. | L (FTC press releases via search; PBS) |
| FTC staff report "Bringing Dark Patterns to Light" (Sept 2022) | US enforcement framing | L |
| FTC "Click-to-Cancel" rule (2024) | Reportedly vacated by the 8th Circuit in July 2025. ROSCA still applies. Verify the current status before citing. | U |

### 8.3 Plugin behaviour

1. **Flag and refuse to generate** any pattern in the 18 Brignull types, the Mathur categories, or DSA Art. 25(3). Examples:
   - a pre-ticked marketing consent box
   - a countdown timer that resets
   - "No thanks, I hate saving money" (confirmshaming)
   - cancellation that takes more steps than sign-up
   - fees revealed only at the last step
   - fake "12 people are viewing this"
   - a "Reject" button lower in hierarchy than "Accept" on consent prompts
2. **Symmetry test:** count the clicks to subscribe vs cancel, and to accept vs reject. They must be equal, with equal visual prominence.
3. **Ethical persuasion is allowed when it is true, user-aligned, and reversible:**
   - real social proof
   - honest scarcity (real stock levels)
   - progress indicators
   - smart defaults that serve the user
   - reminders the user opted into
4. **Fogg Behavior Model:** **B = MAP**. Behavior happens when Motivation, Ability, and a Prompt come together at the same time. If a behavior doesn't happen, at least one is missing. Ethical use: raise *Ability* (simplify) and time *Prompts* to the user's own goals. Don't manufacture motivation through fear or shame. V [behaviormodel.org](https://behaviormodel.org/)
5. **Hooked model** (Eyal 2014): trigger → action → variable reward → investment. Critique: variable-reward loops match "addictive design" and attention-extraction concerns, and the model optimizes habit formation, not user benefit. Eyal's own "manipulation matrix" asks whether the maker would use the product and whether it materially improves users' lives. The plugin should refuse variable-reward loops aimed at compulsive use, especially for minors. L (Eyal *Hooked*, 2014; deceptive.design "addictive design")

---

