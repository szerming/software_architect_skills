---
name: arch-shapes
description: Generate and compare structurally distinct candidate architectures, including a mandatory boring baseline, against the ranked drivers. Use after arch-drivers and before choosing technologies, when the default output would be three variants of the same idea.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Widen the Option Space, Then Compare

This is the highest-leverage skill in the pack. Most architectural regret is
created when a team compares three flavours of its first idea, labels the weakest
one "Option A", and calls the result a trade-off analysis.

The skill separates **option generation** from **option selection**. Generation
happens in isolated contexts with different biases; selection happens with the
architect, against the drivers.

## Preconditions

- `01-drivers.md` exists with `status: READY`.
- At least three ranked drivers, each with a measurable scenario.
- A hard-constraint register. Constraints eliminate options before scoring.

If the driver register is `DRAFT`, go back to `arch-drivers`. A shape comparison
against vague drivers produces a confident, unfalsifiable answer.

## Reuse before you build

| Need | Use | How |
| --- | --- | --- |
| Isolated option generation | Your harness's subagent tool | Three fresh contexts; give each only the frame, drivers, and its prompt |
| Adversarial review of the option set | `arch-review` → `divergence-critic` | Fresh context; reads drivers plus options, not the conversation |
| EGM's review machinery | `egm-review-loop` | Pass the shape artifact as `TargetFile` and the lens prompt as a reviewer |
| A question that needs a runnable answer | `prototype` | Name the question and the decision it unblocks |
| A route too large for one session | `wayfinder` | One decision ticket per option or uncertainty |

If the harness cannot spawn sub-agents, run the three generators sequentially in
separate fresh sessions, or explicitly reset assumptions between passes and say
so in the artifact. A same-context "three options" pass is not isolated.

## Inputs

- `00-frame.md`, `01-drivers.md`, `registers/concerns.md`.
- The hard-constraint register.
- No favoured option. If the architect has one, record it as a hypothesis to test,
  not as the answer.

## Process

### 1. Freeze the inputs

Assemble one generation packet:

- the system boundary and problem statement;
- the top-5 drivers and their scenarios;
- the hard constraints;
- the non-goals.

Do not include the conversation, the vendor shortlist, or the architect's
preference. If the architect insists on an option, add it as `OPT-D` after the
generators return, and mark it as architect-supplied.

### 2. Generate three options in isolation

Spawn three fresh-context sub-agents with the prompts in
`references/option-generator-prompts.md`:

- **Boring-first** — the lowest-novelty shape that plausibly meets the drivers.
- **Decomposition-first** — service/domain boundaries, independent
  deployability, team topology.
- **Data/constraint-first** — data ownership, consistency, auditability, and the
  dominant quality attribute.

Each returns one option with topology, deployment units, data ownership,
consistency, failure domains, scaling axis, innovation tokens, sensitivity
points, trade-off points, risks, non-risks, where it breaks first, and
reversibility.

### 3. Apply the structural-difference test

Two options are distinct only if they differ on at least two of:

- deployment-unit boundaries;
- data ownership;
- consistency model (strong vs eventual);
- failure domain;
- scaling axis;
- team ownership (Conway).

If they differ only in naming or in a technology choice inside the same
structure, they are branding variants. Merge them.

### 4. Apply the strawman test

For each option, ask: could a competent advocate defend this in a room? If not,
replace it. A strawman kept to make the favourite look good is a defect, not
diversity.

### 5. Force the boring baseline

`OPT-A` is always the lowest-novelty option that plausibly meets the drivers. It
may be the Boring-first generator's option or a merge. It must state:

- what would force the team off it;
- how many innovation tokens it spends (preferably zero);
- where it breaks first.

The baseline is not a formality. If the analysis cannot say why the baseline is
insufficient, the baseline is the answer.

### 6. Analyse ATAM-lite

For every option, record:

- **sensitivity points** — which parameter moves which quality attribute;
- **trade-off points** — which parameter moves two attributes in opposite
  directions;
- **risks** — problematic or unmade decisions;
- **non-risks** — good decisions resting on assumptions;
- **where it breaks first** — the first driver to fail as load or requirements
  grow;
- **12-month reversibility** — Type 1, Type 2, or migration, with the cost.

This vocabulary is the difference between "there are trade-offs" and an
auditable analysis.

### 7. Assess every driver against every option

Score `meets / partial / fails` or use a 1–5 scale with anchors defined before
scoring. Every top-5 driver gets a row. Record the evidence or rationale in the
row; a score with no reason is an opinion.

Run a sensitivity analysis with at least three defensible weight sets. If the
ranking flips, say so. A near-tie is a judgement call, not a precision result.

### 8. Review with the divergence critic

Run the `divergence-critic` lens from `arch-review` in fresh context. Give it the
drivers and the option set, not the conversation. Its only job is to find
strawmen, branding variants, and a missing or fake boring baseline. Resolve its
findings in the artifact.

### 9. Write and gate

Write `02-shapes.md` from the template. Then:

```bash
python skills/_shared/scripts/arch_lint.py architecture/<slug> --stage shapes
```

Set `status: READY` only when the structural and strawman tests pass and the
divergence critic has reviewed the set.

## Guardrails

- **At least three options, one boring.** No exceptions for "obviously
  microservices".
- **Structural diversity, not branding.** The validator fails options that differ
  on fewer than two axes.
- **No strawmen.** Each option must be defensible by a competent advocate.
- **Every option states where it breaks first.** An option with no failure mode
  is a sales pitch.
- **No free lunches.** Every option names what it gives up.
- **No scores without anchors and evidence.** A weighted matrix with invented
  weights and unexplained scores is worse than a reasoned paragraph.
- **Do not average options into a compromise.** The architect chooses; the
  generators widen the space.
- **Do not spend innovation tokens on table stakes.** Novelty belongs on the
  differentiator, not on the database or the queue.

## Output

```text
architecture/<slug>/02-shapes.md
```

The artifact contains the option set, the structural-difference table, per-option
ATAM-lite detail, the driver-by-option assessment, a sensitivity analysis, the
divergence review, and a provisional recommendation.

## Gate

- [ ] At least three options, one a defensible boring baseline.
- [ ] Options differ on at least two structural axes.
- [ ] Every option names sensitivity points, trade-off points, risks, non-risks,
      where it breaks first, and reversibility.
- [ ] Every top-5 driver is assessed against every option.
- [ ] At least three weight sets were tested.
- [ ] A fresh-context divergence critic has reviewed the set.
- [ ] `arch_lint.py --stage shapes` reports no blockers.

## Handoff

- `arch-stack` uses the chosen or provisional shape to derive slots. It may not
  reopen the shape without a new ADR.
- `arch-decide` copies the rejected options and their reasons into the decision
  pack. The reasons must be specific, not "worse".
- If no option survives the constraints, return to `arch-frame`: the problem may
  be scoped wrong, or a constraint may be misclassified.

## Failure modes

- **Three variants of one idea.** The structural-difference test catches this.
- **The fake baseline.** A baseline that is deliberately bad so the favourite
  wins. The strawman test and the "what would force us off it" field catch this.
- **Feature-checklist comparison.** Scoring on a list of features rather than on
  the drivers. The driver-by-option table is the defence.
- **Premature technology.** Naming a vendor inside the shape. Keep the shape at
  the topology level; technology belongs to `arch-stack`.
- **Analysis paralysis.** Three or four options are enough. More options usually
  add variants, not information.
