#!/usr/bin/env python3
"""Initialize a collaborative CS/AI paper writing workspace from skill templates.

Supports multiple venues (ICML, NeurIPS, ICLR, UAI, AAAI, CVPR, ACL, or custom)
with automatic default page limits. Safe and idempotent by default: existing
files are preserved unless --force is set.
"""

from __future__ import annotations

import argparse
import datetime as dt
import shutil
import sys
from pathlib import Path

VENUE_DEFAULT_PAGES: dict[str, int] = {
    "icml": 8,
    "neurips": 9,
    "iclr": 10,
    "uai": 8,
    "aaai": 7,
    "cvpr": 8,
    "iccv": 8,
    "eccv": 14,
    "acl": 8,
    "emnlp": 8,
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Initialize a living Markdown workspace for collaborative CS/AI paper writing."
    )
    parser.add_argument(
        "--target",
        type=Path,
        required=True,
        help="Workspace directory. Relative targets resolve under --output-root or --project-root.",
    )
    parser.add_argument(
        "--project-root",
        type=Path,
        help="Existing research checkout. Without --output-root the target must be a subdirectory of it.",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        help="Author-selected output directory. Relative paths resolve under --project-root.",
    )
    parser.add_argument(
        "--title",
        type=str,
        default="Untitled Research Paper",
        help="Working title to pre-fill in 00_paper_hub.md.",
    )
    parser.add_argument(
        "--venue",
        type=str,
        default="ICML",
        help="Target venue (e.g., ICML, NeurIPS, ICLR, UAI, AAAI, CVPR, ACL, or custom).",
    )
    parser.add_argument(
        "--year",
        type=str,
        default=str(dt.date.today().year),
        help="Target conference year (default: current year).",
    )
    parser.add_argument(
        "--page-limit",
        type=int,
        default=None,
        help="Main body page limit (auto-detected from --venue if omitted; defaults to 8).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing files in the target workspace (use with caution).",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    skill_root = Path(__file__).resolve().parent.parent
    template_root = skill_root / "resources" / "templates"

    if not template_root.is_dir():
        print(f"ERROR: Template directory not found at {template_root}", file=sys.stderr)
        return 1

    page_limit = (
        args.page_limit
        if args.page_limit is not None
        else VENUE_DEFAULT_PAGES.get(args.venue.lower(), 8)
    )

    project_root = args.project_root.resolve() if args.project_root is not None else None
    if project_root is not None and not project_root.is_dir():
        print(f"ERROR: Research checkout is unavailable: {project_root}", file=sys.stderr)
        return 1

    output_root = project_root
    if args.output_root is not None:
        if not args.output_root.is_absolute() and project_root is None:
            print("ERROR: Relative --output-root requires --project-root", file=sys.stderr)
            return 1
        output_root = ((project_root or Path()) / args.output_root).resolve()

    target_root = ((output_root or Path()) / args.target).resolve()
    if output_root is not None and not target_root.is_relative_to(output_root):
        print(f"ERROR: Workspace must be inside the output directory: {output_root}", file=sys.stderr)
        return 1
    if args.output_root is None and target_root == project_root:
        print(f"ERROR: Workspace must be a subdirectory of the research checkout: {project_root}", file=sys.stderr)
        return 1

    sources = sorted(source for source in template_root.rglob("*") if source.is_file())
    targets = [(source, target_root / source.relative_to(template_root)) for source in sources]
    for _, destination in targets:
        if not destination.resolve().is_relative_to(target_root):
            print(f"ERROR: Template destination is outside the workspace: {destination}", file=sys.stderr)
            return 1
    target_root.mkdir(parents=True, exist_ok=True)

    today_str = dt.date.today().isoformat()
    created: list[Path] = []
    skipped: list[Path] = []
    overwritten: list[Path] = []

    for src, dst in targets:
        rel = dst.relative_to(target_root)
        dst.parent.mkdir(parents=True, exist_ok=True)

        existed = dst.exists()
        if existed and not args.force:
            skipped.append(rel)
            continue

        if src.suffix == ".md":
            text = src.read_text(encoding="utf-8")
            text = text.replace("{{WORKING_TITLE}}", args.title)
            text = text.replace("{{VENUE}}", args.venue)
            text = text.replace("{{YEAR}}", args.year)
            text = text.replace("{{PAGE_LIMIT}}", str(page_limit))
            if rel.name == "00_master_outline.md":
                text = text.replace(
                    "- `YYYY-MM-DD`: Initial master framework skeleton created.",
                    f"- `{today_str}`: Initial master framework skeleton created.",
                )
            dst.write_text(text, encoding="utf-8")
        else:
            shutil.copy2(src, dst)

        if existed:
            overwritten.append(rel)
        else:
            created.append(rel)

    print(
        f"CS Paper Workspace initialized at: {target_root} "
        f"(venue: {args.venue} {args.year}, main-body limit: {page_limit} pages)"
    )
    print(f"  Created:     {len(created)} file(s)")
    print(f"  Overwritten: {len(overwritten)} file(s)")
    print(f"  Skipped:     {len(skipped)} existing file(s)")
    if created:
        print("\nCreated files:")
        for rel in created:
            print(f"  + {rel}")
    if overwritten:
        print("\nOverwritten files:")
        for rel in overwritten:
            print(f"  ~ {rel}")
    if skipped:
        print("\nPreserved existing files (pass --force to overwrite):")
        for rel in skipped:
            print(f"  = {rel}")

    print("\nNext step: Open 00_paper_hub.md and begin Mode 0 (Target Venue Calibration).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
