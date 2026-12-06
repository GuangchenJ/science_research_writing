# Language & Grammar Copy-Editing Audit Playbook (Stage 6)

Use this playbook during **Stage 6 (Pre-Submission Polish)** alongside `scripts/audit_icml_paper.py`. It consolidates every "invisible/hidden error" highlighted across Units 1–5 of Glasman-Deal (2010) — errors that remain **grammatically valid** (so standard spellcheckers miss them) yet silently distort scientific meaning.

---

## Pass 1: Tense-as-Meaning Audit
Check every tense transition intentionally — *"tense changes are always meaningful"* (Unit 1, p. 7):
- [ ] **Introduction — Gap**: Are unresolved gaps in **Present Perfect** (`little attention has been paid`, `few methods have addressed`) rather than Past Simple (`was paid`), which implies the issue ended in the past?
- [ ] **Method — Innovation Attribution**: Can a reader clearly separate **standard existing mechanisms** (`Present Simple`) from **what we ran experimentally** (`Past Simple` / active `we`) and **what cited papers did** (explicit attribution + in-clause citation)?
- [ ] **Results — Strength of Claims**: Are empirical observations scoped to our runs (`Past Simple`), while generalizable behaviors/properties we stand behind use `Present Simple` intentionally?
- [ ] **Abstract**: Present Simple for background/gap/paper actions; deliberate tense for methodology/results/achievements?

## Pass 2: Cohesion & Paragraph Architecture Audit
- [ ] **The "Full Stop → Capital Letter" Test** (Unit 1, p. 7): Read consecutive sentence pairs. Is each gap closed via (1) lexical overlap, (2) explicit pro-form (`This constraint`, not bare ambiguous `This`), (3) semicolon/relative clause, or (4) accurate signalling connector?
- [ ] **Connector Accuracy**:
  - Zero sentence-initial `So,` for results.
  - `since` and `while` free of temporal ambiguity (`because` / `whereas` if unclear).
  - `conversely` / `on the contrary` used **only** for exact opposites.
  - Concession signals placed **early** (`Although A, B` instead of `A, but B`).
- [ ] **Skimming ("Helicopter") Test** (Unit 1, pp. 12–15): Read *only* the first sentence of every paragraph in the paper. Does it produce a coherent summary? Eliminate single-sentence paragraph clusters and bloated walls of text.
- [ ] **No "Tennis Match" Related Work**: Prior studies grouped by paradigm/mechanism, not ping-ponging `However` / `On the other hand`.
- [ ] **Top-Down "Wall Before Bricks"**: Every section and major subsection opens with a conceptual overview before equations or granular metrics.

## Pass 3: Attribution, Citations & Voice Audit
- [ ] **Active `we` Discipline**: `we` refers strictly to the paper's authors — never humanity/readers in general (`It is well known that...` instead of `We know that...`).
- [ ] **In-Clause Citation Placement** (pp. 22, 64, 142): Citations sit directly beside the cited claim/baseline, never dumped lazily at sentence-end where they could accidentally credit prior work with our contribution!
- [ ] **Politeness / "Supervisor Test"** (p. 39): Critiques of prior work are technical, impersonal, and respectful (avoid dismissive words like `failed miserably`, `wrong`, `useless`).

## Pass 4: Articles (`a`/`an`/`the`/`∅`) & Adverb Location Audit
- [ ] **Uncountable Traps**: No `an evidence`, `researches`, `informations`, `equipments`, `knowledges`, `advices`, `a progress`.
- [ ] **Meaning-Flipping `a` vs. `the`**: Check key technical statements (`a relationship` vs. `the relationship`, `two layers` vs. `the two layers`).
- [ ] **Phonetic `a` vs. `an`** before ML acronyms (`an MLP`, `an LLM`, `an LSTM`, `an NLP`, `an RNN`, `an SGD`, `an F1`, `an ODE`, vs. `a U-Net`, `a GPU`, `a ViT`, `a uniform`).
- [ ] **Adverb & Prepositional Clusters** (Unit 2, pp. 56–57): Scan sentences with 2+ trailing prepositional/adverbial phrases; front sentence-level modifiers or split overloaded sentences.
- [ ] **Relative Clauses**: Non-restrictive parenthetical clauses use `, which`; restrictive defining clauses use `that` (without comma).

