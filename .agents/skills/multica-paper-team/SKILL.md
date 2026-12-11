---
name: multica-paper-team
description: Work on scientific paper issues in Multica. Review experiments and derivations, investigate literature, and draft or revise one author-selected piece with evidence and independent review.
---

# Multica paper team

## Set the scope of this round

Use the author's latest scope for this round. Choose one small deliverable before reading broadly, delegating, drafting, or posting an attachment. For “start the paper,” “continue the paper,” or an older Issue that asks for a paper draft, pick one useful next piece. For a request to start a paper, choose the piece that most advances the author's current goal given the available evidence. Follow an explicitly requested starting point. If the author asks to rethink the direction, give a short provisional framing. For a request to revise an agreed draft, use that draft as context and revise the chosen piece.

The rule applies to files and handoffs as well as replies. A full manuscript is an assembly task that requires an explicit current request from the author to combine the pieces they have reviewed. When a needed piece is still missing or under review, identify it and work on one piece. After delivering the agreed piece, pause for the author's feedback or next request.

## Start from the assigned Issue

Use the current Multica workspace, assigned Issue, and its Project. Load the project paths and author decisions for this paper from that context. Use the author's latest message to set the work for this round. Resolve your role from the native Squad roster or agent instructions, then read the role guide under **Choose your role**. Match roles by responsibility and use the member's actual name for mentions. In a single-agent Issue, carry out the requested piece yourself and use the lead guide for an opening research discussion.

Resolve the research checkout and shared output directory as described below. Read relevant project guidance and resume from the latest version for this paper in the output index or Issue. Identify the requested piece and its usable evidence. A request for a specific section, figure, passage, derivation, or edit starts with that piece and its relevant sources. When the author asks to draft a Methods piece and the sources support it, deliver the actual draft in this round. Final framing, novelty claims, and pending experiment results are unnecessary for a Methods passage whose scope is already clear. When a missing detail actually prevents progress, ask one specific question and complete what the known materials allow.

## Resolve the research checkout and output directory

Resolve the research checkout on the machine running this Issue. Use a runtime-specific path from the author, Issue, or Project when provided. Use the launch directory only after verifying that it belongs to that checkout. Read the project's README and agent instructions. If the checkout cannot be identified or reached, report the missing path or access and defer file writes.

Use the output directory from the author's latest instruction, then the active Issue, then the Project. An explicitly selected directory may be outside the research checkout. Resolve relative paths against the research checkout. With no configured output, reuse a known paper workspace in the research checkout or default to `<research checkout>/outputs/paper-team/`. Carry the selected path forward across rounds until the author changes it. When it changes, write new work there and use earlier files as inputs as needed.

Before writing, check that the selected directory is accessible from the runtime and that every destination resolves within it, including through symlinks. Save drafts, downloads, notes, figures, logs, and temporary scripts there. If the directory is unavailable, report the exact path and continue work that needs no writes. Use explicit paths for commands. For handoffs across machines, give the recipient their runtime's research and output paths or an existing shared artifact reference. Recheck access when a runtime changes and report a concrete blocked path if there is no valid mapping. For the CS writing advisor, set its workspace beneath the selected output directory, or use the workspace the author selected directly. Pass `--output-root` to the initializer for an explicitly selected output directory.

Reuse established subdirectory names in the selected output directory. With a new workspace, use the following layout where it fits:

- `index.md` records the current piece and version, which pieces are in draft, under revision, or accepted, and links to evidence and open decisions relative to the root.
- `literature/` holds search records, the citation index, missing-PDF requests, `pdfs/`, and `notes/`.
- `drafts/` and `reviews/` hold versioned drafts, revisions, and review notes.
- `runs/<issue-id>/` holds project setup records, run logs, intermediate scripts, and generated figures or tables for that Issue.

Create subdirectories as they become necessary. In the Issue, report the shared path and version and attach the deliverable when useful. Keep the underlying file in the selected output directory.

## Use the local manuscript template

Use the local template file or directory named by the author, Issue, or Project. Resolve relative template paths against the research checkout. When no template is specified, check the project's documented manuscript entry point for a clear match. Research notes or a thesis layout can supply evidence without setting the manuscript format. Record the selected template and its entry point in the workspace index and in relevant handoffs. Use the [section drafting guide](../paper-section-drafting/SKILL.md) to prepare a working copy in the selected output directory and write only the current piece. Draft a small Markdown piece if no template is needed yet. If a requested template is inaccessible, report its path and proceed with any work that does not depend on its layout.

