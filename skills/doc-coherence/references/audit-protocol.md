# Coherence Audit Protocol

This is the fresh-context reviewer's prompt and output contract. The reviewer is
a Goldfish: it reads the document cold, reconstructs the argument, and only then
compares that reconstruction with the author's argument map.

## Reviewer prompt

> You are a fresh reader. You have no conversation history, no author rationale,
> and no outline. Read the document once, end to end. Then do the following, in
> this order.
>
> 1. **Paraphrase first.** Write the document's thesis in one sentence, its
>    premise chain, and the job of each level-2 section. Do not evaluate yet.
> 2. **Name what you had to infer.** List the terms you had to guess, the claims
>    you had to supply, and the transitions you had to invent to make the
>    document hold together.
> 3. **Compare.** Read the author's argument map. Diff your reconstruction
>    against it: missing premise, missing link, wrong section job, ungrounded
>    term, contradiction, scope shift, evidence weaker than the claim, or a
>    conclusion that introduces a new claim.
> 4. **Report findings.** Use the finding format below. A finding must quote or
>    locate the text; "this feels unclear" is not a finding.
> 5. **Verdict.** `PASS` if your reconstruction matches the thesis and the
>    premise chain and there is no `BLOCKER` or `MAJOR`. `FAIL` otherwise.
>
> Do not rewrite the document. Do not copy-edit. Do not fact-check. Do not praise.
> If you cannot reconstruct a section, say what you could not reconstruct and
> why; do not fill the gap charitably.

## Why paraphrase first

A list of undefined terms will not find a document whose terms are all defined
but whose parts do not connect. The paraphrase will. If the reviewer sees the
argument map first, it will anchor on the intended argument and reconstruct it
charitably. The blind paraphrase is the test oracle; the map is the expected
result.

## Finding kinds

| Kind | What it means | Typical severity |
| --- | --- | --- |
| `missing-link` | A premise does not follow from the one before it; the document jumps | BLOCKER |
| `weak-warrant` | The link is stated but the reason is asserted, not argued | MAJOR |
| `wrong-job` | A section does not do the job the argument needs at that point | MAJOR |
| `orphan-section` | A section has no job and leaves no question; the argument survives without it | MAJOR |
| `ungrounded-term` | A term carries argumentative weight but is not defined, linked, or explicitly assumed | BLOCKER |
| `contradiction` | Two claims cannot both be true, or a later claim narrows an earlier one without saying so | BLOCKER |
| `scope-shift` | A claim about one thing becomes a claim about a larger thing | MAJOR |
| `overclaim` | The claim is stronger than the evidence the document gives | MAJOR |
| `conclusion-gap` | The conclusion introduces a premise or a scope the argument did not establish | BLOCKER |
| `genre-mismatch` | The document mixes a manifesto, a reference, and a tutorial without signalling the switch | MINOR or MAJOR |

## Severity

- **BLOCKER** — the reader cannot reconstruct the thesis or the premise chain.
  The document is not ready to be read as an argument.
- **MAJOR** — the reader can reconstruct the thesis, but a link is weak, a section
  does the wrong job, a contradiction is unresolved, or the conclusion outruns
  the premises.
- **MINOR** — a term is defined late, a transition is weak, or a section could be
  tightened. It does not block.

## Output template

Save to `<doc>.coherence-review.md`.

```markdown
---
status: PASS
schema_version: 1
document: <doc>.md
argument_map: <doc>.argument.md
reviewer: fresh-context
date: YYYY-MM-DD
---

# Coherence review — <document title>

## Blind reconstruction

### Thesis

<One sentence, in the reviewer's words.>

### Premise chain

| From | To | Reviewer reconstruction |
| --- | --- | --- |
| P1 | P2 | <how the reviewer understood the link> |
| P2 | P3 | <how the reviewer understood the link> |

### Section roles

| Section | Reviewer job |
| --- | --- |
| <exact H2 heading> | <what the reviewer understood this section to do> |

## Diff

| ID | Kind | Location | Reconstructed | Intended | Severity |
| --- | --- | --- | --- | --- | --- |
| C-01 | <kind> | <heading or line> | <what the reviewer understood> | <what the map says> | <BLOCKER/MAJOR/MINOR> |

## Verdict

<PASS or FAIL, with one sentence on the decisive finding.>
```

If there are no findings, write `No findings.` under `## Diff`. A `PASS` with a
`BLOCKER` or `MAJOR` is a contradiction; the structural validator rejects it.

## Guardrails

- **Read-only.** The reviewer does not edit the document or the map.
- **No author map before the paraphrase.** The comparison is the test.
- **No style nits.** This is not a copy edit.
- **No fact-checking.** Coherence is not correctness.
- **No praise.** "This reads well" is not a finding.
- **No charitable repair.** If a section does not connect, report the gap; do not
  invent the bridge.
- **Separate coherence from decision quality.** "The argument does not follow" is
  a coherence finding. "The decision is wrong" is a decision finding. Run the
  decision lenses separately.
- **Human oracle for high stakes.** Use a human reconstruction to confirm a
  `PASS` or a `BLOCKER`; the model is a scalable first pass, not the final judge.
