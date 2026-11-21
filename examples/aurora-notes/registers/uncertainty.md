# Uncertainty Register

## Register

| ID | Type | Statement | Confidence | Impact | Resolution method | Ticket | Owner | Kill criterion | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ASM-01 | assumption | Current document volume is 30 TB and grows 20% a year. | medium | high | Pull the storage report from IT operations | OPS-114 | Ops lead | Volume is below 10 TB, which weakens the growth driver | 2026-11-28 |
| ASM-02 | assumption | Three squads can own three services without new hires. | low | high | Staffing plan with the engineering director | STAFF-07 | Eng director | Fewer than two squads are available, which rules out OPT-B | 2026-12-05 |
| RSK-01 | risk | Search index lag exceeds 60 s at 3× volume during month-end. | — | high | Load test at 3× before the stack decision; monitor index lag | PERF-21 | Platform lead | Lag > 120 s at 3× for two consecutive tests | 2026-12-12 |
| Q-001 | question | Does the framework contract require a specific audit format? | — | medium | Ask the client compliance lead | CONTRACT-05 | Commercial lead | A format is required that the audit store cannot produce | 2026-11-30 |

## Revisit triggers

| ID | Decision | Trigger | Owner | Review date |
| --- | --- | --- | --- | --- |
| REV-1 | AD-001 (document store) | EU residency interpretation changes, or the managed service adds a region outside the EU | CTO | 2027-03-31 |
| REV-2 | AD-002 (search) | Index lag exceeds 60 s at 3× volume for two consecutive months | Platform lead | 2027-06-30 |
| REV-3 | AD-003 (object storage) | Egress or storage cost exceeds 20% of the three-year TCO model | Finance delegate | 2027-09-30 |

## Rules

- `ASM` is a belief; `RSK` is a threat; `Q` is a missing answer.
- Every `ASM` has a resolution method and an owner.
- A `Q` that blocks a Type 1 decision prevents `READY`.
- Retire items with evidence; do not delete them.
