# Unit 1: Introduction & Related Work

Distilled from Glasman-Deal, *Science Research Writing* (2010), Unit 1 (pp. 1–43), adapted for ICML manuscripts.

> **When to finalize**: Draft a working outline during Stage 1, but **finalize prose in Stage 5** — only after Method, Experiments, and verified headline numbers are locked (Glasman-Deal, p. 1).

---

## 1. Glasman-Deal's 4-Component Introduction Model (ICML-Adapted)

Do **not** open an Introduction immediately with your solution or narrow problem; readers need a shared "meeting place" first (*"show them the wall before you examine the bricks"*, p. 18). Move from broad → narrow across four components:

| Component | Core Moves (Glasman-Deal) | ICML Adaptation & Concrete Content |
| :--- | :--- | :--- |
| **1. Significance & Background** | • Establish the importance of the field/topic<br>• Provide accepted background facts (with citations if research-based)<br>• Define key terminology from the title<br>• Present the general problem area / current research focus | 1 short opening paragraph grounding *why* this ML capability/problem matters now (avoid hype clichés like "In recent years, deep learning has revolutionized everything"). Define core terms concisely. |
| **2. Previous / Current Research** | • Brief, structured overview of key prior approaches and contributions<br>• Draw a "research map" showing main paradigms | Summarize the 2–3 dominant families of prior methods cleanly (save exhaustive survey details for the `Related Work` section). |
| **3. Gap / Problem / Prediction** | • Locate a specific gap, bottleneck, or failure mode in prior work<br>• State the exact research problem or hypothesis to be tested | Introduced with a clear contrast signal (`However`, `Despite these advances`, `Although`). Explain *why* existing approaches fall short conceptually, theoretically, or empirically (ideally illustrated by **Figure 1**). |
| **4. The Present Paper** | • Describe what the paper does and its core idea/insight<br>• Briefly summarize methodology/theory<br>• Announce headline verified findings<br>• (Optional) Paper roadmap | State the core mechanism/insight cleanly, preview verified headline quantitative/theoretical results (no excessive detail that steals from Method/Experiments), and state the final contributions supported by the evidence and comparison with prior work recorded in `02_storyline_and_claims.md`. |

### Related Work Organization Rules (Avoiding the "Tennis Match")
Whether `Related Work` is placed in Section 2 or before the Conclusion, **never** pour citations onto the page as disconnected one-sentence summaries or ping-pong back and forth (`A did X. However, B did Y. On the other hand, C did Z.`). Glasman-Deal (pp. 21–22) recommends three logical orderings:
1. **By Approach / Paradigm / Mechanism** *(best for ICML)*: Group papers into 2–4 thematic clusters; summarize the shared assumption/limitation of each cluster, then contrast with our work.
2. **General → Specific**: Move from broad paradigm papers to the closest competing baselines.
3. **Chronological**: Only when historical evolution directly explains why the current bottleneck exists.

**Citation Placement Rule** (p. 22, 64): Citations do *not* automatically belong at the end of a sentence. Place `\citep{...}` immediately after the claim or method it supports so you never misattribute another paper's idea — or accidentally credit others with your own contribution!

---

## 2. Grammar & Writing Skills (Unit 1)

### 2.1 Tense Pairs (Tense Changes Always Signal Meaning)