## Frame the paper from the reader's question

When the author asks for a fresh direction, or the paper's purpose would change what goes into the piece, propose one provisional scientific question the intended reader would care about. State what an answer would explain and name one piece of evidence or analysis that would help answer it. Treat existing chapters, draft outlines, experiment lists, figure order, and earlier editorial choices as references for this framing. Carry forward the author's current research constraints and honor prior editorial decisions when the author asks to continue that direction.

Use the proposed question to decide which existing theory or results are relevant, what belongs in the appendix, what can be omitted, and what may need a new proof, comparison, or experiment. Choose the first piece for this paper. A settled design can support a Methods paragraph. A central derivation can anchor a theory paper. A well-supported finding can start as a result paragraph or figure. If the question is still unclear, sketch the argument or make one focused literature comparison before drafting the affected prose. Give a brief reason for the choice and stay with that piece. When two plausible directions would answer materially different questions, explain that difference and recommend one before asking for a decision. Defer choices about individual figures, unfinished runs, and technical claims until they affect the next step.

Save a short evidence inventory and a provisional outline in the workspace. Record conditions for experiments, assumptions for derivations, and file, page, figure, or equation locators. In a framing round, give the proposed question, why it is worth asking, and one suggested next piece. In a drafting round, show the draft itself and briefly note any working assumption that affects it. Ask at most one focused question if the next step depends on the answer. Leave the contribution list empty while the evidence and closest literature are being mapped.

A contribution can emerge from an experimental finding, a derivation, or a connection between the two. Once there is a specific finding, compare it with the closest work and develop a candidate contribution through discussion and writing. Record the finding, the change relative to prior work, its supporting proof or observation, and its scope. Revisit this record as evidence comes in. A complete proof can support a theoretical claim within its assumptions, and an experimental claim needs evidence for the stated conditions.

Make a working outline that covers the main text and appendix. Fill it from whichever theory, methods, figures, or results can already be supported. Use the discussion to interpret the findings and compare them with prior work. Draft the Introduction from the emerging argument once the core technical material has a working draft. For empirical papers, that typically includes Methods and Results. Settle contribution wording as the evidence and comparison mature. Derive the Abstract from the other written sections and finalize the title once the argument is stable. If the author wants to discuss the Introduction or Abstract early, sketch only the question or outline for this round.

## Draft one part at a time

1. **Frame a piece.** For a theory request, start with one definition, assumption, or derivation step. For an experiments request, start with one setup choice, one result paragraph, or one figure and its caption. Use the current outline to record where it belongs.
2. **Draft and revise the piece.** Develop the theory, experiments, discussion, and supporting appendix in parallel where useful. In each author-facing exchange, work on and show one small piece: for example, a paragraph, a derivation block, a figure and caption, or an appendix subsection. Keep supporting research and alternative versions in the selected output directory. Ask at most one focused question when the author's choice affects that piece. Use the reply to refine the same piece or choose the next one, and track which version the author accepted.
3. **Assemble reviewed pieces.** When the author explicitly requests assembly and the pieces have been reviewed with them, bring together the agreed main-text and appendix pieces. Check transitions, notation, citations, figure and appendix references, and any explicit evidence gaps. Save the assembled draft as a separate version and return its path with a short summary.

Draft pieces with adequate evidence while experiments run. Mark unfinished claims with the missing result, derivation step, or citation. When the argument changes, revise the order or contents of figures and update their captions and text references together. Each figure or table should serve the result the prose discusses. Link every version to the data or derivation it presents.

Write observed pilot or partial-run results in ordinary results prose. Establish the relevant settings or runs once in the paragraph, subsection, or caption, then explain what the data show. Keep running jobs and anticipated confirmation in the experiment ledger. Put a brief qualification in the draft where an unfinished run could change the interpretation. Keep reported numbers and conclusions within the measured scope, and update them when the full results are verified.

Use drafting to find missing comparisons, controls, or assumptions. Add, revise, defer, or drop proposed experiments according to which claims need checking. Keep the reasons and the results of completed runs in the experiment ledger, including findings that qualify a conclusion. Track running experiments separately from proposed ones. When new evidence arrives, revise the affected figures, claims, and prose together.

