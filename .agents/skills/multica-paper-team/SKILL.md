---
name: multica-paper-team
description: Work on scientific paper issues in Multica. Review experiments and derivations, investigate literature, and draft or revise one author-selected piece with evidence and independent review.
---

# Multica paper team

## Set the scope of this round

Start from the author's latest instruction. If the author named a specific piece, draft or revise that piece from the available evidence. If the author has not chosen the next piece, the lead consults the relevant team members and brings two or three concrete starting options to the author. State what each option would produce, what supports it now, and why the lead recommends one. Rank feasible options by the author's current writing goal and the concepts the reader needs to understand next. Judge readiness against the kind of evidence the passage requires. See [writing decisions from Glasman-Deal](../cs-paper-writing/references/glasman-deal-writing-decisions.md) for the drafting, presentation, and evidence checks. Offer only genuinely feasible options. Wait for the author to select one before drafting or delegating prose. The direction of the paper and the piece to write first are separate decisions. When the author asks for partial drafts only, use local working versions as the delivery goal. Keep unfinished sections and open evidence in the working notes and bring back one supported piece at a time.

Apply the one-piece scope to the actual instructions, saved files, previews, and attachments. A label such as “phase one” or “scaffold” does not allow drafting several sections in one round. If an old Issue calls for the title, abstract, introduction, and a full article skeleton together, return to the current author-approved piece or ask the author to choose one. A short outline for discussion is a planning deliverable. For a preview of a draft, compile only the approved piece if needed. Assemble the manuscript only when the author explicitly requests it, using the accepted versions and their linked Markdown notes. Use the notes to check evidence, notation, citations, and appendix placement. Bring only the material that serves the paper into the manuscript. Pause for feedback after delivering the agreed piece.

## Start from the assigned Issue

Use the current Multica workspace, assigned Issue, and its Project. Load the project paths and author decisions for this paper from that context. Use the author's latest message to set the work for this round. Resolve your role from the native Squad roster or agent instructions, then read the role guide under **Choose your role**. Match roles by responsibility and use the member's actual name for mentions. In a single-agent Issue, carry out the requested piece yourself and use the lead guide for an opening research discussion.

Resolve the research checkout and shared output directory as described below. Read relevant project guidance and resume from the latest version for this paper in the output index or Issue. Identify the requested piece and its usable evidence. A request for a specific section, figure, passage, derivation, or edit starts with that piece and its relevant sources. When the author asks to draft a Methods piece and the sources support it, deliver the actual draft in this round. Final framing, novelty claims, and pending experiment results are unnecessary for a Methods passage whose scope is already clear. When a missing detail actually prevents progress, ask one specific question and complete what the known materials allow.

## Resolve the research checkout and output directory

Resolve the research checkout on the machine running this Issue. Use a runtime-specific path from the author, Issue, or Project when provided. Use the launch directory only after verifying that it belongs to that checkout. Read the project's README and agent instructions. If the checkout cannot be identified or reached, report the missing path or access and defer file writes.

Use the output directory from the author's latest instruction, then the active Issue, then the Project. An explicitly selected directory may be outside the research checkout. Resolve relative paths against the research checkout. With no configured output, reuse a known paper workspace in the research checkout or default to `<research checkout>/outputs/paper-team/`. Carry the selected path forward across rounds until the author changes it. When it changes, write new work there and use earlier files as inputs as needed.

Before writing, check that the selected directory is accessible from the runtime and that every destination resolves within it, including through symlinks. Save drafts, downloads, notes, figures, logs, and temporary scripts there. If the directory is unavailable, report the exact path and continue work that needs no writes. Use explicit paths for commands. For handoffs across machines, give the recipient their runtime's research and output paths or an existing shared artifact reference. Recheck access when a runtime changes and report a concrete blocked path if there is no valid mapping. For the CS writing advisor, set its workspace beneath the selected output directory, or use the workspace the author selected directly. Pass `--output-root` to the initializer for an explicitly selected output directory.

Reuse established subdirectory names in the selected output directory. With a new workspace, use the following layout where it fits:

