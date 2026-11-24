---
name: doc-coherence
description: Audit a human-facing document for global argument coherence. Use when a document reads well sentence by sentence but the thesis, premises, and sections do not compose, or before marking a human-facing artifact READY.
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Document Coherence

A document can be locally fluent and globally incoherent. Every sentence reads
well; the thesis does not follow from the sections, or a section does not follow
from the one before it. Grammar, style, and structural checks do not catch this.
This skill does.

This is the **document-quality track**, not a decision lens. Use it on
human-facing documents: READMEs, design documents, ADRs, research notes,
proposals, handoffs. Do not use it on agent instructions (`AGENTS.md`,
`SKILL.md`) unless the user asks; those are optimized for a different reader.

The distinction that matters:

- **Cohesion** is surface-level: headings, connectives, repeated terms, tables.
  A document can be highly cohesive and still not make sense.
- **Coherence** is the reader's global model: thesis, premises, section jobs,
  scope, contradictions, conclusion. This skill tests coherence.

## What it checks

- **Thesis.** Can a cold reader state the one claim the document makes?
- **Premise chain.** Does each premise follow from the one before it, and is
  there a stated warrant for each link?
- **Section jobs.** Does each section do one job, and does it leave the reader
  with the question the next section answers?
- **Term grounding.** Is every term that carries argumentative weight defined,
  linked, or explicitly assumed?
- **Contradictions.** Are claims that conflict with each other resolved?
- **Scope.** Does a claim that starts narrow stay narrow, or does it silently
  expand?
- **Conclusion.** Does the conclusion follow from the premises, or does it
  introduce a new claim?
- **Genre.** Is this a manifesto, a reference, a tutorial, a research summary, or
  a decision record? Each has a different evidence standard.

## Reuse before you build

| Need | Use | How |
| --- | --- | --- |
| A naive-reader paraphrase | EGM `egm-comprehension` | Run it first, in fresh context, with no author map. Its "paraphrase first" step is the seed of this audit |
| Building the argument before drafting | `writing-shape` | Use its grounding and transition questions: "What does this paragraph do that the previous one didn't?" "If I cut this, what breaks?" |
| Copy editing and claim calibration | EGM `egm-style` | Run it after coherence; do not confuse style with argument |
| Decision quality | `arch-review` lenses | Run the six decision lenses separately. Coherence does not replace them |

If a referenced skill is unavailable, use its fallback inline. Do not claim a
fresh-context review happened in the same context.

## Inputs

- the target document;
- the audience's prerequisite knowledge;
- the document's genre;
- the author's argument map, if it exists;
- a harness that can create a fresh context. If it cannot, stop and say so.

## Modes

### `audit` — diagnose an existing document

1. Resolve `<doc>.argument.md` and `<doc>.coherence-review.md`.
2. If the argument map does not exist, stop. Run `shape` first. The audit
   compares a blind reconstruction to the author's intent; without the intent,
   it is just another reading.
3. Spawn a fresh-context reviewer with [the audit protocol](references/audit-protocol.md).
   The reviewer must **not** see the argument map, the conversation, or the
   author's rationale. It sees only the document and the audience prerequisites.
4. The reviewer writes its own thesis, premise chain, section roles, and inferred
   terms. Then it diffs that reconstruction against the argument map.
5. Write the review to `<doc>.coherence-review.md`.
6. Run the structural check:

   ```bash
   python3 <pack>/skills/_shared/scripts/argument_lint.py <doc>.argument.md
   ```

7. The author resolves each finding as `ACCEPT`, `CONTEST`, or `DEFER`. A
   `DEFER` needs an owner and a date. Do not silently drop a finding.
8. Set the review to `PASS` only when no `BLOCKER` or `MAJOR` remains.

### `shape` — build the argument before drafting

1. Ask the author for the thesis, three to six premises, the warrant for each
   link, one job per section, the terms that carry argumentative weight, any
   contradictions, the falsifier, the audience, and the genre.
