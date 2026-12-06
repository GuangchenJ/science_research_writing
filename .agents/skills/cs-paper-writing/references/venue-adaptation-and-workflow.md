# Venue Adaptation, Target Articles & Write-While-Experimenting Guide

This manual bridges Hilary Glasman-Deal's *Science Research Writing* (2010) to top **CS / AI / ML conference venues** (**ICML, NeurIPS, ICLR, UAI, AAAI, CVPR, ACL**, or custom venues).

---

## 0. Quick-Reference Venue Profiles

Always verify exact limits against the current year's official Call for Papers (`cfp`), as page caps and required statements can evolve year-to-year:

| Venue | Main Body Limit | Layout | Double-Blind | Typical Required / Special Elements |
| :--- | :---: | :---: | :---: | :--- |
| **ICML** | **8 pages** | 2-column | Yes | Mandatory **Impact Statement** (unnumbered, excluded from 8 pp); LLM disclosure if substantial |
| **NeurIPS** | **9 pages** | 1-column | Yes | Mandatory **NeurIPS Paper Checklist** (after References); Broader Impact / Limitations expected |
| **ICLR** | **9–10 pages** | 1-column | Yes | OpenReview public discussion; Ethics & Reproducibility Statements encouraged (excluded from limit) |
| **UAI** | **8 pages** | 2-column | Yes | Concise uncertainty/probabilistic rigor; check current year's reproducibility/broader impact guidance |
| **AAAI** | **7 pages** | 2-column | Yes | Strict 7-page main body + Reproducibility Checklist; tight space discipline |
| **CVPR / ICCV / ECCV** | **8 pages** | 2-column | Yes | Visual-first storytelling (strong Fig. 1 teaser & qualitative comparisons); supplementary zip |
| **ACL / EMNLP** | **8 pages** (long) / **4 pages** (short) | 2-column | Yes | Mandatory **Limitations** section (excluded from 8 pp) + optional Ethics Statement |

---

## 1. Hourglass Symmetry Mapped to an ICML Paper

Glasman-Deal's central structural insight is that a research article is **symmetrical** like an hourglass:

```text
          [ TITLE & ABSTRACT ]                 <- Unit 5: Standalone summary (written LAST)
     \____________________________/
      \       INTRODUCTION       /             <- Unit 1: Broad -> Narrow (locked LATE)
       \     (RELATED WORK)     /                 (Can be Sec. 2 or Sec. 5 in ICML)
        |----------------------|
        |  PRELIMINARIES &     |               <- Unit 2: Central Report Part 1
        |  METHOD / THEORY     |                  (Drafted FIRST while experimenting)
        |----------------------|
        |  EXPERIMENTS &       |               <- Unit 3: Central Report Part 2
        |  RESULTS / ANALYSIS  |                  (Updated iteratively as runs finish)
        |----------------------|
       /  DISCUSSION, LIMITA-   \              <- Unit 4: Narrow -> Broad (mirrors Intro)
      /   TIONS & CONCLUSION     \                (+ Mandatory ICML Impact Statement)
     /____________________________\
          [ REFERENCES & APPENDICES ]          <- Unlimited pages in ICML
```

### How Glasman-Deal's 5 Units Map to ICML Sections

| Book Unit | Typical ICML Section(s) | ICML-Specific Additions Beyond IMRaD |
| :--- | :--- | :--- |
| **Unit 1** | `1. Introduction` (+ `Related Work`) | Figure 1 teaser/overview; explicit **Contributions** bullet list (3–4 items); Related Work placed either as Sec. 2 (before Method) or Sec. 5 (before Conclusion). |
| **Unit 2** | `Preliminaries` / `Problem Setup` + `Method` (+ `Theoretical Analysis`) | Explicit notation table/conventions; `algorithm` pseudocode block; Theorem/Proposition statements (proofs in Appendix); explicit justification of every architectural/algorithmic choice; complexity analysis. |
| **Unit 3** | `Experiments` / `Empirical Evaluation` | Research Questions (`RQ1`..`RQk`); Setup (datasets, baselines, metrics, compute, seeds); Main results table; Ablation study; Sensitivity/diagnostic plots; Failure-case analysis. |
| **Unit 4** | `Discussion`, `Limitations`, `Conclusion`, `Impact Statement` | Honest **Limitations** subsection (critical for ICML reviewers); mandatory **Impact Statement** (unnumbered section after Conclusion, excluded from the 8-page limit). |
| **Unit 5** | `Title` & `Abstract` | Title Case; single-paragraph Abstract (~150–250 words) combining problem, gap, key idea, and verified headline results; zero citations unless strictly necessary. |

