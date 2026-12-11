# Sources for the paper-team workflow

The writing modules adapt Hilary Glasman-Deal, *Science Research Writing for Non-Native Speakers of English* (Imperial College Press, 2010). For page-specific principles and their application to staged team writing, see [writing decisions from Glasman-Deal](../../cs-paper-writing/references/glasman-deal-writing-decisions.md). See the [repository copy](../../../../Glasman-Deal%20-%202010%20-%20Science%20research%20writing%20for%20non-native%20speakers%20o.pdf).

| Book units | What the paper team adopts |
| --- | --- |
| Unit 1, especially §1.3 | Relate existing findings to the motivation and unresolved question. Test the structure against venue papers. |
| Unit 2, especially §2.3 | Order the method around procedure, rationale, and what a reader needs to reproduce it. |
| Unit 3, especially §3.3 | Orient the reader to displays and comparisons, report relevant results, and calibrate interpretation. |
| Unit 4, especially §4.3 | Return to the question, connect findings to their context, and distinguish implications from future work. |
| Unit 5 | Finalize title and abstract after the body provides the needed evidence and scope. |

The search and citation modules draw on recorded search strategies, relevance screening, verification against primary records, and evidence ledgers in [K-Dense literature review](https://github.com/K-Dense-AI/scientific-agent-skills/blob/main/skills/literature-review/SKILL.md), [citation management](https://github.com/K-Dense-AI/claude-scientific-writer/blob/main/.claude/skills/citation-management/SKILL.md), and [scientific writing](https://github.com/K-Dense-AI/claude-scientific-writer/blob/main/.claude/skills/scientific-writing/SKILL.md). The separation between a guided question, annotated reading and claim verification also draws on [Researcher Agent](https://github.com/drader/researcher_agent/blob/main/skills/research/SKILL.md). The team skills turn these methods into reusable instructions for collaborative paper writing.

Google DeepMind's [Scientific Literature for Antigravity](https://deepmind.google/blog/scientific-data-curation-citation-verification-with-google-antigravity/) informed the separation between retrieval and judgment. Paper Finder resolves identifiers and handles mechanical retrieval. Dataset Curator links extracted observations to table, figure, or supplement locations. Citation Checker separates bibliographic verification from verifying that the cited passage supports the claim. The corresponding team skills adapt those methods to local PDF records and paper review.
