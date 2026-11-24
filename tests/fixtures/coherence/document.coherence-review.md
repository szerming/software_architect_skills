---
status: PASS
schema_version: 1
document: document.md
argument_map: document.argument.md
reviewer: fresh-context
date: 2026-11-24
---

# Coherence review — Write the Decision Before the Code

## Blind reconstruction

### Thesis

A short decision record written before work starts is cheaper than repeatedly
searching for and relitigating decisions.

### Premise chain

| From | To | Reviewer reconstruction |
| --- | --- | --- |
| P1 | P2 | Decisions are lost in chat, so a durable record makes them findable. |
| P2 | P3 | A findable record prevents repeated argument, so it costs less than relitigation. |

### Section roles

| Section | Reviewer job |
| --- | --- |
| The problem | Establish the cost of lost decisions. |
| The proposal | Describe the record. |
| What it costs | Compare the one-time cost with the repeated cost. |
| How we would know it failed | State the falsifier. |

## Diff

| ID | Kind | Location | Reconstructed | Intended | Severity |
| --- | --- | --- | --- | --- | --- |
| C-01 | term | The proposal | "decision record" is clear from the description. | Defined in the proposal. | MINOR |

## Verdict

The document reconstructs cleanly. The one minor finding is that the term is
defined by description rather than a glossary entry; it does not block.
