#!/usr/bin/env python3
"""Structural validator for a document argument map and its coherence review.

The validator checks the contract, not whether the argument is good. It is
deliberately opinionated about the presence of a thesis, a premise chain, a
warrant for every link, a job for every section, a grounding for every term, a
falsifier, and a blind reconstruction. It is deliberately silent about whether
the thesis is true, the warrant is convincing, or the section job is honest.
That is the `doc-coherence` reviewer's job.

Usage:
    python argument_lint.py README.argument.md
    python argument_lint.py README.argument.md --document README.md --review README.coherence-review.md
    python argument_lint.py README.argument.md --json

Exit codes: 0 = no blockers or majors, 1 = at least one blocker or major.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

GENRES = {"manifesto", "reference", "tutorial", "research", "decision", "mixed"}
LINK_STATUSES = {"supported", "assumed", "contested", "missing"}
GROUNDINGS = {"defined", "linked", "assumed", "undefined"}
SEVERITIES = {"BLOCKER", "MAJOR", "MINOR"}
REVIEW_STATUSES = {"PASS", "FAIL"}


@dataclass
class Finding:
    severity: str  # BLOCKER | MAJOR | MINOR
    code: str
    message: str
    file: str = ""


@dataclass
class Report:
    findings: list[Finding] = field(default_factory=list)

    def add(self, severity: str, code: str, message: str, file: str = "") -> None:
        self.findings.append(Finding(severity, code, message, file))

    def blocker(self, code: str, message: str, file: str = "") -> None:
        self.add("BLOCKER", code, message, file)

    def major(self, code: str, message: str, file: str = "") -> None:
        self.add("MAJOR", code, message, file)

    def minor(self, code: str, message: str, file: str = "") -> None:
        self.add("MINOR", code, message, file)

    @property
    def failed(self) -> bool:
        return any(f.severity in {"BLOCKER", "MAJOR"} for f in self.findings)

    def counts(self) -> dict[str, int]:
        out = {"BLOCKER": 0, "MAJOR": 0, "MINOR": 0}
        for f in self.findings:
            out[f.severity] += 1
        return out


# --------------------------------------------------------------------------
# Markdown helpers
# --------------------------------------------------------------------------


def read_text(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---"):
        return {}, text
    end = text.find("\n---", 3)
    if end == -1:
        return {}, text
    raw = text[3:end].strip("\n")
    body = text[end + 4 :]
    data: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        data[key.strip()] = value.split("#", 1)[0].strip()
    return data, body


def section(body: str, needle: str) -> str:
    """Return the content of the first heading (H2 or H3) containing needle."""
    lines = body.splitlines()
    start = None
    level = None
    for i, line in enumerate(lines):
        m = re.match(r"^(#{2,3})\s+(.*)$", line)
        if not m:
            continue
        if needle.lower() in m.group(2).lower():
            start = i + 1
            level = len(m.group(1))
            break
    if start is None:
        return ""
    out = []
    for line in lines[start:]:
        m = re.match(r"^(#{1,3})\s+", line)
        if m and len(m.group(1)) <= level:
            break
        out.append(line)
    return "\n".join(out)


def parse_table(text: str) -> dict[str, list[str]] | None:
    blocks: list[list[str]] = []
    current: list[str] = []
    for line in text.splitlines():
        if line.strip().startswith("|"):
            current.append(line.strip())
        else:
            if current:
                blocks.append(current)
                current = []
    if current:
        blocks.append(current)

    for block in blocks:
        rows = []
        for line in block:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
        if len(rows) >= 1:
            return {"headers": rows[0], "rows": rows[1:]}
    return None


def col(headers: list[str], *names: str) -> int | None:
    lowered = [h.lower() for h in headers]
    for name in names:
        for i, h in enumerate(lowered):
            if name.lower() in h:
                return i
    return None


def cell(row: list[str], idx: int | None) -> str:
    if idx is None or idx >= len(row):
        return ""
    return row[idx].strip()


def norm(text: str) -> str:
    text = text.strip().lower().replace("`", "").replace("*", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip(" :.-—")


def is_placeholder(text: str) -> bool:
    t = text.strip().lower()
    if not t or t in {"tbd", "todo", "...", "…", "—", "-", "–", "n/a"}:
        return True
    return "<" in t or "todo" in t or "tbd" in t


def headings(text: str) -> list[tuple[str, str]]:
    out = []
    for raw in re.findall(r"^#{1,6}\s+(.+)$", text, re.MULTILINE):
        out.append((raw.strip(), norm(raw)))
    return out


def h2s(text: str) -> list[tuple[str, str]]:
    out = []
    for raw in re.findall(r"^##\s+(.+)$", text, re.MULTILINE):
        out.append((raw.strip(), norm(raw)))
    return out


def split_ids(text: str) -> list[str]:
    return [t for t in re.split(r"[,\s]+", text.strip()) if t]


# --------------------------------------------------------------------------
# Argument map
# --------------------------------------------------------------------------


class ArgumentMap:
    def __init__(self, map_path: Path, document: str | None = None, review: str | None = None):
        self.map_path = map_path
        self.report = Report()
        self.fm: dict[str, str] = {}
        self.body = ""
        self._document_override = document is not None
        self._review_override = review is not None
        self.doc_path = Path(document) if document else self._default_doc()
        self.review_path = Path(review) if review else self._default_review()
        self.doc_text = ""
        self.doc_h2: list[tuple[str, str]] = []
        self.doc_headings: list[tuple[str, str]] = []
        self.premises: dict[str, str] = {}
        self.premise_order: list[str] = []
        self.links: dict[str, dict[str, str]] = {}

    def _default_doc(self) -> Path:
        name = self.map_path.name
        if name.endswith(".argument.md"):
            return self.map_path.with_name(name[: -len(".argument.md")] + ".md")
        return self.map_path.with_suffix(".md")

    def _default_review(self) -> Path:
        name = self.map_path.name
        if name.endswith(".argument.md"):
            return self.map_path.with_name(name[: -len(".argument.md")] + ".coherence-review.md")
        return self.map_path.with_suffix(".coherence-review.md")

    def _resolve(self, value: str, default: Path) -> Path:
        if not value:
            return default
        path = Path(value)
        return path if path.is_absolute() else self.map_path.parent / path

    def load(self) -> None:
        text = read_text(self.map_path)
        if not text:
            self.report.blocker("MAP_MISSING", "argument map not found", str(self.map_path))
            return
        self.fm, self.body = parse_frontmatter(text)
        if not self._document_override:
            self.doc_path = self._resolve(self.fm.get("document", ""), self.doc_path)
        if not self._review_override:
            self.review_path = self._resolve(self.fm.get("review", ""), self.review_path)
        self.doc_text = read_text(self.doc_path)
        self.doc_h2 = h2s(self.doc_text)
        self.doc_headings = headings(self.doc_text)

    # -- checks ------------------------------------------------------------

    def check_frontmatter(self) -> None:
        for key in ("status", "schema_version", "document", "updated", "genre"):
            if not self.fm.get(key):
                self.report.blocker("FRONTMATTER", f"missing frontmatter key '{key}'", str(self.map_path))
        status = self.fm.get("status", "").upper()
        if status and status not in {"DRAFT", "READY"}:
            self.report.major("FRONTMATTER", f"unknown status '{status}'; use DRAFT or READY", str(self.map_path))
        genre = self.fm.get("genre", "").lower()
        if genre and genre not in GENRES:
            self.report.major("FRONTMATTER", f"unknown genre '{genre}'", str(self.map_path))

    def check_document(self) -> None:
        if not self.doc_text:
            self.report.blocker("DOCUMENT_MISSING", "document not found", str(self.doc_path))
            return
        if not self.doc_h2:
            self.report.major("DOCUMENT_SECTIONS", "document has no level-2 sections to map", str(self.doc_path))

    def check_thesis(self) -> None:
        thesis = section(self.body, "Thesis").strip()
        if is_placeholder(thesis):
            self.report.blocker("THESIS", "thesis is empty or a placeholder", str(self.map_path))

    def check_premises(self) -> None:
        text = section(self.body, "Premises")
        t = parse_table(text)
        if not t:
            self.report.blocker("PREMISES_MISSING", "missing premises table", str(self.map_path))
            return
        h = t["headers"]
        idc = col(h, "ID")
        pc = col(h, "Premise")
        sc = col(h, "Status")
        if None in (idc, pc, sc):
            self.report.blocker("PREMISES_COLUMNS", "premises table needs ID, Premise, and Status columns", str(self.map_path))
            return
        for row in t["rows"]:
            pid = cell(row, idc)
            premise = cell(row, pc)
            status = cell(row, sc).lower()
            if not re.fullmatch(r"P\d+", pid):
                self.report.major("PREMISE_ID", f"invalid premise id '{pid}'", str(self.map_path))
                continue
            if pid in self.premises:
                self.report.major("PREMISE_DUP", f"duplicate premise id '{pid}'", str(self.map_path))
                continue
            if is_placeholder(premise):
                self.report.major("PREMISE_EMPTY", f"{pid} has no premise text", str(self.map_path))
            if status not in {"stated", "implied", "assumed", "contested"}:
                self.report.major("PREMISE_STATUS", f"{pid} has unknown status '{status}'", str(self.map_path))
            self.premises[pid] = premise
            self.premise_order.append(pid)
        if len(self.premises) < 3:
            self.report.major("PREMISE_COUNT", "an argument map needs at least three premises", str(self.map_path))

    def check_links(self) -> None:
        text = section(self.body, "Links")
        t = parse_table(text)
        if not t:
            self.report.blocker("LINKS_MISSING", "missing links table", str(self.map_path))
            return
        h = t["headers"]
        idx = {
            "id": col(h, "ID"),
            "from": col(h, "From"),
            "to": col(h, "To"),
            "warrant": col(h, "Warrant"),
            "evidence": col(h, "Evidence"),
            "status": col(h, "Status"),
        }
        if any(v is None for v in idx.values()):
            self.report.blocker("LINKS_COLUMNS", "links table needs ID, From, To, Warrant, Evidence, and Status columns", str(self.map_path))
            return
        for row in t["rows"]:
            lid = cell(row, idx["id"])
            src = cell(row, idx["from"])
            dst = cell(row, idx["to"])
            warrant = cell(row, idx["warrant"])
            evidence = cell(row, idx["evidence"])
            status = cell(row, idx["status"]).lower()
            if not re.fullmatch(r"L\d+", lid):
                self.report.major("LINK_ID", f"invalid link id '{lid}'", str(self.map_path))
                continue
            if lid in self.links:
                self.report.major("LINK_DUP", f"duplicate link id '{lid}'", str(self.map_path))
                continue
            if status not in LINK_STATUSES:
                self.report.major("LINK_STATUS", f"{lid} has unknown status '{status}'", str(self.map_path))
            if is_placeholder(warrant):
                self.report.major("LINK_WARRANT", f"{lid} has no warrant", str(self.map_path))
            if is_placeholder(evidence):
                self.report.major("LINK_EVIDENCE", f"{lid} has no evidence", str(self.map_path))
            if status == "missing":
                self.report.blocker("LINK_MISSING", f"{lid} is marked missing: {src} -> {dst}", str(self.map_path))
            if status == "contested":
                self.report.major("LINK_CONTESTED", f"{lid} is contested: {src} -> {dst}", str(self.map_path))
            for pid in (src, dst):
                if pid not in self.premises:
                    self.report.major("LINK_UNKNOWN", f"{lid} references unknown premise '{pid}'", str(self.map_path))
            self.links[lid] = {"from": src, "to": dst, "status": status}
        for a, b in zip(self.premise_order, self.premise_order[1:]):
            if not any(link["from"] == a and link["to"] == b for link in self.links.values()):
                self.report.blocker("LINK_GAP", f"no link from {a} to {b}", str(self.map_path))

    def check_sections(self) -> None:
        text = section(self.body, "Sections")
        t = parse_table(text)
        if not t:
            self.report.major("SECTIONS_MISSING", "missing sections table", str(self.map_path))
            return
        h = t["headers"]
        idx = {
            "section": col(h, "Section"),
            "job": col(h, "Job"),
            "leaves": col(h, "Leaves"),
            "supports": col(h, "Supports"),
        }
        if any(v is None for v in idx.values()):
            self.report.major("SECTIONS_COLUMNS", "sections table needs Section, Job, Leaves reader asking, and Supports columns", str(self.map_path))
            return
        rows: dict[str, dict[str, str]] = {}
        for row in t["rows"]:
            sec = cell(row, idx["section"])
            if not sec:
                self.report.major("SECTION_ROW", "sections table has an empty Section cell", str(self.map_path))
                continue
            job = cell(row, idx["job"])
            leaves = cell(row, idx["leaves"])
            supports = cell(row, idx["supports"])
            if is_placeholder(job):
                self.report.major("SECTION_JOB", f"section '{sec}' has no job", str(self.map_path))
            if is_placeholder(leaves):
                self.report.major("SECTION_LEAVES", f"section '{sec}' does not name the question it leaves", str(self.map_path))
            if is_placeholder(supports):
                self.report.major("SECTION_SUPPORT", f"section '{sec}' does not say what it supports", str(self.map_path))
            for token in split_ids(supports):
                if token in {"reference", "tutorial", "limits", "evidence"}:
                    continue
                if not re.fullmatch(r"(P|L)\d+", token):
                    self.report.major("SECTION_SUPPORT_UNKNOWN", f"section '{sec}' has unknown support '{token}'", str(self.map_path))
                elif token not in self.premises and token not in self.links:
                    self.report.major("SECTION_SUPPORT_UNKNOWN", f"section '{sec}' references unknown {token}", str(self.map_path))
            rows[norm(sec)] = {"job": job, "leaves": leaves, "supports": supports}
        for raw, n in self.doc_h2:
            if n not in rows:
                self.report.major("SECTION_MISSING", f"document section '{raw}' has no argument-map row", str(self.map_path))
        doc_names = {n for _, n in self.doc_h2}
        for n in rows:
            if n not in doc_names:
                self.report.major("SECTION_UNKNOWN", f"argument map names a section not in the document: '{n}'", str(self.map_path))

    def check_terms(self) -> None:
        text = section(self.body, "Terms")
        if not text.strip():
            self.report.major("TERMS_MISSING", "missing terms table", str(self.map_path))
            return
        if re.search(r"\bnone\b", text, re.IGNORECASE) and not parse_table(text):
            return
        t = parse_table(text)
        if not t:
            self.report.major("TERMS_FORMAT", "terms section needs a table or 'None.'", str(self.map_path))
            return
        h = t["headers"]
        tc = col(h, "Term")
        gc = col(h, "Grounding")
        lc = col(h, "Location")
        if None in (tc, gc, lc):
            self.report.major("TERMS_COLUMNS", "terms table needs Term, Grounding, and Location columns", str(self.map_path))
            return
        known_headings = {n for _, n in self.doc_headings}
        for row in t["rows"]:
            term = cell(row, tc)
            grounding = cell(row, gc).lower()
            location = cell(row, lc)
            if not term:
                continue
            if grounding == "undefined":
                self.report.blocker("TERM_UNDEFINED", f"term '{term}' is undefined", str(self.map_path))
                continue
            if grounding not in GROUNDINGS:
                self.report.major("TERM_GROUNDING", f"term '{term}' has unknown grounding '{grounding}'", str(self.map_path))
                continue
            if is_placeholder(location):
                self.report.major("TERM_LOCATION", f"term '{term}' has no location", str(self.map_path))
                continue
            if grounding in {"defined", "linked"}:
                m = re.search(r"^(?:line\s+)?(\d+)$", location, re.IGNORECASE)
                if m and not location.lower().startswith(("http", "www")):
                    line_no = int(m.group(1))
                    if self.doc_text and not (1 <= line_no <= len(self.doc_text.splitlines())):
                        self.report.major("TERM_LOCATION", f"term '{term}' points to line {line_no}, outside the document", str(self.map_path))
                elif not location.lower().startswith(("http", "www")):
                    loc_norm = norm(location)
                    if known_headings and loc_norm not in known_headings and not any(
                        h.startswith(loc_norm + " ") or h.startswith(loc_norm + " —") for h in known_headings
                    ):
                        self.report.major("TERM_LOCATION", f"term '{term}' points to unknown heading '{location}'", str(self.map_path))

    def check_contradictions(self) -> None:
        text = section(self.body, "Contradictions")
        if not text.strip():
            self.report.major("CONTRADICTIONS_MISSING", "missing contradictions section; write 'None.' if there are none", str(self.map_path))
            return
        if re.search(r"\bnone\b", text, re.IGNORECASE) and not parse_table(text):
            return
        t = parse_table(text)
        if not t:
            self.report.major("CONTRADICTIONS_FORMAT", "contradictions section needs a table or 'None.'", str(self.map_path))
            return
        h = t["headers"]
        ac = col(h, "Claim A")
        bc = col(h, "Claim B")
        rc = col(h, "Resolution")
        if None in (ac, bc, rc):
            self.report.major("CONTRADICTIONS_COLUMNS", "contradictions table needs Claim A, Claim B, and Resolution columns", str(self.map_path))
            return
        for row in t["rows"]:
            a = cell(row, ac)
            b = cell(row, bc)
            resolution = cell(row, rc).strip()
            if not a or not b:
                self.report.major("CONTRADICTION_ROW", "contradiction row is missing a claim", str(self.map_path))
                continue
            if is_placeholder(resolution) or resolution.lower() in {"unresolved", "open"}:
                self.report.blocker("CONTRADICTION", f"unresolved contradiction between '{a}' and '{b}'", str(self.map_path))

    def check_falsifier(self) -> None:
        text = section(self.body, "Falsifier").strip()
        if is_placeholder(text):
            self.report.major("FALSIFIER", "missing falsifier: what evidence would change the thesis?", str(self.map_path))

    def check_review(self) -> None:
        text = read_text(self.review_path)
        if not text:
            self.report.blocker("REVIEW_MISSING", "coherence review not found", str(self.review_path))
            return
        rfm, rbody = parse_frontmatter(text)
        status = rfm.get("status", "").upper()
        if status not in REVIEW_STATUSES:
            self.report.blocker("REVIEW_STATUS", "review status must be PASS or FAIL", str(self.review_path))
        review_doc = rfm.get("document", "")
        if review_doc and self.doc_path.name and Path(review_doc).name != self.doc_path.name:
            self.report.major("REVIEW_DOCUMENT", f"review names document '{review_doc}', expected '{self.doc_path.name}'", str(self.review_path))
        review_map = rfm.get("argument_map", "")
        if review_map and Path(review_map).name != self.map_path.name:
            self.report.major("REVIEW_MAP", f"review names argument map '{review_map}', expected '{self.map_path.name}'", str(self.review_path))

        recon = section(rbody, "Blind reconstruction")
        thesis = section(recon, "Thesis").strip()
        if is_placeholder(thesis):
            self.report.blocker("REVIEW_THESIS", "blind reconstruction has no thesis", str(self.review_path))
        chain = parse_table(section(recon, "Premise chain"))
        if not chain:
            self.report.major("REVIEW_CHAIN", "blind reconstruction has no premise-chain table", str(self.review_path))
        else:
            h = chain["headers"]
            if col(h, "From") is None or col(h, "To") is None:
                self.report.major("REVIEW_CHAIN", "premise-chain table needs From and To columns", str(self.review_path))
            if not any(col(h, n) is not None for n in ("Reconstruction", "Reviewer", "Reviewer reconstruction")):
                self.report.major("REVIEW_CHAIN", "premise-chain table needs a reconstruction column", str(self.review_path))
        roles = parse_table(section(recon, "Section roles"))
        if not roles:
            self.report.major("REVIEW_ROLES", "blind reconstruction has no section-roles table", str(self.review_path))

        diff_text = section(rbody, "Diff")
        findings: list[dict[str, str]] = []
        if re.search(r"\bno findings\b|\bnone\b", diff_text, re.IGNORECASE) and not parse_table(diff_text):
            pass
        else:
            t = parse_table(diff_text)
            if not t:
                self.report.major("REVIEW_DIFF", "diff section needs a findings table or 'No findings.'", str(self.review_path))
            else:
                h = t["headers"]
                idx = {
                    "severity": col(h, "Severity"),
                    "location": col(h, "Location"),
                    "kind": col(h, "Kind"),
                }
                if None in (idx["severity"], idx["location"]):
                    self.report.major("REVIEW_DIFF", "diff table needs Severity and Location columns", str(self.review_path))
                else:
                    for row in t["rows"]:
                        severity = cell(row, idx["severity"]).upper()
                        location = cell(row, idx["location"])
                        kind = cell(row, idx["kind"])
                        if severity not in SEVERITIES:
                            self.report.major("REVIEW_SEVERITY", f"unknown finding severity '{severity}'", str(self.review_path))
                            continue
                        if is_placeholder(location):
                            self.report.major("REVIEW_LOCATION", f"{severity} finding has no location", str(self.review_path))
                        findings.append({"severity": severity, "location": location, "kind": kind})
        blocking = any(f["severity"] in {"BLOCKER", "MAJOR"} for f in findings)
        if status == "PASS" and blocking:
            self.report.blocker("REVIEW_STATUS_PASS", "review is PASS but contains a BLOCKER or MAJOR finding", str(self.review_path))
        if status == "FAIL" and not blocking:
            self.report.major("REVIEW_STATUS_FAIL", "review is FAIL but contains no BLOCKER or MAJOR finding", str(self.review_path))
        if self.fm.get("status", "").upper() == "READY" and status and status != "PASS":
            self.report.major("MAP_NOT_PASS", "argument map is READY but the coherence review is not PASS", str(self.map_path))

    def run(self) -> None:
        self.load()
        self.check_frontmatter()
        self.check_document()
        self.check_thesis()
        self.check_premises()
        self.check_links()
        self.check_sections()
        self.check_terms()
        self.check_contradictions()
        self.check_falsifier()
        self.check_review()


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate a document argument map and coherence review.")
    parser.add_argument("argument_map", help="path to <document>.argument.md")
    parser.add_argument("--document", help="override the document path")
    parser.add_argument("--review", help="override the coherence-review path")
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    args = parser.parse_args(argv)

    am = ArgumentMap(Path(args.argument_map), args.document, args.review)
    am.run()
    counts = am.report.counts()
    if args.json:
        print(json.dumps({
            "argument_map": str(am.map_path),
            "document": str(am.doc_path),
            "review": str(am.review_path),
            "findings": [f.__dict__ for f in am.report.findings],
            "counts": counts,
            "failed": am.report.failed,
        }, indent=2))
    else:
        for f in am.report.findings:
            loc = f" [{f.file}]" if f.file else ""
            print(f"{f.severity:<7} {f.code:<22} {f.message}{loc}")
        print(f"\n{counts['BLOCKER']} blocker(s), {counts['MAJOR']} major, {counts['MINOR']} minor")
        if not am.report.findings:
            print("No findings. The argument-map contract holds; judgement is still yours.")
    return 1 if am.report.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
