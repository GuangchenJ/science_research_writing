# ICML Paper Writing Advisor Skill

A portable Agent Skill that turns an AI coding agent into an **ICML research & writing advisor (导师式协同伙伴)** — thinking and discussing *with* you across sessions while you run experiments, grounded in Hilary Glasman-Deal's *Science Research Writing: For Non-Native Speakers of English* (Imperial College Press, 2010).

## Core Design Philosophy

1. **Advisor First — Never One-Shot Paper Dumping**: The agent does **not** rush to write your paper for you. Its default mode is focused Socratic dialogue (2–4 sharp questions per turn, constructive ICML Area Chair pushback) that helps you think clearly about framing, claims, method design, and experiments. Full prose drafting happens *only* when an outline is aligned and you explicitly ask to draft it.
2. **Three Living Outputs Grown Through Discussion (`paper_workspace/`)**:
   - **Watchouts & Pitfalls** (`05_watchouts_and_revisions.md` + per-section Watchouts): reviewer traps, overclaiming risks, foreshadowing reminders, notation hazards, and Glasman-Deal writing traps specific to your paper.
   - **Structured Thinking & Research Docs** (`00_paper_hub.md` through `04_method_and_theory_spec.md`): target ICML articles, storyline & Claim–Evidence Contract, verified experiment ledger, notation & design-choice justifications.
   - **Incrementally Evolving Paper Framework** (`06_paper_outline/00_master_outline.md` + 6 section outlines): grows organically from story spine → move-by-move outline → topic sentences & table/figure specs → final `.tex`.
