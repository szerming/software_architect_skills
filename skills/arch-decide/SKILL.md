---
name: arch-decide
description: Assemble the architecture decision pack, the concern-to-vendor traceability matrix, the uncertainty retirement plan, and the ARCH-CONTEXT handoff. Use when the frame, drivers, shapes, and stack dossier are READY and another agent or architect needs to act on them.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Decide and Hand Off

The decision is not the document. The decision is the chain from a stakeholder
concern to a quality-attribute scenario to a driver to a shape to a slot to a
technology to an ADR to the trigger that would reopen it. This skill makes that
chain visible and hands it to the next agent without the conversation.

## Preconditions

- `00-frame.md`, `01-drivers.md`, `02-shapes.md`, and `03-stack.md` all exist with
  `status: READY`.
- At least one accepted ADR under `decisions/`.
- If any upstream artifact is `DRAFT`, do not proceed. The `READY` lie is worse
  than an honest draft.

## Reuse before you build

| Need | Use | How |
| --- | --- | --- |
| A final adversarial pass | `arch-review` → `falsifier` | Fresh context; reads the decision pack and evidence ledger |
| Downstream implementation design | `egm-draft` (EGM) | Feed `ARCH-CONTEXT.md` plus the drivers and ADRs |
| Conversation-to-spec synthesis | `to-spec` (mattpocock) | Feed the context; do not re-interview |
| Spec-driven planning | Spec Kit `plan` / `tasks` | Treat slots and decisions as fixed constraints |
| Long-horizon follow-up | `wayfinder` (mattpocock) | Turn each open `ASM`/`Q` into a research or prototype ticket |

## Inputs

- All stage artifacts and the registers.
- The ADRs and the evidence ledger.
- The architect's approval, including any conditions.

## Process

### 1. Read the whole chain

Read the frame, drivers, shapes, stack, ADRs, and registers. Do not rely on the
conversation. If an artifact references an ID that does not exist, fix the
reference or record it as an open question; do not invent a definition.

### 2. Build the traceability matrix

One row per concern-to-decision path:

```text
CON-01 → QAS-PERF-01 → DRV-1 → OPT-A → SLOT-1 → TEC-1 → AD-001 → REV-1
```

Rules:

- Every `CON` from the frame/concern register appears at least once.
- Every accepted `AD` appears at least once.
- A concern with no decision yet links to the `Q` or `ASM` that blocks it.
- If a decision serves several concerns, repeat the decision; do not invent a new
  ID.
- The matrix is an index, not a second copy of the artifacts. Link, do not
  restate.

### 3. Consolidate uncertainty

Open `registers/uncertainty.md`. For every item:

- `ASM` — has an owner, a resolution method, a due date, and a kill criterion.
- `RSK` — has a leading indicator and a mitigation or acceptance.
- `Q` — has an owner and a date; a `Q` blocking a Type 1 decision prevents
  `READY`.
- `REV` — names the decision it reopens and the condition, not a vague promise.

Retire items; do not delete them. An assumption that is now verified moves to the
evidence ledger and is marked retired with its evidence.

### 4. Check the decision classes

For each ADR, confirm the door type:

- **Type 1 (one-way)** — did it get the full treatment: drivers, distinct
  options, dated evidence, independent review, architect sign-off?
- **Type 2 (two-way)** — is a one-page memo enough? If the full pack was used, was
  that proportionate?
- **Migration** — is there a migration budget and a rollback plan?

If a Type 1 decision was made with Type 2 rigour, say so and send it back. If a
Type 2 decision was made with Type 1 ceremony, simplify it.

### 5. Write ARCH-CONTEXT.md

Use `references/arch-context-template.md`. It is a compact handoff, not a
restatement. It must include:

- the problem and scope;
- the stakeholders and concerns that constrain the architecture;
- the top-5 drivers with measures;
- the chosen shape and why;
- the stack decisions with rejected alternatives;
- the residual risks and assumptions;
- the uncertainty retirement plan;
- the decision index;
- the revisit triggers;
- the downstream handoff instructions;
- the traceability matrix;
- the approval and its conditions.

### 6. Gate and review

```bash
python skills/_shared/scripts/arch_lint.py architecture/<slug> --stage decide
```

Run the `falsifier` lens from `arch-review` in fresh context. It asks what
evidence would change the decision, which claims are assumptions dressed as
facts, and what the leading indicator of failure is. Resolve blockers.

Set `ARCH-CONTEXT.md` to `status: READY` only when:

- every upstream artifact is `READY`;
- the traceability matrix resolves every concern and decision;
- every assumption has an owner and a method;
- every decision has a revisit trigger;
- the architect has approved, with any conditions recorded.

## Guardrails

- **No READY with a DRAFT upstream.** The gate refuses it; do not route around
  the gate.
- **No orphan IDs.** Every `CON`, `QAS`, `DRV`, `OPT`, `SLOT`, `TEC`, and `AD`
  referenced must resolve.
- **No decision without a revisit trigger.** Decisions expire; record when.
- **No assumption without an owner and a method.** An unowned assumption is a
  risk pretending to be a fact.
- **No `TBD` in a READY artifact.** Move it to the uncertainty register.
- **No narrative archaeology.** The handoff links to the artifacts; it does not
  retell the conversation.
- **No silent rejection.** Every rejected option keeps its specific reason.

## Output

```text
architecture/<slug>/ARCH-CONTEXT.md
```

The file carries `status`, `schema_version`, `slug`, `updated`, the upstream
list, the decision summary, the uncertainty plan, the traceability matrix, and the
approval.

## Gate

- [ ] All four upstream artifacts are `READY`.
- [ ] Every concern appears in the traceability matrix.
- [ ] Every accepted decision appears in the matrix and the decision index.
- [ ] Every assumption has an owner, a resolution method, and a due date.
- [ ] Every risk has a leading indicator and a mitigation or acceptance.
- [ ] Every decision has a revisit trigger with an owner and a date or event.
- [ ] Every Type 1 decision got the full treatment; no Type 2 decision got
      disproportionate ceremony.
- [ ] The `falsifier` lens has reviewed the pack in fresh context.
- [ ] `arch_lint.py --stage decide` reports no blockers.
- [ ] The architect has approved, and any conditions are recorded.

## Handoff

- **EGM `egm-draft`** — read `ARCH-CONTEXT.md`, `01-drivers.md`, and the ADRs.
  Settled decisions are constraints. If the design exposes a new decision, open a
  new ADR and return here.
- **mattpocock `to-spec`** — use the domain glossary, drivers, and decisions as
  the source of truth. The spec is downstream; it does not re-litigate the
  architecture.
- **Spec Kit `plan` / `tasks`** — treat slots and decisions as fixed. New
  technical unknowns become `ASM` items and return to `arch-stack` or the
  uncertainty register.
- **`arch-review`** — when the design changes, re-run the relevant lens against
  this file and the changed artifact.

## Failure modes

- **The READY lie.** A polished handoff over a draft driver register. The gate
  exists to prevent this; do not bypass it.
- **The lost rejection.** A rejected option with no reason, so it gets
  re-proposed in three months.
- **The orphan concern.** A stakeholder concern that never reached a scenario or
  a decision, discovered after launch.
- **The permanent decision.** No revisit trigger, so a choice made for last
  year's constraints survives into next year's.
- **The narrative handoff.** A long document that restates the conversation
  instead of linking the artifacts. A fresh agent cannot tell what is decided.
- **The approval that never happened.** `status: READY` without the architect's
  name and conditions.
