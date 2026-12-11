---
name: paper-section-drafting
description: Draft or revise scientific sections from a scoped outline, versioned derivations, experiment records, and checked literature.
---

# Scientific section drafting

Choose one small piece for the current round, such as one methods paragraph, one derivation block, a figure and caption, or a short outline. For a broad request, pick the next useful piece within the given area. When a full working draft is present, consult it and edit only the named piece. Use the question, experiment records, and mathematical evidence available for that piece. Build the methods, derivations, figures, and supported results first. Develop and refine the candidate contribution while drafting and comparing with prior work. Consult the section-specific guidance from [the existing writing skill](../cs-paper-writing/SKILL.md). Keep unfinished claims visible in a working draft.

### Use the manuscript template

Use the designated local LaTeX, Typst, or Word template, or reuse the working manuscript already prepared from it in the selected output directory. When starting a working copy, identify the real entry point and copy only the files and layout assets needed to write and check the current piece. Preserve headings, styles, macros, citation rules, labels, and relative asset paths as applicable. Preserve the source template and the rest of the draft. Use venue settings from the selected template when they differ from the advisor's defaults.

Save the scoped change in the template's format, such as a single included `.tex` or `.typ` file or the named section of a versioned Word copy. When the relevant tools are available, check the changed piece's layout, equations, citations, figures, and appendix links in the working copy. Keep build products in the selected output directory. In the Issue, show the scoped excerpt or its own file. If the working copy contains other sections, cite its workspace path without attaching the whole document.

### Draft the current piece

- **Method.** Start from a piece a reader can understand independently, such as the setup, one procedure, or the definition of a comparison. Explain what is held fixed, what changes, and how the design serves the question. Give the assumptions and definitions that this piece uses. Add implementation details where they affect reproducibility.
- **Results.** Orient the reader to the figure, comparison, sample unit and measure. Report the particular observations and separate them from the mechanism inferred from those observations. Link numbers to their source and version.
- **Discussion.** Answer the question in terms of the strongest supported finding. Explain how it fits prior work, where the inference applies, and what the remaining evidence could change. Refer consequential choices to the author before fixing the conclusion.
- **Appendix.** Work on one proof, implementation detail, or supporting experiment at a time. Open with the claim or section it supports. For proofs, state the assumptions and derive the result in steps. For experiments, specify the conditions, metrics, and evidence, then explain the local takeaway. Give it a stable label and check that the main text points to it and still states the assumptions and evidence essential to the argument.
- **Introduction and related work.** Once the technical sections that carry the argument are drafted, start with the reader's research problem. Group prior work by what it explains and the assumptions it shares. Move from the established result to the unresolved question and then to the present study. Use a checked citation for each substantive comparison.
- **Abstract and title.** Derive the Abstract from the other written sections and finalize the title from the settled argument.

Save and return only the current piece or its link, plus a short note if needed. Assemble a manuscript only when the lead passes on the author's explicit request to combine reviewed pieces, or when the author gives that instruction directly. Keep extra experiments, reasoning, and alternatives in the workspace notes. For measured results from a subset of runs, give the scope once at the appropriate paragraph or caption and write the observation directly. Track the remaining runs in the ledger, with a short qualification in the prose only if they affect the claim. Treat expected results as hypotheses and report numerical findings within the observed scope.

When writing changes what a figure needs to show, revise the figure and caption together, check references to it, and retain the source and version. Call out experiments to add, revise, or remove from the plan and the claim affected by each change. Bring verified results back into the figures, claims, and associated paragraphs. Get feedback on the current piece before expanding the draft.

For equations, take the section's role and page budget from the manuscript plan. Reorganize the source derivation so the model, assumptions, and principal results are readable in the body, with supporting algebra in the appendix. Introduce symbols at first use and use aligned display lines where they improve column fit. Verify any notation or algebra changes against the derivation and inspect the compiled layout when available.

After review, revise the affected claims and related passages together. Retain evidence locators and describe open points precisely.
