# Unit 3: Experiments & Results

Distilled from Glasman-Deal, *Science Research Writing* (2010), Unit 3 (pp. 91–153), adapted for ICML empirical evaluation and analysis sections.

> **When to draft**: **Stage 1 (skeleton with `[TBD: EXP-XX]` slots) → Stage 3 (iteratively updated every time an experiment finishes)**. Never fabricate placeholder results; update prose only from verified entries in `03_experiment_ledger.md`.

---

## 1. Core Principle: Results Do Not Speak for Themselves

*"You can describe your results in numbers or percentages, but those numbers or percentages are already visible to your reader in the graph or table; your reader needs to know what the numbers or quantities mean"* (pp. 92, 103).

If you only report **naked numbers** (*"Table 1 shows that our method achieved 78.4% and Baseline X achieved 76.1%"*), reviewers will not share your interpretation — and your Conclusions will feel abrupt or unjustified. Every key experimental subsection must clearly separate three functions (p. 119–120):
1. **Evaluation** — *What the numbers mean* (e.g., *"consistently outperforms all baselines by a substantial margin of +2.3%"* vs. *"yields only a marginal difference"*).
2. **Explanation** — *Why the result occurred* (connecting back to your mechanism, theory, or diagnostic ablation).
3. **Implication** — *What the result suggests* (bridging smoothly toward Discussion/Conclusion).

---

## 2. Glasman-Deal's 4-Component Results "Menu" (ICML-Adapted)

Move **top-down ("show the wall before the bricks")** for the overall Experiments section AND at the start of each experimental subsection (`4.1 Main Benchmarks`, `4.2 Ablation Studies`, `4.3 Diagnostics & Efficiency`):

| Component | Core Moves (Glasman-Deal) | ICML Adaptation & Concrete Content |
| :--- | :--- | :--- |
| **1. Framing, Setup & Overview** | • Revisit research aims / questions / predictions<br>• Expand experimental methodology (often detailed here rather than Method, pp. 120–121)<br>• Give a high-level overview of the overall trend | Open Section 4 by stating the **Research Questions (`RQ1`–`RQk`)** our experiments answer (mapped to `CLM-XX`), followed by concise **Experimental Setup** (datasets, strong baselines, metrics, seeds/error bars, compute budget; full hyperparameters in Appendix). Begin each subsection with the overarching takeaway. |
| **2. Invitation, Key Findings & Comparisons** | • Invite the reader to view a table/figure<br>• Highlight specific/key results in detail with evaluative language (do NOT give equal detail to trivial and key findings!)<br>• Compare with baselines/prior work & theoretical predictions | **Pre-figure framing rule (p. 116)**: If a figure/table has multiple possible interpretations, **state the key takeaway BEFORE inviting the reader to look** (*"Our method converges 2× faster across all noise levels (Figure 3)."*). Order findings logically (foundational results first, headline/ablations next). |
| **3. Anomalies / Edge Cases *(Only When Visible & Significant)*** | • Address obvious anomalies constructively without self-sabotage<br>• Quantify/minimize impact; suggest plausible causes | **Glasman-Deal's rule (p. 121)**: Only discuss a problem in results if a careful reader would actually notice it — *never* invent or volunteer invisible flaws! When a real anomaly appears in a table/curve, bound its scope cleanly, explain why it happens, and keep focus on the main positive findings. |
| **4. Early Implications** | • Offer a measured transition sentence interpreting what the findings suggest | End major result blocks with a pivotal interpretation sentence (`These results suggest/indicate that...`) leading naturally into Discussion/Conclusion. |

---

## 3. Grammar & Writing Skills (Unit 3)

### 3.1 Sequence — 8 Precise Temporal Groups (pp. 94–99)
Essential for describing training dynamics, multi-stage pipelines, convergence curves, and online/RL rollouts. Do not overuse bare `then` or `next` (which show order only, not duration or proximity):

