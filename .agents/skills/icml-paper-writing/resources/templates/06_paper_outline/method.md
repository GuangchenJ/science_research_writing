# Section Outline: Method & Theory (Unit 2)

> Load `references/unit2-methodology-and-theory.md` and sync continuously with `04_method_and_theory_spec.md`. Discuss conceptual overview, justifications, and constraints *before* drafting LaTeX equations.

## 1. Subsection Map (Top-Down: "Show the Wall Before the Bricks")

| Subsection | Unit 2 Components Used | Key Equations / Algorithm / Figure | Main Justification Highlighted |
| :--- | :--- | :--- | :--- |
| **3.1 Preliminaries & Problem Setup** | 1 (Overview, Background, Notation) | Eqs. (1)–(2) | Why standard formulation breaks |
| **3.2 Proposed Method Overview** | 1 (Top-down overview), 3 (Relation to prior) | Fig. 2 | High-level conceptual intuition |
| **3.3 Core Mechanism / Algorithm** | 2 (Precise details, Justification, Rigor) | Eqs. (3)–(5), Alg. 1 | Why each design choice over simpler alternatives |
| **3.4 Theoretical Analysis / Complexity** | 2 (Guarantees), 4 (Assumptions & Constraints) | Thm. 1, Prop. 1 | Explicit assumptions + practical overhead |

## 2. Paragraph-by-Paragraph Outline & Design Notes
- **3.1 Preliminaries**:
  -
- **3.2 Overview**:
  -
- **3.3 Core Mechanism**:
  -
- **3.4 Analysis / Scope & Constraints**:
  - *(Foreshadow assumptions and practical constraints honestly here — never hide them until Discussion!)*

## 3. Section-Specific Watchouts ("Do Not Forget / Traps to Avoid")
- *(e.g., Clearly separate standard prior procedures from our exact novel modification via tense & explicit markers)*
- *(e.g., Check symbol consistency against `04_method_and_theory_spec.md` — no overloaded Greek letters!)*
- *(e.g., Every constraint/assumption foreshadowed here should link cleanly to Limitations in `discussion_conclusion.md`)*

## 4. Revision Notes & Superseded Decisions
- *(Record dropped components, simplified objectives, revised theorem assumptions, or notation changes — link to `05_watchouts_and_revisions.md`)*

## 5. Unit 2 Quality & Grammar Checks
- [ ] Consistent active Present Simple for algorithmic/mathematical definitions; clear separation from standard prior procedures and specific empirical runs
- [ ] Every equation symbol matches `04_method_and_theory_spec.md`
- [ ] Every major architectural/objective choice has an explicit **"Why?"** justification
- [ ] Borrowed components briefly explained in self-contained prose while highlighting our exact novel step (Option 3)
- [ ] Checked `a`/`an`/`the` (including acronyms: `an MLP`, `an LLM`, `a U-Net`) and eliminated ambiguous adverb clusters
