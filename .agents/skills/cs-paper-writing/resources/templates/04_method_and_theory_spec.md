# Method & Theory Specification (Stage 2)

> Grounded in Glasman-Deal Unit 2: lock notation, conceptual overview ("the wall"), design-choice justifications, relation to prior work, and assumptions **before** drafting LaTeX equations.

## 1. High-Level Conceptual Overview ("The Wall Before the Bricks")
*(2–4 plain-English sentences explaining how the method works conceptually before introducing symbols, plus what Figure 2 should visualize.)*
- **Overview**:
- **Figure 2 (Architecture / Pipeline Diagram) Spec**:

## 2. Master Notation Table (Zero Symbol Overloading!)
| Manuscript symbol | Domain / type | Meaning | First introduced in | Source symbol and locator, if different |
| :--- | :--- | :--- | :--- | :--- |
| $\mathcal{X}, \mathcal{Y}$ | Spaces | Input and output spaces | Sec. 3.1 | |
| $\theta$ | $\mathbb{R}^d$ | Model parameters | Sec. 3.1 | |
| | | | | |

For a reparameterization, record the relation between the source and manuscript expressions and the assumptions under which it holds.

## 3. Problem Formulation
- **Setup**:
- **Objective**:
- **Constraints / Evaluation Criterion**:

## 4. Component-by-Component Design & Justification Table (Unit 2 Core!)
Every non-trivial design choice must answer: *Why this choice instead of a simpler alternative?*

| Component | Technical Specification (Equation / Step) | Justification ("Why?") | Rejected Simpler Alternative | Relation to Prior Work (`Identical` / `Modified` / `Novel`) |
| :--- | :--- | :--- | :--- | :--- |
| **Comp. 1** | | | | |
| **Comp. 2** | | | | |
| **Comp. 3** | | | | |

## 5. Algorithm Pseudocode Plan (`Algorithm 1`)
- **Inputs**:
- **Core Loop**:
- **Outputs**:
- **Time / Memory Complexity**: $O(\cdot)$ compared to baseline $O(\cdot)$

## 6. Theoretical Claims & Proof Tracker *(if applicable)*
| ID | Type (`Def`/`Lem`/`Prop`/`Thm`) | Informal Statement | Explicit Assumptions | Proof Status (`idea`/`draft`/`verified`) | Location (Main vs. Appendix) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **THM-01** | Theorem | | | `idea` | Main (Proof in App. A) |

## 7. Known Methodological Constraints, Edge Cases & Assumptions
*(Foreshadow these honestly in Method rather than surprising reviewers in Discussion!)*
- **Constraint 1**: *(What it is + why unavoidable / how mitigated)*
- **Constraint 2**:
