# Unit 4: Discussion, Limitations, Conclusion & Impact Statement

Distilled from Glasman-Deal, *Science Research Writing* (2010), Unit 4 (pp. 154–196), adapted for ICML Discussion, Limitations, Conclusion, and mandatory Impact Statement sections.

> **When to draft**: **Stage 4 — once main empirical/theoretical findings stabilize**. Mirrors the Introduction in reverse (narrow → broad) and helps the reader exit the paper with clear takeaways.

---

## 1. Glasman-Deal's 4-Component Discussion/Conclusion Model (ICML-Adapted)

*"Saying what your results **are** is the central function of the Results section; talking about what they **mean** is the central function of the Discussion"* (p. 175).

| Component | Core Moves (Glasman-Deal) | ICML Adaptation & Concrete Content |
| :--- | :--- | :--- |
| **1. Revisit & Summarize ("Echo")** | • Revisit the most significant aspect of your paper (gap solved, method, or key findings)<br>• Summarize overarching findings briefly | **The Echo Principle (pp. 171, 187)**: Intentionally reuse the exact key terminology from your Introduction/Method/Results so readers immediately connect answers back to your original questions. **Do not add brand-new experimental results or unmentioned methodological details here!** |
| **2. Mapping onto the Research Landscape** | • Locate your paper explicitly on the field's research map relative to key prior works introduced earlier | Show how your findings *extend*, *unify*, *confirm*, *challenge*, or *refute* the specific paradigms set up in Intro/Related Work (avoid introducing dozens of brand-new citations for the first time here, p. 174). |
| **3. Achievements & Refined Implications** | • State concrete contributions/achievements clearly (do not be shy!)<br>• Refine underlying mechanisms and broader implications | Go beyond rephrasing Table 1: explain *why* the mechanism works conceptually and what practitioners/theorists can reliably take away. Qualify novelty claims responsibly with **`to our knowledge`** after thorough literature checks (p. 177). |
| **4. Scope & Forward-Looking Future Work** | • Frame boundaries concisely as exciting directions for future research (NOT self-flagellation!)<br>• Highlight broader applicability and inspiration for the community | **Anti-Defensive Rule (Glasman-Deal pp. 178, 191–192)**: Never spend half a page apologizing for weaknesses! Express any necessary limitation **briefly**, place a **positive strength right next to it in the same sentence**, and pivot via `therefore` into an exciting future direction (`future work should...`) that *raises* the paper's stature as a launchpad for the community. |

### `future work should` vs. `future work will` (pp. 87, 192)
- **`Future work should...`** / **`It would be valuable to...`**: Invites the research community to build on your paper (generates follow-up citations and continuity!).
- **`Future work will...`** / **`We are currently extending...`**: Announces your own active next project ("hands off!"). Choose intentionally!

---

## 2. Grammar & Writing Skills: Modal Verbs Master Reference (pp. 158–167)

Modal verbs calibrate the **truth value** and **epistemic risk** of scientific claims. Two rules trip up even advanced writers:

