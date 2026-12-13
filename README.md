# CS / AI Conference Paper Writing Advisor Skill (`cs-paper-writing`)

A portable Agent Skill that turns an AI coding agent into an **interactive CS / AI research & writing advisor (导师式协同伙伴)** — thinking and discussing *with* you across sessions while you run experiments, grounded in Hilary Glasman-Deal's *Science Research Writing: For Non-Native Speakers of English* (Imperial College Press, 2010).

Works across **ICML, NeurIPS, ICLR, UAI, AAAI, CVPR/ICCV/ECCV, ACL/EMNLP**, or any custom CS venue via pluggable `--venue` profiles.

## Core Design Philosophy

1. **Advisor First — Never One-Shot Paper Dumping**: Default mode is focused Socratic dialogue (2–4 sharp questions per turn, constructive Area Chair pushback) that helps you think clearly about framing, claims, method design, and experiments. Full prose drafting happens *only* when an outline is aligned and you explicitly ask to draft it.
2. **Three Living Outputs Grown Through Discussion (`paper_workspace/`)**:
   - **Watchouts & Pitfalls** (`05_watchouts_and_revisions.md` + per-section Watchouts): reviewer traps, foreshadowing reminders, notation hazards, and Glasman-Deal writing traps specific to your paper.
   - **Structured Thinking & Research Docs** (`00_paper_hub.md` through `04_method_and_theory_spec.md`): target venue articles, storyline & Claim–Evidence Contract, verified experiment ledger, notation & design-choice justifications.
   - **Incrementally Evolving Paper Framework** (`06_paper_outline/00_master_outline.md` + 6 section outlines): grows organically from story spine → move-by-move outline → topic sentences & table/figure specs → final `.tex`.
