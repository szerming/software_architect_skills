---
name: arch-drivers
description: Turn stakeholder concerns into measurable quality-attribute scenarios, a hard-constraint register, ranked drivers, and an ISO/IEC 25010 coverage matrix. Use after arch-frame and before comparing architectures, when NFRs are vague or missing.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Make the Drivers Measurable

This is the cliff in front-end architecture. Concept work is well served by
existing tools; quantified quality attributes are not. An architecture cannot be
compared against "fast" or "scalable". This skill produces the denominator for
every later trade-off.

## Preconditions

- `architecture/<slug>/00-frame.md` exists with `status: READY` and verdict `go`.
- `registers/concerns.md` exists and names at least one `STK`/`CON` pair.
- If the frame is `needs-clarification`, resolve the named `Q-` ids first. If it
  is `kill`, stop.

## Reuse before you build

| Need | Use | How |
| --- | --- | --- |
| Elicit requirements from the architect | `grilling` | Interview the frontier; do not run a generic questionnaire |
| A stakeholder cannot be interviewed | `to-questionnaire` | Send it; record the answer as `EVD` and close the `Q-` |
| Current facts (limits, versions, benchmarks) | `research` | Background agent; primary sources; cite in the evidence ledger |
| Domain terms | `domain-modeling` | Reuse or extend `GLOSSARY.md` |
| A number is unknowable today | `prototype` or a spike | Record an `ASM` with a resolution method; do not invent a number |

## Inputs

- `00-frame.md` and `registers/concerns.md`.
- Any existing SLOs, incident history, contracts, regulatory documents, and
  capacity data.

## Process

### 1. Read the frame and the concerns

For each `CON-n`, decide whether it is a quality attribute, a functional
requirement, a constraint, or a preference. Only quality attributes become
scenarios. A concern that is really a solution goes back to the frame.

### 2. Build two registers, never one

**Hard constraints (`CST-n`)** are non-negotiable boundaries: regulatory,
contractual, organisational, technical, budget, or deadline. They eliminate
options. They are never scored or weighted. Each needs a source, an owner, a
verification method, and the consequence of violation.

**Targets (`TGT-n`)** are desired levels. They are negotiable. Each needs a
current baseline, a desired value, a best and worst case, a measurement method,
a window, and an owner. A target without a baseline is unfalsifiable.

If a constraint is really a preference ("we would rather stay on AWS"), it is a
target or an assumption, not a constraint. If a target is really a legal
requirement, it is a constraint. Do not let a constraint enter a weighted matrix.

### 3. Elicit quality-attribute scenarios

Use the six-field format from `references/nfr-register-template.md`: source,
stimulus, artifact, environment, response, response measure. Add the scenario
type and the drivers it supports.

Cover four types:

- **usage** — normal operation;
- **change** — the cost or time to make a likely modification;
- **fault** — detection, containment, and recovery;
- **growth** — behaviour as load, data, or tenants grow.

At least one fault and one growth scenario are mandatory. Most NFR lists contain
only happy-path usage and therefore miss the failures that decide the
architecture.

The response measure must contain a number, a unit, and a window. Prefer
percentiles over averages. If the stakeholder says "fast", ask "fast for whom,
doing what, under what load, and how would we know we missed it?"

If a number is genuinely unknowable, do not invent one. Write the scenario with
`TBD` in the measure, record an `ASM` or `Q` with an owner and a resolution
method, and keep the artifact `DRAFT`. A `READY` driver register has no invented
precision.

### 4. Rank the drivers

Use the ATAM utility-tree pair `(importance, risk)`: importance to the business,
and risk that the architecture will fail to satisfy it. Rank the top five. A
driver is not a quality characteristic ("security"); it is the specific pressure
that will shape the architecture ("tenant data isolation under a shared
database").

Record a whole-number weight and the linked scenarios. If two drivers are
actually the same pressure, merge them. If everything is a top driver, nothing
is.

### 5. Cover ISO/IEC 25010

Walk the nine characteristics in `references/iso25010-checklist.md`. For each,
link a scenario or write `N/A` with a reason a regulator or operator would
accept. Do not weight the characteristics; the weights belong to the drivers.

### 6. Name the trade-off pairs

A trade-off pair is a parameter that moves two quality attributes in opposite
directions (consistency vs availability, isolation vs cost, flexibility vs
operability). Naming the pair now prevents a later option comparison from
claiming a free lunch.

### 7. Write, gate, and review

Write `01-drivers.md` from the template. Then:

```bash
python skills/_shared/scripts/arch_lint.py architecture/<slug> --stage drivers
```

Run the `nfr-auditor` lens from `arch-review` in fresh context, with the frame,
concern register, and evidence ledger as `GoldfishContext`. Resolve blockers.
Set `status: READY` only when every top driver has a testable scenario.

## Guardrails

- **Ban weasel words.** "Fast", "scalable", "secure", "robust", "reliable",
  "high availability" are not measures. The validator rejects them in the
  response-measure column.
- **Constraints eliminate; targets trade.** Never put a hard constraint into a
  weighted matrix.
- **Every top-5 driver has at least one scenario.** No orphan drivers.
- **Every scenario has an environment and an artifact.** "The system responds in
  under 200 ms" is not testable until you say which system, under what load.
- **Include change, fault, and growth.** Usage-only is a happy-path fiction.
- **Do not invent numbers.** An assumption with an owner beats a fabricated
  percentile. A `READY` register with invented numbers is worse than a `DRAFT`.
- **Measure the operational and economic qualities too.** On-call burden, cost
  per tenant, and exit cost are legitimate drivers even though ISO 25010 does not
  name them.

## Output

```text
architecture/<slug>/01-drivers.md
```

The artifact contains the constraint register, target register, QAS table, ranked
drivers, ISO 25010 coverage, trade-off pairs, and the elicitation record.

## Gate

- [ ] Every constraint has a source, verification method, and consequence.
- [ ] Every target has a baseline and a measurement method.
- [ ] Every scenario has all six fields and a numeric measure with a unit and a
      window.
- [ ] At least one fault and one growth scenario.
- [ ] Every top-5 driver has at least one scenario.
- [ ] All nine ISO/IEC 25010 characteristics are addressed or waived with a
      reason.
- [ ] At least one trade-off pair is named.
- [ ] Every assumption has an owner and a resolution method.
- [ ] `arch_lint.py --stage drivers` reports no blockers.
- [ ] The `nfr-auditor` lens has reviewed it in fresh context.

## Handoff

- `arch-shapes` reads this file and the ranked drivers. It must assess every
  top-5 driver against every option.
- `arch-stack` reads the constraints as must-have gates and the drivers as
  criteria. It may not score a constraint.
- `arch-decide` copies the residual assumptions into the uncertainty plan.

## Failure modes

- **Attribute names instead of scenarios.** "Security" is a heading. "An
  unauthenticated caller cannot read another tenant's rows; verified by a
  cross-tenant test suite; zero failures" is a scenario.
- **Averaged latency.** A p50 hides the tail that users feel. Ask for p95/p99 and
  a window.
- **The missing environment.** A measure without load, data size, or concurrency
  is not reproducible.
- **Constraint laundering.** A legal requirement placed in a scoring matrix so a
  favourite option can outweigh it.
- **Fake precision.** A number with no source and no owner. Mark it `ASM` and
  schedule the measurement.
