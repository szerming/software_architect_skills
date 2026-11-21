---
status: proposed
adr: AD-001
door: Type 2
date: <YYYY-MM-DD>
deciders: []
consulted: []
informed: []
revisit_trigger: REV-1
supersedes:
superseded_by:
---

# AD-001 — <short noun phrase>

## Context and problem statement

<The forces in play, written neutrally. No decision yet. Link the frame,
drivers, and shape.>

## Decision drivers

- DRV-1: <driver and why it matters>
- CST-01: <hard constraint that eliminates options>
- QAS-PERF-01: <scenario the decision must satisfy>

## Considered options

- **OPT-A / TEC-1:** <one line>
- **OPT-B / TEC-2:** <one line>
- **Do nothing / keep current:** <one line; always include this where meaningful>

## Decision outcome

Chosen option: **<OPT-x / TEC-y>**, because <the two or three drivers that decide
it>. <State the main thing this choice gives up.>

## Consequences

### Positive

- <benefit>

### Negative

- <cost, risk, or capability given up; this section may not be empty>

### Neutral

- <consequence that is neither good nor bad>

## Confirmation

<How compliance is verified: a review, a test, a quota check, a contract clause,
a benchmark, a date at which the assumption is rechecked.>

## Pros and cons of the options

### <OPT-A / TEC-1>

- **Good:** <...>
- **Neutral:** <...>
- **Bad:** <...>

### <OPT-B / TEC-2>

- **Good:** <...>
- **Neutral:** <...>
- **Bad:** <...>

## Links

- Frame: `00-frame.md`
- Drivers: `01-drivers.md`
- Shape: `02-shapes.md`
- Evidence: `EVD-01`, `EVD-02`
- Traceability: `CON-01 → QAS-PERF-01 → DRV-1 → OPT-A → SLOT-1 → TEC-1`

## Revisit trigger

- **REV-1:** Reopen this decision if <measurable condition>, owned by <role>,
  reviewed on <YYYY-MM-DD> or when <event> occurs.
- **If reopened, the question is:** <the specific question, not "revisit the
  stack">
