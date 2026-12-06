# AI Conference Craft, Anti-Patterns & ICML Standards

> **Authority Scope**: **Hilary Glasman-Deal (2010) + your Target ICML Articles remain Priority 1** for paper structure, moves, grammar, and vocabulary. This manual adds **Priority 2 human ML scholarship & official ICML standards** (ICML Author/Reviewer Guidelines, Lipton & Steinhardt's *Troubling Trends in Machine Learning Scholarship*, Steinhardt's *Advice for Authors*) plus **Priority 3 AI-safety hygiene** (preventing citation hallucinations and robotic LLM prose).

---

## 1. The ICML Acceptance Bar: "Correct + (Idea or Result)"

Top ML reviewers handle 4–8 papers per cycle and form a preliminary impression within the **first 5 minutes** (Title + Abstract + Figure 1 + Page 1). An ICML paper must clear two gates simultaneously:

1. **Rigorous Correctness**: Sound math with explicit assumptions; fair, statistically valid experiments (multiple seeds + uncertainty); reproducible details; zero claims outrunning evidence.
2. **Compelling Scientific Value**: Either a genuinely clarifying **idea** (new formulation, mechanism, or theoretical lens) OR a decisive **result** (major empirical breakthrough, tight bound, or revealing diagnostic discovery).
3. **Self-Contained 8-Page Main Body**: ICML reviewers are **not obligated** to read Appendices or supplementary files. Every claim, main equation, core experimental setup, and headline result required to judge acceptance must stand inside the 8-page main body.

### Official ICML Reviewer Evaluation Dimensions
Use these exact dimensions when stress-testing drafts in Mode 6 (`07_review_and_submission_log.md`):
- **Claims & Evidence**: Are all claims clearly stated and rigorously supported by theory or experiments?
- **Methods & Evaluation Criteria**: Do methods, datasets, baselines, and metrics genuinely test the stated problem?
- **Theoretical Claims**: Are proofs correct, assumptions realistic/explicit, and notation consistent?
- **Experimental Designs / Analyses**: Are ablations controlled, hyperparameters fairly tuned, and uncertainty reported?
- **Relation to Broader Scientific Literature**: Are closely related and concurrent works accurately positioned?
- **Clarity, Honesty & Limitations**: Are assumptions, failure modes, and boundaries stated transparently?

---

## 2. Lipton & Steinhardt's Four ML Scholarship Anti-Patterns

Watch out for these four failure modes during advising discussions and record paper-specific guards in `05_watchouts_and_revisions.md`:

| Anti-Pattern | What It Looks Like | Advisor Fix |
| :--- | :--- | :--- |
| **1. Conflating Explanation & Speculation** | Presenting an unverified intuition (*"our loss flattens the loss landscape"*) as established fact. | Separate verified results/proofs from intuition explicitly; test mechanistic explanations via targeted diagnostics (`EXP-XX`) or label them honestly as hypotheses. |
| **2. Obscuring Sources of Empirical Gains** | Claiming a complex new module drove +2% accuracy when the true gain came from stronger augmentation, longer training, or tuned LR schedules. | Run controlled ablations toggling one change at a time under **matched compute & hyperparameter search budgets** across all baselines. |
| **3. "Mathiness"** | Piling on decorative notation or vacuous theorems to create an illusion of rigor where plain English is clearer. | Give plain-English intuition *before* equations; keep every symbol purposeful and verified against `04_method_and_theory_spec.md`. |
| **4. Suitcase Words & Anthropomorphism** | Using vague, human-like terms (*"the model understands / believes / reasons / thinks / wants"*) or umbrella terms (*"improves performance"*). | Replace with precise technical observables (*"reduces ECE by 1.8%"*, *"improves top-1 accuracy"*, *"cuts wall-clock latency by 1.9×"*). Keep terminology strictly consistent — never swap synonyms for the same concept! |

---

## 3. Top 7 ICML Rejection Triggers (and Pre-Emptive Defenses)

