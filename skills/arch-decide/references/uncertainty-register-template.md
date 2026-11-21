# Uncertainty Register

One register for assumptions, risks, open questions, and revisit triggers. An
assumption without an owner and a resolution method is a guess wearing a suit.

## Register

| ID | Type | Statement | Confidence | Impact | Resolution method | Ticket | Owner | Kill criterion | Due |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ASM-01 | assumption | <what we believe but have not verified> | low / medium / high | high / medium / low | <spike, benchmark, reference call, document, prototype> | <wayfinder ticket or link> | <name or role> | <condition that would falsify it> | <YYYY-MM-DD> |
| RSK-01 | risk | <what could go wrong> | — | | <mitigation or early warning> | | | | |
| Q-001 | question | <what we cannot decide yet> | — | | <who can answer it> | | | | |

## Revisit triggers

A decision without a revisit trigger is treated as permanent. Write the condition
that would reopen it.

| ID | Decision | Trigger | Owner | Review date |
| --- | --- | --- | --- | --- |
| REV-1 | AD-001 | <measurable condition or event> | <name or role> | <YYYY-MM-DD> |

## Rules

- `ASM` is a belief; `RSK` is a threat; `Q` is a missing answer. Do not blur them.
- Every `ASM` has a resolution method and an owner, even if the method is
  "accept and monitor".
- A `Q` that blocks a Type 1 decision prevents `READY`.
- A `REV` names the decision it reopens and the condition, not a vague promise to
  "revisit the architecture".
- Retire items; do not delete them. Move a retired assumption to the bottom with
  its evidence and date.
