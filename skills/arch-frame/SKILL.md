---
name: arch-frame
description: Bound an ambiguous or greenfield architecture engagement before any requirements or technology work. Produces a problem frame, stakeholder/concern register, non-goals, decision charter, and a go / needs-clarification / kill verdict. Use when the problem is not yet settled, when a request jumps straight to a stack, or when starting a new architecture workspace.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Frame the Engagement

Most architecture failures are scoped before they are designed. This skill makes
the scope, the stakeholders, the decision rights, and the stopping condition
explicit before anyone proposes a topology or a vendor.

It is deliberately thin. The interview itself is delegated to `grilling` (and
`domain-modeling` for vocabulary) rather than reimplemented.

## Preconditions

None. This is the entry point. If a workspace already exists, read
`00-frame.md` and `registers/concerns.md` first; do not overwrite a `READY` or
`KILLED` frame without asking.

## Reuse before you build

| Situation | Use | Why |
| --- | --- | --- |
| Any interview | `grilling` (mattpocock) | The design-tree frontier, recommended answers, and the facts-vs-decisions split are already solved |
| Terminology and ADR habit | `domain-modeling` (mattpocock) | Reuse `GLOSSARY.md` if it exists; do not invent a parallel glossary |
| The work is a feature inside an existing project | `egm-brainstorm` (EGM) | Its feature-scoped problem drilling is the right tool; return here only for system-level framing |
| A stakeholder cannot be interviewed live | `to-questionnaire` (mattpocock) | Send a questionnaire; record the answer as evidence and close the question |
| The engagement is larger than one session | `wayfinder` (mattpocock) | Chart a map of decision tickets; use this skill to name the destination |

If a referenced skill is unavailable, use the fallback process below. Do not
claim a delegated interview happened when it did not.

## Inputs

- The user's brief, however vague.
- Any existing documents, repository, glossary, or prior ADRs.
- The names of the people who can decide and the people who must be consulted.

## Process

### 1. Create or locate the workspace

Use `architecture/<slug>/`. If it does not exist, run:

```bash
python skills/_shared/scripts/new_workspace.py <slug> --title "<System name>"
```

If the script is unavailable, create the tree in `_shared/workspace-convention.md`
and copy the templates from this skill's `references/`.

### 2. Classify the engagement

Before interviewing, decide which of these it is:

- **Greenfield system** — a new system or platform. Continue.
- **Major redesign** — an existing system whose boundaries or qualities change.
  Continue, and treat the current system as the status quo constraint.
- **Feature in an existing project** — a bounded change. Stop and use
  `egm-brainstorm` instead. This pack is for system-level framing.
- **A decision already made, seeking justification** — say so. A frame built to
  launder a decision is worse than no frame. Ask what would change the decision.

### 3. Interview the frontier

Call the Skill tool for `grilling` and `domain-modeling`. Give `grilling` the
brief and these targets:

- the problem in the stakeholder's words, not the solution;
- who has the problem, who pays for it, and who operates it;
- what happens if nothing is done;
- the hard boundary (time, money, regulation, contracts, existing systems);
- what success looks like, and how it would be measured;
- what is explicitly out of scope.

Ask the whole independent frontier in one round; put a recommended answer on each
question so the user can accept or redirect. Look up facts yourself. The user
owns the decisions.

Fallback frontier if `grilling` is unavailable: ask the same six targets as a
numbered list, with a recommended answer under each, and wait for the answers
before the next round.

### 4. Build the stakeholder and concern register

Use the ISO/IEC/IEEE 42010 categories as a checklist: users, operators, acquirers,
owners, suppliers, developers, builders, maintainers. Add regulators, auditors,
and payers where relevant.

For each stakeholder: what do they care about, who answers for it, and what are
they entitled to decide? Write the concern in their language. "We need Kafka" is
a proposal, not a concern; translate it to the underlying need (ordering,
replay, decoupling, throughput).

### 5. Separate problem from solution

If the user names a technology, a pattern, or a vendor, do not accept it as a
requirement. Record it as one of:

