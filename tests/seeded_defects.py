#!/usr/bin/env python3
"""Seeded-defect tests for the arch-frontload validator.

A demo proves the pack can produce a document. These tests prove the pack can
catch a bad one. Run from the repository root:

    python tests/seeded_defects.py

The clean example must pass; every seeded defect must fail. Exit code 1 on any
disagreement.
"""

from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "aurora-notes"
LINT = ROOT / "skills" / "_shared" / "scripts" / "arch_lint.py"


def run(workspace: Path, stage: str) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(LINT), str(workspace), "--stage", stage],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise AssertionError(f"seed not found in {path}: {old[:80]!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


def sub(path: Path, pattern: str, replacement: str) -> None:
    text = path.read_text(encoding="utf-8")
    updated, count = re.subn(pattern, replacement, text, flags=re.DOTALL)
    if not count:
        raise AssertionError(f"pattern not found in {path}: {pattern!r}")
    path.write_text(updated, encoding="utf-8")


def apply_case(workspace: Path, mutate) -> None:
    mutate(workspace)


def flatten_shapes(workspace: Path) -> None:
    """Make OPT-B a branding variant of OPT-A on every structural axis."""
    path = workspace / "02-shapes.md"
    text = path.read_text(encoding="utf-8")
    pairs = {
        "| Deployment units | One app plus one search cluster | Three services, independently deployed | Ingest workers, broker, query and audit services |":
        "| Deployment units | One app plus one search cluster | One app plus one search cluster | Ingest workers, broker, query and audit services |",
        "| Data ownership | One relational database, tenant schemas | One database per service; search index per region | Event log is the source of truth; read models per query |":
        "| Data ownership | One relational database, tenant schemas | One relational database, tenant schemas | Event log is the source of truth; read models per query |",
        "| Consistency model | Strong | Strong within a service; eventual index | Eventual across all read models |":
        "| Consistency model | Strong | Strong | Eventual across all read models |",
        "| Failure domain | The whole application | One service at a time | Broker or a consumer group |":
        "| Failure domain | The whole application | The whole application | Broker or a consumer group |",
        "| Scaling axis | Whole application and read replicas | Search scales independently | Ingestion partitions and consumer count |":
        "| Scaling axis | Whole application and read replicas | Whole application and read replicas | Ingestion partitions and consumer count |",
        "| Team ownership (Conway) | One squad | Three squads | Two platform squads |":
        "| Team ownership (Conway) | One squad | One squad | Two platform squads |",
    }
    for old, new in pairs.items():
        if old not in text:
            raise AssertionError(f"shape row not found: {old[:80]!r}")
        text = text.replace(old, new, 1)
    path.write_text(text, encoding="utf-8")


CASES = [
    ("frame: drop a non-goal", "frame",
     lambda w: sub(w / "00-frame.md", r"- \*\*NG-[12]:\*\*.*?\n", "")),
    ("drivers: weasel measure", "drivers",
     lambda w: replace(w / "01-drivers.md",
                       "p95 query ≤ 800 ms; p80 time-to-find ≤ 30 s in the usability test",
                       "fast enough")),
    ("drivers: remove fault and growth", "drivers",
     lambda w: sub(w / "01-drivers.md", r"\| (fault|growth) \|", "| usage |")),
    ("shapes: branding variants", "shapes", flatten_shapes),
    ("shapes: missing failure mode", "shapes",
     lambda w: replace(w / "02-shapes.md",
                       "- **Where it breaks first:** Search latency at 3× document volume, because indexing and query share the same cluster.",
                       "- **Where it breaks first:**")),
    ("stack: candidate without evidence", "stack",
     lambda w: replace(w / "03-stack.md",
                       "| TEC-1 | PostgreSQL 17 on Amazon RDS | no | pass | 4.2 | $180k–$260k | managed, Multi-AZ | standard SQL export | high; widely represented in training data | EVD-01, EVD-04 |",
                       "| TEC-1 | PostgreSQL 17 on Amazon RDS | no | pass | 4.2 | $180k–$260k | managed, Multi-AZ | standard SQL export | high; widely represented in training data | — |")),
    ("stack: expired evidence", "stack",
     lambda w: replace(w / "registers" / "evidence.jsonl",
                       '"expires_at":"2027-02-28"', '"expires_at":"2025-01-01"')),
    ("stack: ADR with no negative consequence", "stack",
     lambda w: sub(w / "decisions" / "AD-001-document-store.md",
                   r"### Negative\n\n- .*?\n\n### Neutral",
                   "### Negative\n\n### Neutral")),
    ("decide: missing concern in matrix", "decide",
     lambda w: sub(w / "ARCH-CONTEXT.md", r"\| CON-06 \|.*?\n", "")),
    ("decide: unfilled placeholder", "decide",
     lambda w: replace(w / "ARCH-CONTEXT.md", "The full register is in",
                       "The <MISSING-NAME> register is in")),
    ("decide: approval still DRAFT", "decide",
     lambda w: replace(w / "ARCH-CONTEXT.md", "- **Status:** READY", "- **Status:** DRAFT")),
    ("upstream: DRAFT drivers", "stack",
     lambda w: replace(w / "01-drivers.md", "status: READY", "status: DRAFT")),
]


def main() -> int:
    if not EXAMPLE.exists():
        print(f"example not found: {EXAMPLE}", file=sys.stderr)
        return 1

    failures = 0
    rc, out = run(EXAMPLE, "all")
    if rc != 0:
        failures += 1
        print(f"FAIL clean example should pass (rc={rc})")
        print(out[:800])
    else:
        print("PASS clean example passes")

    for name, stage, mutate in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp) / "ws"
            shutil.copytree(EXAMPLE, workspace)
            apply_case(workspace, mutate)
            rc, out = run(workspace, stage)
            if rc == 1:
                print(f"PASS {name} (stage {stage})")
            else:
                failures += 1
                print(f"FAIL {name} (stage {stage}) -> rc={rc}; expected a blocker")
                print(out[:600])

    print(f"\n{len(CASES) + 1 - failures}/{len(CASES) + 1} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
