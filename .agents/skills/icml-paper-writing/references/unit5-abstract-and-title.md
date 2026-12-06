# Unit 5: Abstract & Title Craft

Distilled from Glasman-Deal, *Science Research Writing* (2010), Unit 5 (pp. 197–228), adapted for ICML abstracts and titles.

> **When to draft**: **Stage 5 — LAST!** *"The content of the Abstract is derived from the rest of the article, not the other way around"* (p. 198). Never include a claim, method detail, or number in the Abstract or Title that is not verified in the paper body.

---

## 1. Abstract Architecture (5 Components, 2 Models → ICML Hybrid)

An ICML abstract must function as a **standalone, self-contained representation** of the paper (reviewers bid on papers and form their first impression solely from the Title + Abstract!).

### Glasman-Deal's 5 Components (p. 213)
1. **Background / Aim / Problem / What the Paper Does**
2. **Methodology / Key Insight** *(always comes before Results!)*
3. **Results / Achievement / Contribution / Implications**
4. **Applications** *(optional)*
5. **Limitations / Future Work** *(rare in abstracts — include only if central to the paper's finding)*

### Two Classic Models vs. The ICML Sweet Spot
- **Model 1 (Structured Summary)**: Covers Components 1 → 2 → 3 → (4/5) distinctly, 1–2 sentences each. Best when the problem context needs clear setup for a broad ICML audience.
- **Model 2 (Compact Method + Results Focus)**: Selects 2–3 core components and **combines multiple components per sentence**. Best for narrow, well-known benchmarks where readers already know the background.
- **ICML Hybrid Sweet Spot (~150–250 words, single paragraph)**:
  - **Sentence 1** (Background + Problem): Ground the important task/phenomenon and state the concrete bottleneck/gap in existing approaches.
  - **Sentence 2–3** (What the Paper Does + Core Method/Insight): Introduce your named method/framework/theory and explain *how* its key mechanism solves the bottleneck.
  - **Sentence 4** (Theoretical / Empirical Headline Results): Report specific verified gains/bounds with evaluative quantity framing (never bare *"better"* or *"various benchmarks"*!).
  - **Sentence 5** (Achievement / Implication / Code note if anonymous): Summarize the broader takeaway or generality.

### Sentence-Combining Patterns (pp. 210–211)
Do **not** copy-paste verbatim sentences from the body; compress by combining moves:
- **Gap + Achievement**: *"In contrast to prior methods that require $O(N^2)$ memory, our [Method] achieves linear complexity while..."*
- **Problem + Method**: *"To eliminate representation collapse under distribution shift, we propose [Method], which..."*
- **Method + Headline Result**: *"By decoupling X from Y, [Method] reduces error by 18.4% on [Benchmark] and improves throughput by 2.3×."*

---

## 2. Grammar, Tense & Language in Abstracts (pp. 201–205)

### Verb Tense Matrix for Abstracts
Because word counts are tight, **verb tense carries the attribution and confidence load**:

| Move in Abstract | Conventional Tense | Example |
| :--- | :--- | :--- |
| **Background facts & current Gap/Problem** | **Present Simple** | *"Existing diffusion samplers **suffer** from slow convergence..."* |
| **What the paper itself does / presents** | **Present Simple** | *"In this paper, we **introduce**... / This work **analyzes**..."* |
| **Empirical procedures / experiments executed** | **Past Simple** *(or Present Simple for mathematical/algorithmic formulations in the paper)* | *"We **evaluated** [Method] across five benchmarks..."* vs. *"The algorithm **computes**..."* |
| **Results & Findings** | **Present Simple** *(common & punchy in ICML)* OR **Past Simple** *(mixed tense allowed: *"Experiments **showed** that X **improves** Y"* elevates the finding to a general truth!)* | *"Extensive experiments **demonstrate** that [Method] **outperforms**..."* |
| **Achievements / Contributions** | **Present Simple** or **Present Perfect** | *"Our framework **provides**... / We **have derived** tight bounds..."* |
| **Applications** | **Present Simple** | *"This approach **can be applied** to..."* |

### Length, Searchability & Precision Rules
1. **Draft full → trim ruthlessly** (p. 204): Write all essential content first, then cut non-essential words until crisp (target 150–250 words, single paragraph; check ICML OpenReview character/word limits).
2. **Keywords for Discovery & Reviewer Matching** (p. 204): Include exact domain keywords naturally so ICML's reviewer-assignment matcher routes your paper to the *right* experts!
3. **Define Acronyms on First Use** (p. 205): Never drop undefined jargon/acronyms in the Abstract. (Don't define an acronym if you never use it again inside the Abstract.)
4. **No Vague Hand-Waving or Weak Double-Hedges** (pp. 211, 220):
   - Avoid *"various methods"*, *"several datasets"*, *"better performance"*, *"will be discussed"*. Specify *what* was found (exact benchmarks/metrics/bounds with evaluative context, e.g., *"reduces latency by as much as 42%"*).
   - Avoid stacked weak hedges like *"seem to suggest"* or *"tend to be related to"* in the Abstract; keep hedging clean (`suggest`, `indicate`, `may`) only where uncertainty is genuinely central.
5. **Citations in Abstracts** (p. 207): Rare — include a citation *only* if the paper directly extends, resolves, or refutes one specific named paper/theorem.

---

## 3. Creating an Effective ICML Title (Section 5.6, pp. 224–228)

More people read your Title than your Abstract, and more read your Abstract than your paper. A title must attract the **right** reviewers and predict the paper's exact content honestly.

### Construction Strategies
1. **Convert your research question or core contribution into a crisp noun phrase** (p. 225):
   - *"How does X affect Y?"* → *"The Effect of X on Y"*
   - *"Can we achieve X via Y?"* → *"[Acronym]: Achieving X via Y"* (common & effective in ICML when the acronym is memorable and descriptive)
   - **Result-stating title** (when you have a crisp scientific discovery, p. 227): *"Attention Sink Emerges from Softmax Normalization in Autoregressive Transformers"*
2. **ICML Case Convention**: Note that while some journals use sentence case (Glasman-Deal p. 225), **ICML style uses Title Case** (`\icmltitle{...}` — capitalize major words, lowercase short articles/prepositions/conjunctions unless first/last/after a colon).

### Five Title Grammar & Content Traps (pp. 225–227)
1. **Ambiguous Compound Noun Stacks**: English compound nouns are **right-headed** (the rightmost noun is the actual head; everything to the left modifies it). Stacking 4+ nouns (`Sparse Adaptive Attention Graph Transformer Pruning Framework`) creates parsing ambiguity — break it up with clear prepositions or participles (`Adaptive Sparse Pruning for Graph Attention Transformers`).
2. **Preposition Precision**: Prepositions radically change title meaning:
   - `with` can mean *using* OR *having* (prefer `via` / `using` when indicating method!).
   - `evidence for X` (supports existence) ≠ `evidence of X` (observable sign).
   - `from` vs. `in` vs. `on` vs. `for`: prefer explicit action participles (`Controlling...`, `Stabilizing...`) over vague `in`/`of` chains.
3. **Avoid Filler Openings & Informal Punctuation**: Cut *"A Study of..."*, *"An Investigation into..."*, *"Towards..."* (unless truly preliminary). Avoid question marks unless the paper genuinely answers a crisp yes/no empirical question.
4. **Stay Neutral**: Avoid subjective self-praise (*"A Superior/Reliable/Novel Method..."*) and avoid modal verbs (*"May"*, *"Could"*) in titles.
5. **Scope Honesty**: Never over-promise! If your proof or experiments only cover linear MDPs or vision transformers, reflect that scope in the title so reviewers don't penalize you for unmet expectations (p. 227).

---

## 4. Curated Vocabulary Bank (Unit 5, pp. 217–221)

- **Background / Problem**: *widely used, is based on, recent studies, however, although, computationally expensive, limited, impractical, inaccurate, bottleneck, drawback, there remains a need for...*.
- **What the Paper Does**: *We propose / introduce / present / formulate / analyze / investigate / extend / demonstrate / show*; *This paper introduces / presents / examines / establishes...*.
- **Results & Achievements**: *achieve, demonstrate, ensure, guarantee, obtain, outperform, reduce, reveal, validate, yield*; *accurate, consistent, effective, efficient, improved, principled, robust, scalable, simple, superior*; *for the first time, in good agreement with*.
- **Implications & Applications**: *indicate(s) that, suggest(s) that, demonstrate(s) that, can be applied to, make it possible to, general applicability*.

---

## 5. Co-Authoring Discussion Checklist (Stage 5)

Before finalizing `06_paper_outline/abstract_title.md` and `.tex`:
1. Draft **3 candidate titles** (descriptive, method-acronym, finding-led) and discuss which best attracts the right ICML reviewers without over-promising scope.
2. Inspect the title for **compound-noun ambiguity**, **preposition precision**, and **Title Case**.
3. Verify the Abstract is a **single paragraph (~150–250 words)** containing zero claims/numbers absent from the paper body and zero undefined acronyms.
4. Confirm exact **numeric match** between Abstract headline figures and Tables/Figures + `03_experiment_ledger.md`.
5. Check the **Abstract Verb Tense Matrix** (Present Simple for gap & paper actions; clean, deliberate tense for methods/results/achievements).
