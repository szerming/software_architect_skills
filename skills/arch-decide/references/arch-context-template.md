---
status: DRAFT
schema_version: 1
slug: <slug>
updated: <YYYY-MM-DD>
upstream: [00-frame.md, 01-drivers.md, 02-shapes.md, 03-stack.md]
---

# <System> — Architecture Context

This is the compact handoff. It is written for a fresh agent or a new architect
who has none of the conversation. It links to the detailed artifacts rather than
restating them.

## 1. Problem and scope

<The problem, the system boundary, and the outcome. Three paragraphs maximum.>

## 2. Stakeholders and concerns

<The stakeholders who constrain the architecture and the concerns that matter.
Link `registers/concerns.md` for the full register.>

## 3. Ranked drivers (top 5)

| Rank | ID | Driver | Scenario | Measure |
| --- | --- | --- | --- | --- |
| 1 | DRV-1 | <driver> | QAS-PERF-01 | <p95 ≤ 5 s> |

## 4. Chosen shape

- **Option:** OPT-A — <name>
- **Topology:** <one paragraph>
- **Why:** <the drivers that decide it>
- **What would force a change:** <the condition from `02-shapes.md`>

## 5. Stack decisions

| Slot | Chosen | Rejected | Decision | Door |
| --- | --- | --- | --- | --- |
| SLOT-1 | TEC-1 | TEC-2 | AD-001 | Type 2 |

## 6. Rejected options and why

<One line per rejected option or candidate, with the specific driver or
constraint. Not "worse" and not a strawman.>

## 7. Residual risks and assumptions

<The risks and assumptions that survive the decision. Link
`registers/uncertainty.md` for the full register.>

## 8. Uncertainty retirement plan

| ID | Uncertainty | How it is retired | Owner | Due |
| --- | --- | --- | --- | --- |
| ASM-01 | <assumption> | <spike / benchmark / reference call> | <name> | <YYYY-MM-DD> |

## 9. Decision index

| AD | Title | Status | Door | Revisit |
| --- | --- | --- | --- | --- |
| AD-001 | <title> | accepted | Type 2 | REV-1 |

## 10. Revisit triggers

| ID | Decision | Trigger | Owner | Review date |
| --- | --- | --- | --- | --- |
| REV-1 | AD-001 | <condition> | <name> | <YYYY-MM-DD> |

## 11. Downstream handoff

- **EGM `egm-draft`:** read this file plus `01-drivers.md` and the ADRs. Do not
  re-litigate settled decisions; open a new ADR if the design exposes a gap.
- **mattpocock `to-spec`:** use the domain glossary and the decisions as the
  source of truth. The spec is downstream of this context, not a replacement.
- **Spec Kit `plan` / `tasks`:** treat the slots and decisions as fixed
  constraints; record any new technical unknown as an `ASM` and return it here.
- **`arch-review`:** use the lenses against this file when the design changes.

## 12. Traceability matrix

| Concern | QAS | Driver | Option | Slot | Technology | Decision | Revisit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CON-01 | QAS-PERF-01 | DRV-1 | OPT-A | SLOT-1 | TEC-1 | AD-001 | REV-1 |

## 13. Approval

- **Architect:** <name>
- **Date:** <YYYY-MM-DD>
- **Status:** DRAFT
- **Conditions:** <what must be true before this is treated as settled>
