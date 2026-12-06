#!/usr/bin/env python3
"""Audit a CS/AI paper workspace, LaTeX manuscript, and optional compiled PDF.

Supports multiple venues (--venue ICML, NeurIPS, ICLR, UAI, AAAI, CVPR, ACL,
or generic) with venue-aware page limits, anonymization checks, and required
section checks.

Checks:
  1. Living Markdown workspace sync (claims, experiments, placeholders, revisions, citations)
  2. LaTeX placeholders, double-blind anonymization, venue-required sections, cross-refs
  3. Glasman-Deal scientific style, ML scholarship, anti-AI-slop & anti-defensive writing
  4. Compiled PDF page budget & PDF Author metadata anonymization

Modes:
  --mode draft       Informational report during active research (always exits 0).
  --mode submission  Strict delivery gate (exits 1 if any BLOCKER remains).
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


@dataclass
class Finding:
    severity: str  # BLOCKER, WARNING, INFO
    category: str
    location: str
    message: str


REQUIRED_WORKSPACE_FILES = [
    "00_paper_hub.md",
    "01_target_articles.md",
    "02_storyline_and_claims.md",
    "03_experiment_ledger.md",
    "04_method_and_theory_spec.md",
    "05_watchouts_and_revisions.md",
    "06_paper_outline/00_master_outline.md",
    "06_paper_outline/abstract_title.md",
    "06_paper_outline/introduction.md",
    "06_paper_outline/related_work.md",
    "06_paper_outline/method.md",
    "06_paper_outline/experiments.md",
    "06_paper_outline/discussion_conclusion.md",
    "07_review_and_submission_log.md",
]

SKIP_DIRS = {".git", "build", "out", "_minted", "__pycache__", "node_modules"}

# Default main-body page limits (always verify against the current year's CFP)
VENUE_DEFAULT_PAGES: dict[str, int] = {
    "icml": 8,
    "neurips": 9,
    "iclr": 10,
    "uai": 8,
    "aaai": 7,
    "cvpr": 8,
    "iccv": 8,
    "eccv": 14,  # LNCS format; verify against current CFP
    "acl": 8,
    "emnlp": 8,
    "generic": 8,
}


def detect_venue_from_workspace(ws: Path) -> str | None:
    """Read Target Venue from 00_paper_hub.md if present."""
    hub = ws / "00_paper_hub.md"
    if not hub.is_file():
        return None
    text = hub.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"\*\*Target Venue\*\*:\s*`([^`]+)`", text)
    if not m:
        return None
    raw = m.group(1).strip()
    token = raw.split()[0] if raw else ""
    if token and "{{" not in token:
        return token
    return None


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit collaborative CS/AI paper workspace, LaTeX source, and compiled PDF."
    )
    parser.add_argument("--workspace", type=Path, help="Path to paper_workspace/ directory.")
    parser.add_argument("--tex", type=Path, help="Path to a .tex file or directory of .tex files.")
    parser.add_argument("--pdf", type=Path, help="Path to compiled PDF for page-limit & metadata check.")
    parser.add_argument(
        "--venue",
        type=str,
        default=None,
        help="Target venue profile (ICML, NeurIPS, ICLR, UAI, AAAI, CVPR, ACL, or generic). Auto-detected from 00_paper_hub.md if omitted.",
    )
    parser.add_argument(
        "--page-limit",
        type=int,
        default=None,
        help="Override main body page limit (auto-detected from --venue if omitted).",
    )
    parser.add_argument(
        "--mode",
        choices=("draft", "submission"),
        default="draft",
        help="draft = informational (exit 0); submission = strict gate (exit 1 on blockers).",
    )
    parser.add_argument("--json", action="store_true", help="Output findings as JSON.")
    return parser.parse_args()


def strip_tex_comment(line: str) -> str:
    """Remove unescaped % comments from a single LaTeX line."""
    i = 0
    while i < len(line):
        if line[i] == "%":
            # Count consecutive backslashes before %
            bs = 0
            j = i - 1
            while j >= 0 and line[j] == "\\":
                bs += 1
                j -= 1
            if bs % 2 == 0:
                return line[:i]
        i += 1
    return line


def strip_inline_math_and_cmds(text: str) -> str:
    """Roughly strip inline math and LaTeX command names for prose-level style checks."""
    text = re.sub(r"\$\$.*?\$\$", " MATH ", text)
    text = re.sub(r"\$[^$]*\$", " MATH ", text)
    text = re.sub(r"\\(cite[a-zA-Z]*|ref|eqref|autoref|cref|Cref|label|url|href|texttt|code|includegraphics|resizebox|vspace|hspace)\*?(\[[^\]]*\])?\{[^}]*\}", " ", text)
    text = re.sub(r"\\[!,:;]", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", " ", text)
    return text


def audit_workspace(ws: Path, mode: str, findings: list[Finding]) -> None:
    if not ws.is_dir():
        findings.append(
            Finding("BLOCKER", "workspace", str(ws), "Workspace directory does not exist.")
        )
        return

    for rel in REQUIRED_WORKSPACE_FILES:
        if not (ws / rel).exists():
            findings.append(
                Finding(
                    "WARNING" if mode == "draft" else "BLOCKER",
                    "workspace",
                    rel,
                    "Missing standard collaborative workspace file.",
                )
            )

    md_files = sorted(ws.rglob("*.md"))
    placeholder_sev = "INFO" if mode == "draft" else "BLOCKER"

    placeholder_re = re.compile(r"\[TBD[^\]]*\]|\b(TODO|FIXME|XXX)\b")
    cite_needed_re = re.compile(r"\[CITE-NEEDED[^\]]*\]")
    revision_re = re.compile(r"\[(NEEDS-REVISION|STALE)[^\]]*\]")
    meta_doc_re = re.compile(
        r"Zero\s+(?:unresolved\s+)?(?:`?\[TBD|`TBD`)|`\[TBD:\s*EXP-XX[^\]]*\]`|`\[(NEEDS-REVISION|STALE|CITE-NEEDED)[^\]]*\]`|tagged\s+with\s+`\[NEEDS-REVISION"
    )
    for md in md_files:
        rel = str(md.relative_to(ws))
        lines = md.read_text(encoding="utf-8", errors="replace").splitlines()
        for idx, line in enumerate(lines, 1):
            if line.lstrip().startswith(">") or meta_doc_re.search(line):
                continue
            rm = revision_re.search(line)
            if rm:
                findings.append(
                    Finding(
                        placeholder_sev,
                        "needs-revision",
                        f"{rel}:{idx}",
                        f"Pending deferred revision tag '{rm.group(0)}'.",
                    )
                )
            cm = cite_needed_re.search(line)
            if cm:
                findings.append(
                    Finding(
                        placeholder_sev,
                        "citation-verification",
                        f"{rel}:{idx}",
                        f"Unverified citation placeholder '{cm.group(0)}' (verify via .bib/proceedings).",
                    )
                )
            m = placeholder_re.search(line)
            if m:
                findings.append(
                    Finding(
                        placeholder_sev,
                        "workspace-placeholder",
                        f"{rel}:{idx}",
                        f"Unresolved placeholder '{m.group(0)}'.",
                    )
                )

    # Parse Claim and Experiment tables for cross-sync
    claims_file = ws / "02_storyline_and_claims.md"
    ledger_file = ws / "03_experiment_ledger.md"

    ledger_exps: dict[str, str] = {}
    if ledger_file.exists():
        for line in ledger_file.read_text(encoding="utf-8", errors="replace").splitlines():
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 8:
                exp_match = re.search(r"\b(EXP-\d+)\b", cells[0])
                if exp_match:
                    exp_id = exp_match.group(1)
                    status = cells[-1].strip("` ").lower()
                    ledger_exps[exp_id] = status
                    if status in {"planned", "running", "needs_rerun"}:
                        findings.append(
                            Finding(
                                placeholder_sev,
                                "experiment-status",
                                f"03_experiment_ledger.md ({exp_id})",
                                f"Experiment {exp_id} is still '{status}'.",
                            )
                        )

    if claims_file.exists():
        for line in claims_file.read_text(encoding="utf-8", errors="replace").splitlines():
            if not line.strip().startswith("|"):
                continue
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 6:
                clm_match = re.search(r"\b(CLM-\d+)\b", cells[0])
                if clm_match:
                    clm_id = clm_match.group(1)
                    evidence = cells[2]
                    status = cells[4].strip("` ").lower()
                    if status in {"hypothesis", "partially_supported"}:
                        findings.append(
                            Finding(
                                placeholder_sev,
                                "claim-status",
                                f"02_storyline_and_claims.md ({clm_id})",
                                f"Claim {clm_id} status is '{status}' (not yet verified/resolved).",
                            )
                        )
                    for ref_exp in re.findall(r"\bEXP-\d+\b", evidence):
                        if ledger_exps and ref_exp not in ledger_exps:
                            findings.append(
                                Finding(
                                    "WARNING",
                                    "claim-exp-sync",
                                    f"02_storyline_and_claims.md ({clm_id})",
                                    f"Referenced {ref_exp} is not registered in 03_experiment_ledger.md.",
                                )
                            )


def collect_tex_files(tex_path: Path) -> list[Path]:
    if tex_path.is_file():
        return [tex_path]
    files: list[Path] = []
    for p in sorted(tex_path.rglob("*.tex")):
        if any(part in SKIP_DIRS for part in p.parts):
            continue
        files.append(p)
    return files


def audit_latex(tex_path: Path, venue: str, mode: str, findings: list[Finding]) -> None:
    if not tex_path.exists():
        findings.append(
            Finding("BLOCKER", "latex", str(tex_path), "LaTeX path does not exist.")
        )
        return

    tex_files = collect_tex_files(tex_path)
    if not tex_files:
        findings.append(
            Finding("WARNING", "latex", str(tex_path), "No .tex files found.")
        )
        return

    base_dir = tex_path.parent if tex_path.is_file() else tex_path
    placeholder_sev = "INFO" if mode == "draft" else "BLOCKER"
    gate_sev = "WARNING" if mode == "draft" else "BLOCKER"

    labels: dict[str, str] = {}
    refs: list[tuple[str, str]] = []
    has_impact_statement = False
    has_checklist = False
    has_limitations = False
    has_abstract = False
    has_bibliography = False

    # Patterns
    tex_placeholder_re = re.compile(
        r"\\(tbd|todo|TBD|TODO)\s*\{|\[(NEEDS-REVISION|STALE|CITE-NEEDED)[^\]]*\]|\b(TBD|TODO|FIXME|XXX)\b|\?\?|\\cite[a-zA-Z]*\{\s*\?\s*\}|\\ref\{\s*\?\s*\}"
    )
    deanon_pkg_re = re.compile(
        r"\\usepackage\s*\[[^\]]*\b(?:accepted|final)\b[^\]]*\]\s*\{(?:icml|neurips)|\\iclrfinalcopy\b"
    )
    non_anon_url_re = re.compile(
        r"https?://(?:www\.)?(github\.com|gitlab\.com|bitbucket\.org|huggingface\.co)/[A-Za-z0-9_.-]+",
        re.IGNORECASE,
    )
    local_path_re = re.compile(r"(/home/[A-Za-z0-9_.-]+/|/Users/[A-Za-z0-9_.-]+/|C:\\Users\\)")
    self_id_re = re.compile(
        r"\b(in our previous (paper|work|study)|in our prior (paper|work|study)|we previously (proposed|introduced|showed)|our earlier (paper|work|study))\b",
        re.IGNORECASE,
    )
    ack_section_re = re.compile(r"\\section\*?\{\s*Acknowledg(?:e)?ments?\s*\}", re.IGNORECASE)
    impact_re = re.compile(r"\\section\*?\{\s*(?:Broader\s+)?Impact\s+Statement\s*\}", re.IGNORECASE)
    checklist_re = re.compile(r"\\section\*?\{\s*(?:NeurIPS\s+)?Paper\s+Checklist\s*\}", re.IGNORECASE)
    limitations_re = re.compile(r"\\(?:sub)?section\*?\{\s*Limitations\b", re.IGNORECASE)
    contraction_re = re.compile(
        r"\b(don't|can't|won't|isn't|aren't|wasn't|weren't|didn't|doesn't|hasn't|haven't|it's|we're|they're|that's|there's|let's)\b",
        re.IGNORECASE,
    )
    latin_err_re = re.compile(
        r"\b(criterias|datas|phenomenas|hypothesises|axises|a\s+criteria|this\s+criteria|a\s+phenomena|this\s+phenomena|a\s+hypotheses|this\s+hypotheses|these\s+datum|a\s+analyses)\b",
        re.IGNORECASE,
    )
    uncountable_err_re = re.compile(
        r"\b(evidences|informations|equipments|researches|knowledges|advices|an\s+evidence|an\s+information)\b",
        re.IGNORECASE,
    )
    a_before_vowel_acronym_re = re.compile(
        r"\ba\s+(MLP|LLM|LSTM|NLP|RNN|SGD|ODE|SDE|F1|MSE|MAE|NLL|SVM|MDP|RLHF|RL|EM)\b"
    )
    an_before_cons_word_re = re.compile(
        r"\ban\s+(U-Net|GPU|GAN|VAE|ViT|CNN|GNN|BERT|GPT|CLIP|uniform|universal|unique|unit|user|useful)\b"
    )
    informal_quant_re = re.compile(
        r"\b(a lot of|lots of|pretty much|kind of|sort of|really good|very good)\b",
        re.IGNORECASE,
    )
    ai_slop_re = re.compile(
        r"\b(delve(?:s|d|ing)?|tapestry|beacon|testament to|in the realm of|multifaceted|poised to|revolutioniz(?:e|es|ed|ing)|game[- ]changer|seamlessly|it is (?:important|worth) noting that)\b",
        re.IGNORECASE,
    )
    suitcase_word_re = re.compile(
        r"\b(?:the|our|this|a)\s+(?:model|network|algorithm|method|agent|transformer)\s+(?:understands|believes|wants|thinks|knows)\b",
        re.IGNORECASE,
    )
    defensive_writing_re = re.compile(
        r"\b(our (?:method|approach|model|work) suffers from|a major limitation of our|we acknowledge that our|merely a preliminary|only a (?:modest|preliminary) first step|seem(?:s)? to suggest|may somewhat|might possibly|could potentially be somewhat)\b",
        re.IGNORECASE,
    )
    sentence_initial_so_re = re.compile(r"(?:^|\.\s+)So,\s")

    for tf in tex_files:
        rel = str(tf.relative_to(base_dir))
        raw_lines = tf.read_text(encoding="utf-8", errors="replace").splitlines()
        in_verbatim = False
        in_math_env = False
        prev_started_contrast = False

        for idx, raw_line in enumerate(raw_lines, 1):
            loc = f"{rel}:{idx}"

            # Check raw line for explicit TODO/TBD/NEEDS-REVISION markers even in comments
            if re.search(r"%\s*(TODO|TBD|FIXME|NEEDS-REVISION|STALE)\b", raw_line):
                findings.append(
                    Finding(
                        placeholder_sev,
                        "latex-placeholder",
                        loc,
                        f"Unresolved comment marker: {raw_line.strip()[:80]}",
                    )
                )

            line = strip_tex_comment(raw_line)
            if not line.strip():
                continue

            if re.search(r"\\begin\{(verbatim|lstlisting|minted)\}", line):
                in_verbatim = True
                continue
            if re.search(r"\\end\{(verbatim|lstlisting|minted)\}", line):
                in_verbatim = False
                continue
            if in_verbatim:
                continue

            if re.search(r"\\begin\{(equation|align|gather|multline|eqnarray)\*?\}|\\\[", line):
                in_math_env = True
            if re.search(r"\\end\{(equation|align|gather|multline|eqnarray)\*?\}|\\\]", line):
                in_math_env = False
                continue

            # Structural checks
            if impact_re.search(line):
                has_impact_statement = True
            if checklist_re.search(line):
                has_checklist = True
            if limitations_re.search(line):
                has_limitations = True
            if r"\begin{abstract}" in line:
                has_abstract = True
            if r"\bibliography{" in line or r"\printbibliography" in line or r"\begin{thebibliography}" in line:
                has_bibliography = True

            # Labels & references
            for m in re.finditer(r"\\label\{([^}]+)\}", line):
                labels[m.group(1).strip()] = loc
            for m in re.finditer(r"\\(?:eq|auto|page|[cC])?ref\{([^}]+)\}", line):
                for key in m.group(1).split(","):
                    k = key.strip()
                    if k:
                        refs.append((k, loc))

            # Placeholders in active LaTeX (ignore macro definition lines)
            if not re.search(r"\\(?:re)?newcommand\{\\tbd\}", line):
                pm = tex_placeholder_re.search(line)
                if pm:
                    findings.append(
                        Finding(
                            placeholder_sev,
                            "latex-placeholder",
                            loc,
                            f"Unresolved placeholder/marker '{pm.group(0)}' in LaTeX.",
                        )
                    )

            # Anonymization checks
            if deanon_pkg_re.search(line):
                findings.append(
                    Finding(
                        gate_sev,
                        "anonymization",
                        loc,
                        "Camera-ready / non-anonymous style option active ([accepted]/[final]/\\iclrfinalcopy) — de-anonymizes paper!",
                    )
                )
            um = non_anon_url_re.search(line)
            if um and "anonymous" not in um.group(0).lower():
                findings.append(
                    Finding(
                        gate_sev,
                        "anonymization",
                        loc,
                        f"Potential non-anonymous repository URL: {um.group(0)}",
                    )
                )
            if local_path_re.search(line):
                findings.append(
                    Finding(
                        gate_sev,
                        "anonymization",
                        loc,
                        "Local filesystem path containing username detected.",
                    )
                )
            sm = self_id_re.search(line)
            if sm:
                findings.append(
                    Finding(
                        gate_sev,
                        "anonymization",
                        loc,
                        f"First-person self-identifying citation phrase: '{sm.group(0)}'. Cite in third person.",
                    )
                )
            if ack_section_re.search(line):
                findings.append(
                    Finding(
                        gate_sev,
                        "anonymization",
                        loc,
                        "Acknowledgements section active; omit during double-blind ICML review.",
                    )
                )

            # Skip preamble / pure command lines / display math for prose-style checks
            if in_math_env or line.lstrip().startswith(("\\documentclass", "\\usepackage", "\\newcommand", "\\renewcommand", "\\Declare")):
                continue

            prose = strip_inline_math_and_cmds(line)

            # Glasman-Deal style checks (WARNING)
            # Strip mathematical factorials like n!, (k-1)!, 0! before checking prose '!'
            prose_no_fact = re.sub(r"(?:\b[A-Za-z0-9]+|[)\]}])!", " ", prose)
            if "!" in prose_no_fact and not re.search(r"\\(resizebox|scalebox|textbf|!)", raw_line):
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-style",
                        loc,
                        "Exclamation mark '!' in scientific prose (Unit 4: use academic vocabulary instead).",
                    )
                )
            cm = contraction_re.search(prose)
            if cm:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-style",
                        loc,
                        f"Informal contraction '{cm.group(0)}' in academic prose.",
                    )
                )
            if sentence_initial_so_re.search(prose):
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-style",
                        loc,
                        "Sentence-initial 'So,' for result (Unit 1: too informal; use Therefore/Consequently/Hence).",
                    )
                )
            lm = latin_err_re.search(prose)
            if lm:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-grammar",
                        loc,
                        f"Latin/Greek singular-plural issue '{lm.group(0)}' (Appendix C).",
                    )
                )
            ucm = uncountable_err_re.search(prose)
            if ucm:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-grammar",
                        loc,
                        f"Uncountable noun misuse '{ucm.group(0)}' (Unit 2).",
                    )
                )
            am = a_before_vowel_acronym_re.search(prose)
            if am:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-grammar",
                        loc,
                        f"Article mismatch '{am.group(0)}' — use 'an {am.group(1)}' (phonetic vowel sound, Unit 2).",
                    )
                )
            anm = an_before_cons_word_re.search(prose)
            if anm:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-grammar",
                        loc,
                        f"Article mismatch '{anm.group(0)}' — use 'a {anm.group(1)}' (phonetic consonant sound, Unit 2).",
                    )
                )
            iqm = informal_quant_re.search(prose)
            if iqm:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-style",
                        loc,
                        f"Informal quantifier '{iqm.group(0)}' (Unit 3: use precise academic quantity vocabulary).",
                    )
                )
            asm = ai_slop_re.search(prose)
            if asm:
                findings.append(
                    Finding(
                        "WARNING",
                        "anti-ai-slop",
                        loc,
                        f"LLM prose cliché / filler '{asm.group(0)}' — replace with plain, direct scientific prose.",
                    )
                )
            swm = suitcase_word_re.search(prose)
            if swm:
                findings.append(
                    Finding(
                        "WARNING",
                        "ml-scholarship",
                        loc,
                        f"Anthropomorphic 'suitcase word' phrasing '{swm.group(0)}' (Lipton & Steinhardt) — state the precise measurable behavior instead.",
                    )
                )
            dwm = defensive_writing_re.search(prose)
            if dwm:
                findings.append(
                    Finding(
                        "WARNING",
                        "anti-defensive-writing",
                        loc,
                        f"Defensive/timid self-undercutting phrasing '{dwm.group(0)}' — state verified strengths confidently and frame scope forward as future opportunity (Glasman-Deal Units 3–5).",
                    )
                )

            # Tennis-match contrast detector
            starts_contrast = bool(re.match(r"^\s*(However|On the other hand)\b", prose))
            if starts_contrast and prev_started_contrast:
                findings.append(
                    Finding(
                        "WARNING",
                        "glasman-deal-cohesion",
                        loc,
                        "Consecutive contrast openings ('However'/'On the other hand') — check for 'tennis-match' flow (Unit 1).",
                    )
                )
            if prose.strip():
                prev_started_contrast = starts_contrast

    # Global venue-specific structural checks
    v_low = venue.lower()
    if v_low == "icml" and not has_impact_statement:
        findings.append(
            Finding(
                gate_sev,
                "venue-compliance",
                str(tex_path),
                "Missing mandatory ICML 'Impact Statement' section (\\section*{Impact Statement}).",
            )
        )
    if v_low == "neurips" and not has_checklist:
        findings.append(
            Finding(
                gate_sev,
                "venue-compliance",
                str(tex_path),
                "Missing mandatory NeurIPS 'Paper Checklist' section.",
            )
        )
    if v_low in {"acl", "emnlp"} and not has_limitations:
        findings.append(
            Finding(
                gate_sev,
                "venue-compliance",
                str(tex_path),
                f"Missing mandatory {venue.upper()} 'Limitations' section.",
            )
        )
    if not has_abstract:
        findings.append(
            Finding(
                gate_sev,
                "venue-compliance",
                str(tex_path),
                "Missing \\begin{abstract} environment.",
            )
        )
    if not has_bibliography:
        findings.append(
            Finding(
                gate_sev,
                "venue-compliance",
                str(tex_path),
                "No bibliography command found (\\bibliography / \\printbibliography).",
            )
        )

    # Cross-reference checks
    referenced_keys = {k for k, _ in refs}
    for key, loc in refs:
        if key not in labels:
            findings.append(
                Finding(
                    gate_sev,
                    "latex-xref",
                    loc,
                    f"Undefined LaTeX reference '\\ref{{{key}}}' (no matching \\label).",
                )
            )
    for key, loc in labels.items():
        if key.startswith(("fig:", "tab:", "alg:")) and key not in referenced_keys:
            findings.append(
                Finding(
                    "WARNING",
                    "latex-xref",
                    loc,
                    f"Unreferenced figure/table/algorithm label '{key}' — every visual should be discussed in prose.",
                )
            )


def audit_pdf(pdf_path: Path, venue: str, page_limit: int, mode: str, findings: list[Finding]) -> None:
    if not pdf_path.exists():
        findings.append(
            Finding("BLOCKER", "pdf", str(pdf_path), "Compiled PDF not found.")
        )
        return

    pdfinfo = shutil.which("pdfinfo")
    pdftotext = shutil.which("pdftotext")
    if not pdfinfo or not pdftotext:
        findings.append(
            Finding(
                "WARNING",
                "pdf",
                str(pdf_path),
                "pdfinfo/pdftotext not available on PATH; skipping automated PDF page-limit check.",
            )
        )
        return

    info = subprocess.run([pdfinfo, str(pdf_path)], capture_output=True, text=True, check=False)
    gate_sev = "WARNING" if mode == "draft" else "BLOCKER"

    # Check PDF Author metadata for double-blind anonymization leaks
    author_m = re.search(r"^Author:\s*(.+)$", info.stdout, re.MULTILINE)
    if author_m:
        author_val = author_m.group(1).strip()
        if author_val and author_val.lower() not in {"anonymous", "anonymous authors", "anonymous author(s)", "n/a", "none"}:
            findings.append(
                Finding(
                    gate_sev,
                    "anonymization",
                    str(pdf_path),
                    f"PDF Author metadata is non-anonymous ('{author_val}') — scrub with \\hypersetup{{pdfauthor={{}}}} before ICML upload!",
                )
            )

    m = re.search(r"^Pages:\s+(\d+)", info.stdout, re.MULTILINE)
    if not m:
        findings.append(
            Finding("WARNING", "pdf", str(pdf_path), "Could not parse page count from pdfinfo.")
        )
        return

    total_pages = int(m.group(1))

    boundary_page: int | None = None
    boundary_label = ""
    preceding_chars = 0
    boundary_re = re.compile(
        r"(?:^|\n)\s*(?:\d+\.?\s+)?"
        r"(?:References|Impact\s+Statement|Broader\s+Impact(?:\s+Statement)?|"
        r"(?:NeurIPS\s+)?Paper\s+Checklist|Limitations|Ethics\s+Statement|"
        r"Ethical\s+Considerations|Reproducibility\s+Statement|"
        r"Acknowledg(?:e)?ments?|Appendix(?:\s+[A-Z])?)\s*(?:\n|$)",
        re.IGNORECASE,
    )

    for p in range(1, total_pages + 1):
        res = subprocess.run(
            [pdftotext, "-f", str(p), "-l", str(p), str(pdf_path), "-"],
            capture_output=True,
            text=True,
            check=False,
        )
        bm = boundary_re.search(res.stdout)
        if bm:
            boundary_page = p
            boundary_label = bm.group(0).strip()
            # Ignore short running header (< 140 chars) before the heading on page 9
            preceding_chars = len(res.stdout[: bm.start()].strip())
            break

    if boundary_page is None:
        if total_pages > page_limit:
            findings.append(
                Finding(
                    gate_sev,
                    "page-limit",
                    str(pdf_path),
                    f"PDF has {total_pages} pages and no 'Impact Statement'/'References' boundary was detected; verify main body <= {page_limit} pages ({venue}).",
                )
            )
        else:
            findings.append(
                Finding(
                    "INFO",
                    "page-limit",
                    str(pdf_path),
                    f"PDF has {total_pages} total page(s) (<= {page_limit}-page {venue} limit).",
                )
            )
        return

    if boundary_page <= page_limit:
        findings.append(
            Finding(
                "INFO",
                "page-limit",
                str(pdf_path),
                f"Main body fits within {page_limit}-page {venue} limit ('{boundary_label}' begins on page {boundary_page} of {total_pages}).",
            )
        )
    elif boundary_page == page_limit + 1 and preceding_chars < 160:
        findings.append(
            Finding(
                "INFO",
                "page-limit",
                str(pdf_path),
                f"Main body fits cleanly on {page_limit} pages ('{boundary_label}' starts at top of page {boundary_page} of {total_pages}).",
            )
        )
    else:
        findings.append(
            Finding(
                gate_sev,
                "page-limit",
                str(pdf_path),
                f"Main body appears to exceed {page_limit}-page {venue} limit ('{boundary_label}' begins on page {boundary_page} with {preceding_chars} chars preceding it on that page).",
            )
        )


def main() -> int:
    args = parse_args()
    if not any((args.workspace, args.tex, args.pdf)):
        print("Provide at least one of --workspace, --tex, or --pdf.", file=sys.stderr)
        return 2

    findings: list[Finding] = []
    ws_venue = detect_venue_from_workspace(args.workspace) if args.workspace else None
    if args.venue is None:
        venue = ws_venue or "generic"
    else:
        venue = args.venue
        if ws_venue and ws_venue.lower() != venue.lower():
            findings.append(
                Finding(
                    "WARNING",
                    "venue-mismatch",
                    "00_paper_hub.md",
                    f"CLI --venue '{venue}' differs from workspace Target Venue '{ws_venue}' in 00_paper_hub.md.",
                )
            )

    page_limit = (
        args.page_limit
        if args.page_limit is not None
        else VENUE_DEFAULT_PAGES.get(venue.lower(), 8)
    )

    if args.workspace:
        audit_workspace(args.workspace, args.mode, findings)
    if args.tex:
        audit_latex(args.tex, venue, args.mode, findings)
    if args.pdf:
        audit_pdf(args.pdf, venue, page_limit, args.mode, findings)

    blockers = [f for f in findings if f.severity == "BLOCKER"]
    warnings = [f for f in findings if f.severity == "WARNING"]
    infos = [f for f in findings if f.severity == "INFO"]

    if args.json:
        payload = {
            "venue": venue,
            "page_limit": page_limit,
            "mode": args.mode,
            "summary": {
                "blockers": len(blockers),
                "warnings": len(warnings),
                "info": len(infos),
                "passed": (len(blockers) == 0) if args.mode == "submission" else True,
            },
            "findings": [asdict(f) for f in findings],
        }
        print(json.dumps(payload, indent=2))
    else:
        print(f"=== CS/AI Paper Audit Report (venue: {venue}, limit: {page_limit}p, mode: {args.mode}) ===")
        print(f"Summary: {len(blockers)} blocker(s), {len(warnings)} warning(s), {len(infos)} info item(s)\n")
        for group_name, group in (("BLOCKERS", blockers), ("WARNINGS", warnings), ("INFO", infos)):
            if not group:
                continue
            print(f"[{group_name}]")
            for f in group:
                print(f"  - ({f.category}) {f.location}: {f.message}")
            print()

        if args.mode == "submission":
            if blockers:
                print(f"RESULT: FAIL — Resolve all BLOCKER items before {venue} submission.")
            else:
                print("RESULT: PASS — No submission blockers detected (review WARNINGs manually).")
        else:
            print("RESULT: DRAFT REPORT — Use '--mode submission' as your final pre-submission gate.")

    if args.mode == "submission" and blockers:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