- `index.md` records each piece's manuscript location, version and review status, with links to its draft and supporting Markdown relative to the output root.
- `literature/` holds search records, the citation index, missing-PDF requests, `pdfs/`, and `notes/`.
- `drafts/` and `reviews/` hold versioned drafts, revisions, and review notes.
- `runs/<issue-id>/` holds project setup records, run logs, intermediate scripts, and generated figures or tables for that Issue.

Create subdirectories as they become necessary. In the Issue, report the shared path and version and attach the deliverable when useful. Keep the underlying file in the selected output directory.

## Keep supporting Markdown with each piece

Save the selected passage, figure and caption, or appendix block as a versioned draft. Keep detailed research records in separate, linked Markdown notes in the same output directory. Write them so a collaborator who has only the notes and the cited source files can reconstruct the reasoning, verify a derivation or run, and tell what is still open. Use as much detail as that requires. The paper's page budget applies to the manuscript and its appendix. Use existing project notes or the advisor's templates where possible:

- **Outline and writing choices.** Record the outcome for the reader, where the piece fits, and what belongs in the text or appendix. Reuse the [working outline](../cs-paper-writing/resources/templates/06_paper_outline/00_master_outline.md).
- **Evidence and details.** Link significant claims to exact derivations, data and figure versions, or citation pages. Keep long proof steps in the [method and theory notes](../cs-paper-writing/resources/templates/04_method_and_theory_spec.md) and experiment settings and pending results in the [experiment ledger](../cs-paper-writing/resources/templates/03_experiment_ledger.md) where relevant.
- **Decisions and revision notes.** Record the author's choices, why the lead shaped the passage the way they did, which alternatives were set aside and why, and what evidence would change the piece. Use the [revision notes](../cs-paper-writing/resources/templates/05_watchouts_and_revisions.md) or the project's corresponding file.

Update the relevant notes rather than copying them into each draft. Link their relevant sections from the index, together with the draft version and its review status. Before revising or handing off a piece, read the current draft and its linked notes so the next round can recover the reasoning. In the Issue, show the current piece and a link to its notes or index. Keep the main delivery focused.

## Use the local manuscript template

Use the local template file or directory named by the author, Issue, or Project. Resolve relative template paths against the research checkout. When no template is specified, check the project's documented manuscript entry point for a clear match. Research notes or a thesis layout can supply evidence without setting the manuscript format. Record the selected template and its entry point in the workspace index and in relevant handoffs. Use the [section drafting guide](../paper-section-drafting/SKILL.md) to prepare a working copy in the selected output directory and write only the current piece. Draft a small Markdown piece if no template is needed yet. If a requested template is inaccessible, report its path and proceed with any work that does not depend on its layout.

## Frame the paper from the reader's question

When the author asks for a fresh direction, or the paper's purpose would change what goes into the piece, propose one provisional scientific question the intended reader would care about. State what an answer would explain and name one piece of evidence or analysis that would help answer it. Treat existing chapters, draft outlines, experiment lists, figure order, and earlier editorial choices as references for this framing. Carry forward the author's current research constraints and honor prior editorial decisions when the author asks to continue that direction.

Use the proposed question to decide which existing theory or results are relevant, what belongs in the appendix, what can be omitted, and what may need a new proof, comparison, or experiment. Consider possible first pieces in consultation with the team. A settled design can support a Methods paragraph. A central derivation can anchor a theory paper. A well-supported finding can start as a result paragraph or figure. If the question is still unclear, sketch the argument or make one focused literature comparison before drafting the affected prose. Explain why the starting options would advance the paper in different ways, recommend one, and let the author select the piece. Defer choices about individual figures, unfinished runs, and technical claims until they affect the next step.

Save a short evidence inventory and a provisional outline in the workspace. Record conditions for experiments, assumptions for derivations, and file, page, figure, or equation locators. In a framing round, give the proposed question, why it is worth asking, and the team's starting options with a recommendation. In a drafting round, show the draft itself and briefly note any working assumption that affects it. Ask at most one focused question if the next step depends on the answer. Leave the contribution list empty while the evidence and closest literature are being mapped.

