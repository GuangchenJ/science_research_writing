# Section Outline: Experiments & Results (Unit 3 — Iterative Sync)

> Load `references/unit3-experiments-and-results.md` and keep 100% synced with `03_experiment_ledger.md` and `02_storyline_and_claims.md`.
> **Rule**: Never write "naked numbers" and never fabricate pending results. Use `[TBD: EXP-XX | metric]` until verified!

## 1. Research Questions (Mapped to Claims)
- **RQ1** (`CLM-01` / `EXP-01`): *Does our method outperform strong baselines on...?*
- **RQ2** (`CLM-02` / `EXP-02`): *Which components drive the observed gains?*
- **RQ3** (`CLM-03` / `EXP-03`): *Does the empirical behavior match our theoretical/mechanistic hypothesis?*
- **RQ4** (`CLM-04` / `EXP-04`): *How does the method scale / behave under shift or compute constraints?*

## 2. Experimental Setup Summary (Main Text vs. Appendix Split)
- **In Main Text**: Datasets, strong baselines, core metrics, number of random seeds, fairness/compute matching statement.
- **Deferred to Appendix**: Exhaustive hyperparameter grids, dataset preprocessing scripts, extended hardware/runtime specs.

## 3. Results Subsections, Tables & Figures Plan

### 4.1 Main Benchmark Results (`EXP-01` → `Table 1`)
- **Pre-Table Takeaway Sentence (Wall before bricks)**: `[TBD: EXP-01 | overarching trend]`
- **Table 1 Skeleton**: Rows = Baselines + Ours; Columns = Datasets/Metrics (mean ± std over $K$ seeds)
- **Evaluation** (what the numbers mean):
- **Explanation** (why it occurs):
- **Anomalies / Failure Cases** (if any):
- **Early Implication**:

### 4.2 Ablation Studies (`EXP-02` → `Table 2` / `Fig. 3`)
- **Pre-Table Takeaway Sentence**: `[TBD: EXP-02 | component contributions]`
- **Evaluation + Explanation**:

### 4.3 Diagnostics, Sensitivity & Efficiency (`EXP-03`, `EXP-04` → `Fig. 4`)
- **Pre-Figure Takeaway Sentence** *(comment BEFORE inviting reader to inspect complex plots!)*: `[TBD: EXP-03 | diagnostic trend]`
- **Evaluation + Explanation**:
- **Failure Modes / Limitations Surfaced Here**: *(Foreshadow cleanly for Discussion!)*

## 4. Section-Specific Watchouts ("Do Not Forget / Traps to Avoid")
- *(e.g., Never leave "naked numbers" — always pair numbers with calibrated evaluative/explanatory prose)*
- *(e.g., Check whether compute/hyperparameter budgets are strictly fair across baselines)*
- *(e.g., Reserve "statistically significant" strictly for tested p-values/confidence intervals)*

## 5. Revision Notes & Superseded Decisions
- *(Record whenever experiment results reshaped RQs, added diagnostic ablations, or downgraded earlier claims — sync with `05_watchouts_and_revisions.md`)*

## 6. Unit 3 Quality & Grammar Checks
- [ ] Every table/figure answers an explicit RQ and has zero "naked numbers"
- [ ] Complex figures have takeaway commentary *before* the reader is invited to inspect them
- [ ] `in Fig. X` (visible inside) vs. `from Fig. X` (deduced from) used accurately
- [ ] Sequence, frequency, quantity, and causality language calibrated honestly
- [ ] Zero unresolved `[TBD: EXP-XX]` or `[NEEDS-REVISION]` tags at submission lock
