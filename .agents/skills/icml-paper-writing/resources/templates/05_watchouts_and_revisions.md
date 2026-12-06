# Advisor Watchouts, Pitfalls & Backtrack Revision Log

> **Purpose**: This is our shared memory of **"things we MUST watch out for"** and **"earlier decisions we changed and why."** Review this file at the start of every session and whenever a new experiment or insight challenges earlier thinking.

---

## 1. Global Paper Watchouts ("Points to Watch Out For")
Record critical traps discovered during our discussions so we never accidentally repeat them when outlining or drafting.

| ID | Category (`Framing` / `Reviewer Trap` / `Overclaim` / `Foreshadowing` / `Notation` / `Writing`) | Watchout / What Must Be Handled Carefully | Applies To (File / Section) | Status (`active` / `resolved`) |
| :--- | :--- | :--- | :--- | :--- |
| **W-01** | `Reviewer Trap` | *(Example: Do not claim universal gains; check whether baseline X was tuned under the same compute budget)* | `experiments.md`, `introduction.md` | `active` |
| **W-02** | `Foreshadowing` | *(Example: Any limitation we plan to discuss in Sec. 5 MUST be mentioned first in Method or Experiments — Glasman-Deal pp. 65, 121)* | `method.md`, `discussion_conclusion.md` | `active` |
| **W-03** | `Overclaim` | *(Example: Keep causal language hedged unless backed by controlled ablation or proof)* | `experiments.md`, `abstract_title.md` | `active` |

---

## 2. Backtrack & Cascade-Revision Log ("Earlier Discussions We Changed")
Every time a new insight, theoretical snag, or experimental finding forces us to revise or overturn an earlier decision, log it here so we never drift back to outdated framing or forget why we pivoted.

| Rev ID | Date | Trigger (Experiment / Theory / Discussion) | Previous View (Superseded) | New Agreed Direction | Cascaded Files Updated or Tagged `[NEEDS-REVISION]` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **R-01** | `YYYY-MM-DD` | *(e.g., `EXP-02` ablation showed component B had negligible effect)* | *(e.g., Claimed both A and B were essential)* | *(e.g., Simplified method to A only; moved B to Appendix ablations)* | *(e.g., `02_storyline_and_claims.md`, `04_method_and_theory_spec.md`, `06_paper_outline/method.md`)* |

---

## 3. Open Tensions & Unresolved Debates
Ideas we are still thinking through where we have NOT committed to a final choice yet (revisit in future advising sessions):
- **Tension 1**: *(e.g., Should Related Work go in Section 2 or Section 5? Waiting until Method length is clearer.)*
- **Tension 2**:

---

## 4. Paper-Specific Glasman-Deal Writing Reminders
Track recurring language or structural habits specific to *this* manuscript:
- **Core Terminology to Keep Consistent ("Echo" Terms)**:
  - Our method name: ``
  - Core phenomenon / bottleneck term: ``
  - Primary metric(s): ``
- **Tense Agreement for This Paper** *(calibrated from `01_target_articles.md`)*:
  - Method / Algorithm: `Present Simple (active "we")`
  - Specific Experimental Runs: `Past Simple` (or `Present Simple` for generalizable empirical properties)
  - Intro Gap: `Present Perfect` (`little attention has been paid`, `few works have addressed`)