---

## 2. Target Articles Calibration Protocol (Stage 0)

Glasman-Deal (*Introduction: How to Use This Book*, p. ix) emphasizes that before writing, you must collect **3–4 recent target articles** in your exact subfield and venue to reverse-engineer local conventions rather than guessing.

### Selection Criteria for ICML Target Articles
Choose 3–4 papers that:
1. Were accepted to **ICML** (or closely aligned NeurIPS/ICLR venues) within the last 2–3 years, ideally Oral/Spotlight or from top English-writing labs.
2. Match your **paper archetype**:
   - **Empirical / Methodological** (new algorithm, architecture, training objective, or system)
   - **Theoretical / Statistical** (bounds, sample complexity, convergence guarantees, validated by synthetic/small-scale experiments)
   - **Empirical Study / Analysis / Benchmark** (systematic discovery, scaling laws, diagnostic phenomena)
3. Deal with a closely related problem so you can inspect how reviewers expect claims to be validated (which baselines, datasets, metrics, ablations, and theoretical assumptions are standard).

### What to Reverse-Engineer into `01_target_articles.md`
For each target article, discuss and record:
- **Section Order & Page Budget**: How many pages go to Intro, Related Work (Sec. 2 vs. Sec. 5?), Method/Theory, Experiments, Discussion/Conclusion?
- **Opening Strategy**: How does Sentence 1 establish significance? Does Figure 1 appear on page 1 or page 2?
- **Voice & Tense Conventions**: Active `we` vs. passive? Present Simple vs. Past Simple in Method and Experiments?
- **Validation Bar**: What baselines, seeds/confidence intervals, ablations, and compute details do accepted papers in this sub-area always include?
- **Signature Phrasing**: 5–10 natural sentence patterns for introducing gaps, justifying design choices, framing results, and stating limitations.

---

## 3. Page Budget Heuristics (Scale Proportionally to Your Venue Limit)

Plan the page budget early in `00_paper_hub.md` so writing and experiments stay right-sized (shown below for an **8-page** venue like ICML/UAI/CVPR/ACL; for **9-page NeurIPS** or **10-page ICLR**, add ~0.5–1.0 pp to Method/Theory or Experiments):

| Section | Empirical / Method Paper | Hybrid (Method + Theory) | Theory-First Paper |
| :--- | :---: | :---: | :---: |
| Title + Abstract + Introduction (+ Fig. 1) | 1.25 – 1.5 pp | 1.25 – 1.5 pp | 1.25 – 1.5 pp |
| Related Work (if Sec. 2; else near end) | 0.5 – 0.75 pp | 0.5 – 0.75 pp | 0.5 – 0.75 pp |
| Preliminaries / Problem Setup | 0.5 – 0.75 pp | 0.75 – 1.0 pp | 0.75 – 1.0 pp |
| Proposed Method (+ Algorithm / Fig. 2) | 1.5 – 2.25 pp | 1.25 – 1.75 pp | 1.0 – 1.5 pp |
| Theoretical Analysis (Main Theorems) | 0 – 0.5 pp | 1.0 – 1.5 pp | 2.5 – 3.5 pp |
| Experiments (Main + Ablations + Analysis) | 2.5 – 3.5 pp | 1.75 – 2.25 pp | 0.75 – 1.5 pp |
| Discussion, Limitations & Conclusion | 0.5 – 0.75 pp | 0.5 – 0.75 pp | 0.4 – 0.6 pp |
| **Total Main Body** | **≤ 8.0 pp** | **≤ 8.0 pp** | **≤ 8.0 pp** |

*Rule of thumb*: Push full proofs, extended hyperparameter tables, extra datasets, qualitative dumps, and implementation boilerplate into well-organized **Appendices**, referenced cleanly from the main text.

---

## 4. The Write-While-Experimenting Philosophy

Glasman-Deal repeatedly warns against waiting for a "perfect" completed project before writing:
- **Draft Report Sections Before Finalizing Intro** (Unit 1, p. 1): *"You need to be certain about what you have done and what you have found in order to write the Introduction, and so the best time to write it will be after you have written, or at least drafted, the report sections."*
- **Let Results Refine Aims** (Unit 3, p. 115): *"When you examine your results carefully you may even decide to go back to the Introduction and redefine the original aim(s) in relation to the results you obtained."*
- **Do Not Wait for Perfection** (Unit 2, p. 65; Unit 3, p. 121): Writing while results are still evolving surfaces methodological flaws early and clarifies which imperfections deserve follow-up experiments vs. transparent limitation statements.

