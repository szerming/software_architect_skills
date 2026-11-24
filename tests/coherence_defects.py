#!/usr/bin/env python3
"""Seeded-defect tests for the document-coherence contract.

A demo proves the pack can produce a document. These tests prove the pack can
catch a broken argument map or an overclaimed coherence review. Run from the
repository root:

    python3 tests/coherence_defects.py

The clean fixture must pass; every seeded defect must fail. Exit code 1 on any
disagreement.

This suite exercises `argument_lint.py`, which checks the contract, not whether
the argument is good. The semantic review is the `doc-coherence` skill's job;
these tests prove the review cannot silently omit its own evidence.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
FIXTURE = ROOT / "tests" / "fixtures" / "coherence"
LINT = ROOT / "skills" / "_shared" / "scripts" / "argument_lint.py"


def run(workspace: Path) -> tuple[int, str]:
    proc = subprocess.run(
        [sys.executable, str(LINT), str(workspace / "document.argument.md")],
        capture_output=True,
        text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def replace(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if old not in text:
        raise AssertionError(f"seed not found in {path}: {old[:80]!r}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")


CASES = [
    ("map: empty thesis", lambda w: replace(
        w / "document.argument.md",
        "A one-page decision record, written before the work starts, saves more time than\nit costs.",
        "TBD",
    )),
    ("map: drop a premise", lambda w: replace(
        w / "document.argument.md",
        "| P3 | The cost of writing the record is lower than the cost of relitigating the decision. | stated |\n",
        "",
    )),
    ("map: mark a link missing", lambda w: replace(
        w / "document.argument.md",
        "| L1 | P1 | P2 | If the problem is search and memory, a durable record addresses it directly. | The problem section names search and relitigation as the cost. | supported |",
        "| L1 | P1 | P2 | If the problem is search and memory, a durable record addresses it directly. | The problem section names search and relitigation as the cost. | missing |",
    )),
    ("map: remove a link warrant", lambda w: replace(
        w / "document.argument.md",
        "| L1 | P1 | P2 | If the problem is search and memory, a durable record addresses it directly. | The problem section names search and relitigation as the cost. | supported |",
        "| L1 | P1 | P2 | — | The problem section names search and relitigation as the cost. | supported |",
    )),
    ("map: drop a section row", lambda w: replace(
        w / "document.argument.md",
        "| What it costs | Show the cost is lower than the status quo. | How would we know it failed? | P3, L2 |\n",
        "",
    )),
    ("map: unknown section support", lambda w: replace(
        w / "document.argument.md",
        "| The proposal | Describe the record and what it contains. | What does it cost? | P2, L1 |",
        "| The proposal | Describe the record and what it contains. | What does it cost? | P9 |",
    )),
    ("map: undefined term", lambda w: replace(
        w / "document.argument.md",
        "| relitigate | assumed | audience |",
        "| relitigate | assumed | audience |\n| front half | undefined | — |",
    )),
    ("map: unresolved contradiction", lambda w: replace(
        w / "document.argument.md",
        "## Contradictions\n\nNone.",
        "## Contradictions\n\n| Claim A | Claim B | Resolution |\n| --- | --- | --- |\n| Decisions are lost. | Decisions are findable. | unresolved |",
    )),
    ("map: empty falsifier", lambda w: replace(
        w / "document.argument.md",
        "## Falsifier\n\nIf teams with decision records relitigate the same decision as often as teams\nwithout them, the proposal has failed.",
        "## Falsifier\n\nTBD",
    )),
    ("review: PASS with a blocker", lambda w: replace(
        w / "document.coherence-review.md",
        "| C-01 | term | The proposal | \"decision record\" is clear from the description. | Defined in the proposal. | MINOR |",
        "| C-01 | term | The proposal | \"decision record\" is clear from the description. | Defined in the proposal. | BLOCKER |",
    )),
    ("review: finding without location", lambda w: replace(
        w / "document.coherence-review.md",
        "| C-01 | term | The proposal |",
        "| C-01 | term | — |",
    )),
    ("review: missing blind thesis", lambda w: replace(
        w / "document.coherence-review.md",
        "A short decision record written before work starts is cheaper than repeatedly\nsearching for and relitigating decisions.",
        "TBD",
    )),
]


def main() -> int:
    if not FIXTURE.exists():
        print(f"fixture not found: {FIXTURE}", file=sys.stderr)
        return 1

    failures = 0
    rc, out = run(FIXTURE)
    if rc != 0:
        failures += 1
        print(f"FAIL clean fixture should pass (rc={rc})")
        print(out[:800])
    else:
        print("PASS clean fixture passes")

    for name, mutate in CASES:
        with tempfile.TemporaryDirectory() as tmp:
            workspace = Path(tmp) / "coherence"
            shutil.copytree(FIXTURE, workspace)
            mutate(workspace)
            rc, out = run(workspace)
            if rc == 1:
                print(f"PASS {name}")
            else:
                failures += 1
                print(f"FAIL {name} -> rc={rc}; expected a blocker or major")
                print(out[:600])

    total = len(CASES) + 1
    print(f"\n{total - failures}/{total} checks passed")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