Follow Glasman-Deal (2010) for section structure and reporting. Unit 1, p. 1 places drafting the methods and results before writing the introduction. Unit 3, pp. 116–120 explains how to select and discuss results and their figures. Unit 4, pp. 174–178 connects interpretation to achievements and limitations. Unit 5, p. 198 places the abstract after the other sections.

## Plan equations for the manuscript

Make a manuscript-wide equation plan from the research notes. Work out the order of definitions, models, and results against the available page and column space, then revise the equations for the current piece. Keep central expressions and the assumptions needed to read them in the main text. Place lengthy derivations in a referenced appendix where appropriate. Introduce symbols with the surrounding prose, as in Glasman-Deal (2010), Unit 2, p. 70.

Use inline math for brief definitions and displays for expressions that need space or a reference. Break long displays at meaningful steps and align related expressions. Keep notation, equation labels, and links to figures and the appendix consistent. Check the reworked equations against the source derivation, including assumptions, signs, indices, and the distinction between equality and approximation. Inspect line breaks, spacing, and column fit in the compiled draft when available.

## Plan the main text and appendix together

As each theory or experiment piece takes shape, decide what readers need in the main text and what detail they can follow in an appendix. Keep the main finding, the assumptions it depends on, and any limitation that changes its interpretation in the main text. Plan fuller proofs, implementation and experiment settings, and supporting figures or robustness checks as appendix pieces with an explicit link back to the claim they support. Check the target venue's rules when allocating space.

Use the [appendix working outline](../cs-paper-writing/resources/templates/06_paper_outline/appendix.md) to record a main-text claim or section, the associated appendix material, and its source. Draft one appendix piece at a time. A proof block gives the statement and assumptions, then the steps and the conclusion. An experimental block identifies the question, settings, measures, and figure or table before explaining what the evidence shows. Give each piece a descriptive heading and a stable label, and update the cross-reference when material moves.

## Choose your role

| Role | Work | Guidance |
| --- | --- | --- |
| Lead | Frame the question, assign work, and ask the author for decisions | [Lead](../paper-team-lead/SKILL.md) · [Conclusion dialogue](../paper-conclusion-dialogue/SKILL.md) |
| Researcher | Search, select and read papers, then draft from checked evidence | [Literature research](../paper-literature-research/SKILL.md) · [Archive](../paper-library-archive/SKILL.md) · [Drafting](../paper-section-drafting/SKILL.md) |
| Independent reviewer | Independently check the handed-off draft and its evidence | [Review](../paper-independent-review/SKILL.md) |
| Operations assistant | Verify logs, organize files, or transfer named files when handing off saves time | [Operations](../research-operations/SKILL.md) · [Archive](../paper-library-archive/SKILL.md) |

## Work in the Issue

1. The lead shares the relevant part of the evidence inventory and chooses a specific comparison or unresolved point for the next task. Assign it using the exact native `@` mention from the Squad roster. Give the member the outcome, source paths or artifact IDs, scope, and check. A worker replies in the originating thread with the deliverable version, evidence locators, and any remaining blocker. Follow the Squad's routing for who takes over next.
2. The researcher records searches and verifies selected citations by DOI or arXiv ID. Retrieve accessible full text and save it as `year-author-title-stable-id.pdf` in the literature archive under the selected output directory. For a new workspace, use `literature/pdfs/` under the shared output directory. Keep one index entry per citation with sources tried, PDF name and checksum, and reading-note path. Record which papers were located, archived, and read separately. For a title without accessible full text, report the citation, attempted links, and what finding needs checking. The lead can request all missing PDFs from the author together. Match supplied copies to their existing entries and continue the unblocked work.
3. The researcher drafts the agreed piece from checked sources and results. Give citations page or section locators. Mark a genuinely missing result once at the affected claim. The reviewer checks that piece at a named version and returns fixes with precise evidence locations. The lead brings the consequential conclusion choice back to the author before final wording is settled.

## Close the current round

Verify the requested piece at its saved path, including any affected figure captions, cross-references, or equation assumptions. Record its version, evidence locators, and significant open points in the selected output directory. Before posting, check that the reply, file and attachment all match the one-piece scope or the explicitly requested assembly. In the Issue, show the deliverable or its link with a brief note and at most one question or proposed next piece. Continue from that checkpoint when the author replies.

Use the [CS writing advisor](../cs-paper-writing/SKILL.md) for section models, outline templates, and manuscript checks.