| Tense Pair | Rule & Scientific Meaning | Example & Pitfall |
| :--- | :--- | :--- |
| **Present Simple** vs. **Present Continuous** | **Present Simple** = accepted facts, established truths, permanent definitions. **Present Continuous** = temporary/ongoing trend. | *"Diffusion models **generate** samples by iteratively denoising..."* (accepted truth). Even for your own results, Present Simple communicates stronger generality than Past Simple (see Unit 3). |
| **Past Simple** vs. **Present Perfect** | Not just *when* it happened, but **current relevance**! **Past Simple** = completed specific past study (author-focused or time-anchored). **Present Perfect** = ongoing research trend or unresolved gap that directly motivates **this paper NOW**. | **Correct**: *"Although X **was demonstrated** in 2022, little attention **has been paid** to Y."* (still unresolved now!)<br>**Pitfall**: *"...little attention **was paid** to Y."* (implies only back then — maybe already solved!). |
| **Paper Description** vs. **Project Aim** | Use **Present Simple** for what the paper itself does/contains (`This paper presents...`, `Section 3 analyzes...`). Use **Past Simple** for the original aim before experiments (`Our goal was to...`), or **Present Simple** when framing ongoing/general objectives (`The aim of this work is...`). | Avoid random tense shifts within the same move. |
| **`little` vs. `a little`** / **`few` vs. `a few`** | `little` / `few` = *virtually none* (signals a gap!). `a little` / `a few` = *a small positive amount*. | *"Few methods address..."* (strong gap) vs. *"A few methods address..."* (neutral count). |

### 2.2 Signalling Language — Closing the Gap Between Sentences
*"The space between a full stop and the next capital letter is a dangerous space"* (p. 7). Connect adjacent sentences deliberately using one of **four mechanisms**:
1. **Lexical Overlap**: Repeat the key concept from the end of Sentence 1 near the start of Sentence 2.
2. **Pronoun / Pro-Form Glue**: `These methods...`, `This formulation...`, `On the basis of these criteria...`, `Such instability...`. (Avoid bare ambiguous `This` without a noun — write `This bottleneck`, not `This causes...`!)
3. **Semicolon or Relative (`which`) Clause**: Join tightly coupled ideas without a full stop.
4. **Signalling Connectors** (choose precisely; do not repeat `however` and `therefore` endlessly):

| Function | Conventional Connectors | Critical Pitfalls (Glasman-Deal, pp. 9–11) |
| :--- | :--- | :--- |
| **Cause** | `because`, `as`, `since` (+ clause); `due to`, `on account of`, `in view of` (+ noun / `the fact that`) | `since` can mean "from that time" — avoid if temporally ambiguous. Starting a sentence with `Because` is completely acceptable in formal science writing. |
| **Result** | `therefore`, `consequently`, `hence`, `as a result (of which)`, `which is why`, `so` (mid-sentence) | **Never start a sentence with `So`** to state a result (too informal). Use `then` mainly in `If x, then y`. |
| **Contrast / Difference** | `however`, `whereas`, `while`, `on the other hand`, `by contrast`, `but` | Use `on the contrary` / `conversely` **only** when the *exact opposite* is true, not for mere difference. Avoid `while` if it could be read as "at the same time". |
| **Unexpectedness / Concession** | (+ clause) `Although`, `Even though`, `Though`; (+ noun) `Despite`, `In spite of`, `Regardless of`, `Notwithstanding`; (sentence link) `nevertheless`, `nonetheless`, `however`, `yet`, `even so` | Put concession signals **early** (`Although X, Y` > `X, but Y`) so readers do not have to loop back. Avoid informal `still` / `anyway`. |
| **Addition** | `in addition`, `moreover`, `furthermore`, `also`, `secondly`, `apart from that/which`, `what is more` | `besides` is persuasive/emphatic rather than neutral — use sparingly. |

### 2.3 Active/Passive & Dummy Subjects
- Use **`we`** for the authors/research team (standard in ICML), **never** to mean people/humanity in general — use `It is well known/widely assumed that...` instead.
- Use **dummy subjects** (`This paper introduces...`, `The proposed framework resolves...`) or explicit markers (`Here`, `In this work`) whenever agentless passives (`X is presented`) might blur whose contribution is being described.

### 2.4 Paragraphing & Skimmability ("Helicopter Ride Over Paris")
Busy ICML reviewers skim titles, abstracts, figures, and **the first sentence of each paragraph** before reading deeply (pp. 12–15).
- Start every paragraph with a clear **topic sentence** announcing its single core point.
- Every subsequent sentence must support, elaborate, contrast, or exemplify that topic sentence.
- Eliminate both single-sentence paragraph clusters and half-page walls of text.