1. **Before beginning**: *beforehand, earlier, formerly, in advance, originally, previously, prior to*
2. **At the start / first step**: *at first, at the beginning, at the start, firstly, in the beginning, initially, to begin with, to start with*
3. **Order / sequence**: *after, afterwards, earlier, next, once, previously, prior to, secondly, subsequently, then*
4. **After a short interval**: *before long, shortly after, soon*
5. **After a long interval / late stage**: *eventually, in time, later, later on, subsequently, towards the end*
6. **Simultaneous / tightly coupled (implies possible link!)**: *as, as soon as, at that point, at the same time, immediately, in the meantime, just then, meanwhile, simultaneously, straight away, upon + -ing, when, while*
7. **End / last step**: *at the end, eventually, finally, lastly*
8. **After the end**: *afterwards, eventually, in the end, later, later on*

### 3.2 Frequency — 11-Tier Calibrated Scale (pp. 99–102)
Always indicate how consistently a result holds across seeds, tasks, or datasets. Note that frequency words reflect both objective rate and **expectation** (a failure rate of 15% may be *frequent* if expected to be 0%, whereas 57% accuracy may be *rare* if expected to be 95%):

| Tier | Strength | Expressions |
| :---: | :--- | :--- |
| **1** | 100% | *each/every time, without exception, on every occasion, always, invariably* |
| **2** | Very high (expected) | *as a rule, generally, normally, usually, habitually* |
| **3** | High (recurring) | *regularly, repeatedly* |
| **4** | Above average | *frequently, often, commonly* |
| **5** | Majority (>50%) | *more often than not* |
| **6** | Neutral (50%) | *as often as not* |
| **7** | Below average | *sometimes, on some occasions, at times* |
| **8** | Low | *occasionally, now and then, from time to time* |
| **9** | Very low | *rarely, seldom, infrequently* |
| **10** | Near zero | *hardly ever, barely ever, almost never, scarcely ever* |
| **11** | 0% | *on no occasion, not once, at no time, never* |

### 3.3 Quantity — 5 Framing Groups (pp. 102–108)
The exact same figure looks different depending on whether you write *"the two curves are very similar"* vs. *"noticeably different"*, or *"in as many as 23% of cases"* vs. *"in only 23% of cases"*. Choose quantity words consciously and honestly:

1. **Magnifying / large**: *a great deal of, a number of, appreciable, as many as, at least, considerable, greater than, marked, more than, most, much, numerous, over, significant, substantial, upwards of*
2. **Minimizing / small**: *a few, a little, as few as, barely, below, few, fewer than, hardly, infinitesimal, less, little, marginal, negligible, only, slight, small, under*
3. **Emphasizing degree**: *appreciably, by far, considerably, easily (over/under), even (higher/lower), exceptionally, extremely, far (above/below), particularly, substantially, well (under/over)*
4. **Proximity / closeness**: *approximately, close to, just (over/under), nearly, practically, slightly, virtually*
5. **Non-committal / cautious**: *fairly, in some cases, moderate, quite, rather, reasonably, relatively, some, somewhat, to some extent*

*(Note: Reserve **statistically significant** strictly for results backed by a statistical test; otherwise use **substantial**, **marked**, **notable**, or **consistent**.)*

### 3.4 Causality & Risk Calibration (pp. 108–111, 148–149)
Unqualified causal claims (`X caused Y`) invite immediate rejection unless proven by controlled ablations or theory.

- **Direction & Scope Traps**:
  - `X results from Y` (Y → X) vs. `X results in Y` (X → Y).
  - `a cause of` / `a factor in` (one among several factors) vs. `the cause of` (the sole cause!).
- **Causality Strength Spectrum**:
  - **Strong direct cause**: *cause, produce, generate, yield, bring about, create, effect, result in, be due to, be the consequence of, account for, attribute/ascribe to*.
  - **Partial / contributing cause**: *contribute to, be a factor in, influence, affect*.
  - **Initial / triggering cause**: *initiate, trigger, originate in, stem from, arise from, give rise to, elicit*.
  - **Weak / correlational (safe without causal proof!)**: *be associated with, be linked to, be related to, be connected to, accompany, correlate with*.
- **Four Softening Levers** (combine thoughtfully — never stack so many hedges that the sentence says nothing!):
  1. *Introductory hedge*: `The evidence suggests that...`, `It appears/seems likely that...`, `This implies that...`, `It may be inferred that...`
  2. *Frequency qualifier*: `often`, `commonly`, `generally`
  3. *Quantity qualifier*: `in most cases`, `to some extent`, `across all tested benchmarks`
  4. *Modal verb*: `may`, `might`, `could` (see Unit 4 for full modal rules)