### How Writing Drives Experiments in Practice

1. **Contract Before Compute**: Before launching expensive GPU runs, co-author the **Claim–Evidence Matrix** (`02_storyline_and_claims.md`) and register each planned run in `03_experiment_ledger.md` with an explicit ID (`EXP-01`, `EXP-02`, ...), target hypothesis, baselines, metrics, and table/figure destination.
2. **Skeleton Outlines & Tables Early**: Build the whole-paper framework in `06_paper_outline/00_master_outline.md` and section move outlines in `06_paper_outline/experiments.md` using explicit placeholders (do not rush into full prose before ideas stabilize):
   - Markdown: `[TBD: EXP-02 | ImageNet-1K top-1 acc ± std across 3 seeds]`
   - Deferred revision tag when an earlier doc becomes outdated: `[NEEDS-REVISION: explain what changed]`
   - LaTeX:
     ```latex
     % Add to preamble during drafting (remove or disable before submission):
     \newcommand{\tbd}[2]{\textcolor{red}{\textbf{[TBD #1: #2]}}}
     ```
3. **Incremental Ingestion & Backtracking Discipline**: When a batch of experiments finishes:
   - Log exact raw/verified numbers in `03_experiment_ledger.md`.
   - Debrief together like advisor & student: *Do these numbers genuinely prove `CLM-XX` to a skeptical ICML reviewer, and do they contradict anything we agreed on earlier?*
   - **Never silently stretch prose to rescue weak numbers — and never leave stale claims in earlier docs.** Choose one of three honest paths, update affected docs (or tag them `[NEEDS-REVISION: ...]`), and log the pivot in `05_watchouts_and_revisions.md`:
     1. **Design a diagnostic experiment** (`EXP-new`) to isolate why the effect is smaller/noisy.
     2. **Narrow or recalibrate the claim** (e.g., from "universally outperforms" to "achieves consistent gains in the low-data / high-noise regime").
     3. **Document the failure mode or trade-off explicitly** in Method/Results and carry it cleanly into Limitations.
4. **Foreshadow Limitations Early**: Glasman-Deal stresses (pp. 65, 121) that you should **never** mention a methodological or empirical limitation for the first time in the Discussion/Conclusion. Record known trade-offs as watchouts in `05_watchouts_and_revisions.md` and inside Method/Experiments outlines, then synthesize them into actionable future work in Discussion.

---

## 5. Venue Compliance & Submission Gate

Check these non-negotiable venue requirements in `07_review_and_submission_log.md` and via `scripts/audit_paper.py --venue <VENUE> --mode submission`:

1. **Double-Blind Anonymization**:
   - Use the anonymous style option (e.g., `\usepackage{icml202X}` NOT `[accepted]`, `\usepackage{neurips_202X}` NOT `[final]`, `\usepackage{iclr202X_conference}` NOT `\iclrfinalcopy`).
   - Strip author names, affiliations, emails, grant numbers, acknowledgements, non-anonymous GitHub/HuggingFace/project URLs, local paths (`/home/<user>/`), and PDF `Author:` metadata.
   - Cite your own prior work in the **third person** ("Smith et al. (2024) proposed...") rather than "In our previous work (Smith et al., 2024)...".
2. **Page Limit & Venue-Specific Mandatory Sections**:
   - Main body must fit within the venue's strict limit (e.g., **8 pp** ICML/UAI/CVPR/ACL, **9 pp** NeurIPS, **10 pp** ICLR, **7 pp** AAAI).
   - Include venue-required statements/checklists (e.g., **Impact Statement** for ICML, **Paper Checklist** for NeurIPS, **Limitations** for ACL/EMNLP).
3. **Empirical Rigor Expected by ICML Reviewers**:
   - Report uncertainty (mean ± std across multiple random seeds, confidence intervals, or statistical tests where applicable).
   - Compare against strong, fair, properly tuned baselines under matched compute/budget.
   - Document datasets, splits, hyperparameters, and compute resources (in main text or Appendix).
   - State all theoretical assumptions explicitly and verify whether empirical setups satisfy them.
4. **Zero Unresolved Placeholders**:
   - Zero `TBD`, `TODO`, `FIXME`, `XXX`, `??`, `\tbd{`, or broken `\ref`/`\cite` entries.
   - Every headline metric in Abstract and Introduction matches the final Tables/Figures to the exact decimal.
