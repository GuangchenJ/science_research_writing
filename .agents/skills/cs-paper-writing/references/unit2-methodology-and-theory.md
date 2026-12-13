# Unit 2: Methodology, Preliminaries & Theory

Distilled from Glasman-Deal, *Science Research Writing* (2010), Unit 2 (pp. 44–90), with examples adapted for Method, Preliminaries, and Theoretical Analysis. See [writing decisions from Glasman-Deal](glasman-deal-writing-decisions.md) for the general principles and their team-workflow applications.

> **When to draft**: **Stage 2 — early while experiments are still running!** Formalizing notation, algorithm steps, and design justifications early reveals bugs, hidden assumptions, and missing ablations before compute is wasted.

---

## 1. Glasman-Deal's 4-Component Methodology "Menu" (ICML-Adapted)

Unlike a classroom lab report (written for teachers who already know the right method), a research paper **teaches peers a new method and persuades them to trust it** (p. 44, 60). You must communicate both *"this is exactly what we built/proved"* AND *"we had principled reasons for every design decision."*

Select components for the topic and venue. A brief overview usually helps the reader place the details, especially when the procedure is unfamiliar (pp. 59–60, 66–67).

| Component | Core Moves (Glasman-Deal) | ICML Adaptation & Concrete Content |
| :--- | :--- | :--- |
| **1. Overview, Setup & Sources** | • General overview of the method/framework<br>• Restate the research purpose/problem<br>• Supply essential background & sources of base models/tools | Start with a 1-paragraph architectural/conceptual overview (ideally pointing to **Figure 2 / Pipeline diagram**), followed by **Preliminaries / Problem Formulation** with unambiguous notation (synced to `04_method_and_theory_spec.md`). |
| **2. Precise Details, Justification & Rigor** | • Exact reproducible technical specifications<br>• **Justify design choices** (and why alternatives were rejected)<br>• Signal that appropriate care/rigor was taken | Present exact equations, loss functions, **Algorithm 1** pseudocode, complexity ($O(\cdot)$), and theoretical guarantees (Theorems/Propositions with assumptions stated explicitly). Never drop an equation without stating *why* it has that form. |
| **3. Relation to Prior Methods** | • Distinguish what is **identical** (Option 1), **similar/modified** (Option 2), or **significantly different/novel** (Option 3) vs. prior work | Give brief self-contained summaries of borrowed components (professional courtesy — do not force readers to look up cited papers to follow your math, p. 63), while spotlighting your exact novel modification! |
| **4. Difficulties & scope where relevant** | • Explain a difficulty when it affects the procedure or interpretation (pp. 65–67). | State the assumptions a model or theorem depends on. For a methodological difficulty, explain its practical effect and any relevant mitigation or robustness check. |

---

## 2. Grammar & Writing Skills (Unit 2)

### 2.1 Passives & Tense Pairs — Protecting Your Contribution
If you mix tenses carelessly in agentless passives (`is computed` vs. `was computed`), readers cannot tell **standard prior procedures** apart from **your novel contribution** — *"if the reader cannot identify your contribution, that is a disaster!"* (p. 48).

Use Glasman-Deal's **5 Disambiguation Rules** (pp. 49–50):

| Case | What You Mean | How to Write It Clearly in ICML |
| :--- | :--- | :--- |
| **1. Your experimental/implementation action** | Action *we* executed during experiments (`was trained/sampled/tuned`) | Use active **Past Simple** (*"We trained..."*) or explicit marker + Past Simple passive (*"In our experiments, gradients were clipped..."*). |
| **2. Another paper's action** | Action performed by a cited study | Cite **inside the clause** with explicit attribution (*"In Smith et al. (2023), representations were projected..."* or *"Smith et al. (2023) projected..."*). |
| **3. Standard procedure / established property** | What is normally done or how an existing method works | Use **Present Simple** (*"Layer normalization rescales activations..."* / *"Following standard practice (Ba et al., 2016), inputs are normalized..."*). |
| **4. Describing a figure / diagram** | Walking through Fig. 2 showing your pipeline | Use **Present Simple** to describe the diagram (*"As illustrated in Figure 2, the encoder maps..."*), and switch cleanly back to Past Simple when describing specific experimental runs. |
| **5. Mathematical / algorithmic definition** *(standard in ML & pure math!)* | Describing your algorithm, equations, or proofs | Use active **Present Simple** (*"We define..."*, *"At iteration $t$, our algorithm updates..."*) or dummy subject (*"The proposed objective minimizes..."*). Keep tense consistent throughout the Method section! |

### 2.2 Mastering `a`, `an`, `the`, and `∅` (Zero Article)
Articles are one of the highest-frequency sources of "invisible errors" that flip technical meaning (pp. 50–55).

