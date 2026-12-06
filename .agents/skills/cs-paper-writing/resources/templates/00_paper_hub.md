# Paper Hub — Advisor & Author Master Dashboard

> **Role**: Single source of truth across co-thinking and co-authoring sessions. Read this file and `05_watchouts_and_revisions.md` first at the start of every session, and update **Session Handoff** + **Pending Revisions** before wrapping up.

## 1. Project Metadata
- **Working Title**: `{{WORKING_TITLE}}`
- **Target Venue**: `{{VENUE}} {{YEAR}}` (Main body limit: **{{PAGE_LIMIT}} pages** + references/appendices per venue CFP)
- **Submission Deadline**: `YYYY-MM-DD` (Abstract deadline: `YYYY-MM-DD`)
- **Paper Archetype**: `[ ] Empirical / Method  [ ] Hybrid (Method + Theory)  [ ] Theory-First  [ ] Empirical Analysis`
- **LaTeX Source Path**: `../latex/` *(optional — only needed once ready to draft `.tex`)*
- **Code / Experiment Repo Path**: `../` *(update if different)*
- **Current Focus Mode**: `Mode 0 — Target Venue ({{VENUE}}) Calibration & Initial Brainstorming`

## 2. Living Documents Progress Tracker
| Working Area | Living Document(s) | Status | Notes |
| :--- | :--- | :--- | :--- |
| **Target Calibration** | `01_target_articles.md` | `not_started` | 3–4 recent {{VENUE}} papers |
| **Storyline & Claims** | `02_storyline_and_claims.md` | `not_started` | Core gap + Claim–Evidence Contract |
| **Experiment Plan & Logs** | `03_experiment_ledger.md` | `not_started` | Synced iteratively as runs complete |
| **Method & Theory Spec** | `04_method_and_theory_spec.md` | `not_started` | Notation + design justifications |
| **Watchouts & Revisions** | `05_watchouts_and_revisions.md` | `active` | Traps, foreshadowing & backtrack log |
| **Whole-Paper Framework** | `06_paper_outline/00_master_outline.md` + section outlines | `not_started` | Evolving skeleton (outline before prose!) |
| **Review & Delivery Gate** | `07_review_and_submission_log.md` | `not_started` | Mock review, 7-pass audit & submission gate |

## 3. Main Body Page Budget Tracker (Target ≤ {{PAGE_LIMIT}}.0 Pages)
| Section | Target Pages | Current Est. | Linked Outline |
| :--- | :---: | :---: | :--- |
| Title + Abstract + Introduction (+ Fig. 1) | 1.5 | 0.0 | `06_paper_outline/introduction.md` |
| Related Work (Sec. 2 or Sec. 5?) | 0.5 | 0.0 | `06_paper_outline/related_work.md` |
| Preliminaries & Proposed Method (+ Alg./Theory) | 2.5 | 0.0 | `06_paper_outline/method.md` |
| Experiments & Analysis (Tables + Ablations) | 2.75 | 0.0 | `06_paper_outline/experiments.md` |
| Discussion, Limitations & Conclusion | 0.75 | 0.0 | `06_paper_outline/discussion_conclusion.md` |
| **Main Body Total (Must be ≤ {{PAGE_LIMIT}}.0)** | **{{PAGE_LIMIT}}.0** | **0.0** | |
| Venue-Specific Statement / Checklist *(if required, e.g., ICML Impact / NeurIPS Checklist)* | ~0.25 | 0.0 | `06_paper_outline/discussion_conclusion.md` |

## 4. Open Questions & Active Debates (Next Discussion Agenda)
- [ ] **Q1**: *(What core technical, framing, or experimental question should we think through next?)*
- [ ] **Q2**:

## 5. Pending Backtrack / Revision Flags
List any earlier documents currently tagged with `[NEEDS-REVISION: ...]` after a recent pivot or experiment surprise:
- [ ] *(None currently pending — see `05_watchouts_and_revisions.md` for full history)*

## 6. Session Handoff Notes
- **Last Session Summary**:
- **Key Decisions & Watchouts Added**:
- **Experiments Currently Running**:
- **Next Session Focus**:
