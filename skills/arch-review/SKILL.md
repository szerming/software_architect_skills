---
name: arch-review
description: Run fresh-context, read-only front-end architecture review lenses against a frame, driver register, option set, stack dossier, or decision pack. Use before marking an artifact READY, or when a design needs an adversarial pass that is not captured by the conversation that produced it.
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Front-End Review Lenses

This is a thin wrapper around the review engine you already have. It does not
reimplement EGM's Goldfish. It supplies the **front-end lenses** that EGM's
default reviewers do not have: stakeholder coverage, NFR testability, divergence
quality, day-2 economics, falsification, and compliance/lock-in.

If EGM is installed, delegate to `egm-review-loop` with these lens prompts as the
reviewers and the artifact plus upstream files as `GoldfishContext`. If it is not,
spawn fresh-context read-only sub-agents directly with the same prompts.

## The lenses

| Lens | Standard | Use on | Core question |
| --- | --- | --- | --- |
| [`stakeholder-concern`](references/lenses/stakeholder-concern.md) | ISO/IEC/IEEE 42010 | frame, drivers, decide | Whose concern has no owner, no scenario, or no decision? |
| [`nfr-auditor`](references/lenses/nfr-auditor.md) | QAS gate + ISO/IEC 25010 | drivers, shapes | Is every quality goal testable, and are fault and growth covered? |
| [`divergence-critic`](references/lenses/divergence-critic.md) | structural-difference + strawman tests | shapes | Are these genuinely different topologies, or branding variants? |
| [`day2-economist`](references/lenses/day2-economist.md) | CBAM + cloud WAF question banks | shapes, stack | Who runs this at 3 a.m., and what does year three cost? |
| [`falsifier`](references/lenses/falsifier.md) | ADR gate + pre-mortem | stack, decide | What evidence would change this decision, and what is the kill criterion? |
| [`compliance-lockin`](references/lenses/compliance-lockin.md) | constraint register + exit analysis | stack, decide | Which regulatory or contractual claim is unverified, and what is the exit path? |

Reuse EGM's `comprehension`, `style`, and `structural` lenses unchanged for
document quality. Do **not** use `implementation-readiness` at the front end; it
pushes toward over-specification before the drivers are settled.

## Document-quality track

The six lenses above audit decision quality, not prose. For a human-facing
artifact, also run a separate `doc-coherence` audit in fresh context. It reads the
artifact cold, reconstructs its argument, and diffs that reconstruction against
the author's argument map. It is not a seventh decision lens; it is a separate
track.

- Use `doc-coherence` `audit` mode on a README, frame, dossier, ADR, research
  note, or handoff.
- Use `doc-coherence` `shape` mode before drafting a new human-facing artifact.
- Save the argument map as `<artifact>.argument.md` and the review as
  `<artifact>.coherence-review.md`.
- Run `argument_lint.py` on the map. It checks the contract, not the argument.

If EGM's `comprehension`, `style`, or `structural` lenses are available, use them
for the naive-reader and copy-edit passes. `doc-coherence` owns the argument
reconstruction.

## Preconditions

- A target artifact that exists and is substantial enough to review.
- The artifact's upstream artifacts, so the reviewer can judge fitness rather
  than just internal consistency.
- A harness that can create a fresh context. If it cannot, stop and say so. A
  review in the same context is not a Goldfish review.

## Inputs

- `TargetFile`: the artifact under review.
- `Stage`: frame, drivers, shapes, stack, or decide.
- `Lenses`: one or more from the table above.
- `GoldfishContext`: the upstream artifacts, `registers/evidence.jsonl`, and any
  named standard the lens needs. Resolve URLs to local files before spawning if
  the reviewer cannot open URLs.

## Process

### 1. Assemble the context

For each lens, build a reading list:

- the target artifact;
- the upstream artifacts it depends on;
- the evidence ledger;
- the relevant standard (the lens file names it);
- the concern register for stakeholder coverage.

Do not include the conversation, the architect's rationale, or a summary written
by the Elephant. The reviewer must read the artifact cold.

### 2. Spawn in parallel

If `egm-review-loop` is available, pass:

- `TargetFile` — the artifact;
- `SemanticTarget` — `full file` or a named section;
- `Reviewers` — the lens names or paths;
- `Standards` — the standard named in each lens;
- `GoldfishContext` — the reading list.

Otherwise spawn one sub-agent per lens, each with the lens file's prompt and the
reading list. Tell each: read-only, no conversation history, no tools that
modify the workspace.

### 3. Collect findings

Each lens returns findings in this shape:

```markdown
## Finding

- **Severity:** BLOCKER | MAJOR | MINOR
- **Location:** <section heading, table row, or line>
- **Claim:** <what is wrong or missing>
- **Evidence:** <the artifact text or missing artifact that supports the finding>
- **Why it matters:** <the decision or driver at risk>
- **Remediation:** <the smallest fix that resolves it>
```

No praise. No summary of what is good unless the lens asks for it. A finding
without a location and evidence is not actionable.

### 4. Synthesize and categorize

Deduplicate overlapping findings. For each, the Elephant context assigns exactly
one category:

- **ACCEPT** — the finding is correct; fix it or record the blocker.
- **CONTEST** — the finding misreads the artifact; cite the text that refutes it.
- **DEFER** — real but not blocking; record it as an `ASM`, `RSK`, or `Q` with an
  owner and a due date.

Do not silently drop a finding. Do not apply a fix to a Type 1 decision without
the architect's approval.

### 5. Write the review record

Save to `reviews/<YYYY-MM-DD>-<stage>-<lens>.md` with:

- the target and context list;
- the lens and standard;
- the findings and their categories;
- what changed as a result;
- what remains open.

## Guardrails

- **Read-only.** A reviewer does not edit the artifact or the code.
- **Fresh context.** No conversation history, no Elephant summary.
- **No praise.** "Looks good" is not a review. If there are no findings, say what
  was checked and what remains unverified.
- **No same-context review.** If the harness cannot isolate, stop.
- **Cite the location.** A finding without a section, table row, or line is not
  actionable.
- **Do not review style unless the lens is style.** The six front-end lenses are
  about decision quality, not prose. For argument coherence, use the separate
  `doc-coherence` track; do not turn a decision lens into a copy edit.
- **Do not rubber-stamp.** A clean review that has not tried to falsify the
  artifact is a failure of the lens.

## Output

```text
architecture/<slug>/reviews/<YYYY-MM-DD>-<stage>-<lens>.md
```

Plus a short summary in chat: the blockers, the contested findings, and what the
architect must decide.

## Handoff

- Return control to the stage skill. The stage skill resolves ACCEPT findings,
  records DEFER items, and only then marks the artifact `READY`.
- If a lens finds a missing upstream concern or driver, route back to
  `arch-frame` or `arch-drivers` rather than patching the downstream artifact.
- If the review changes a decision, write a new ADR; do not edit an accepted one.
