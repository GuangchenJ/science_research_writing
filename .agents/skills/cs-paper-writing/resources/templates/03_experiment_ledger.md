# Living Experiment Ledger (Write-While-Experimenting Tracker)

> **Rule**: Never invent or extrapolate numbers. Log only verified metrics directly from experiment logs, CSVs, or scripts. Map every experiment ID (`EXP-XX`) to its claim (`CLM-XX`) and paper placeholder (`[TBD: EXP-XX]`).

## 1. Master Experiment Registry
Status values: `planned` | `running` | `done` | `needs_rerun` | `dropped`

| Exp ID | Linked Claim | Research Question / Hypothesis | Datasets / Benchmarks | Baselines | Seeds & Metric | Target Table/Fig | Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **EXP-01** | `CLM-01` | Main comparison against baselines | | | | Table 1 | `planned` |
| **EXP-02** | `CLM-02` | Component-wise ablation study | | | | Table 2 | `planned` |
| **EXP-03** | `CLM-03` | Mechanistic diagnostic / theory check | | | | Fig. 3 | `planned` |
| **EXP-04** | `CLM-04` | Sensitivity / scaling / compute trade-off | | | | Fig. 4 | `planned` |

---

## 2. Detailed Experiment Entries

### EXP-01: [Short Descriptive Title]
- **Linked Claim(s)**: `CLM-01`
- **Status**: `planned`
- **Protocol & Config**:
  - Datasets / Splits:
  - Baselines (with matched budget/tuning details):
  - Key Hyperparameters & Compute (GPU type, hours, seeds):
  - Raw Log / Script / Plot Path:
- **Verified Results**:
  - `[TBD: EXP-01 | paste verified table/numbers once run completes]`
- **Anomalies / Failure Modes Observed**:
  - *(Record honestly! Will inform diagnostic ablations or Limitations.)*
- **Co-Author Interpretation (Unit 3)**:
  - *Evaluation* (what the numbers mean):
  - *Explanation* (why this happened):
  - *Implication / Claim Impact* (does `CLM-01` hold or need revision?):

---

### EXP-02: [Short Descriptive Title]
- **Linked Claim(s)**: `CLM-02`
- **Status**: `planned`
- **Protocol & Config**:
  - Variants ablated:
  - Raw Log / Script / Plot Path:
- **Verified Results**:
  - `[TBD: EXP-02 | paste verified ablation numbers]`
- **Anomalies / Failure Modes Observed**:
  -
- **Co-Author Interpretation (Unit 3)**:
  - *Evaluation*:
  - *Explanation*:
  - *Implication / Claim Impact*:

---

## 3. Experiment-to-Paper Sync & Backtrack Queue
Track completed runs that still need to be synced into `06_paper_outline/experiments.md`, `.tex`, `02_storyline_and_claims.md`, or triggered a revision in `05_watchouts_and_revisions.md`:
- [ ] *(None pending yet)*
