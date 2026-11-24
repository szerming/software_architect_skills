---
status: DRAFT
schema_version: 1
document: document.md
review: document.coherence-review.md
updated: 2026-11-24
genre: mixed
audience: []
---

# Argument map — <document title>

> This file is the author's intended argument. It is not a second copy of the
> document. Keep it small enough that a cold reader's reconstruction can be
> compared with it. Replace every angle-bracket placeholder before setting
> `status: READY`.

## Thesis

<One sentence. If it takes two, the document has two theses.>

## Scope

- In scope: <what this document argues about>
- Out of scope: <what it deliberately does not argue>
- Falsifier: <what evidence would change the thesis>

## Premises

| ID | Premise | Status |
| --- | --- | --- |
| P1 | <first premise> | stated |
| P2 | <second premise> | stated |
| P3 | <third premise> | stated |

Status is `stated`, `implied`, `assumed`, or `contested`. An `assumed` premise
needs a named owner or a link to the assumption register.

## Links

| ID | From | To | Warrant | Evidence | Status |
| --- | --- | --- | --- | --- | --- |
| L1 | P1 | P2 | <why P2 follows from P1> | <what supports the link> | supported |
| L2 | P2 | P3 | <why P3 follows from P2> | <what supports the link> | supported |

The links are the load-bearing joints. `Warrant` is the reasoning; `Evidence` is
the document text, data, or source that supports it. Status is `supported`,
`assumed`, `contested`, or `missing`. A `missing` link is a blocker: the argument
does not reach the next premise yet.

## Sections

| Section | Job | Leaves reader asking | Supports |
| --- | --- | --- | --- |
| <exact H2 heading> | <what this section does for the argument> | <the question the next section answers> | P1 |
| <exact H2 heading> | <what this section does for the argument> | <the question the next section answers> | P2, L1 |

Use the exact text of each level-2 heading. If a section is reference material
rather than argument, mark `Supports` as `reference` and say why in `Job`. A
section with no job is a candidate for deletion; a section that leaves no
question is either the end of the argument or a dead end.

## Terms

| Term | Grounding | Location |
| --- | --- | --- |
| <term that carries argumentative weight> | defined | <heading where it is defined> |
| <term the audience already knows> | assumed | audience |
| <term defined elsewhere> | linked | <URL or heading> |

Grounding is `defined`, `linked`, `assumed`, or `undefined`. `undefined` is a
blocker. Do not list every noun; list the terms a reader must hold to follow the
argument.

## Contradictions

None.

If there are contradictions, replace `None.` with:

| Claim A | Claim B | Resolution |
| --- | --- | --- |
| <claim> | <conflicting claim> | <how the document reconciles them> |

An `unresolved` resolution is a blocker.

## Falsifier

<What evidence would change the thesis? State it so a reader could recognize the
evidence if it appeared.>