- a **hard constraint** (`CST-n`) with a source and a verification method, or
- an **assumption** (`ASM-n`) with an owner and a resolution method.

A named technology may be a decision already made outside this engagement. If so,
record it as a constraint and say who decided it.

### 6. Write the non-goals and the charter

At least three non-goals. A non-goal is a thing this effort deliberately will not
do, not a thing it will do later.

The decision charter names the destination, what is in and out of scope, who
decides, who is consulted, who is informed, the deadline and budget, the
reversibility class (Type 1, Type 2, or migration), and the definition of done.
If the reversibility class is Type 2, say whether the full pack is warranted; it
often is not.

### 7. Decide the verdict

- **`go`** — the problem is real, bounded, owned, and worth an architecture
  effort. Proceed to `arch-drivers`.
- **`needs-clarification`** — one or more `Q-` ids block the frame. List them,
  name who can answer, and stop.
- **`kill`** — there is no viable path, no owner, no budget, or the problem is
  better solved without a new system. Killing here is a success: it saves the
  rest of the pipeline. Record what would change the verdict.

### 8. Write and gate

Write `00-frame.md` and `registers/concerns.md` from the templates. Then:

```bash
python skills/_shared/scripts/arch_lint.py architecture/<slug> --stage frame
```

Run the `stakeholder-concern` lens from `arch-review` in fresh context. Resolve
blockers. Set `status: READY` (or `KILLED`) only when the gate passes.

## Guardrails

- **No solution commitment.** No topology, framework, vendor, or database is a
  decision in this stage. Constraints and assumptions are allowed if sourced.
- **Every concern has an owner.** An unowned concern is a risk; record it as one.
- **At least three non-goals.** If the user cannot name three, the scope is not
  understood yet.
- **Kill is allowed.** Do not manufacture a `go` to keep the process moving.
- **Do not interview for facts.** If a fact is in a document, a repo, or a public
  source, find it. Ask only what only the user can decide.
- **Do not use the full pack for a Type 2 decision.** Use
  `references/type-2-memo-template.md` and write
  `decisions/MEMO-<slug>.md`; the memo is the artifact, not a miniature dossier.

## Output

```text
architecture/<slug>/
├── 00-frame.md
├── decisions/
│   └── MEMO-<slug>.md          # Type 2 only
└── registers/
    └── concerns.md
```

For a Type 2 decision, also write `decisions/MEMO-<slug>.md` from
`references/type-2-memo-template.md`.

`00-frame.md` carries `status`, `schema_version`, `slug`, `updated`, the problem
statement, outcomes, non-goals, known constraints, assumptions, the decision
charter, and the verdict.

## Gate

- [ ] The system of interest and its boundary are named.
- [ ] The problem is written from the stakeholder's perspective.
- [ ] At least three non-goals.
- [ ] Every stakeholder has a concern, and every concern has an owner.
- [ ] Decision rights are explicit.
- [ ] The decision charter has a destination, deciders, reversibility, and a
      definition of done.
- [ ] The verdict is `go`, `needs-clarification`, or `kill`, with a rationale.
- [ ] Any named technology is tagged as a constraint or an assumption, not a
      decision.
- [ ] `arch_lint.py --stage frame` reports no blockers.

## Handoff

- `go` → `arch-drivers`.
- `needs-clarification` → resolve the named `Q-` ids, then rerun this skill.
- `kill` → stop. Keep the frame; it is evidence for the next attempt.
- Feature-scoped → `egm-brainstorm`, then return to `arch-drivers` only if the
  feature changes system-level drivers.

## Failure modes

- **Solution smuggling.** A "non-goal" that names a vendor, or a "constraint"
  with no source. Send it back to the constraint/assumption split.
- **Stakeholder theatre.** A long list of roles with no concerns or no decision
  rights. Cut it to the people who can change the outcome.
- **Premature charter.** A definition of done that is "write the architecture
  document". The done condition is a decision the architect can defend.
- **Zombie frame.** A `needs-clarification` frame that keeps being used
  downstream. The gate refuses it; do not route around the gate.