---

## 3. Curated Vocabulary Bank (Unit 1, pp. 34–40)

### Move 1: Establishing Significance
- **Nouns / Phrases**: *a central/crucial/fundamental/major issue*, *a challenging area*, *a key/powerful/widely adopted technique*, *a dramatic/significant/rapid increase*, *a vital aspect*, *potential applications*, *of growing interest*, *extensive study in recent years*, *well-documented*, *widely recognised*, *play a key/major role in*.
- **Patterns**:
  - *"[Topic] has attracted considerable research interest in recent years due to..."*
  - *"A central challenge in [field] is how to ensure..."*
  - *"[Mechanism] plays a key role in..."*

### Move 2: Literature Review Verbs (Beyond `did` / `showed` / `found`)
- **Action / Construction**: *adopt, apply, construct, design, develop, formulate, generate, implement, incorporate, introduce, model, propose, simulate, utilise*.
- **Analysis / Investigation**: *analyse, calculate, categorise, classify, compare, conduct, correlate, detect, determine, estimate, evaluate, examine, explore, identify, investigate, measure, monitor, quantify, review, test*.
- **Claims / Findings**: *achieve, argue, assume, claim, conclude, confirm, demonstrate, establish, explain, extend, improve, indicate, interpret, note, observe, overcome, point out, predict, prove, report, reveal, show, solve, suggest, support*.

### Move 3: Gap / Problem / Criticism
- **Adjectives**: *ambiguous, computationally demanding, expensive, impractical, inaccurate, inadequate, incapable of, incompatible with, incomplete, inconclusive, inconsistent, ineffective, inefficient, inflexible, insufficient, limited, misleading, over-simplistic, problematic, questionable, redundant, restricted, time-consuming, unclear, unproven, unrealistic, unresolved, unsatisfactory, unsupported*.
- **Nouns / Verbs / Frames**: *absence of, bottleneck, drawback, flaw, gap, lack of, limitation, obstacle, weakness*; *be confined to, fail to, fall short of, neglect, overlook, remain unstudied/unclear, require clarification, suffer from*; *few studies have..., little evidence is available, little work has been done, unfortunately, there remains a need for...*.
- **The "Professor/Supervisor Politeness Test"** (p. 39): Your reviewer may be the author of the paper you critique! Soften harsh absolute criticisms (`unsuccessful`, `flawed`, `wrong`) into impersonal, respectful technical precision (*"may not always generalize to..."*, *"relies on the restrictive assumption that..."*, *"incurs prohibitive computational overhead when..."*).

### Move 4: Describing the Present Paper
- **Subjects & Framing**: *This paper / The present work / Our approach / Here, we...*; *aim, goal, objective, purpose, overview*.
- **Verbs**: *address, attempt, compare, demonstrate, describe, enable, evaluate, facilitate, focus on, formulate, illustrate, improve, introduce, minimise, offer, outline, present, propose, provide, reveal, unify*.
- **Roadmap Caution** (p. 40): Never use generic `discuss` for every section in a paper roadmap — match the exact function (`Section 2 formulates...`, `Section 3 analyzes...`, `Section 4 evaluates...`).

---

## 4. Co-Authoring Discussion Checklist (Stage 5)

Before drafting `.tex`, align with the author in `06_paper_outline/introduction.md` and `06_paper_outline/related_work.md`:
1. Does Sentence 1 establish genuine significance without generic AI-sounding filler?
2. Is the **specific gap** sharpened enough that the proposed method feels like the inevitable answer?
3. Does every bullet in the **Contributions** list trace 1-to-1 to a `verified` claim in `02_storyline_and_claims.md`?
4. Do all headline numbers in the Intro exactly match `03_experiment_ledger.md` and the final Tables/Figures?
5. Is `Related Work` grouped by approach/mechanism (zero tennis-match paragraphs) with clean citation placement?
6. Can a reviewer skim *only* the first sentence of each paragraph + Figure 1 and grasp the entire paper's story?