3. **Agent-Maintained Living Sync (No Stale Docs)**: Whenever a new discussion point or experimental result supersedes earlier notes, the agent **proactively edits the affected earlier `.md` files directly** so the workspace always stays clean and up-to-date — only pausing to discuss when a genuine strategic fork arises.
4. **Human-First Writing Authority Hierarchy**:
   - **Priority 1**: Hilary Glasman-Deal (*Science Research Writing*, 2010) + your Target Venue Articles — full distillation of Units 1–5 and Appendices A–D.
   - **Priority 2**: Human CS/ML scholarship & official venue standards (Lipton & Steinhardt's *Troubling Trends* & *Advice for Authors*, ICML / NeurIPS / ICLR / UAI / ACL venue profiles).
   - **Priority 3**: AI-assistance safety guardrails only (zero fabricated metrics/citations via `[TBD]` / `[CITE-NEEDED]`, purging LLM prose clichés, and automated compliance auditing).
5. **Confident, Community-Inspiring Storytelling (Anti-Defensive Writing)**: Eliminates GPT-style apologetic disclaimers and self-sabotaging hedging. Anchored in Glasman-Deal's persuasion craft, the advisor helps craft an inspiring *"Aha!"* narrative, showcases verified strengths boldly, never volunteers invisible flaws, and frames any necessary scope boundaries briefly alongside strengths as exciting future directions for the community.
6. **Multi-Venue Delivery Gate**: `init_paper_workspace.py` and `audit_paper.py` accept `--venue` (`ICML`, `NeurIPS`, `ICLR`, `UAI`, `AAAI`, `CVPR`, `ACL`, or custom) and `--page-limit`, checking placeholders, citations, double-blind anonymization (including **PDF `Author:` metadata**), venue-required sections, Glasman-Deal / anti-AI-slop / anti-defensive-writing warnings, and page limits.

---

## Repository Structure

```text
.agents/skills/cs-paper-writing/
├── SKILL.md                                     # Main advisor operating system & drafting gate
├── references/                                  # Progressive-disclosure manuals (loaded on demand)
│   ├── advisor-dialogue-and-revision-protocol.md # Advisor persona, Socratic bank, watchouts & doc sync
│   ├── ai-conference-craft-and-anti-patterns.md # CS/AI standards, Lipton & Steinhardt, visuals, anti-AI-slop
│   ├── venue-adaptation-and-workflow.md         # Multi-venue profiles (ICML/NeurIPS/ICLR/UAI/AAAI/CVPR/ACL)
│   ├── unit1-introduction-and-related-work.md   # Unit 1: 4-component model, tenses, signalling, vocab
│   ├── unit2-methodology-and-theory.md          # Unit 2: Menu model, passives, a/the, adverbs, vocab
│   ├── unit3-experiments-and-results.md         # Unit 3: Results menu, sequence, frequency, quantity, causality
│   ├── unit4-discussion-limitations-conclusion.md # Unit 4: Reverse hourglass, modals, scope & future work
│   ├── unit5-abstract-and-title.md              # Unit 5: Abstract models, tense matrix, title grammar
│   ├── language-and-grammar-audit.md            # Mode 6: 7-pass copy-editing audit playbook
│   └── vocabulary-and-appendices.md             # Appendices A–D quick lookup
├── resources/templates/                         # Living Markdown workspace templates (14 files)
│   ├── 00_paper_hub.md                          # Master dashboard, open debates & page budget
│   ├── 01_target_articles.md                    # Reverse-engineering 3–4 recent target-venue papers
│   ├── 02_storyline_and_claims.md               # Compelling story, Claim–Evidence Contract & defenses
│   ├── 03_experiment_ledger.md                  # Living experiment plan, verified metrics & anomalies
│   ├── 04_method_and_theory_spec.md             # Notation table, design justifications & proof tracker
│   ├── 05_watchouts_and_revisions.md            # Global watchouts, change trail & open tensions
│   ├── 06_paper_outline/                        # Whole-paper skeleton + 6 section outlines w/ watchouts
│   └── 07_review_and_submission_log.md          # Mock venue review, 7-pass audit & delivery gate
└── scripts/
    ├── init_paper_workspace.py                  # Multi-venue safe, idempotent workspace initializer
    └── audit_paper.py                           # Multi-venue draft report & strict submission gate
```

---

## How to Use in Any CS / AI Paper Project

### Option 1: Antigravity (Workspace or Global)
- **Project-local**: Copy `.agents/skills/cs-paper-writing/` into your paper repo's `.agents/skills/` directory.
- **Global (all projects on your machine)**:
  ```bash
  mkdir -p ~/.gemini/config/skills
  ln -s "$(pwd)/.agents/skills/cs-paper-writing" ~/.gemini/config/skills/cs-paper-writing
  ```

### Option 2: Claude Code / Codex / Cursor / Other Agent-Skill Tools
Copy or symlink `.agents/skills/cs-paper-writing` into your tool's skill folder (e.g., `.claude/skills/cs-paper-writing/` or `~/.claude/skills/cs-paper-writing/`).

---

## Quick Start Inside a Paper Repository

1. **Initialize the collaborative workspace for your target venue**:
   ```bash
   # ICML (8-page default)
   python3 .agents/skills/cs-paper-writing/scripts/init_paper_workspace.py \
     --project-root "$PWD" --target paper_workspace --venue ICML --year 2026 --title "Your Working Title"

   # NeurIPS (9-page default) or UAI (8-page default)
   python3 .agents/skills/cs-paper-writing/scripts/init_paper_workspace.py \
     --project-root "$PWD" --target paper_workspace --venue NeurIPS --year 2026
   ```
2. **Run the multi-venue audit script**:
   ```bash
   # During active discussion & experiments (non-blocking progress report):
   python3 .agents/skills/cs-paper-writing/scripts/audit_paper.py \
     --workspace ./paper_workspace --tex ./latex --venue ICML --mode draft

   # Before submission (strict delivery gate — exits non-zero on blockers):
   python3 .agents/skills/cs-paper-writing/scripts/audit_paper.py \
     --workspace ./paper_workspace --tex ./latex --pdf ./latex/main.pdf --venue NeurIPS --mode submission
   ```

## Attribution
Writing models, grammar principles, and vocabulary classifications are distilled from Hilary Glasman-Deal, *Science Research Writing: For Non-Native Speakers of English* (Imperial College Press, 2010), adapted into an interactive, advisor-led CS/AI conference workflow.

## Multica paper team

Use [multica-paper-team](.agents/skills/multica-paper-team/SKILL.md) as the shared writing Skill. The lead sets direction, reviews the draft, lightly edits where useful, and delivers the piece. The PhD researcher is the primary writer and handles literature, evidence notes, drafting, and substantive revisions. The peer independently checks facts and discusses findings with the team. The operations assistant handles bounded chores. Use the same Skill across projects and squads. It defines how to work incrementally from a Multica Issue and deliver each piece back to the same discussion.

### Import into Multica Cloud

In your existing Multica Cloud workspace, import `dist/multica-paper-team.skill` from **Team → Skills → New skill → Import from local** and attach it to the native agents in the squad. Set each agent's role label, or use the equivalent roles in the Squad roster. In the leader's instructions, ask them to load `multica-paper-team` at the start of each paper task, deliver one small piece, and assemble a manuscript only when the author asks to combine reviewed pieces.

Set the research checkout in the Project or Issue and select a runtime connected to the same cloud workspace with access to that checkout, the selected output directory, and any manuscript template. Give the squad a Todo Issue with the next piece to work on, such as reviewing an experiment log or drafting a methods subsection. A single agent can also use the Skill on an individual Issue. See [reusable Multica setup](MULTICA_SETUP.md) for the steps and [proj-snap-dyn example](examples/proj-snap-dyn.md) for sample Project and Issue settings.

When changing the Skill source, rebuild its archive with `python3 scripts/export_multica_skill.py` and explicitly re-import it into the workspace. Files installed into a project checkout are discovered by the tools configured for that checkout. On an existing Issue, update any old assignment that still asks for a complete draft so it names the current piece.

Record the research checkout and any common output directory or local manuscript template in the Project description. The author's latest instruction or the active Issue can override either path. Resolve relative paths from the research checkout. An explicit output directory can be outside the checkout and receives manuscript copies, references, figures, logs, and interim scripts.

A local LaTeX, Typst, or Word manuscript template can be a file or a directory with an entry point. The Skill uses a working copy under the selected output directory and drafts or revises the current piece in that format. The bundled Markdown templates are for research notes and outlines.

[Multica Skills](https://multica.ai/docs/skills) · [Multica Squads](https://multica.ai/docs/squads) · [Project resources](https://multica.ai/docs/project-resources)
