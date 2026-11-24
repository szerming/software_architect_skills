---
status: READY
schema_version: 1
document: document.md
review: document.coherence-review.md
updated: 2026-11-24
genre: manifesto
audience: [engineering managers, senior engineers]
---

# Argument map — Write the Decision Before the Code

## Thesis

A one-page decision record, written before the work starts, saves more time than
it costs.

## Scope

- In scope: decisions that are expensive to reverse.
- Out of scope: reversible implementation details.
- Falsifier: teams with records relitigate as often as teams without them.

## Premises

| ID | Premise | Status |
| --- | --- | --- |
| P1 | Decisions currently live in chat and are hard to find. | stated |
| P2 | A one-page record makes the decision findable and reviewable. | stated |
| P3 | The cost of writing the record is lower than the cost of relitigating the decision. | stated |

## Links

| ID | From | To | Warrant | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| L1 | P1 | P2 | If the problem is search and memory, a durable record addresses it directly. | The problem section names search and relitigation as the cost. | supported |
| L2 | P2 | P3 | A record that is findable and reviewable prevents the repeated search and argument. | The cost section compares thirty minutes to one relitigation. | supported |

## Sections

| Section | Job | Leaves reader asking | Supports |
| --- | --- | --- | --- |
| The problem | Establish that decisions are lost and relitigated. | How would a record fix that? | P1 |
| The proposal | Describe the record and what it contains. | What does it cost? | P2, L1 |
| What it costs | Show the cost is lower than the status quo. | How would we know it failed? | P3, L2 |
| How we would know it failed | State the falsifier and the leading indicator. | Nothing; the argument is complete. | P3 |

## Terms

| Term | Grounding | Location |
| --- | --- | --- |
| decision record | defined | The proposal |
| relitigate | assumed | audience |

## Contradictions

None.

## Falsifier

If teams with decision records relitigate the same decision as often as teams
without them, the proposal has failed.
