---
name: arch-router
description: Inspect an architecture workspace, report the status of each artifact, and recommend the next skill or external tool. Use at the start of a session, when returning to an engagement, or when unsure whether to frame, elicit drivers, compare shapes, research the stack, decide, or review.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Route the Engagement

A session should not begin by guessing where the architecture work stopped. This
skill reads the workspace and routes.

## Process

### 1. Find the workspace

If the user names one, use it. Otherwise look for `architecture/*/` in the
project root.

```bash
python skills/_shared/scripts/arch_lint.py architecture/ --stage status
```

If no workspace exists, recommend `arch-frame` and stop.

### 2. Read the status, not the prose

For each artifact, read the frontmatter and the gate result. Do not infer progress
from file size or from the user's optimism.

| State | Meaning | Route |
| --- | --- | --- |
| No `00-frame.md` | Not started | `arch-frame` |
| Frame `DRAFT` | Frame incomplete | `arch-frame` |
| Frame verdict `needs-clarification` | Blocked on named `Q-` ids | Resolve the questions, then `arch-frame` |
| Frame verdict `kill` | Terminally stopped | Stop; keep the frame |
| Drivers missing or `DRAFT` | NFRs not measurable | `arch-drivers` |
| Shapes missing or `DRAFT` | No real option set | `arch-shapes` |
| Stack missing or `DRAFT` | Technology ungrounded | `arch-stack` |
| Decide missing or `DRAFT` | No handoff | `arch-decide` |
| All `READY` | Ready to hand off | `egm-draft`, `to-spec`, or Spec Kit `plan` |
| A downstream design changed | Re-check the decision | `arch-review` with the relevant lens |

### 3. Check for an honest blocker

Before naming the next stage, check `registers/uncertainty.md`:

- An `ASM` with no owner or no resolution method blocks the stage that depends on
  it.
- A `Q` that blocks a Type 1 decision prevents `READY`.
- A `REV` whose review date has passed means the decision should be rechecked
  before it is relied on.

If the blocker is a fact the agent can find, dispatch `research`. If it needs a
human, dispatch `to-questionnaire` or `grilling`. If it needs a runnable answer,
dispatch `prototype`.

### 4. Route to the right external tool

| Need | Tool |
| --- | --- |
| Interview the architect | `grilling` / `grill-with-docs` |
| Feature-scoped concept work | `egm-brainstorm` |
| Pull knowledge from an absent stakeholder | `to-questionnaire` |
| Find a fact | `research` |
| Answer a question with running code | `prototype` |
| Work larger than one session | `wayfinder` |
| Adversarial design review | `arch-review`, or EGM `egm-review-loop` with the pack's lenses |
| Implementation design | `egm-draft` |
| Spec and tickets | `to-spec`, `to-tickets`, Spec Kit |
| Long-horizon route-finding | `wayfinder` |

### 5. Recommend, do not act

State:

- the workspace and its artifact statuses;
- the one next action, and why;
- any blocker the action will hit;
- whether the decision is Type 1, Type 2, or migration, and therefore whether the
  full pack is proportionate.

For a Type 2 decision, recommend the one-page memo instead of the full pipeline.
For a Type 1 decision, do not skip the lenses.

## Guardrails

- **Read the files, not the conversation.** The workspace is the source of truth.
- **Do not advance a stage with a DRAFT upstream.** The gate will refuse it; do
  not route around the gate.
- **Do not recommend a stage the engagement does not need.** A Type 2 decision
  does not need a stack dossier.
- **Do not treat a `READY` artifact as correct.** `READY` means the contract
  holds; judgement is still the architect's.
- **Name the blocker.** A recommendation without the blocker is optimism.

## Output

A short status table and one recommended next action, with the reason and the
blocker. No long summary of the architecture; the artifacts hold that.
