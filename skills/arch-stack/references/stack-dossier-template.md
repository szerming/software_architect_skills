---
status: DRAFT
schema_version: 1
slug: <slug>
updated: <YYYY-MM-DD>
upstream: [01-drivers.md, 02-shapes.md]
---

# <System> — Stack Dossier

## 1. Slots

A slot is a responsibility the chosen shape requires, not a product category.
Name the shape that requires it and the drivers it serves.

| ID | Slot | Required by | Driver IDs | Must-have gates |
| --- | --- | --- | --- | --- |
| SLOT-1 | <e.g. operational database> | <OPT-A> | <DRV-2, DRV-4> | <CST-01, CST-03> |
| SLOT-2 | <e.g. async transport> | | | |

## 2. Evaluation criteria

Derive 6–10 criteria from the ranked drivers. Set weights before scoring and
write the rationale. Apply must-have gates before any score. Use whole numbers
and define what 1, 3, and 5 mean.

| ID | Criterion | Weight | Anchor 1 | Anchor 3 | Anchor 5 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| CRIT-1 | <e.g. operational burden> | <weight> | <heavy bespoke ops> | <managed, some ops> | <fully managed> | <DRV-n> |
| CRIT-2 | | | | | | |
| CRIT-3 | | | | | | |
| CRIT-4 | | | | | | |
| CRIT-5 | | | | | | |
| CRIT-6 | | | | | | |

## 3. Candidates per slot

For each slot: 2–3 candidates, including the status quo or "keep current".
A candidate that fails a must-have gate is eliminated, not penalised.

### SLOT-1 — <slot>

| ID | Candidate | Status quo? | Gate result | Score | TCO 3y (range) | Day-2 ops | Lock-in / exit | AI coding proficiency | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TEC-1 | <candidate> | yes | pass | | <low–high> | | | | EVD-01, EVD-02 |
| TEC-2 | <candidate> | no | pass | | | | | | EVD-03 |

#### TEC-1 — <candidate>

- **Version / release:** <version, release date, `EVD` id>
- **Licence:** <licence and terms, `EVD` id>
- **Support / EOL:** <support window and EOL date, `EVD` id>
- **Managed options / quotas:** <managed service, limits, regions, `EVD` id>
- **Security posture:** <known issues, supply-chain posture, `EVD` id>
- **TCO model and assumptions:** <three-year range; licence, hosting, egress,
  storage growth, support, people time, migration>
- **Day-2 operations:** <on-call, upgrades, backup/restore, DR, observability,
  failure modes>
- **Lock-in and exit:** <data export, API compatibility, switching cost,
  contractual exit, escrow>
- **AI coding proficiency:** <evidence on how well coding agents use it; cite a
  benchmark or a trial, or mark as an open assumption>
- **12-month pre-mortem:** <it is twelve months later and this failed; what
  happened? Leading indicator and mitigation for each failure mode>
- **Kill criterion:** <the measurable condition under which the team abandons it>
- **Rejected because (if not chosen):** <the specific driver or gate, not "worse">

#### TEC-2 — <candidate>

(Copy the same labels. Do not leave any label empty.)

### SLOT-2 — <slot>

(Copy the same structure for the next slot.)

## 4. Weighted comparison and sensitivity

- **Gate results:** <which candidates were eliminated by which constraint>
- **Weight set A:** <weights; ranking>
- **Weight set B:** <weights; ranking>
- **Weight set C:** <weights; ranking>
- **Near-ties:** <candidates whose order flips within a defensible range>
- **Decision sensitivity:** <the criterion or evidence that most changes the answer>

## 5. Decisions

Every accepted choice gets an ADR. Every ADR has a door type and a revisit
trigger.

| AD | Slot | Chosen | Rejected | Door type | Revisit trigger |
| --- | --- | --- | --- | --- | --- |
| AD-001 | SLOT-1 | TEC-1 | TEC-2 | Type 2 | REV-1: <condition> |
| AD-002 | SLOT-2 | | | | |

## 6. Open evidence gaps

Claims that could not be verified to `verified` confidence. Each has an owner and
a due date; none may remain for a Type 1 decision at `READY`.

| ID | Claim | Why it matters | Owner | Due |
| --- | --- | --- | --- | --- |
| ASM-01 | <claim> | <which decision depends on it> | <name or role> | <YYYY-MM-DD> |

## 7. Gate

- [ ] Every slot is required by the chosen shape and linked to drivers.
- [ ] Every slot has at least two candidates, including the status quo.
- [ ] Must-have gates are applied before scoring.
- [ ] Weights are set and justified before scores.
- [ ] At least three defensible weight sets were tested.
- [ ] Every load-bearing technology claim cites an `EVD` with a URL, retrieval
      date, source type, confidence, and expiry.
- [ ] No `assumed` evidence supports a load-bearing claim in a `READY` dossier.
- [ ] Every candidate has a TCO range, day-2 operations, lock-in/exit, and a
      pre-mortem.
- [ ] Every accepted decision has an ADR with alternatives, a negative
      consequence, a door type, and a revisit trigger.
