#!/usr/bin/env python3
"""Export the writing library's paper-team workflow as one Multica workspace skill."""

import argparse
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

REPO = Path(__file__).resolve().parents[1]
SKILLS = REPO / ".agents" / "skills"
ROLES = (
    "paper-team-lead",
    "paper-conclusion-dialogue",
    "paper-literature-research",
    "paper-library-archive",
    "paper-section-drafting",
    "paper-independent-review",
    "research-operations",
)
ADVISOR = "references/cs-paper-writing"


def export(output: Path) -> None:
    entry = (SKILLS / "multica-paper-team" / "SKILL.md").read_text(encoding="utf-8")
    entry = entry.replace("../cs-paper-writing/SKILL.md", f"{ADVISOR}/guide.md")
    entry = entry.replace("../cs-paper-writing/", f"{ADVISOR}/")
    guides = {}
    for role in ROLES:
        path = f"references/{role}.md"
        entry = entry.replace(f"../{role}/SKILL.md", path)
        guide = (SKILLS / role / "SKILL.md").read_text(encoding="utf-8")
        guide = guide.replace("../cs-paper-writing/SKILL.md", "cs-paper-writing/guide.md")
        guides[path] = guide

    advisor = SKILLS / "cs-paper-writing"
    advisor_guide = (advisor / "SKILL.md").read_text(encoding="utf-8")
    advisor_guide = advisor_guide.replace("../paper-team/SKILL.md", "../../SKILL.md")
    output.parent.mkdir(parents=True, exist_ok=True)
    with ZipFile(output, "w", compression=ZIP_DEFLATED) as bundle:
        bundle.writestr("SKILL.md", entry)
        for path, content in guides.items():
            bundle.writestr(path, content)
        bundle.writestr(f"{ADVISOR}/guide.md", advisor_guide)
        for dirname in ("references", "resources", "scripts"):
            for source in sorted((advisor / dirname).rglob("*")):
                if source.is_file() and source.suffix in {".md", ".py"}:
                    bundle.write(source, f"{ADVISOR}/{source.relative_to(advisor).as_posix()}")
        bundle.write(REPO / "LICENSE", "LICENSE")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=REPO / "dist" / "multica-paper-team.skill")
    args = parser.parse_args()
    export(args.output)
    print(args.output)