2. Write `<doc>.argument.md` from [the argument-map template](references/argument-map-template.md).
3. Run `argument_lint.py` until it reports no blockers or majors.
4. Only then draft. Each section must do its stated job and leave the question
   the next section answers.
5. After drafting, run the `audit` mode. The map is the hypothesis; the document
   is the test.

## The argument map

The map is the missing artifact. It is not a second copy of the document. It is
the author's intended argument, small enough to compare against a cold reader's
reconstruction.

- **Thesis** — one sentence. If it takes two, the document has two theses.
- **Premises** — three to six claims that support the thesis.
- **Links** — the load-bearing joints. Each link names its warrant and evidence.
  A link marked `missing` is a blocker, not a formatting problem.
- **Sections** — one row per level-2 heading, with the exact heading text, the
  job, the question it leaves, and the premise or link it supports.
- **Terms** — only the terms that carry argumentative weight. Mark each
  `defined`, `linked`, or `assumed`. `undefined` is a blocker.
- **Contradictions** — claims that conflict. Write `None.` if there are none.
- **Falsifier** — what evidence would change the thesis. A document with no
  falsifier is a manifesto, not an argument.

Use [the template](references/argument-map-template.md).

## The review record

The review record is the blind reconstruction and the diff. It has three parts:

1. **Blind reconstruction** — the reviewer's thesis, premise chain, and section
   roles, written before seeing the map.
2. **Diff** — the differences between the reconstruction and the map. A wrong
   paraphrase is a finding. A missing link is a finding. A section doing the
   wrong job is a finding.
3. **Verdict** — `PASS` or `FAIL`, with the findings that support it.

Use [the audit protocol](references/audit-protocol.md). The record is a finding
list, not a rewrite.

## Gate

An argument map is `READY` when:

- [ ] `argument_lint.py` reports no blockers or majors;
- [ ] the thesis is one sentence and the falsifier is stated;
- [ ] every consecutive premise pair has a link with a warrant and evidence;
- [ ] every document section has a job and a question it leaves;
- [ ] every load-bearing term is grounded;
- [ ] there are no unresolved contradictions;
- [ ] a fresh-context reviewer has reconstructed the thesis and premise chain;
- [ ] the review is `PASS`, or every remaining finding is a `DEFER` with an owner
      and a date.

## Guardrails

- **Read-only.** The reviewer does not edit the document or the map.
- **Fresh context.** No conversation history, no author map before the
  paraphrase, no Elephant summary.
- **No style nits.** This is not a copy edit. Style and claim calibration are
  `egm-style`'s job.
- **No fact-checking.** Coherence is not correctness. Pair this with the decision
  lenses and evidence review.
- **No praise.** "This reads well" is not a finding.
- **Distinguish the two failures.** "I cannot reconstruct the thesis" is a
  coherence finding. "The thesis is wrong" is a decision finding. Do not blur
  them.
- **Do not add structure as a substitute for argument.** A table is a record of
  an argument, not evidence that one exists.
- **Do not rely on an LLM verdict for a high-stakes document.** Use a human
  reconstruction as the oracle; the model is a scalable first pass.
- **Do not review a document in the context that wrote it.** A same-context
  review is not a Goldfish review.

## Output

```text
<doc>.argument.md              # the author's intended argument
<doc>.coherence-review.md      # the blind reconstruction and diff
```

## Failure modes

- **The fluent non sequitur.** Every section is well written; the reader cannot
  say why the conclusion follows.
- **The feature tour.** The document is organized by what the product has, not by
  what the reader needs to conclude.
- **The orphan section.** A section has no job and leaves no question; it could be
  removed without breaking the argument.
- **The ungrounded term.** A load-bearing term is introduced as if defined
  ("the missing middle", "the front half") and never grounded.
- **The scope shift.** A claim about two systems becomes a claim about the
  ecosystem, or a claim about a demo becomes a claim about the product.
- **The retracted conclusion.** The conclusion is asserted early and qualified
  away in Limitations instead of being argued within its limits.
- **The structural proxy.** Tables, IDs, and gates create the appearance of
  proof without a warrant.