#### Rule 1: Singular countable nouns require a determiner (`a`, `the`, `this`, `our`, `each`, etc.).
Watch out for **dual-use nouns** that are uncountable in general use but countable for specific instances (pp. 51–53):
- *Always uncountable (no plural, no `a`)*: `advice, equipment, evidence, information, knowledge, machinery, progress, research, stuff, transport, wealth, welfare`. (Write *"a piece of evidence"*, *"prior research"*, NOT *"an evidence"* or *"researches"*.)
- *Uncountable in general, countable when referring to distinct types/instances*: `analysis/analyses, behavior/behaviors, calculation/calculations, capacity/capacities, design/designs, error/errors, experience/experiences, failure/failures, growth, loss/losses, paper/papers, performance, policy/policies, power, pressure, theory/theories, time/times, treatment/treatments, work/works`.

#### Rule 2: Shared Knowledge (`the`) vs. New / Unspecified (`a`/`an`)
- **Use `the`** when **both writer and reader know which referent is meant**, even on first mention:
  - Previously introduced (*"We introduce a regularizer... **The** regularizer penalizes..."*)
  - Implicitly shared via context (*"Given a neural network, **the** final layer..."*, *"We trained a transformer, but **the** attention weights diverged"*)
  - Unique referent (*"**the** global minimum"*, *"**the** optimal policy"*, *"**the** Frobenius norm"*)
- **Use `a`/`an`** when the reader does not yet know which item, or any instance suffices (*"We add **a** projection head"*, *"Consider **a** convex function $f$"*).
- **Watch for Meaning Flips** (p. 55):
  - *"This regularization may obscure **a** correlation between $X$ and $Y$."* (if one exists) vs. *"...obscure **the** correlation..."* (presupposes one definitely exists!).
  - *"Each node connects to `∅` two adjacent layers."* (any two) vs. *"...connects to **the** two adjacent layers."* (there are only two!).
- **Phonetic `a` vs. `an`** (sound, NOT spelling! p. 55):
  - Consonant sound → **`a`**: *a U-Net*, *a uniform prior*, *a Euclidean metric*, *a GPU*, *a ViT*, *a heuristic*.
  - Vowel sound → **`an`**: *an MLP* ("em"), *an LLM* ("el"), *an LSTM*, *an NLP task*, *an RNN*, *an SGD step*, *an F1 score*, *an HIV/MRI/ODE model*, *an unbiased estimator*.

### 2.3 Adverbs & Adverb Location (Preventing Ambiguous Modifiers)
Ambiguous adverb clusters create **hidden errors** that look grammatically correct but say the wrong thing (pp. 56–57):
- *Ambiguous*: *"We evaluate the model trained on noisy labels with temperature scaling after epoch 10."* (Which clause do `with temperature scaling` and `after epoch 10` modify?)
- **Fixes**:
  1. Front sentence-level adverbs (*"After epoch 10, we apply temperature scaling to..."*).
  2. Break overcrowded prepositional/adverbial chains into two crisp clauses or sentences.
  3. Watch restrictive vs. non-restrictive relative clauses: comma + `which` adds parenthetical info (*"the encoder, which has 12 layers, outputs..."*); no comma + `that` restricts which subset (*"the layers that exceed threshold $\tau$ are pruned"*).

### 2.4 Units & Notation Hygiene
- Put a space between numbers and SI units (`10 ms`, `32 GB`, `0.5 s`); SI symbols do not take a trailing period (p. 62).
- Keep each recurring symbol's meaning stable across sections. Use the notation table in `04_method_and_theory_spec.md` to connect manuscript symbols to the source derivation.
- When the notes expand a shared term in several formulas, try naming that term once if it is meaningful to the reader. For example, in comparing $f(x)+\eta(g(x)+h(x))$ and $f(x)+\eta(g(x)-h(x))$, introducing $b(x)=f(x)+\eta g(x)$ can make the differing terms $\pm\eta h(x)$ immediately visible. Define $b$ near the comparison and check the compact forms by substitution. Keep the expanded forms with their assumptions in the detailed notes. This is a manuscript presentation technique.

---

## 3. Curated Vocabulary Bank (Unit 2, pp. 77–87)

### 1. Overview & Sources
*all / both / each / the majority of*; *was/were acquired from, adapted from, constructed, devised, formulated, generated by, implemented in, initialized with, obtained from, provided by, sampled from, trained on*; *is publicly/commercially available*.

### 2. Structural & Spatial Organization (for Architectures, Graphs, Tensors)
*adjacent to, aligned with, parallel to, perpendicular to, equidistant, upstream/downstream of, inner/outer, upper/lower, boundary, margin, converge, intersect, bisect*; *is coupled to, connected to, embedded in, fed into, mounted on, positioned between, concatenated with, projected onto*; *twice as wide/fast (as) = twice the width/speed (of)*.