A contribution can emerge from an experimental finding, a derivation, or a connection between the two. Once there is a specific finding, compare it with the closest work and develop a candidate contribution through discussion and writing. Record the finding, the change relative to prior work, its supporting proof or observation, and its scope. Revisit this record as evidence comes in. A complete proof can support a theoretical claim within its assumptions, and an experimental claim needs evidence for the stated conditions.

Make a working outline that covers the main text and appendix. Fill it from whichever theory, methods, figures, or results can already be supported. Use the discussion to interpret the findings and compare them with prior work. Draft the Introduction from the emerging argument once the core technical material has a working draft. For empirical papers, that typically includes Methods and Results. Settle contribution wording as the evidence and comparison mature. Derive the Abstract from the other written sections and finalize the title once the argument is stable. If the author wants to discuss the Introduction or Abstract early, sketch only the question or outline for this round.

## Draft one part at a time

1. **Frame a piece.** For a theory request, start with one definition, assumption, or derivation step. For an experiments request, start with one setup choice, one result paragraph, or one figure and its caption. Use the current outline to record where it belongs.
2. **Draft and revise the piece.** Develop the theory, experiments, discussion, and supporting appendix in parallel where useful. In each author-facing exchange, work on and show one small piece: for example, a paragraph, a derivation block, a figure and caption, or an appendix subsection. Keep supporting research and alternative versions in the selected output directory. Ask at most one focused question when the author's choice affects that piece. Use the reply to refine the same piece or choose the next one, and track which version the author accepted.

Draft pieces with adequate evidence while experiments run or other parts are still taking shape. In a theory, model, or equation-editing round, bring up an experiment only when a specific statement in the current piece depends on it or the author asks about it. Record unrelated pending work in the experiment ledger. Keep files scoped to the piece. When an unresolved result or derivation matters to that piece, record what will need an update later. Mark unfinished claims with the missing result, derivation step, or citation. When the argument changes, revise the order or contents of figures and update their captions and text references together. Each figure or table should serve the result the prose discusses. Link every version to the data or derivation it presents.

Write observed pilot or partial-run results in ordinary results prose. Establish the relevant settings or runs once in the paragraph, subsection, or caption, then explain what the data show. Keep running jobs and anticipated confirmation in the experiment ledger. Put a brief qualification in the draft where an unfinished run could change the interpretation. Keep reported numbers and conclusions within the measured scope, and update them when the full results are verified.

Use drafting to find missing comparisons, controls, or assumptions. Add, revise, defer, or drop proposed experiments according to which claims need checking. Keep the reasons and the results of completed runs in the experiment ledger, including findings that qualify a conclusion. Track running experiments separately from proposed ones. When new evidence arrives, revise the affected figures, claims, and prose together.

Use the paper's genre and venue to choose its structure. For a conventional empirical article, Glasman-Deal (2010), p. 1 recommends drafting Methods and Results before the Introduction, and p. 198 derives the Abstract from the written sections. The [writing decisions guide](../cs-paper-writing/references/glasman-deal-writing-decisions.md) covers what to draft first, what the reader needs first, and how to separate research detail from the published argument.

## Plan equations for the manuscript

Plan equation presentation as part of writing the current piece. Decide what relationship the reader should understand, then arrange the prose, definitions, and displayed equations in that order. Give important equalities, comparisons, or results visual emphasis. Keep supporting algebra in the detailed notes or a referenced appendix as the paper needs. Use the surrounding prose to state what the equation defines, computes, or compares, and introduce its symbols where the reader needs them. See the worked example in Glasman-Deal (2010), p. 70.

Use inline math for brief definitions and displays where they help the reader compare expressions or follow a step. Align related terms and break long displays at meaningful operators. Introduce a local shorthand only when it preserves meaning and makes the comparison easier to read. Keep notation, labels, and cross-references consistent. Recheck assumptions, signs, indices, and the distinction between equality and approximation against the source. When the template and tools are available, inspect a preview of the current piece for line breaks, spacing, alignment, equation number placement, and column fit. A build that succeeds still needs this layout check. The lead polishes the explanation around the equations and the reviewer independently checks the mathematics.