- **Claim-Strength Calibration Ladder** (p. 149):
  - Strongest: *"We found that gradient clipping prevents divergence."* (Present Simple = general law)
  - Scoped: *"We found that gradient clipping prevented divergence."* (Past Simple = scoped to our runs)
  - Associative: *"Gradient clipping was associated with reduced divergence."*
  - Hedged: *"Our ablations suggest that gradient clipping may mitigate divergence under high learning rates."*

### 3.5 Additional Unit 3 Mechanics
- **`in` vs. `from` with Figures/Tables** (p. 139): `in Fig. 1` = visibly displayed inside the figure; `from Fig. 1` = deduced/concluded from the figure.
- **Early Signalling** (p. 119): Prefer *"Although mean accuracy was similar, variance dropped sharply"* over *"Mean accuracy was similar, but variance dropped sharply"* — early `Although` lets the reader parse the contrast without looping back.
- **Citation Placement** (p. 142): Never place a baseline citation at the end of a sentence describing *your* results; anchor it right next to the baseline's numbers/claim.

---

## 4. Curated Vocabulary Bank (Unit 3, pp. 137–149)

- **Revisiting Aims**: *as outlined in Section X, in order to test..., we hypothesized/reasoned that..., to investigate whether..., our objective here is to...*.
- **Overview**: *overall, on the whole, in general, across all benchmarks/seeds, it is evident from Table X that..., the results are organized around three questions:...*.
- **Inviting to View**: *Table X summarizes/reports/compares...*, *Figure X plots/illustrates/displays/reveals...*, *as shown/detailed/listed in Table X*, *as can be observed from Figure X*, *comparing Figures X and Y reveals that...*.
- **Objective Change Verbs**: *accelerate, change, decline, decrease, delay, drop, expand, fall, increase, level off, match, peak, plateau, precede, reduce, remain constant/unchanged, rise, vary*.
- **Subjective / Evaluative Modifiers**: *appreciable, clear, comparable, consistent, distinct, dominant, dramatic, equivalent, marked, minimal, negligible, noticeable, pronounced, rapid, remarkable, robust, sharp, slight, smooth, steep, striking, strong, substantial, sudden, surprising, unexpected*.
- **Comparing with Baselines / Prior Work**: *outperforms, surpasses, matches, is comparable to, compares favorably with, is consistent with, corroborates, confirms, reinforces, aligns with, contradicts, diverges from, refutes, is unlike, as predicted by...*.
- **Handling Problems / Failure Cases Professionally**:
  - *Acknowledge + bound*: *a slight degradation, a minor mismatch, slightly higher variance, less pronounced under [condition], negligible overhead, limited to [regime]*.
  - *Suggest cause*: *may be attributed to, likely stems from, appears to result from, difficult to estimate when..., beyond the scope of this evaluation*.
  - *Avoid deceptive "code phrases"* (pp. 145–147): Do not hide cherry-picking behind *"Typical results are shown"* or hide missing proofs behind *"It is obvious"*. State selection criteria and failure modes transparently — ICML reviewers reward scientific honesty!
- **Early Implications**: *these findings suggest/indicate/imply that..., this provides compelling evidence that..., this can be attributed to..., it is plausible that..., empirically, [X] appears to...*.

---

## 5. Co-Authoring Discussion Checklist (Stage 3 Sync Loop)

Whenever ingesting new experiment results into `03_experiment_ledger.md` and `06_paper_outline/experiments.md`:
1. Are **all numbers, error bars, and seeds verified** directly from logs/scripts (zero invented or extrapolated values)?
2. Does every table/figure answer a specific **RQ** tied to a **CLM-XX** in `02_storyline_and_claims.md`?
3. Have we eliminated **naked numbers** — does every key finding include calibrated evaluation + explanation?
4. If an experiment underperformed or produced an anomaly, have we **reconciled the claim** in `02_storyline_and_claims.md` rather than stretching prose?
5. Are remaining pending runs clearly tagged with `[TBD: EXP-XX]` (never silently skipped)?
6. Did we check tense (`Past Simple` for run-specific observations vs. `Present Simple` for generalizable behaviors) and avoid causal overclaiming?