3. **Agent-Maintained Living Sync (No Stale Docs)**: Real research changes mid-flight. Whenever a new discussion point or experimental result supersedes earlier notes, the agent **proactively edits the affected earlier `.md` files directly** (briefly noting what changed and recording major shifts in `05_watchouts_and_revisions.md`) so the workspace always stays clean and up-to-date — only pausing to discuss when a genuine strategic fork arises.
4. **Human-First Writing Authority Hierarchy**:
   - **Priority 1**: Hilary Glasman-Deal (*Science Research Writing*, 2010) + your Target ICML Articles — full distillation of Units 1–5 and Appendices A–D (hourglass symmetry, section Move models, "wall before bricks", tense-as-meaning, cohesion/signalling, passives & `a`/`the`, frequency/quantity/causality calibration, modal truth-value traps, abstract/title craft).
   - **Priority 2**: Human ML scholarship & official ICML standards (ICML Author/Reviewer Guidelines, Lipton & Steinhardt's *Troubling Trends* & *Advice for Authors* — self-contained 8-page main body, controlled ablations, anti-"mathiness", avoiding suitcase words, teaser/pipeline figures, mock review aligned with the ICML reviewer form).
   - **Priority 3**: AI-assistance safety guardrails only (zero hallucinated numbers/citations via `[TBD]` / `[CITE-NEEDED]`, purging LLM prose clichés, and automated PDF/LaTeX compliance auditing).
5. **Confident, Community-Inspiring Storytelling (Anti-Defensive Writing)**: Eliminates GPT-style apologetic disclaimers and self-sabotaging hedging. Anchored in Glasman-Deal's persuasion craft, the advisor helps craft an inspiring *"Aha!"* narrative, showcases verified strengths boldly, never volunteers invisible flaws, and frames any necessary scope boundaries briefly alongside strengths as exciting future directions for the community.
6. **Write-While-Experimenting + ICML Delivery Gate**: Standardized placeholders (`[TBD: EXP-XX]`, `[CITE-NEEDED: ...]`, `\tbd{EXP-XX}{...}`), zero fabricated metrics or citations, and an automated audit script covering placeholders, pending `[NEEDS-REVISION]` flags, claim–experiment sync, double-blind anonymization (including **PDF `Author:` metadata**), mandatory Impact Statement, cross-references, Glasman-Deal / anti-AI-slop / anti-defensive-writing warnings, and the 8-page main body limit.

---

## Repository Structure

```text
.agents/skills/icml-paper-writing/
├── SKILL.md                                     # Main advisor operating system & drafting gate
├── references/                                  # Progressive-disclosure manuals (loaded on demand)
│   ├── advisor-dialogue-and-revision-protocol.md # Advisor persona, Socratic bank, watchouts & doc sync
│   ├── ai-conference-craft-and-anti-patterns.md # ICML standards, Lipton & Steinhardt, visuals, anti-AI-slop
│   ├── icml-adaptation-and-workflow.md          # Hourglass symmetry, target articles, 8-page budget, ICML rules
│   ├── unit1-introduction-and-related-work.md   # Unit 1: 4-component model, tenses, signalling, vocab
│   ├── unit2-methodology-and-theory.md          # Unit 2: Menu model, passives, a/the, adverbs, vocab
│   ├── unit3-experiments-and-results.md         # Unit 3: Results menu, sequence, frequency, quantity, causality
│   ├── unit4-discussion-limitations-conclusion.md # Unit 4: Reverse hourglass, modals, limitations, Impact Statement
│   ├── unit5-abstract-and-title.md              # Unit 5: Abstract models, tense matrix, title grammar
│   ├── language-and-grammar-audit.md            # Mode 6: 6-pass copy-editing audit playbook
│   └── vocabulary-and-appendices.md             # Appendices A–D quick lookup
├── resources/templates/                         # Living Markdown workspace templates (14 files)
│   ├── 00_paper_hub.md                          # Master dashboard, open debates & pending revisions
│   ├── 01_target_articles.md                    # Reverse-engineering 3–4 recent ICML papers
│   ├── 02_storyline_and_claims.md               # Core thesis, Claim–Evidence Contract & pivot defenses
│   ├── 03_experiment_ledger.md                  # Living experiment plan, verified metrics & anomalies
│   ├── 04_method_and_theory_spec.md             # Notation table, design justifications & proof tracker
│   ├── 05_watchouts_and_revisions.md            # Global watchouts, backtrack revision log & open tensions
│   ├── 06_paper_outline/                        # Whole-paper skeleton + 6 section outlines w/ watchouts
│   │   ├── 00_master_outline.md
│   │   ├── abstract_title.md
│   │   ├── introduction.md
│   │   ├── related_work.md
│   │   ├── method.md
│   │   ├── experiments.md
│   │   └── discussion_conclusion.md
│   └── 07_review_and_submission_log.md          # Mock ICML review, 6-pass audit & delivery gate
└── scripts/
    ├── init_paper_workspace.py                  # Safe, idempotent workspace initializer
    └── audit_icml_paper.py                      # Draft status report & strict ICML submission gate
```

---

## How to Use in Your ICML Paper Projects

### Option 1: Antigravity (Workspace or Global)
- **Project-local**: Copy `.agents/skills/icml-paper-writing/` into your ICML paper repo's `.agents/skills/` directory.
- **Global (all projects on your machine)**:
  ```bash
  mkdir -p ~/.gemini/config/skills
  ln -s "$(pwd)/.agents/skills/icml-paper-writing" ~/.gemini/config/skills/icml-paper-writing
  ```

### Option 2: Claude Code / Codex / Cursor / Other Agent-Skill Tools
Copy or symlink `.agents/skills/icml-paper-writing` into your tool's skill folder (e.g., `.claude/skills/icml-paper-writing/` or `~/.claude/skills/icml-paper-writing/`).

---

## Quick Start Inside a Paper Repository

1. **Initialize the collaborative workspace** (or ask your AI agent to start `icml-paper-writing`):
   ```bash
   python3 .agents/skills/icml-paper-writing/scripts/init_paper_workspace.py \
     --target ./paper_workspace \
     --title "Your Working ICML Paper Title" \
     --year 2026
   ```
2. **Discuss iteratively across sessions while running experiments**:
   - **Brainstorm & Calibrate**: Reverse-engineer 3–4 target ICML papers (`01_target_articles.md`), sharpen claims (`02_storyline_and_claims.md`), plan decisive experiments (`03_experiment_ledger.md`), and capture early traps (`05_watchouts_and_revisions.md`).
   - **Build the Paper Framework First**: Evolve `06_paper_outline/00_master_outline.md` and section move plans grounded in Glasman-Deal Units 1–5 *before* drafting `.tex`.
   - **Backtrack Explicitly When Reality Pushes Back**: Debrief new results/failures together, revise superseded claims/outlines, or mark downstream files `[NEEDS-REVISION: reason]` so nothing goes stale.
   - **Draft & Polish When Ready**: Move from aligned outline to `.tex` one section at a time, locking Intro, Related Work, Abstract, and Title last.
3. **Run the audit script**:
   ```bash
   # During active discussion & experiments (non-blocking progress report):
   python3 .agents/skills/icml-paper-writing/scripts/audit_icml_paper.py \
     --workspace ./paper_workspace --tex ./latex --mode draft

   # Before ICML submission (strict delivery gate — exits non-zero on blockers):
   python3 .agents/skills/icml-paper-writing/scripts/audit_icml_paper.py \
     --workspace ./paper_workspace --tex ./latex --pdf ./latex/main.pdf --mode submission
   ```

## Attribution
Writing models, grammar principles, and vocabulary classifications are distilled from Hilary Glasman-Deal, *Science Research Writing: For Non-Native Speakers of English* (Imperial College Press, 2010), adapted into an interactive, advisor-led ICML workflow.