### Critical Rule A: The `must` Paradox (p. 158)
- **No modal** = direct empirical/mathematical proof (*"The accuracy drop **was** caused by label noise."* — you proved it via ablation).
- **`must` / `must have`** = **virtual certainty by inference, NOT direct proof** (*"The accuracy drop **must have been** caused by label noise."* — you strongly deduce it, because you didn't directly measure it! Nobody looks at a clock and says *"It must be 10:00"*).
- **`may` / `might` / `could`** = genuine possibility (*"may have been caused by"* — one plausible explanation among others).

### Critical Rule B: Meaning Shifts in Negative & Past Forms (pp. 161–166)

| Meaning Category | Present (+) | Present (−) | Past (+) | Past (−) | Critical Traps |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Ability / Capability** | `can` | `cannot` | `could` (general)<br>`could have` (unrealized) | `could not`<br>`could not have` | Use **`was/were able to`** (not `could`) for a *specific* past success (*"The solver was able to converge in 50 steps"*). For future/other tenses, switch to `be able to` / `be capable of`. |
| **2. Possibility / Options** | `may`, `might`, `could`, `can` | `may not`, `might not` *(NOT `cannot`/`could not`!)* | `may have`, `might have`, `could have` *(NOT `can have`!)* | `may not have`, `might not have` | `might` is slightly weaker than `may`; add `well` (`may well`) to strengthen. **`cannot` does NOT mean "possibly not" — it means IMPOSSIBLE!** |
| **3. Probability / Expectation** | `should`, `ought to` | `should not`, `ought not to` | `should have`, `ought to have` | `should not have`, `ought not to have` | Watch ambiguity between *expectation* (*"The bound should hold for large $n$"*) and *advice* (*"Parameters should be normalized"*). `ought to` is rarer in ML papers. |
| **4. Virtual Certainty** | `must`, `have to` | **`cannot`**, **`could not`** *(NOT `must not`!)* | `must have` | `cannot have`, `could not have` | **`must not` means PROHIBITED, never "certainly not"!** Use `cannot` / `cannot have` for virtual certainty that something is false. |
| **5. Advice / Recommendation** | `should`, `ought to` | `should not` | `should have` *(didn't happen!)* | `should not have` *(did happen!)* | `should have` criticizes an omission; `should not have` criticizes an action taken. |
| **6. Necessity / Obligation** | `must`, `need to`, `have to` | `need not`, `do not need to`, `do not have to` | `needed to`, `had to` | `did not need to` vs. `need not have` | **`did not need to X`** leaves open whether X was done; **`need not have X`** means you *did* X unnecessarily! |

*Quick Intuition Scale (Professor Windblast test, pp. 164–165)*:
`may/might/could` (possibly) → `should` (probably) → `must` (almost certainly, no direct proof) → `[no modal]` (verified directly) | `cannot` (almost certainly NOT).

---

## 3. Curated Vocabulary Bank (Unit 4, pp. 187–193)

### Mapping onto Existing Research
- **Adjectival / Prepositional**: *analogous to, comparable to, compatible with, consistent with, in contradiction to, in contrast to, in good agreement with, in line with, significantly different from, the first of its kind (to our knowledge), remarkably similar to, unlike*.
- **Verbs**: *broadens, challenges, compares well with, confirms, contradicts, corresponds to, corroborates, differs from, expands, extends, goes against, lends support to, mirrors, modifies, proves, provides insight into, provides support for, refutes, supports, tends to refute, unifies, verifies*. *(Simple comparatives — faster, tighter, more sample-efficient — are often clearer than ornate adjectives.)*

### Stating Achievements & Contributions (No `!` Permitted in Science Writing!)
- **Strong `!`-Substitutes** *(use sparingly — ONLY when truly backed by decisive evidence!)*: *compelling, crucial, dramatic, exceptional, invaluable, outstanding, powerful, remarkable, striking, surprising, undeniable, unique, unprecedented, vital*.
- **Measured Positive Language** *(workhorse vocabulary for ICML)*: *accurate, advantageous, appropriate, beneficial, clear, comprehensive, convincing, cost-effective, effective, efficient, encouraging, feasible, flexible, general, important, lightweight, novel, practical, principled, relevant, robust, scalable, simple, stable, straightforward, strong, superior, useful, valid, valuable*.
- **Achievement Verbs**: *assist, compare well with, confirm, enable, enhance, ensure, facilitate, improve, offer an understanding of, outperform, provide a framework for, provide insight into, provide the first evidence of, remove the need for, represent a new approach to, reveal, rule out, solve, succeed in, yield*.

### Limitations & Future Research
*at present, encouraging, fruitful, further investigation is needed, future work should/will..., holds promise, it would be beneficial/valuable to..., promising direction, remain to be determined/explored, research opportunity, starting point, should be validated/extended/investigated*.

### Applications & Applicability
*applicability, can be applied to, could potentially be extended to, have potential in, make it possible to, may serve as, could eventually lead to, suitable for*. *(Only state applications that naturally follow from your work — never invent far-fetched applications, p. 177.)*

---

## 4. ICML Mandatory Impact Statement Guidelines

ICML requires a dedicated **Impact Statement** section (typically unnumbered `\section*{Impact Statement}`, excluded from the 8-page main body limit, placed right after Conclusion and before References — verify current year's `icml202X.sty` author guide).

- **Do**:
  - Be concise (1 short paragraph for foundational ML work; 1–2 paragraphs if there are concrete deployment/safety/privacy/bias/environmental implications).
  - Discuss *specific, realistic* potential positive and negative societal consequences (dual-use risks, fairness/bias amplification, privacy leakage, compute/energy footprint, safety-critical misuse) and any concrete mitigations.
  - For purely theoretical or general-purpose algorithmic work without specific foreseeable harms beyond standard ML advances, state that concisely and honestly (matching ICML's official template guidance) rather than fabricating dramatic sci-fi risks.
- **Do Not**:
  - Leave out the Impact Statement (immediate compliance failure!).
  - Copy vague boilerplate without checking whether your specific data, domain, or model raises concrete ethical/dual-use concerns.

---

## 5. Co-Authoring Discussion Checklist (Stage 4)

Before drafting `.tex`, verify in `06_paper_outline/discussion_conclusion.md`:
1. Does the opening **echo** the exact terminology of our core problem/aim from the Intro?
2. Does the section explain what the findings **mean** (not merely copy-pasting numbers from Experiments)?
3. Are zero new experimental results or surprise first-time limitations introduced here?
4. Are all causal/implication modals (`may`/`might`/`could`/`should`/`must`/`cannot`) accurately calibrated to our actual proof level?
5. Are **Limitations** honest, concrete, paired with scope boundaries, and connected cleanly to actionable future work (`should` vs. `will`)?
6. Is the **ICML Impact Statement** present, truthful, and appropriately scoped?
