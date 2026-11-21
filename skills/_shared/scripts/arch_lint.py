#!/usr/bin/env python3
"""Structural validator for the arch-frontload workspace.

The validator checks the contract, not the prose. It is deliberately
opinionated about presence, links, dates, and status, and deliberately silent
about whether the architecture is any good. Prose quality is the job of the
arch-review lenses.

Usage:
    python arch_lint.py <workspace> --stage all
    python arch_lint.py <workspace> --stage drivers
    python arch_lint.py <workspace> --stage status
    python arch_lint.py architecture/ --stage status

Exit codes: 0 = no blockers or majors, 1 = at least one blocker or major.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

STAGES = ["frame", "drivers", "shapes", "stack", "decide"]
STAGE_FILES = {
    "frame": "00-frame.md",
    "drivers": "01-drivers.md",
    "shapes": "02-shapes.md",
    "stack": "03-stack.md",
    "decide": "ARCH-CONTEXT.md",
}
STATUSES = {"DRAFT", "READY", "KILLED", "SUPERSEDED"}
WEASEL_WORDS = re.compile(
    r"\b(fast|quick|scalable|secure|robust|reliable|performant|efficient|"
    r"high[- ]availability|highly available|flexible|easy|simple|seamless)\b",
    re.IGNORECASE,
)
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
ID_RE = r"\b(?:STK|CON|CST|TGT|DRV|OPT|SLOT|TEC|EVD|ASM|RSK|AD|REV|Q)-\d+\b"
ISO25010 = [
    "functional suitability",
    "performance efficiency",
    "compatibility",
    "interaction capability",
    "reliability",
    "security",
    "maintainability",
    "flexibility",
    "safety",
]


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
        value = value.split("#", 1)[0].strip()
        if value.startswith("[") and value.endswith("]"):
            data[key.strip()] = value
        else:
            data[key.strip()] = value
    return data, body


def list_value(value: str) -> list[str]:
    if not value:
        return []
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [item.strip().strip("'\"") for item in value.split(",") if item.strip()]


def section(body: str, needle: str) -> str:
    """Return the content of the first level-2 section whose heading contains needle."""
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


def subsections(body: str, prefix: str) -> dict[str, str]:
    """Return level-3 subsections whose heading starts with prefix."""
    lines = body.splitlines()
    out: dict[str, str] = {}
    current = None
    buf: list[str] = []
    for line in lines:
        m = re.match(r"^###\s+(.*)$", line)
        if m:
            if current is not None:
                out[current] = "\n".join(buf).strip()
            heading = m.group(1).strip()
            current = heading if heading.upper().startswith(prefix.upper()) else None
            buf = []
        elif current is not None:
            buf.append(line)
    if current is not None:
        out[current] = "\n".join(buf).strip()
    return out


def parse_table_within(text: str) -> list[dict[str, list[str]]]:
    """Parse all Markdown tables in text. Returns headers + rows."""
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

    tables = []
    for block in blocks:
        rows = []
        for line in block:
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
                continue
            rows.append(cells)
        if len(rows) >= 1:
            tables.append({"headers": rows[0], "rows": rows[1:]})
    return tables


def table(text: str) -> dict[str, list[str]] | None:
    tables = parse_table_within(text)
    return tables[0] if tables else None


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


def ids_in(text: str, prefix: str) -> set[str]:
    return set(re.findall(rf"\b{prefix}-\d+\b", text))


def truthy(text: str) -> bool:
    return text.strip().lower() in {"yes", "y", "true", "paid", "current", "keep current", "status quo"}


def parse_date(text: str) -> date | None:
    text = text.strip()
    if not DATE_RE.match(text):
        return None
    try:
        return datetime.strptime(text, "%Y-%m-%d").date()
    except ValueError:
        return None


# --------------------------------------------------------------------------
# Workspace
# --------------------------------------------------------------------------


class Workspace:
    def __init__(self, path: Path):
        self.path = path
        self.report = Report()

    def file(self, name: str) -> Path:
        return self.path / name

    def artifact(self, stage: str) -> tuple[dict[str, str], str, str]:
        name = STAGE_FILES[stage]
        text = read_text(self.file(name))
        fm, body = parse_frontmatter(text)
        return fm, body, name

    def status(self, stage: str) -> str:
        fm, _, _ = self.artifact(stage)
        return fm.get("status", "MISSING")

    def upstream_ready(self, stage: str) -> bool:
        order = {"frame": [], "drivers": ["frame"], "shapes": ["frame", "drivers"],
                 "stack": ["drivers", "shapes"], "decide": ["frame", "drivers", "shapes", "stack"]}
        ok = True
        for parent in order[stage]:
            status = self.status(parent)
            if status != "READY":
                self.report.blocker(
                    "UPSTREAM",
                    f"{STAGE_FILES[stage]} requires {STAGE_FILES[parent]} to be READY; found {status}",
                    STAGE_FILES[stage],
                )
                ok = False
        return ok

    def require_stage(self, stage: str) -> bool:
        fm, body, name = self.artifact(stage)
        if not body.strip():
            self.report.blocker("MISSING", f"{name} is missing or empty", name)
            return False
        status = fm.get("status", "")
        if status not in STATUSES:
            self.report.blocker("STATUS", f"{name} has status '{status or 'missing'}'; expected one of {sorted(STATUSES)}", name)
        for key in ("schema_version", "slug", "updated"):
            if key not in fm:
                self.report.major("FRONTMATTER", f"{name} frontmatter is missing '{key}'", name)
        if fm.get("updated") and parse_date(fm["updated"]) is None:
            self.report.major("FRONTMATTER", f"{name} has an invalid updated date '{fm['updated']}'", name)
        return True

    def reject_tbd(self, stage: str) -> None:
        fm, body, name = self.artifact(stage)
        if fm.get("status") != "READY":
            return
        for token in ("TBD", "TODO", "FIXME", "lorem ipsum"):
            if re.search(rf"\b{re.escape(token)}\b", body, re.IGNORECASE):
                self.report.blocker("TBD", f"{name} is READY but still contains '{token}'", name)
        placeholder = re.search(r"<[^<>\n]{2,60}>", body)
        if placeholder:
            self.report.blocker(
                "PLACEHOLDER",
                f"{name} is READY but contains an unfilled placeholder: {placeholder.group(0)}",
                name,
            )

    # -- evidence ---------------------------------------------------------

    def evidence(self) -> dict[str, dict]:
        path = self.file("registers/evidence.jsonl")
        out: dict[str, dict] = {}
        if not path.exists():
            return out
        for lineno, line in enumerate(read_text(path).splitlines(), 1):
            line = line.strip()
            if not line:
                continue
            try:
                item = json.loads(line)
            except json.JSONDecodeError as exc:
                self.report.blocker("EVIDENCE", f"registers/evidence.jsonl line {lineno} is not valid JSON: {exc}", "registers/evidence.jsonl")
                continue
            eid = item.get("id", "")
            if not re.fullmatch(r"EVD-\d+", eid):
                self.report.blocker("EVIDENCE", f"evidence line {lineno} has invalid id '{eid}'", "registers/evidence.jsonl")
                continue
            out[eid] = item
        return out

    def check_evidence(self, require_ready: bool = False) -> dict[str, dict]:
        path = self.file("registers/evidence.jsonl")
        ledger = self.evidence()
        if require_ready and not path.exists():
            self.report.blocker("EVIDENCE", "registers/evidence.jsonl is required for a READY stack dossier", "registers/evidence.jsonl")
        today = date.today()
        for eid, item in ledger.items():
            for key in ("claim", "value", "source_url", "source_type", "retrieved_at", "confidence", "expires_at"):
                if not item.get(key):
                    self.report.blocker("EVIDENCE", f"{eid} is missing '{key}'", "registers/evidence.jsonl")
            url = item.get("source_url", "")
            if url and not re.match(r"^https?://", url):
                self.report.blocker("EVIDENCE", f"{eid} source_url is not http(s): {url}", "registers/evidence.jsonl")
            if item.get("source_type") not in {"vendor-doc", "registry", "standard", "benchmark", "analyst", "reference-call", "internal"}:
                self.report.major("EVIDENCE", f"{eid} has unknown source_type '{item.get('source_type')}'", "registers/evidence.jsonl")
            if item.get("confidence") not in {"verified", "reported", "assumed"}:
                self.report.major("EVIDENCE", f"{eid} has unknown confidence '{item.get('confidence')}'", "registers/evidence.jsonl")
            for key in ("retrieved_at", "expires_at"):
                if item.get(key) and parse_date(str(item[key])) is None:
                    self.report.major("EVIDENCE", f"{eid} has invalid {key} '{item[key]}'", "registers/evidence.jsonl")
            expires = parse_date(str(item.get("expires_at", "")))
            if require_ready and expires and expires < today:
                self.report.blocker("EVIDENCE", f"{eid} expired on {expires}; re-verify and append a new line", "registers/evidence.jsonl")
        return ledger

    # -- uncertainty ------------------------------------------------------

    def uncertainty(self) -> dict[str, list[str]]:
        path = self.file("registers/uncertainty.md")
        t = table(section(read_text(path), "Register"))
        if not t:
            t = table(read_text(path))
        if not t:
            return {}
        headers = t["headers"]
        idx = {
            "id": col(headers, "ID"),
            "type": col(headers, "Type"),
            "statement": col(headers, "Statement", "Assumption", "Question"),
            "confidence": col(headers, "Confidence"),
            "impact": col(headers, "Impact"),
            "method": col(headers, "Resolution", "How to resolve", "Method"),
            "owner": col(headers, "Owner"),
            "kill": col(headers, "Kill"),
            "due": col(headers, "Due", "Needed by"),
        }
        out = {}
        for row in t["rows"]:
            ident = cell(row, idx["id"])
            if not ident:
                continue
            out[ident] = row
            if not cell(row, idx["method"]):
                self.report.blocker("UNCERTAINTY", f"{ident} has no resolution method", "registers/uncertainty.md")
            if not cell(row, idx["owner"]):
                self.report.blocker("UNCERTAINTY", f"{ident} has no owner", "registers/uncertainty.md")
        return out

    # -- stages -----------------------------------------------------------

    def check_frame(self) -> None:
        if not self.require_stage("frame"):
            return
        fm, body, name = self.artifact("frame")
        status = fm.get("status", "")
        if status == "KILLED":
            if not section(body, "Verdict"):
                self.report.blocker("FRAME", "a KILLED frame must record a verdict and rationale", name)
            return

        non_goals = section(body, "Non-goals")
        bullets = [ln for ln in non_goals.splitlines() if re.match(r"^\s*[-*]\s+\S", ln)]
        if len(bullets) < 3:
            self.report.blocker("FRAME", f"needs at least 3 non-goals; found {len(bullets)}", name)

        concerns_path = self.file("registers/concerns.md")
        concerns_text = read_text(concerns_path)
        ct = table(concerns_text)
        if not ct:
            self.report.blocker("FRAME", "registers/concerns.md is missing a stakeholder/concern table", "registers/concerns.md")
        else:
            hid = col(ct["headers"], "ID")
            hstk = col(ct["headers"], "Stakeholder")
            hcon = col(ct["headers"], "Concern")
            if hid is None or hstk is None or hcon is None:
                self.report.blocker("FRAME", "concerns table needs ID, Stakeholder, and Concern columns", "registers/concerns.md")
            rows = [r for r in ct["rows"] if cell(r, hid).startswith("STK-")]
            if not rows:
                self.report.blocker("FRAME", "concerns table has no STK- rows", "registers/concerns.md")
            for row in rows:
                if not re.search(r"CON-\d+", cell(row, hcon)):
                    self.report.major("FRAME", f"{cell(row, hid)} has no CON- reference", "registers/concerns.md")

        charter = section(body, "Decision charter")
        for label in ("Destination", "Decider", "Reversibility", "Definition of done"):
            if not re.search(rf"{re.escape(label)}", charter, re.IGNORECASE):
                self.report.major("FRAME", f"decision charter is missing '{label}'", name)
        if "Reversibility" in charter and not re.search(r"Type\s*[12]|migration", charter, re.IGNORECASE):
            self.report.major("FRAME", "reversibility should classify the decision as Type 1, Type 2, or migration", name)

        verdict_text = section(body, "Verdict")
        verdict = ""
        m = re.search(r"Verdict\**[ \t]*:[ \t]*\**[ \t]*(go|needs-clarification|kill)", verdict_text, re.IGNORECASE)
        if m:
            verdict = m.group(1).lower()
        if not verdict:
            self.report.blocker("FRAME", "verdict must be go, needs-clarification, or kill", name)
        if verdict == "needs-clarification" and status == "READY":
            self.report.blocker("FRAME", "a needs-clarification frame cannot be READY", name)
        if verdict in {"go", "needs-clarification"} and not section(body, "Problem statement"):
            self.report.blocker("FRAME", "missing problem statement", name)

    def check_drivers(self) -> None:
        if not self.require_stage("drivers"):
            return
        fm, body, name = self.artifact("drivers")
        if fm.get("status") == "KILLED":
            return

        constraints = table(section(body, "Hard constraints"))
        if not constraints:
            self.report.blocker("DRIVERS", "missing hard-constraint table", name)
        else:
            src = col(constraints["headers"], "Source")
            for row in constraints["rows"]:
                if not cell(row, src):
                    self.report.major("DRIVERS", f"constraint {cell(row, col(constraints['headers'], 'ID'))} has no source", name)

        qas = table(section(body, "Quality-attribute scenarios"))
        if not qas:
            self.report.blocker("DRIVERS", "missing quality-attribute scenario table", name)
            return
        h = qas["headers"]
        idx = {k: col(h, *v) for k, v in {
            "id": ["ID"], "source": ["Source"], "stimulus": ["Stimulus"],
            "artifact": ["Artifact"], "env": ["Environment"], "response": ["Response"],
            "measure": ["Response measure", "Measure"], "type": ["Type"],
        }.items()}
        for key, i in idx.items():
            if i is None:
                self.report.blocker("DRIVERS", f"QAS table is missing the '{key}' column", name)
        types = set()
        qas_ids = set()
        for row in qas["rows"]:
            qid = cell(row, idx["id"])
            if not qid.startswith("QAS-"):
                self.report.major("DRIVERS", f"invalid QAS id '{qid}'", name)
                continue
            qas_ids.add(qid)
            for key in ("source", "stimulus", "artifact", "env", "response", "measure"):
                if not cell(row, idx[key]):
                    self.report.blocker("DRIVERS", f"{qid} is missing '{key}'", name)
            measure = cell(row, idx["measure"])
            if measure and not re.search(r"\d", measure):
                self.report.blocker("DRIVERS", f"{qid} response measure has no number: '{measure}'", name)
            if measure and WEASEL_WORDS.search(measure):
                self.report.blocker("DRIVERS", f"{qid} response measure contains a weasel word: '{measure}'", name)
            qtype = cell(row, idx["type"]).lower()
            types.add(qtype)
            if qtype not in {"usage", "change", "fault", "growth"}:
                self.report.major("DRIVERS", f"{qid} has unsupported type '{qtype}'; use usage, change, fault, or growth", name)
        if not ({"fault", "growth"} & types):
            self.report.blocker("DRIVERS", "include at least one fault or growth scenario, not only happy-path usage", name)

        drivers = table(section(body, "Ranked drivers"))
        if not drivers:
            self.report.blocker("DRIVERS", "missing ranked-driver table", name)
        else:
            dh = drivers["headers"]
            did = col(dh, "ID")
            dqas = col(dh, "QAS", "Linked")
            for row in drivers["rows"][:5]:
                for qid in re.findall(r"QAS-[A-Z]+-\d+", cell(row, dqas)):
                    if qid not in qas_ids:
                        self.report.blocker("DRIVERS", f"{cell(row, did)} references unknown {qid}", name)
            if len(drivers["rows"]) < 1:
                self.report.blocker("DRIVERS", "at least one ranked driver is required", name)

        coverage = table(section(body, "ISO/IEC 25010 coverage"))
        if not coverage:
            self.report.major("DRIVERS", "missing ISO/IEC 25010 coverage table", name)
        else:
            names = " ".join(cell(r, col(coverage["headers"], "Characteristic")) for r in coverage["rows"]).lower()
            for characteristic in ISO25010:
                if characteristic not in names:
                    self.report.major("DRIVERS", f"ISO/IEC 25010 coverage is missing '{characteristic}'", name)
            for row in coverage["rows"]:
                status_cell = cell(row, col(coverage["headers"], "Status"))
                if status_cell.lower().startswith("n/a") and "—" not in status_cell and "-" not in status_cell.replace("n/a", ""):
                    self.report.minor("DRIVERS", f"waived characteristic '{cell(row, 0)}' should give a reason", name)

        pairs = table(section(body, "Trade-off pairs"))
        if not pairs or not pairs["rows"]:
            self.report.major("DRIVERS", "name at least one trade-off pair", name)

        self.uncertainty()

    def check_shapes(self) -> None:
        if not self.require_stage("shapes"):
            return
        fm, body, name = self.artifact("shapes")
        if fm.get("status") == "KILLED":
            return

        options = table(section(body, "Option set"))
        if not options:
            self.report.blocker("SHAPES", "missing option-set table", name)
            return
        oh = options["headers"]
        oid = col(oh, "ID")
        oboring = col(oh, "Boring")
        opt_ids = [cell(r, oid) for r in options["rows"] if cell(r, oid).startswith("OPT-")]
        if len(opt_ids) < 3:
            self.report.blocker("SHAPES", f"needs at least 3 distinct options; found {len(opt_ids)}", name)
        if not any(truthy(cell(r, oboring)) for r in options["rows"]):
            self.report.blocker("SHAPES", "at least one option must be the boring baseline", name)

        diff = table(section(body, "Structural difference"))
        if not diff:
            self.report.blocker("SHAPES", "missing structural-difference table", name)
        else:
            dh = diff["headers"]
            opt_cols = [i for i, h in enumerate(dh) if h.upper().startswith("OPT-")]
            if len(opt_cols) < 3:
                self.report.major("SHAPES", "structural-difference table needs a column per option", name)
            axes = diff["rows"]
            if len(axes) < 6:
                self.report.major("SHAPES", f"structural-difference table needs at least 6 axes; found {len(axes)}", name)
            for i in range(len(opt_cols)):
                for j in range(i + 1, len(opt_cols)):
                    diffs = 0
                    for row in axes:
                        left, right = cell(row, opt_cols[i]), cell(row, opt_cols[j])
                        if left and right and left != right:
                            diffs += 1
                    if diffs < 2:
                        self.report.blocker(
                            "SHAPES",
                            f"{dh[opt_cols[i]]} and {dh[opt_cols[j]]} differ on {diffs} structural axis/axes; "
                            "they are branding variants and must be merged or changed",
                            name,
                        )

        details = subsections(section(body, "Option details"), "OPT-")
        if not details:
            self.report.blocker("SHAPES", "missing per-option detail blocks", name)
        for opt, text in details.items():
            for label in ("Sensitivity points", "Trade-off points", "Risks", "Non-risks",
                          "Where it breaks first", "Reversibility", "What would force us off this"):
                m = re.search(rf"{re.escape(label)}\**[ \t]*:[ \t]*\**[ \t]*(.*)", text, re.IGNORECASE)
                if not m or not m.group(1).strip():
                    self.report.blocker("SHAPES", f"{opt} is missing a non-empty '{label}'", name)

        assessment = table(section(body, "Driver-by-option"))
        if not assessment:
            self.report.major("SHAPES", "missing driver-by-option assessment table", name)
        else:
            header_text = " ".join(assessment["headers"])
            for opt in opt_ids:
                if opt not in header_text:
                    self.report.major("SHAPES", f"assessment table has no column for {opt}", name)

        review = section(body, "Divergence review")
        for label in ("Structural difference test", "Strawman test", "Boring baseline"):
            if label.lower() not in review.lower():
                self.report.major("SHAPES", f"divergence review is missing '{label}'", name)
        if "strawman test" in review.lower() and "pass" not in review.lower():
            self.report.blocker("SHAPES", "strawman test has not passed", name)

    def check_stack(self) -> None:
        if not self.require_stage("stack"):
            return
        fm, body, name = self.artifact("stack")
        if fm.get("status") == "KILLED":
            return

        slots = table(section(body, "Slots"))
        if not slots or not any(cell(r, col(slots["headers"], "ID")).startswith("SLOT-") for r in slots["rows"]):
            self.report.blocker("STACK", "missing SLOT- rows", name)

        criteria = table(section(body, "Evaluation criteria"))
        if not criteria or len(criteria["rows"]) < 6:
            self.report.major("STACK", "define at least 6 evaluation criteria", name)

        ledger = self.check_evidence(require_ready=fm.get("status") == "READY")
        candidates = subsections(section(body, "Candidates per slot"), "SLOT-")
        if not candidates:
            self.report.blocker("STACK", "missing per-slot candidate sections", name)
        for slot, text in candidates.items():
            t = None
            for candidate_table in parse_table_within(text):
                if col(candidate_table["headers"], "Candidate"):
                    t = candidate_table
                    break
            if not t:
                self.report.blocker("STACK", f"{slot} has no candidate table", name)
                continue
            h = t["headers"]
            tec_ids = [cell(r, col(h, "ID")) for r in t["rows"] if cell(r, col(h, "ID")).startswith("TEC-")]
            if len(tec_ids) < 2:
                self.report.blocker("STACK", f"{slot} needs at least 2 candidates; found {len(tec_ids)}", name)
            status_q = col(h, "Status quo", "Current")
            if status_q is None or not any(truthy(cell(r, status_q)) for r in t["rows"]):
                self.report.major("STACK", f"{slot} should include the status quo or 'keep current'", name)
            evidence_col = col(h, "Evidence")
            for row in t["rows"]:
                tec = cell(row, col(h, "ID"))
                if not tec.startswith("TEC-"):
                    continue
                refs = set(re.findall(r"EVD-\d+", cell(row, evidence_col)))
                if not refs:
                    self.report.blocker("STACK", f"{tec} cites no EVD evidence", name)
                for ref in refs:
                    if ref not in ledger:
                        self.report.blocker("STACK", f"{tec} cites unknown {ref}", name)
            for tec in tec_ids:
                if not re.search(rf"####\s+{re.escape(tec)}\b", text):
                    self.report.minor("STACK", f"{tec} has no detail block", name)

        detail_text = section(body, "Candidates per slot")
        for label in ("Licence", "Support", "TCO", "Day-2", "Lock-in", "Kill criterion"):
            if label.lower() not in detail_text.lower():
                self.report.major("STACK", f"candidate details are missing '{label}'", name)

        decisions = table(section(body, "Decisions"))
        if not decisions or not decisions["rows"]:
            self.report.blocker("STACK", "missing decision table", name)
        else:
            dh = decisions["headers"]
            ad_ids = ids_in(" ".join(cell(r, col(dh, "AD", "Decision")) for r in decisions["rows"]), "AD")
            ad_files = sorted(self.file("decisions").glob("*.md")) if self.file("decisions").exists() else []
            file_ids = {m.group(0) for p in ad_files for m in re.finditer(r"AD-\d+", p.name)}
            for ad in ad_ids:
                if ad not in file_ids:
                    self.report.blocker("STACK", f"decision {ad} has no ADR file under decisions/", name)
            for path in ad_files:
                self.check_adr(path)

        if fm.get("status") == "READY":
            for eid, item in ledger.items():
                if item.get("confidence") == "assumed" and eid in detail_text:
                    self.report.blocker("STACK", f"{eid} is assumed but the dossier is READY; verify or move it to uncertainty", name)

    def check_adr(self, path: Path) -> None:
        text = read_text(path)
        fm, body = parse_frontmatter(text)
        name = str(path.name)
        if fm.get("door") not in {"Type 1", "Type 2", "migration", "type 1", "type 2"}:
            self.report.blocker("ADR", f"{name} is missing a valid door classification", name)
        if not fm.get("revisit_trigger"):
            self.report.blocker("ADR", f"{name} is missing revisit_trigger in frontmatter", name)
        considered = section(body, "Considered options")
        bullets = [ln for ln in considered.splitlines() if re.match(r"^\s*[-*]\s+\S", ln)]
        if len(bullets) < 2:
            self.report.blocker("ADR", f"{name} needs at least 2 considered options", name)
        consequences = section(body, "Consequences")
        negative = re.search(r"###[ \t]+Negative[ \t]*\n(.*?)(?=\n###[ \t]|\Z)", consequences, re.IGNORECASE | re.DOTALL)
        if not negative or not re.search(r"^\s*[-*]\s+\S", negative.group(1), re.MULTILINE):
            self.report.blocker("ADR", f"{name} must record at least one negative consequence", name)
        if not section(body, "Confirmation").strip():
            self.report.major("ADR", f"{name} needs a Confirmation section", name)
        if not section(body, "Decision outcome").strip():
            self.report.blocker("ADR", f"{name} needs a Decision outcome section", name)

    def check_decide(self) -> None:
        if not self.require_stage("decide"):
            return
        fm, body, name = self.artifact("decide")
        if fm.get("status") == "READY":
            for stage in ("frame", "drivers", "shapes", "stack"):
                if self.status(stage) != "READY":
                    self.report.blocker("DECIDE", f"cannot be READY while {STAGE_FILES[stage]} is {self.status(stage)}", name)

        matrix = table(section(body, "Traceability matrix"))
        if not matrix:
            self.report.blocker("DECIDE", "missing traceability matrix", name)
        else:
            header_text = " ".join(matrix["headers"])
            for required in ("Concern", "QAS", "Driver", "Option", "Decision"):
                if required.lower() not in header_text.lower():
                    self.report.blocker("DECIDE", f"traceability matrix is missing '{required}'", name)
            frame_text = read_text(self.file("00-frame.md")) + read_text(self.file("registers/concerns.md"))
            cons = ids_in(frame_text, "CON")
            matrix_text = " ".join(" ".join(r) for r in matrix["rows"])
            for con in sorted(cons):
                if con not in matrix_text:
                    self.report.blocker("DECIDE", f"{con} does not appear in the traceability matrix", name)
            stack_text = read_text(self.file("03-stack.md"))
            ads = ids_in(stack_text, "AD")
            for ad in sorted(ads):
                if ad not in matrix_text:
                    self.report.blocker("DECIDE", f"{ad} does not appear in the traceability matrix", name)

        if "revisit" not in body.lower():
            self.report.blocker("DECIDE", "missing revisit triggers", name)
        approval = section(body, "Approval")
        if fm.get("status") == "READY" and re.search(r"Status\**[ \t]*:[ \t]*\**\s*DRAFT", approval, re.IGNORECASE):
            self.report.blocker("DECIDE", "frontmatter is READY but the Approval section still says DRAFT", name)
        self.uncertainty()

    # -- driver -----------------------------------------------------------

    def run(self, stage: str, allow_draft: bool = False) -> None:
        if stage == "all":
            for s in STAGES:
                if not allow_draft:
                    self.upstream_ready(s)
                getattr(self, f"check_{s}")()
                self.reject_tbd(s)
        else:
            if not allow_draft:
                self.upstream_ready(stage)
            getattr(self, f"check_{stage}")()
            self.reject_tbd(stage)


# --------------------------------------------------------------------------
# Status
# --------------------------------------------------------------------------


def discover(path: Path) -> list[Path]:
    if (path / "00-frame.md").exists():
        return [path]
    arch = path / "architecture"
    if arch.exists():
        return sorted(p for p in arch.iterdir() if p.is_dir() and (p / "00-frame.md").exists())
    return []


def print_status(paths: list[Path]) -> int:
    if not paths:
        print("No workspaces found. Pass an architecture/<slug> directory, or create one with new_workspace.py.")
        return 1
    for ws in paths:
        print(f"\n{ws}")
        for stage in STAGES:
            fm, body, name = Workspace(ws).artifact(stage)
            status = fm.get("status", "MISSING")
            print(f"  {stage:<8} {status:<11} {name}")
    return 0


# --------------------------------------------------------------------------
# CLI
# --------------------------------------------------------------------------


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate an arch-frontload workspace.")
    parser.add_argument("workspace", nargs="?", default=".", help="architecture/<slug> directory or a root containing architecture/")
    parser.add_argument("--stage", default="all", choices=STAGES + ["all", "status"])
    parser.add_argument("--allow-draft", action="store_true", help="do not require upstream artifacts to be READY")
    parser.add_argument("--json", action="store_true", help="emit findings as JSON")
    args = parser.parse_args(argv)

    path = Path(args.workspace)
    if args.stage == "status":
        return print_status(discover(path))

    ws = Workspace(path)
    if not (path / "00-frame.md").exists() and not (path / "01-drivers.md").exists():
        print(f"Not a workspace: {path}", file=sys.stderr)
        return 1

    stages = STAGES if args.stage == "all" else [args.stage]
    for stage in stages:
        if not args.allow_draft:
            ws.upstream_ready(stage)
        getattr(ws, f"check_{stage}")()
        ws.reject_tbd(stage)

    counts = ws.report.counts()
    if args.json:
        print(json.dumps({
            "workspace": str(path),
            "findings": [f.__dict__ for f in ws.report.findings],
            "counts": counts,
            "failed": ws.report.failed,
        }, indent=2))
    else:
        for f in ws.report.findings:
            loc = f" [{f.file}]" if f.file else ""
            print(f"{f.severity:<7} {f.code:<12} {f.message}{loc}")
        print(f"\n{counts['BLOCKER']} blocker(s), {counts['MAJOR']} major, {counts['MINOR']} minor")
        if not ws.report.findings:
            print("No findings. The contract holds; judgement is still yours.")
    return 1 if ws.report.failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
