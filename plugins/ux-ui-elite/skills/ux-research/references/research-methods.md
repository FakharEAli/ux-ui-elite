# Research methods, sample sizes and pass bars

Source: R3 UX science research, section 9.

## 9. UX metrics and research methods

| Method or metric | Key numbers | How to run it | Tag |
|---|---|---|---|
| **SUS** | 10 items, 5 points each. Odd items: response − 1. Even items: 5 − response. Sum × 2.5 = 0–100. **Average 68** (about 500 studies). **A > 80.3** (top 10%), **F < 51** (bottom 15%). 74 is about the 70th percentile. | Give it after the test. n ≥ 12 for stable means. Report with a confidence interval. | V [MeasuringU](https://measuringu.com/sus/) |
| **UMUX-Lite** | 2 items, 7 points (capabilities meet requirements, easy to use). Reliability .82/.83. Raw scores run slightly below SUS (about 3.5 points) and can be regression-adjusted, but the adjustment underestimates at high usability (Lah et al. 2020). | Use for in-product pulse surveys. Commonly cited conversion: SUS ≈ 0.65 × UMUX-Lite + 22.9 (U). | L (Lewis, Utesch & Maher 2013, CHI) |
| **SEQ** | Single Ease Question, 7 points, asked after each task. **Average about 5.5** (5.3–5.6) across 400+ tasks and 10,000+ users. | Ask after each task. Tasks below 5.0 = problem tasks. | V [MeasuringU](https://measuringu.com/seq10/) |
| **Task success** | Binary completion. Benchmark average about **78%** completion across tasks (Sauro 2011). | Define the success criteria before the test. Report a binomial confidence interval (adjusted Wald). | L (MeasuringU) |
| **Time on task** | Skewed: report the **geometric mean** or median, successful attempts only. | Time from task start to success | L (Sauro & Lewis, *Quantifying the User Experience*) |
| **HEART** | Happiness, Engagement, Adoption, Retention, Task success. Use with **Goals → Signals → Metrics**. Not every category fits every product (for example, Engagement in enterprise tools). | Workshop for each feature: one goal, one signal, one metric for each relevant letter. | L [Rodden, Hutchinson & Fu 2010](https://research.google.com/pubs/archive/36299.pdf) |
| **5-second test** | Show the page for 5 s, then ask "What is this page for? What do you remember? Who is it for?" Grounded in the 50 ms judgment research (§1.1). | ≥ 20 participants online. Pass if ≥ 80% state the core purpose correctly (heuristic threshold). | L (method) / U (80% bar) |
| **First-click testing** | When the first click is correct, success is about **87%**. When it is wrong, about **46%** (Bailey & Wolfson). | Static screenshot plus task prompt. Record where people click and how long it takes. Pass if ≥ 80% click the correct region (heuristic). | L (Bailey et al., via Springer and practitioner sources) |
| **5-user rule** | Problems found = N[1 − (1 − L)^n], with L = 31%, so **5 users find about 84–85%** of problems. Applies to qualitative, iterative testing of *one* user group. Use 3–4 per group when there are 2 groups, 3 per group for 3 or more. **Quantitative studies need 20**, **card sorting 15**. | Run several small rounds rather than one big one. | V [NN/g](https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/) |
| **Limits of 5 users** | L varies widely by product and task. Rare, severe problems need more users. Benchmarks need confidence intervals (n ≥ 20, often 40+). Eye-tracking heatmaps need about 39 users (NN/g Pernice & Nielsen). | | L (Faulkner 2003; Sauro) / U (39) |
| **Heuristic evaluation severity** | 0 = not a problem. 1 = cosmetic. 2 = minor (low priority). 3 = major (high priority). 4 = catastrophe (fix before release). Factors: **frequency, impact, persistence**, with market impact assessed separately. 3 to 5 evaluators. | Each evaluator rates on their own, then the ratings are averaged. | V [NN/g](https://www.nngroup.com/articles/how-to-rate-the-severity-of-usability-problems/) |
| **Card sorting** | Open (users create the groups) or closed. About **15 participants** (NN/g; Tullis & Wood 2004 found 15–20 gives about 0.90 correlation). | Use a similarity matrix and dendrogram. | V (15, NN/g) / L |
| **Tree testing** | Text-only hierarchy, task-based. Measures success, directness, and first click. About 50+ participants is a typical guideline. Run after card sorting to validate the IA. | Treejack-style tool. Pass if task success ≥ about 70% and directness is high (heuristic). | L / U (thresholds) |

---

