#!/usr/bin/env python3
"""Scaffold an arch-frontload workspace from the pack's templates.

Usage:
    python new_workspace.py <slug> --title "Aurora Notes"
    python new_workspace.py <slug> --root ./architecture --title "Aurora Notes"

Creates <root>/<slug>/ with the stage artifacts, registers, decisions, and
reviews directories. Existing files are left alone unless --force is passed.
"""

from __future__ import annotations

import argparse
import shutil
import sys
from datetime import date
from pathlib import Path

SKILLS = Path(__file__).resolve().parents[2]
TEMPLATES = {
    "arch-frame/references/problem-brief-template.md": "00-frame.md",
    "arch-frame/references/concerns-register-template.md": "registers/concerns.md",
    "arch-drivers/references/nfr-register-template.md": "01-drivers.md",
    "arch-shapes/references/shape-matrix-template.md": "02-shapes.md",
    "arch-stack/references/stack-dossier-template.md": "03-stack.md",
    "arch-decide/references/uncertainty-register-template.md": "registers/uncertainty.md",
    "arch-decide/references/arch-context-template.md": "ARCH-CONTEXT.md",
}


def render(text: str, slug: str, title: str) -> str:
    return (
        text.replace("<slug>", slug)
        .replace("<System>", title)
        .replace("<YYYY-MM-DD>", date.today().isoformat())
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scaffold an arch-frontload workspace.")
    parser.add_argument("slug", help="short kebab-case engagement slug")
    parser.add_argument("--title", default="", help="human-readable system name")
    parser.add_argument("--root", default="architecture", help="parent directory (default: architecture)")
    parser.add_argument("--force", action="store_true", help="overwrite existing files")
    args = parser.parse_args(argv)

    title = args.title or args.slug.replace("-", " ").title()
    target = Path(args.root) / args.slug
    for sub in ("decisions", "registers", "reviews"):
        (target / sub).mkdir(parents=True, exist_ok=True)

    written = 0
    skipped = 0
    for template, destination in TEMPLATES.items():
        source = SKILLS / template
        if not source.exists():
            print(f"missing template: {source}", file=sys.stderr)
            return 1
        out = target / destination
        if out.exists() and not args.force:
            skipped += 1
            continue
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render(source.read_text(encoding="utf-8"), args.slug, title), encoding="utf-8")
        written += 1

    evidence = target / "registers" / "evidence.jsonl"
    if not evidence.exists() or args.force:
        evidence.write_text("", encoding="utf-8")

    print(f"workspace: {target.resolve()}")
    print(f"written: {written}, skipped (already present): {skipped}")
    print("next: arch-frame, then run arch_lint.py --stage frame")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
