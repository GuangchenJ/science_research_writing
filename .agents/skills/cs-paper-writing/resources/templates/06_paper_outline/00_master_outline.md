# Master Paper Framework & Narrative Arc (`00_master_outline.md`)

> **Role**: Bird's-eye skeleton of the entire {{VENUE}} paper. Evolve this file continuously through advisor discussions *before* drafting LaTeX prose. If you read this document from top to bottom, the whole paper's logic should click seamlessly.

---

## 1. One-Paragraph Story Spine (Compelling & Community-Inspiring)
1. **Context & High Stakes**: *(Why does this area matter right now?)*
2. **Sharp Bottleneck / Gap**: *(What concrete flaw limits prior paradigms?)*
3. **The "Aha!" Insight & Clean Solution**: *(What is our memorable, principled idea?)*
4. **Decisive Verified Payoff**: *(Which theory + experiments prove it convincingly? `[TBD: EXP-01]` until verified)*
5. **Community Inspiration & Forward Horizon**: *(What broader lesson or exciting future avenue does this unlock for the ML community?)*

---

## 2. Section-by-Section Skeleton & Page Budget (Target ≤ {{PAGE_LIMIT}}.0 Pages — {{VENUE}} {{YEAR}})

| Sec | Section Title (Working) | Core Goal (1 Sentence) | Key Claims / RQs Covered | Visuals (Figs / Tables / Algs) | Target Pages | Outline File |
| :---: | :--- | :--- | :--- | :--- | :---: | :--- |
| — | **Title & Abstract** | Standalone pitch + verified headline payoff | All verified `CLM` | — | 0.25 | `abstract_title.md` |
| **1** | **Introduction** | Broad → Narrow funnel to gap + contributions | `CLM-01`..`CLM-04` | **Fig. 1** (Teaser / Gap visual) | 1.25 | `introduction.md` |
| **2** | **Related Work** *(or Sec. 5)* | Group prior paradigms cleanly; sharpen our contrast | Gap framing | *(Optional comparison table)* | 0.50 | `related_work.md` |
| **3** | **Preliminaries & Method** | Wall-before-bricks formulation + justified design + theory | `CLM-02`, `CLM-03`, `THM-01` | **Fig. 2** (Overview), **Alg. 1** | 2.50 | `method.md` |
| **4** | **Experiments** | Answer `RQ1`–`RQk` with evaluated results & ablations | `CLM-01`..`CLM-04`, `EXP-01`..`EXP-04` | **Table 1**, **Table 2**, **Fig. 3**, **Fig. 4** | 2.75 | `experiments.md` |
| **5** | **Discussion, Limitations & Conclusion** | Echo Intro → map to field → honest limits → future work | Synthesizes all | — | 0.75 | `discussion_conclusion.md` |
| — | **Venue-Required Statement / Checklist** *(excluded from {{PAGE_LIMIT}} pp if applicable)* | Broader impact / ethics / checklist per {{VENUE}} CFP | {{VENUE}} policy | — | ~0.25 | `discussion_conclusion.md` |
| **App.** | **Appendix / Supplement** *(apply the venue's rules)* | Proofs, reproducibility details, and additional evidence linked to a main-text claim | Main-text claims as needed | Supporting proofs, tables, and figures | As needed | [appendix.md](appendix.md) |

---

## 3. Master Visual Asset Map (Every Figure & Table Must Earn Its Space!)

| Asset | Location | Linked `EXP-XX` / `THM-XX` | One-Sentence Takeaway Message | Status (`idea` / `sketch` / `draft` / `final`) |
| :--- | :--- | :--- | :--- | :--- |
| **Fig. 1** | Intro (p. 1–2) | Motivation / `EXP-01` | | `idea` |
| **Fig. 2** | Method | Method architecture | | `idea` |
| **Alg. 1** | Method | Core algorithm | | `idea` |
| **Table 1** | Sec. 4.1 | `EXP-01` | | `idea` |
| **Table 2** | Sec. 4.2 | `EXP-02` | | `idea` |
| **Fig. 3** | Sec. 4.3 | `EXP-03` | | `idea` |

---

## 4. Cross-Section Consistency Links (Hourglass Checks)
- **Intro Gap ↔ Discussion Resolution**: Does Section 5 directly answer the exact gap set up in Section 1 using echoing terms?
- **Method Constraints ↔ Discussion Limitations**: Is every limitation in Section 5 foreshadowed earlier in Section 3 or Section 4?
- **Claims ↔ Tables/Figures**: Does every bullet in Intro Contributions point to a verified result in `03_experiment_ledger.md`?
- **Main Text ↔ Appendix**: Does each supplement piece have a precise callout, and does the main text give the assumptions and evidence needed to follow its argument?

---

## 5. Framework Revision History
- `YYYY-MM-DD`: Initial master framework skeleton created.