### 3. Specific Technical Action Verbs (Beyond `do` / `use`)
*adapt, adjust, adopt, aggregate, align, approximate, calibrate, clip, combine, compute, condition, constrain, construct, convert, decouple, derive, discard, discretize, decompose, embed, employ, estimate, extract, factorize, filter, formulate, generate, incorporate, initialize, interpolate, invert, isolate, maintain, maximize, minimize, modify, normalize, optimize, partition, perturb, project, prune, quantify, regularize, reparameterize, rescale, restrict, retain, sample, schedule, separate, simulate, stabilize, substitute, threshold, track, transform, tune, weight*.

### 4. Justifying Choices Made (Infinitive / `-ing` / Noun Forms, pp. 82–83)
- **Connective Frames**: *in order to (+ inf)*, *so as to (+ inf)*, *to (+ inf)*, *chosen for (+ noun) / chosen to (+ inf)*, *selected on the basis of...*, *for the purpose of (+ -ing/noun)*, *for the sake of (+ noun/simplicity/tractability)*, *by (+ -ing), we are able to...*, *thereby (+ -ing)*, *thus (+ -ing)*, *which enables/allows/prevents...*, *to take advantage of...*, *one way to avoid...*.
- **Verb Transformation Table (`∅` = avoid awkward nominalization)**:
  - `achieve` / `achieving` / `achievement`
  - `allow` / `allowing` / `∅`
  - `assess` / `assessing` / `assessment`
  - `avoid` / `avoiding` / `avoidance`
  - `compensate for` / `compensating for` / `compensation for`
  - `confirm` / `confirming` / `confirmation`
  - `determine` / `determining` / `determination`
  - `enable` / `enabling` / `∅`
  - `enhance` / `enhancing` / `enhancement`
  - `ensure` / `ensuring` / `∅`
  - `establish` / `establishing` / `establishment`
  - `facilitate` / `facilitating` / `facilitation`
  - `guarantee` / `guaranteeing` / `guarantee`
  - `improve` / `improving` / `improvement`
  - `limit` / `limiting` / `limitation`
  - `minimise` / `minimising` / `∅` (or *minimization* in optimization contexts)
  - `obtain` / `obtaining` / `∅`
  - `overcome` / `overcoming` / `∅`
  - `permit` / `permitting` / `∅`
  - `prevent` / `preventing` / `prevention`
  - `reduce` / `reducing` / `reduction`
  - `remove` / `removing` / `removal`
  - `validate` / `validating` / `validation`

### 5. Communicating Care & Experimental Rigor
*accurately, appropriately, at least, carefully, completely, consistently, directly, independently, individually, identically, precisely, randomly, reliably, repeatedly, rigorously, separately, strictly, suitably, systematically, thoroughly, uniformly*.

### 6. Relating Your Method to Other Studies (3 Precision Tiers, pp. 84–86)
- **Option 1 — Identical**: *according to, as described by [Author] / in [Work], as proposed in, as reported previously, identical to, in accordance with, following [Author], using the protocol of...*. *(Note: `by`/`of` + author name; `in` + paper/reference.)*
- **Option 2 — Similar (Minor Adjustments)**: *a (slightly) modified version of, adapted from, based (partly) on, essentially/largely/virtually the same as, in line with, with minor adjustments/modifications*; verbs: *adapt, adjust, alter, modify, refine, revise*.
- **Option 3 — Significantly Different (Highlight Your Innovation!)**: *a novel step/component is..., loosely/partially based on, although similar in spirit, we depart from [Work] with the following key modifications:...* — **always explain what changed and why it improves upon prior work**.

### 7. Acknowledging Methodological Constraints / Trade-offs Professionally
- **Minimize impact / scope honestly**: *only approximate, minor overhead, negligible variation, slightly more expensive, a tractable relaxation*.
- **Frame unavoidable constraints**: *limited by, inevitably, necessarily, as far as possible, computationally prohibitive to..., impractical without...*.
- **Highlight robustness alongside constraint**: *nevertheless, however, remains reasonably robust, still achieves acceptable accuracy*.
- **Point toward solutions**: *future work should...* (invites community) vs. *future work will...* (your own planned follow-up).

---

## 4. Co-Authoring Discussion Checklist (Stage 2)

Before drafting `.tex`, verify these in `04_method_and_theory_spec.md` and `06_paper_outline/method.md`:
1. Does the section open with a **top-down conceptual overview** ("the wall") before diving into equations ("the bricks")?
2. Is every symbol in the equations defined on first use and consistent with the Notation Table?
3. Is **every major design choice justified** (why this loss/architecture/assumption rather than a simpler baseline)?
4. Can a reader tell immediately what is **borrowed from prior work** vs. what is **our novel contribution** (via tenses, active `we`, and precise citation placement)?
5. Are computational complexity, key assumptions, and practical trade-offs stated transparently?
6. Is there sufficient detail (main text + Appendix pointer) for an independent researcher to re-implement the method?