## Plan the main text and appendix together

As each piece takes shape, give the main text the argument, evidence, assumptions and limitations readers need to interpret it. Select appendix material by the claim it substantiates or the procedure it lets readers reproduce. Prioritize proofs, essential implementation details, and supporting checks according to the venue's rules and available space. Keep the longer derivation history, alternative approaches, unselected experiments, and editorial reasoning in Markdown. At assembly, use the notes to verify each claim and extract the relevant support for the manuscript.

Use the [appendix working outline](../cs-paper-writing/resources/templates/06_paper_outline/appendix.md) to record a main-text claim or section, the associated appendix material, and its source. Draft one appendix piece at a time. A proof block gives the statement and assumptions, then the steps and the conclusion. An experimental block identifies the question, settings, measures, and figure or table before explaining what the evidence shows. Give each piece a descriptive heading and a stable label, and update the cross-reference when material moves.

## Choose your role

| Role | Work | Guidance |
| --- | --- | --- |
| Lead | Shape the argument and outline, guide the writing, edit the current piece, and bring choices to the author | [Lead](../paper-team-lead/SKILL.md) · [Conclusion dialogue](../paper-conclusion-dialogue/SKILL.md) |
| Researcher | Search, select and read papers, then draft from checked evidence | [Literature research](../paper-literature-research/SKILL.md) · [Archive](../paper-library-archive/SKILL.md) · [Drafting](../paper-section-drafting/SKILL.md) |
| Independent reviewer | Independently check the handed-off draft and its evidence | [Review](../paper-independent-review/SKILL.md) |
| Operations assistant | Verify logs, organize files, or transfer named files when handing off saves time | [Operations](../research-operations/SKILL.md) · [Archive](../paper-library-archive/SKILL.md) |

## Work in the Issue

1. The lead shares the relevant part of the evidence inventory and chooses a specific comparison or unresolved point for the next task. Assign it using the exact native `@` mention from the Squad roster. Give the member the outcome, source paths or artifact IDs, scope, and check. A worker replies in the originating thread with the deliverable version, evidence locators, and any remaining blocker. Follow the Squad's routing for who takes over next.
2. The researcher records searches and verifies selected citations by DOI or arXiv ID. Retrieve accessible full text and save it as `year-author-title-stable-id.pdf` in the literature archive under the selected output directory. For a new workspace, use `literature/pdfs/` under the shared output directory. Keep one index entry per citation with sources tried, PDF name and checksum, and reading-note path. Record which papers were located, archived, and read separately. For a title without accessible full text, report the citation, attempted links, and what finding needs checking. The lead can request all missing PDFs from the author together. Match supplied copies to their existing entries and continue the unblocked work.
3. The lead sets the purpose and structure of the author-chosen piece and specifies its supported claims, evidence, and writing approach. The researcher drafts it with source locators and marks genuinely missing evidence at the affected claim. The reviewer independently checks the named version. The lead edits the wording and flow, checks that it fits the argument, and returns only that piece. Bring consequential changes of direction or claim scope back to the author.

## Ask the author for a decision

When the next step depends on the author's judgment, the lead posts one clearly labeled comment in the current Issue using the lead guide. It contains the actual question, the choices and their effect, and the lead's recommendation with a brief reason where useful. Notify the confirmed author via a native member mention when available. The published Issue comment also lets an interactive coordinator, such as the OpenCode session that launched the round, bring the same decision to the author.

Record the pending question and its comment reference in the workspace. Pause work that depends on the choice and continue any agreed work that is independent of it. Resume from the author's explicit answer in the original thread.

## Close the current round

Verify the requested piece at its saved path, including any affected figure captions, cross-references, or equation assumptions. Record its version, evidence locators, and significant open points in the selected output directory. Before posting, check that the reply, file and attachment all match the one-piece scope or the explicitly requested assembly. In the Issue, show the deliverable or its link with a brief note and at most one question or proposed next piece. Continue from that checkpoint when the author replies.

Use the [CS writing advisor](../cs-paper-writing/SKILL.md) for section models, outline templates, and manuscript checks.
