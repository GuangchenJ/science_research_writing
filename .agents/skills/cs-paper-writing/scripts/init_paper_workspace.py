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
        default=Path("./paper_workspace"),
        help="Target workspace directory (default: ./paper_workspace).",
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

    target_root = args.target.resolve()
    target_root.mkdir(parents=True, exist_ok=True)

    today_str = dt.date.today().isoformat()
    created: list[Path] = []
    skipped: list[Path] = []
    overwritten: list[Path] = []

    for src in sorted(template_root.rglob("*")):
        if src.is_dir():
            continue
        rel = src.relative_to(template_root)
        dst = target_root / rel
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