## Pass 5: Results, Causality & Modal Calibration Audit
- [ ] **Zero Naked Numbers** (Unit 3, p. 103): Every key table/figure has prose explaining *what the numbers mean* (evaluation), *why* (explanation), and *what they suggest* (implication).
- [ ] **Pre-Figure Framing** (p. 116): Complex/multi-curve plots have their takeaway stated *before* inviting the reader to inspect them.
- [ ] **`in` vs. `from` Figures/Tables** (p. 139): `in Table 1` (appears directly) vs. `from Table 1` (deduced/inferred).
- [ ] **Causal Direction & Risk**: Verify `result from` vs. `result in`, `a cause of` vs. `the cause of`; downgrade unproven causal verbs (`causes`) to associative (`is associated with`, `correlates with`) or hedged forms without over-hedging into vagueness.
- [ ] **Modal Precision** (Unit 4, pp. 158–166):
  - No `must` for directly proven facts (remove modal!).
  - No `must not` where "impossible" is meant (use `cannot` / `cannot have`).
  - `cannot` (impossible) vs. `may not` (possibly not).
  - `was able to` (specific past success) vs. `could` (general past ability).
  - `future work should` (community invitation) vs. `future work will` (your own next project).

## Pass 6: Discussion Echo, Mechanics & ICML Delivery Audit
- [ ] **Discussion Echo**: Terminology in Discussion/Conclusion matches Introduction/Method/Results consistently; zero new results or surprise first-time limitations introduced in Discussion.
- [ ] **Latin/Greek Plurals** (Appendix C): `criterion/criteria`, `datum/data`, `analysis/analyses`, `basis/bases`, `axis/axes`, `hypothesis/hypotheses`, `appendix/appendices`, `matrix/matrices`, `index/indices`, `phenomenon/phenomena`, `formula/formulae` (or `formulas`), `spectrum/spectra`, `radius/radii`.
- [ ] **Style Hygiene**: Zero exclamation marks (`!`) in prose; zero contractions (`don't`, `can't`, `it's`); proper SI spacing (`10 ms`, no period after SI symbols); correct Latin abbreviations (`i.e.`, `e.g.`, `cf.`, `et al.`, `vs.`).
- [ ] **Cross-Paper Sync**: All numbers in Abstract/Intro/Text match Tables/Figures; all symbols match `04_method_and_theory_spec.md`; zero `TBD`/`TODO`/`??`/`[CITE-NEEDED]`; double-blind clean (including PDF `Author` metadata); Impact Statement present; main body ≤ 8 pages.

## Pass 7: AI Conference Craft, Reverse Outlining & Anti-AI-Slop Audit
Load `references/ai-conference-craft-and-anti-patterns.md` for full rationale:
- [ ] **Reverse-Outlining Check**: Extract *only* the first sentence of every paragraph in each section — verify they form a tight, logical narrative without leaps or repetition.
- [ ] **Purge LLM Clichés & Defensive Writing ("Anti-AI-Slop & Anti-Self-Sabotage")**: Strip out telltale AI buzzwords (`delve`, `tapestry`, `beacon`, `testament to`, `in the realm of`, `multifaceted`, `pivotal`, `poised to`, `revolutionize`, `seamlessly`, `game-changer`), filler openers (`It is worth/important to note that...`), AND GPT-style self-defeating disclaimers (`our method suffers from`, `a major limitation of our`, `merely a preliminary`, `seem to suggest`, `may somewhat`). State verified achievements boldly and inspire the community!
- [ ] **Lipton & Steinhardt Check**: Separate verified explanation from speculation; cut decorative "mathiness"; replace anthropomorphizing suitcase words (`the model understands/believes/thinks/wants`) and vague `"performance"` with exact measurable metrics; use consistent terminology (no synonym-swapping for the same concept).
- [ ] **Prose Over Bullet Walls**: Convert raw bullet lists in Method/Experiments/Discussion into cohesive academic paragraphs (keep bullets mainly for Intro Contributions and Experiment RQs).
- [ ] **Citation & LLM Policy Verification**: Every `\cite{...}` verified against `.bib` / official proceedings (zero hallucinated citations); check current ICML LLM disclosure statement requirements.
- [ ] **Self-Contained 8-Page Main Body**: Confirm that a reviewer who reads *only* pages 1–8 (without opening the Appendix) can evaluate all core claims, main equations, and key empirical comparisons.