1. **Weak or Unfairly Tuned Baselines (#1 empirical rejection)**: Compare against *current* strong SOTA baselines under matched budgets. If a simple baseline performs surprisingly well, analyze *why* instead of hiding it.
2. **Incrementalism Without Insight**: Swapping a component for +0.4% without answering *"why does it work, and when does it fail?"* gets rejected. Pair method changes with mechanistic ablations or theory.
3. **Single-Seed / No Statistical Rigor**: Report **mean ± std across ≥ 3–5 random seeds** (more for RL/high-variance optimization) or bootstrap confidence intervals; reserve *"statistically significant"* strictly for formal tests.
4. **Overclaiming vs. Timid Defensive Writing (Strike the Sweet Spot)**: Never fabricate or promise miracles your experiments don't touch — **and equally, never self-sabotage with GPT-style apologetic disclaimers!** Present your verified contributions with crisp, authoritative confidence; keep necessary caveats concise, non-apologetic, and framed as exciting next steps for the community rather than a laundry list of flaws.
5. **Missing Recent / Concurrent Work**: Perform a fresh arXiv/conference sweep right before submission; cite concurrent papers fairly and contrast cleanly.
6. **Technical / Proof Bugs**: Have someone who did *not* write the proof check every step and assumption in the Appendix.
7. **Desk-Rejection Traps**: Exceeding 8 main-body pages; leaking identity via `[accepted]`, non-anonymous repo URLs, first-person self-citations, local paths, or **PDF `Author:` metadata**; exceeding the 50 MB single-PDF cap; omitting the mandatory **Impact Statement**.

---

## 4. ML Figure, Table & Prose Craft

### Visuals Are Core Content (Design Early!)
- **Figure 1 (Page 1–2 Teaser)**: A time-pressed reviewer should grasp *what breaks in prior work* and *our core insight/payoff* from Figure 1 + its caption alone.
- **Figure 2 (Method Pipeline)**: Every module/arrow in Figure 2 must map 1-to-1 to the equations and subsection names in Section 3.
- **Publication-Grade Tables**: Use clean minimal-ink `booktabs` (`\toprule`, `\midrule`, `\bottomrule` — no vertical gridlines); mark metric direction (`Acc ↑`, `Loss ↓`); **bold** the best and underline second-best; include uncertainty (`± std`); write **self-contained captions** stating dataset, metric, and takeaway.
- **Legibility**: Check font sizes in plots at 100% two-column print scale; use colorblind-safe palettes and distinct line styles/markers.

### Prose Discipline (Reinforcing Glasman-Deal Unit 1 & Steinhardt)
- **Reverse Outlining** *(operationalizing Glasman-Deal's "Helicopter Ride Over Paris", Unit 1 pp. 12–15)*: Extract *only* the first sentence (topic sentence) of every paragraph in a section and read them back-to-back. If the sequence does not form a watertight argument, restructure paragraphs *before* sentence polishing.
- **One Paragraph, One Message**: State the core point in Sentence 1; close every sentence-to-sentence gap explicitly using Glasman-Deal's four connection mechanisms (overlap, pro-form, semicolon/relative clause, accurate signalling connector).
- **Flowing Prose Over Bullet Walls**: Outside the Intro **Contributions** list and Experiment **Research Questions**, write cohesive academic paragraphs rather than raw bullet lists.
- **External Reviewer Test**: 1–2 weeks before submission, have an ML peer outside your narrow sub-area read Abstract + Intro + Figure 1. If the motivation or main insight is unclear, de-jargonize immediately.

---

## 5. Zero-Hallucination Citation & ICML LLM Policy

### Strict Citation Integrity
LLMs frequently hallucinate paper titles, authors, venues, years, or arXiv IDs.
- **NEVER fabricate a `\cite{...}` key or BibTeX entry from memory.**
- Every citation added to `paper_workspace/` or `.tex` must come from: (a) the user's verified `.bib` file, or (b) a live lookup (arXiv, Semantic Scholar, CrossRef, DBLP, or official proceedings) verified for exact title, authors, year, and venue.
- If a citation is still needed during discussion or outlining, insert `[CITE-NEEDED: topic or author hint]` — tracked automatically by `scripts/audit_icml_paper.py` and blocked in `--mode submission`!

### ICML LLM / Generative AI Usage Policy
- **100% Human Accountability**: Authors bear full responsibility for every word, equation, proof, result, and citation in the manuscript — hallucinated references or unverified AI errors carry severe ethical penalties.
- **Transparent Disclosure**: Check the current ICML call for papers for its **LLM Usage Disclosure** requirement (typically an unpaginated note/statement when LLMs contributed substantially to ideation, code, proofs, or drafting; minor grammar/spellchecking usually does not require heavy disclosure).

---

## 6. Anti-AI-Slop & Anti-Defensive-Writing Guide

ICML reviewers immediately distrust manuscripts saturated with robotic AI phrasing — and they penalize manuscripts that apologize for themselves. Audit and purge **both** signatures:

### A. Purge Robotic LLM Clichés ("AI-Slop")
- **Overused LLM Buzzwords**: *delve (into)*, *rich tapestry*, *beacon*, *testament to*, *in the realm of*, *multifaceted*, *intricate*, *pivotal*, *poised to*, *revolutionize*, *game-changer*, *cutting-edge paradigm*, *seamlessly*, *meticulously*, *foster*, *harness(ing)*, *unlock(ing)*.
- **Empty Filler Openers**: *"It is worth noting that..."*, *"It is important to note that..."*, *"In recent years, deep learning has achieved remarkable success..."* → Cut the filler and open directly with the sharp scientific tension!
- **Empty Hype**: Repeating *"leverage"* 15 times or calling trivial tweaks *"groundbreaking"* (replace *"leverage"* with exact verbs: *use, exploit, apply, condition on*).

### B. Purge GPT-Style Defensive Writing (Never Self-Sabotage!)
LLMs default to overly cautious, self-undercutting disclaimers that shrink a strong paper's impact and hand reviewers ready-made rejection bullet points:
- **Never volunteer insignificant or invisible weaknesses** (Glasman-Deal Unit 2 p. 66, Unit 3 p. 121): Do not invent disclaimers for minor edge cases nobody asked about.
- **Cut self-defeating qualifiers**: Never write *"our method suffers from..."*, *"a major limitation of our work is..."*, *"merely a preliminary attempt"*, *"only a modest first step"*, or stacked hedges (*"seem to suggest that X may somewhat improve..."*).
- **Sell verified value boldly & tell an inspiring story**:
  - Highlight the **conceptual insight** and **why it inspires the ML community** (a clean principle, surprising empirical phenomenon, or generalizable mechanism — not just a leaderboard tweak).
  - Use Glasman-Deal's confident positive vocabulary (*substantial, striking, consistent, principled, compelling, effective*) and **Present Simple** for solid, reproducible findings (Units 1, 3, 4, 5).
  - When a brief Limitations note is needed for ICML, **minimize space spent on it**, anchor it directly next to a verified strength (*"While we focus on [scope] where [Method] achieves [strong gain], extending this principle to [domain] opens an exciting avenue for future work"*), and frame it forward as an invitation to the community (`future work should...`).
