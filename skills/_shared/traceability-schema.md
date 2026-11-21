# Traceability Schema

The pack's differentiator is that every architectural claim can be walked from a
stakeholder concern to a vendor choice and back to the trigger that would reopen
it. This file defines the IDs and the checks.

## 1. IDs

| Prefix | Meaning | Created by | Lives in |
| --- | --- | --- | --- |
| `STK-n` | Stakeholder | `arch-frame` | `registers/concerns.md` |
| `CON-n` | Concern held by a stakeholder | `arch-frame` | `registers/concerns.md` |
| `CST-n` | Hard constraint | `arch-frame` or `arch-drivers` | `00-frame.md`, `01-drivers.md` |
| `TGT-n` | Negotiable target | `arch-drivers` | `01-drivers.md` |
| `QAS-<ATTR>-nn` | Quality-attribute scenario | `arch-drivers` | `01-drivers.md` |
| `DRV-n` | Ranked driver | `arch-drivers` | `01-drivers.md` |
| `OPT-n` | Candidate shape | `arch-shapes` | `02-shapes.md` |
| `SLOT-n` | Stack slot | `arch-stack` | `03-stack.md` |
| `TEC-n` | Technology candidate | `arch-stack` | `03-stack.md` |
| `EVD-n` | Evidence item | any stage, usually `arch-stack` | `registers/evidence.jsonl` |
| `ASM-n` | Assumption | any stage | `registers/uncertainty.md` |
| `RSK-n` | Risk | any stage | `registers/uncertainty.md` |
| `Q-n` | Open question | any stage | `registers/uncertainty.md` |
| `AD-n` | Architecture decision | `arch-stack` | `decisions/AD-n-*.md` |
| `REV-n` | Revisit trigger | `arch-stack` / `arch-decide` | ADR and `ARCH-CONTEXT.md` |

Prefixes use uppercase ASCII. Numbers are zero-padded to two digits from 1
(`CON-01`). `QAS` uses the attribute short name: `PERF`, `AVAIL`, `SEC`, `SAFE`,
`COMPAT`, `MAINT`, `FLEX`, `FUNC`, `INTER`, `CHANGE`, `FAULT`.

## 2. Required edges

| From | To | Rule |
| --- | --- | --- |
| `CON-n` | `QAS-*` | Every concern has at least one scenario, or is explicitly waived with a reason |
| `QAS-*` | `DRV-n` | Every scenario supports at least one ranked driver |
| `DRV-n` | `QAS-*` | Every top-5 driver has at least one scenario |
| `DRV-n` | `OPT-n` | Every top-5 driver is assessed against every option |
| `CST-n` | `OPT-n` / `TEC-n` | A constraint eliminates non-compliant options and candidates; it is never a weighted criterion |
| `OPT-n` | `SLOT-n` | Every slot is required by the chosen shape |
| `SLOT-n` | `TEC-n` | Every slot has at least two candidates, including the status quo |
| `TEC-n` | `EVD-n` | Every load-bearing factual claim cites at least one evidence item |
| `AD-n` | `OPT-n` / `TEC-n` | Every decision names the option(s) and candidate(s) it selects or rejects |
| `AD-n` | `REV-n` | Every accepted decision has a condition that would reopen it |

## 3. Traceability matrix

`ARCH-CONTEXT.md` carries one table that makes the chain visible:

```markdown
| Concern | QAS | Driver | Option | Slot | Technology | Decision | Revisit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CON-01 | QAS-PERF-01 | DRV-1 | OPT-A | SLOT-1 | TEC-1 | AD-001 | REV-1 |
```

Rules for the matrix:

- One row per concern-to-decision path.
- A concern with no decision yet links to the open question or assumption that
  blocks it.
- A row may repeat a decision when several concerns justify it; do not invent
  new IDs.
- `arch-lint --stage decide` fails if a `CON-` from `00-frame.md` or an `AD-`
  from `03-stack.md` is absent.

## 4. What the validator checks

`arch_lint.py` is deliberately structural. It checks presence and links, not
prose quality; prose quality is the review lenses' job.

- Every ID referenced in a table resolves to a definition in the expected file.
- Every top-5 `DRV` appears in the shape assessment.
- Every `TEC` row cites at least one `EVD` that exists and is not expired.
- Every `AD` file has a frontmatter `door` and `revisit_trigger`, at least two
  considered options, and at least one negative consequence.
- Every `ASM` in the uncertainty register has an owner and a resolution method.
- Every `CON` appears in the `ARCH-CONTEXT.md` traceability matrix.
