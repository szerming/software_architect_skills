---
status: DRAFT
schema_version: 1
slug: <slug>
updated: <YYYY-MM-DD>
upstream: []
verdict: needs-clarification
---

# <System> — Frame

## 1. System of interest

<What system, product, or capability is being architected? One paragraph. Name
the boundary: what is inside the system and what is outside it.>

## 2. Problem statement

<The problem from the perspective of the people who have it, not from the
perspective of a solution. What is expensive, slow, risky, impossible, or
missing today? What happens if nothing is done?>

## 3. Outcomes and success signals

- **Outcome 1:** <observable change in the world>
  - Signal: <how we would know, with a measure if possible>
- **Outcome 2:** ...

## 4. Non-goals (minimum 3)

- **NG-1:** <something this effort deliberately will not do>
- **NG-2:** ...
- **NG-3:** ...

## 5. Stakeholders and concerns

The canonical register is [`registers/concerns.md`](registers/concerns.md). It
names every stakeholder, the concern they hold, who owns the answer, and what
they are entitled to decide.

Summary: <N> stakeholders, <M> concerns. The concerns that most constrain the
architecture are `CON-01`, `CON-02`, ...

## 6. Constraints already known

| ID | Constraint | Source | Applies to | Verification | Consequence of violation |
| --- | --- | --- | --- | --- | --- |
| CST-01 | <regulatory, contractual, organisational, technical, budget, or deadline boundary> | <link or document> | <system / data / region> | <how compliance is checked> | <what happens if violated> |

## 7. Assumptions and open questions

| ID | Statement | Confidence | How to resolve | Owner |
| --- | --- | --- | --- | --- |
| ASM-01 | <assumption the frame depends on> | low / medium / high | <interview, spike, document, reference call> | <name or role> |
| Q-001 | <question that blocks a decision> | — | <who can answer it> | <name or role> |

## 8. Decision charter

- **Destination:** <what reaching the end of this engagement looks like: a
  decision, an option set, a signed-off architecture, a killed idea>
- **Decisions in scope:** <the decisions this effort will make>
- **Decisions out of scope:** <decisions that belong elsewhere>
- **Decider(s):** <who can say yes; names or roles>
- **Consulted:** <who must be heard>
- **Informed:** <who must be told>
- **Deadline / budget:** <date and any hard spend limit>
- **Reversibility:** <Type 1 one-way door | Type 2 two-way door | migration>
- **Definition of done:** <the artifacts and approvals that close the effort>

## 9. Verdict

- **Verdict:** needs-clarification
- **Rationale:** <why go, needs-clarification, or kill>
- **If kill, what would change it:** <the condition or evidence that would
  reopen the idea>

## 10. Handoff

Next stage: `arch-drivers`, reading this frame and
`registers/concerns.md`. Do not start `arch-drivers` while the verdict is
`kill`; if it is `needs-clarification`, list the blocking `Q-` ids and resolve
them first.
