# Crit method

How elite teams critique, present and polish. Source: R2 section 4, every claim with a URL and a V, L or U tag.

## The UX UI Elite crit rules

- Objective first: who is it for, what must it make them do, what feedback is wanted and not wanted.
- Clarifying questions before opinions.
- Every comment ties to the objective, the user or the rubric. No taste-only notes.
- Use I like (protect it), I wish (change it), What if (explore it).
- At most two topics per hour in a live crit. A timer and a note-taker.
- The maker does not score their own work. The design-critic agent does, in a fresh context.

## 4. Process: how elite teams work

### 4a. Discovery and research
- **Start from user needs and data.** GDS: "Do research, analyse data, talk to users. Don't make assumptions." (V)
- **Identify the few use cases that drive the KPIs**, then cut everything else. (Work & Co, V)
- **Contextual research**: photos of merchants' desks and work environments (Polaris, L). GDS: "Are they in a library? On a phone?" (V)
- **Audit what exists.** Print every flow and lay them side by side (Airbnb, V). Check every colour pair against WCAG (Stripe, V).
- **Quantitative plus emotional research at scale**: eye tracking, preference tests and usability tests, measuring attributes like "energetic" as well as task speed (M3, V).

### 4b. Information architecture and wireframes
- Design the **global chrome first** (Linear's inverted L) and treat views as types to test one by one (V).
- **Start with one thing per page** for transactional forms aimed at the general public. Merge only when research supports it (V).
- Design **mobile and desktop in parallel** to find solutions that scale (Work & Co, V).

### 4c. Exploration
- **Volume**: complete sets of screens per day, "hundreds of screens" (Linear, V).
- **Explore extremes, then subtract** (Polaris, L).
- **"This / not this" boards**, with references from outside software (Polaris, L).
- **Prototype motion early** so stakeholders can feel it (Locomotive, L).
- Run **two designers in parallel on different parts** to speed decisions (Linear, V).

### 4d. Critique rituals (Figma, V: https://www.figma.com/blog/design-critiques-at-figma/)
- Goals of crit: unblock and generate ideas, **raise quality**, keep things consistent, share context. Crits are **not** for roadmap decisions.
- Six formats:
  1. **Standard**: about 10-15 min of context with a slide on "the feedback I am looking for / NOT looking for", then 2-5 min of clarifying questions, then 10+ min of feedback, then thanks and follow-ups.
  2. **Jams and workshops** (Crazy 8s: 8 ideas in 8 minutes).
  3. **Pair design** (2-3 people).
  4. **Silent crit** (comments in the file).
  5. **Paper print-out crit**.
  6. **FYI crit**.
- Feedback modes: **Round-the-room** (about 2 minutes each, inclusive) and **Popcorn** (free-form, which can reward the loudest voice).
- Tips: at most 2 topics per hour, a timer, a note-taker, match the format to the problem.
- Other known frameworks (U, check before quoting):
  - *Discussing Design* (Adam Connor and Aaron Irizarry): feedback ties to objectives, asks "what is the objective, does this element serve it, why or why not".
  - Liz Lerman's Critical Response Process: statements of meaning, artist's questions, neutral questions, opinions with permission.
  - Pixar's Braintrust: notes without authority to mandate.
  - "I like / I wish / What if".
  - The Nielsen Norman Group 10 usability heuristics for heuristic evaluation.

### 4e. QA and polish passes
- **Stress-test by environment, appearance and hierarchy** before building (Linear, V).
- **Feature flag, company-wide dogfooding, private beta, percentage rollout** (Linear, V).
- **Daily design-engineering pairing** (Linear afternoons, V).
- Run the **checklist pass** against written rules (Vercel guidelines, V): focus, hit targets, states, motion, typography details.
- Check on macOS with "Show scroll bars: Always" to see Windows-like overflow, and zoom to 50% to simulate ultra-wide (Vercel, V).
- A **perception study before launch**, aimed at understanding rather than approval (Polaris, L).

### 4f. Design system governance
- A **coverage dashboard, lint rules and migration tools** before any big change. Polaris reached about 90% mainline coverage, and a library update then changed 86% of the admin automatically (L).
- **Open contribution with named maintainers; every issue gets a response** (Carbon, V). GDS opened its Design System to contributions (V).
- Components declare their required and optional elements. **Dividers belong to the component** (Airbnb, V).
- **Few generator inputs rather than many hand-set tokens**: 98 variables became 3 (Linear, V).
- "Consistent, not uniform": patterns are shared along with why they are used, and can change (GDS, V).
- Document while building, not after (Airbnb's lesson, V).

### 4g. Presenting work
- Present the **objective and the feedback wanted** first (Figma, V).
- Show a **north-star concept** (the "concept car") plus how real it can get (Linear, V).
- Show **before, concept and after** side by side (Linear's post does exactly this, V).
- Agencies present outcomes as **3-4 numbers with a short "3 big takeaways" narrative** (Work & Co format, V).
- Show realistic data and states, not a hero shot (inferred from Polaris and Vercel, U).

---

## 5. Award jury criteria

### 5a. Awwwards (V: https://www.awwwards.com/about-evaluation/)

| Criterion | Weight |
|---|---|
| Design | **40%** |
| Usability | **30%** |
| Creativity | **20%** |
| Content | **10%** |

- At least **18 jurors** per site. The **3 scores furthest from the average are dropped**. Voting lasts 5 days.
- Honorable Mention at **6.5 or above**. SOTD goes to the highest scores, and a strong jury score plus at least 10 PRO-user votes can win early.
- SOTD winners go to the developer jury, and **a score above 7 earns the Developer Award**.
- The 8 highest-scoring sites each month are nominated for SOTM; the jury reviews them again, with user votes weighted. SOTM winners are nominated for SOTY.
- **Developer Award sub-criteria** (from a published score breakdown, L: https://maralles.com/technology/developer-award-on-awwwards-for-pyvovarovs-website/): Semantics/SEO, Animations/Transitions, Accessibility, WPO (performance), Responsive design, Markup/Meta. Weights not published. Awwwards' own page describes the award as recognising quality code that works across modern browsers and devices (https://www.awwwards.com/developer-award/ V).

### 5b. CSS Design Awards (CSSDA)
- Three criteria, each scored 0-10: **UI Design, UX Design, Innovation (INN)**. The judge's score is the **average of the three with equal weight**. For example, a judge scoring UI 8, UX 8.2 and INN 7.7 gives 7.97. This was checked on the live homepage (https://www.cssdesignawards.com/ V).
- UI covers layout, composition, colour, style and consistency. UX covers navigation, interaction logic, performance, readability and responsiveness. INN covers creative animation, fresh ideas and technical novelty. (https://tilda.education/en/winning-design-award L; https://www.iasoglobal.com/en/stories/... L)
- Awards: Website of the Day, Special Kudos, Website of the Month, Website of the Year (with Best-in-Class). Public votes run alongside (UX and INN public awards, V homepage). WOTD is reportedly around a score of 8.0 (L).

### 5c. Webby Awards, Websites and Mobile Sites (V: https://www.webbyawards.com/judging-criteria/)
Seven criteria. **No weights are published**; judges give an overall score informed by all seven.

| Criterion | What judges look for (condensed) |
|---|---|
| Content | Engaging, relevant, made for the web; "takes a stand", has a voice |
| Structure and Navigation | Consistent, intuitive, transparent; users can form a mental model |
| Visual Design | High quality and suited to the audience; **improves inclusion** for people with disabilities; "doesn't have to be cutting edge or trendy" |
| Functionality | Loads fast, works on any platform or browser, considers bandwidth and access needs; "technology invisible" |
| Interactivity | Lets users give and receive, not just click; now includes how AI or ML is used |
| Innovation | Truly new rather than iterative; AI must solve real problems "with integrity" |
| Overall Experience | The intangibles: do people come back, bookmark, share? |

### 5d. Others (summary)
- **FWA**: daily FOTD, then FOTM, then FOTY, plus People's Choice. The criteria are commonly cited as design, creativity, innovation, content and UX, with **no public weights** (L, lynxflow survey).
- **Cannes Lions Digital Craft**: a jury rewards "technological artistry". The 2025 jury president praised a solution that "balanced functionality and design with exceptional craft" (V, Cannes 2025 release). Weights not published.
- **D&AD Pencils, Red Dot, iF, Fast Company Innovation by Design**: jury-based on craft, innovation and relevance. No numeric weights found this session (U). Work & Co cites Fast Company IxD wins (V, Accenture release).

### 5e. What the criteria mean for the skills
- Awwwards weights Design plus Usability at 70%. Creativity alone does not win.
- Webby and Cannes now explicitly reward **accessibility and inclusion**. The 2025 Digital Craft Grand Prix was an accessibility project.
- Performance appears in all of them: Awwwards WPO, CSSDA UX, Webby Functionality.
- An audit skill can copy the scoring method: **score Design /10 (40%), Usability /10 (30%), Creativity /10 (20%), Content /10 (10%)**; use Honorable Mention (6.5) as the "competent" bar and about 8 as the "elite" bar; add a separate developer pass (semantics, motion, accessibility, performance, responsive, markup) that must exceed 7.

---

