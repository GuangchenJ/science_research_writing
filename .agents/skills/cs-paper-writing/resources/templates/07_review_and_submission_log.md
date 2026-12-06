# Review, Language Audit & {{VENUE}} Submission Log (Mode 6)

> Load `references/language-and-grammar-audit.md` and `references/ai-conference-craft-and-anti-patterns.md`, and run `scripts/audit_paper.py`. Log every mock {{VENUE}} review critique, language fix, and delivery-gate check here.

## 1. Automated Audit Runs
Record outputs from `scripts/audit_paper.py`:
- **Draft Audit (`--mode draft`)**: `YYYY-MM-DD` — Summary:
- **Submission Gate Audit (`--mode submission`)**: `YYYY-MM-DD` — Status: `[ ] PASS  [ ] FAIL`

## 2. Simulated Harsh {{VENUE}} Review (Top-Venue Reviewer Dimensions)
Role-play a skeptical, time-constrained {{VENUE}} reviewer who has 20 minutes and has **not** read the Appendix:

- **Claims & Evidence**: *(Are claims clearly stated and rigorously substantiated? Any claim outrunning evidence?)*
- **Methods & Evaluation Criteria**: *(Are baselines current, strong, and fairly tuned under matched compute? Are metrics precise?)*
- **Theoretical Claims** *(if any)*: *(Are assumptions realistic/explicit? Any logical gaps or "mathiness"?)*
- **Experimental Designs / Analyses**: *(Multi-seed mean ± std? Controlled ablations isolating the true source of empirical gains?)*
- **Relation to Broader Scientific Literature**: *(Any missing recent/concurrent arXiv work from the last 6–12 months?)*
- **Main-Body Self-Containment**: *(Can pages 1–8 stand alone if the reviewer skips the Appendix?)*
- **External Reviewer Clarity Test**: *(Would an ML researcher outside our narrow sub-area grasp Page 1 + Fig. 1 in 5 minutes?)*

### Actionable Critique Tracker
| Issue ID | Severity (`Critical`/`Major`/`Minor`) | Review Dimension | Reviewer Concern | Resolution (Experiment / Proof / Rewrite / Limitation) | Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **REV-01** | | | | | `open` |
| **REV-02** | | | | | `open` |

## 3. Glasman-Deal + AI Conference 7-Pass Audit
- [ ] **Pass 1 — Tense-as-Meaning**: Intro gap in Present Perfect; Method clearly distinguishes standard vs. our innovation vs. cited work; Results & Abstract tenses deliberate.
- [ ] **Pass 2 — Cohesion & Paragraphing**: Sentence gaps closed; no sentence-initial `So,`; early `Although`; no tennis-match Related Work; prose over bullet walls.
- [ ] **Pass 3 — Attribution & Politeness**: `we` = authors only; citations placed inside exact clause; polite impersonal critique of prior work.
- [ ] **Pass 4 — Articles & Adverbs**: Uncountables clean; meaning-flipping `a`/`the` checked; phonetic `a`/`an` before acronyms (`an MLP`, `a U-Net`); no ambiguous adverb clusters; `, which` vs. `that` clean.
- [ ] **Pass 5 — Results, Causality & Modals**: Zero naked numbers; complex figures framed before viewing; `in` vs. `from` figures; causal strength & modals (`must`/`cannot`/`may not`/`should`) calibrated.
- [ ] **Pass 6 — Echo & Mechanics**: Discussion echoes Intro; zero surprise limitations; Latin/Greek plurals (`criteria`, `analyses`, `matrices`, `phenomena`, `appendices`); zero `!` or contractions; SI units spaced.
- [ ] **Pass 7 — AI Conference Craft & Anti-AI-Slop**: Reverse-outlining topic sentences forms a tight argument; zero LLM clichés (`delve`, `tapestry`, `seamlessly`, `it is worth noting`, excessive `leverage`/`novel`); no "mathiness" or anthropomorphizing suitcase words (`model understands/believes`); every citation verified.

## 4. {{VENUE}} Final Delivery Gate (Must All Be Checked Before Uploading PDF)
- [ ] **Page Limit & File Cap**: Main body (Title through Conclusion) strictly **≤ {{PAGE_LIMIT}} pages** and self-contained; single compiled PDF within {{VENUE}} size cap.
- [ ] **Venue-Required Statement / Checklist**: Required {{VENUE}} statement/checklist included (e.g., Impact Statement for ICML, Paper Checklist for NeurIPS, Limitations for ACL/EMNLP), truthful and appropriately scoped.
- [ ] **LLM / AI Usage Disclosure**: Checked against current {{VENUE}} policy; disclosure statement included if LLMs assisted substantially; 100% of text, equations, and citations human-verified.
- [ ] **Double-Blind Anonymization**: Anonymous {{VENUE}} style option (no `[accepted]`/`[final]`/`\iclrfinalcopy`); zero author names, affiliations, grant numbers, acknowledgements, non-anonymous URLs, local usernames, first-person self-citations, or **PDF `Author:` metadata leaks**.
- [ ] **Zero Placeholders, Stale Revisions & Unverified Citations**: Zero `TBD`, `TODO`, `FIXME`, `XXX`, `??`, `\tbd{`, `[NEEDS-REVISION]`, `[CITE-NEEDED]`, or broken `\ref`/`\cite`.
- [ ] **100% Numeric & Notation Consistency**: Every number in Abstract, Intro, and prose matches final Tables/Figures and `03_experiment_ledger.md`; every equation symbol matches `04_method_and_theory_spec.md`.
- [ ] **Watchouts Cleared**: All active items in `05_watchouts_and_revisions.md` addressed or resolved.
- [ ] **Reproducibility**: Datasets, splits, hyperparameters, multi-seed error bars, and compute documented; anonymized code/supplementary prepared if promised.
- [ ] **LaTeX Compilation**: Zero fatal errors, zero undefined references/citations, zero overflowing margins, legible figures at 100% print scale.
