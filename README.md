# Architecture Frontload Skills

**Small, composable skills for the front half of software architecture: maturing the problem, making quality attributes measurable, widening the option space, grounding technology choices, and handing off a decision a fresh agent can act on.**

This pack is designed to sit beside the tools you already use — [`mattpocock/skills`](https://github.com/mattpocock/skills) and Google's [Elephant-Goldfish Model (EGM)](https://github.com/google/elephant-goldfish-model) — not to replace them. It delegates the interview to `grilling`, the review engine to EGM's Goldfish machinery, the fact-finding to `research`, and the downstream design to `egm-draft` or `to-spec`. What it adds is the missing middle.

---

## Why this exists

The agentic skill ecosystem is now deep on the back half of the lifecycle: turn a known change into a spec, tickets, tests, code, and a review. It is thin on the front half: take a vague, high-stakes, under-specified problem and produce a defensible architectural direction.

Two excellent systems frame the gap:

- **`mattpocock/skills`** is strongest at alignment (`grilling`), shared language (`domain-modeling`), evidence gathering (`research`), pull-based interviewing (`to-questionnaire`), and long-horizon route-finding (`wayfinder`). It assumes a working directory and an existing codebase.
- **EGM** is the strongest process for producing a reviewed design document: Elephant context, stateless Goldfish reviewers, explicit standards, anti-sycophancy, artifact-first delivery. Its unit of work is a feature in a project, and its lenses audit the *document*.

Neither makes quality attributes measurable, generates structurally distinct candidate architectures, grounds technology claims in dated evidence, or traces a stakeholder concern all the way to a vendor choice. That is what this pack owns.

The full research and gap analysis is in [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md).

---

## The skills

| Skill | Job | Output | Gate |
| --- | --- | --- | --- |
| **`arch-router`** | Read the workspace, report status, recommend the next action | a status table and one recommendation | — |
| **`arch-frame`** | Bound the problem: stakeholders, concerns, non-goals, decision charter, `go / needs-clarification / kill` | `00-frame.md`, `registers/concerns.md` | every concern has an owner; verdict is explicit |
| **`arch-drivers`** | Turn concerns into measurable quality-attribute scenarios, constraints vs targets, ranked drivers | `01-drivers.md` | every top driver has a testable scenario; no weasel words |
| **`arch-shapes`** | Generate 3–4 structurally distinct options including a boring baseline, then compare against the drivers | `02-shapes.md` | structural-difference and strawman tests pass |
| **`arch-stack`** | Resolve each slot with candidates, a dated evidence ledger, TCO ranges, day-2 ops, exit path, and ADRs | `03-stack.md`, `decisions/AD-*.md`, `registers/evidence.jsonl` | every load-bearing claim has current evidence |
| **`arch-decide`** | Build the traceability matrix, uncertainty retirement plan, and downstream handoff | `ARCH-CONTEXT.md` | every concern and decision resolves; every decision has a revisit trigger |
| **`arch-review`** | Run fresh-context, read-only front-end lenses against any artifact | `reviews/<date>-<stage>-<lens>.md` | findings are located, evidenced, and categorised |

The three **load-bearing** skills are `arch-drivers`, `arch-shapes`, and `arch-stack`. `arch-frame` is deliberately thin; `arch-decide` is assembly and handoff.

The six review lenses are:

- **Stakeholder/Concern Advocate** — ISO/IEC/IEEE 42010 coverage.
- **NFR Auditor** — scenario testability, fault and growth coverage.
- **Divergence Critic** — strawmen, branding variants, fake boring baseline.
- **Day-2 Operator/Economist** — on-call, recovery, TCO, unit economics.
- **Falsifier** — what would change the decision; kill criteria.
- **Compliance/Lock-in** — unverified constraints and the exit path.

---

## The pipeline

```text
arch-frame ──► arch-drivers ──► arch-shapes ──► arch-stack ──► arch-decide
     │              │               │               │               │
  concerns       QAS register    option set      evidence ledger   handoff
  charter        ranked drivers  ATAM-lite       ADRs              traceability
     │              │               │               │               │
     └──────────────┴────── arch-review lenses ────┴───────────────┘
```

A workspace:

```text
architecture/<slug>/
├── 00-frame.md
├── 01-drivers.md
├── 02-shapes.md
├── 03-stack.md
├── ARCH-CONTEXT.md
├── decisions/
│   ├── AD-001-<slug>.md
│   └── AD-002-<slug>.md
├── registers/
│   ├── concerns.md
│   ├── uncertainty.md
│   └── evidence.jsonl
└── reviews/
    └── <YYYY-MM-DD>-<stage>-<lens>.md
```

Stages are **artifact types, not a forced waterfall**. A real engagement loops. What is mandatory is that an artifact's upstream artifacts exist and are `READY` before it is marked `READY`.

---

## How it composes with tools you already use

| Need | Use what exists | What this pack adds |
| --- | --- | --- |
| Relentless interview | `grilling` / `grill-with-docs` | The frame and driver artifacts, and the gates they must pass |
| Domain language and glossary | `domain-modeling` | Concern/driver traceability attached to the vocabulary |
| Feature-scoped concept work | `egm-brainstorm` | A route back to system-level framing only when needed |
| Knowledge the architect lacks | `to-questionnaire` | `ASM`/`Q` items with owners and resolution methods |
| Facts and prior art | `research` | The dated evidence-ledger schema and validator |
| A question that needs running code | `prototype` | Uncertainty-retirement wiring and kill criteria |
| Work larger than one session | `wayfinder` | Architecture-specific decision tickets |
| Adversarial design review | EGM `egm-review-loop` | Six front-end lenses and their standards |
| Implementation design | `egm-draft` | `ARCH-CONTEXT.md` with settled decisions and IDs |
| Spec and tickets | `to-spec`, `to-tickets`, Spec Kit | Decisions as upstream constraints, not re-litigation |
| Code, tests, code review | `tdd`, `implement`, `code-review` | Out of scope |

If a referenced skill is unavailable, the stage skill describes its fallback inline. The pack never claims a delegated interview or review happened when it did not.

---

## Quick start

### 1. Install the skills

Install the **whole `skills/` tree**, including `_shared/`. The skills reference shared contracts and scripts at `../_shared`, so copying a single skill folder breaks those links.

For OpenCode (this workspace's harness), link or copy `skills/*` into the skills directory:

```bash
ln -sfn "$PWD/skills/"* ~/.agents/skills/
```

For Claude Code, use `~/.claude/skills/` (or `.claude/skills/` in a project). For another harness, use the directory it reads. If you publish this repository, a skills installer such as `npx skills add <org>/<repo>` can copy the tree.

### 2. Scaffold a workspace

```bash
python skills/_shared/scripts/new_workspace.py aurora-notes --title "Aurora Notes"
```

This creates `architecture/aurora-notes/` from the templates. Existing files are left alone unless you pass `--force`.

### 3. Start with the router, or the frame

Ask the agent for `arch-router` if you are returning to an engagement, or `arch-frame` if you are starting one. The router reads the files, not the conversation, and names the next action.

### 4. Validate the gate

```bash
python skills/_shared/scripts/arch_lint.py architecture/aurora-notes --stage all
python skills/_shared/scripts/arch_lint.py architecture/ --stage status
```

The validator checks the contract, not the prose. It fails closed on missing concerns, unmeasurable NFRs, branding-variant options, unsourced or expired evidence, ADRs without a negative consequence or revisit trigger, and traceability gaps.

### 5. Review in fresh context

Ask for `arch-review` with the relevant lens, or let the stage skill invoke it. A review in the same context is not a Goldfish review.

### 6. Hand off

When `ARCH-CONTEXT.md` is `READY`, feed it to `egm-draft`, `to-spec`, or Spec Kit `plan`. The downstream tool gets the decisions and the rejected options, not a transcript.

---

## The five stages in one minute

### `arch-frame` — bound the engagement

Uses the ISO/IEC/IEEE 42010 stakeholder categories as a checklist, separates the problem from a proposed solution, and writes at least three non-goals. The decision charter names the destination, deciders, consulted, reversibility class, and definition of done. The verdict can be **`kill`** — a successful outcome that saves the rest of the pipeline.

Key rule: a named technology may be recorded as a **constraint** or an **assumption**, never as a decision.

### `arch-drivers` — make the quality goals measurable

Produces a constraint register (eliminates options; never scored), a target register (negotiable; has a baseline), and quality-attribute scenarios with source, stimulus, artifact, environment, response, and a numeric response measure. Covers usage, change, fault, and growth scenarios. Ranks the top five drivers with the ATAM `(importance, risk)` pair and checks ISO/IEC 25010 coverage.

Key rule: "fast", "scalable", "secure", and "high availability" are not measures. The validator rejects them.

### `arch-shapes` — widen the option space before comparing

Spawns three fresh-context generators with different biases — boring-first, decomposition-first, data/constraint-first — then applies a structural-difference test, a strawman test, and a mandatory boring baseline. Every option records sensitivity points, trade-off points, risks, non-risks, where it breaks first, and 12-month reversibility. A divergence critic reviews the set in fresh context.

Key rule: three options that differ only in branding are one option.

### `arch-stack` — ground the technology

Derives slots from the chosen shape, applies must-have gates before scoring, and compares 2–3 candidates including the status quo. Every load-bearing claim becomes an evidence-ledger line with a primary URL, retrieval date, source type, confidence, and expiry. The dossier includes a three-year TCO range, day-2 operations, lock-in and exit, AI coding proficiency, a 12-month pre-mortem, and a kill criterion. Every accepted choice gets an ADR with alternatives, a negative consequence, a door type, and a revisit trigger.

Key rule: a deterministic calculator may read only the evidence ledger. No parametric guessing.

### `arch-decide` — make the chain visible

Builds the traceability matrix:

```text
CON-01 → QAS-PERF-01 → DRV-1 → OPT-B → SLOT-2 → TEC-3 → AD-002 → REV-2
```

Consolidates assumptions, risks, open questions, and revisit triggers. Produces `ARCH-CONTEXT.md`, a compact handoff that links to the artifacts instead of retelling the conversation. The `falsifier` lens asks what evidence would change the decision.

Key rule: no `READY` with a `DRAFT` upstream, no orphan ID, no decision without an expiry.

---

## Reversibility sets depth

Not every decision deserves the full pipeline. The workspace convention classifies each decision:

| Type | Test | Treatment |
| --- | --- | --- |
| **Type 1 — one-way door** | Expensive or impossible to reverse in 12 months; data ownership, vendor contract, security boundary, public API | Full pack, all lenses, architect sign-off |
| **Type 2 — two-way door** | Reversible within a sprint or quarter at modest cost | `arch-frame` plus a one-page memo with two options, a recommendation, and a review date |
| **Migration** | Reversible but costly; needs a planned migration | Frame, drivers, shapes, and a lighter stack dossier; ADR with a migration budget |

Applying a full dossier to a reversible choice is waste. Applying a one-page memo to a one-way door is negligence.

---

## Worked example

[`examples/aurora-notes/`](examples/aurora-notes/) is a complete, fictional engagement for a 200-person consultancy replacing SharePoint plus a custom PHP search application.

It demonstrates the whole chain:

```text
CON-01 → QAS-PERF-01 → DRV-1 → OPT-B → SLOT-2 → TEC-3 → AD-002 → REV-2
```

- Three shapes: modular monolith (the boring baseline), service-based (chosen), event-driven CQRS.
- Two slots: document store and search service.
- Two Type 1/Type 2 ADRs with alternatives, negative consequences, and revisit triggers.
- A dated evidence ledger and an uncertainty retirement plan.
- A traceability matrix from every concern to a decision.

The example is illustrative. The evidence URLs are real vendor and registry pages, but the costs and dates are not a recommendation.

Run the validator against it:

```bash
python skills/_shared/scripts/arch_lint.py examples/aurora-notes --stage all
```

---

## Design principles

1. **Decision under uncertainty, not document production.** The artifact is a by-product; the decision is the product.
2. **Divergence before convergence.** Generate options in isolated contexts before the architect chooses.
3. **Evidence with dates, not memory.** A claim without a primary source and a retrieval date is an assumption.
4. **Traceability from concern to vendor.** If the chain breaks, the decision is narrative archaeology.
5. **Reversibility sets depth.** Ceremony proportional to the cost of being wrong.
6. **Fresh-context review.** A reviewer that can see the conversation can be captured by it.
7. **Compose, don't rebuild.** Delegate the interview, the review engine, the fact-finding, and the downstream design.
8. **Kill is a successful outcome.** Stopping a bad idea early is cheaper than four more artifacts.

---

## Validation

The pack ships a seeded-defect test, not a demo:

```bash
python tests/seeded_defects.py
```

It asserts that the clean example passes and that the validator catches each of these seeded defects:

- a dropped non-goal;
- a weasel-word response measure;
- the removal of fault and growth scenarios;
- a branding variant disguised as an option;
- an option with no failure mode;
- a candidate with no evidence;
- expired evidence;
- an ADR with no negative consequence;
- a concern missing from the traceability matrix;
- an unfilled placeholder in a `READY` artifact;
- a `READY` stage with a `DRAFT` upstream.

This is the validation plan from the research: a pack that can produce a document is not the same as a pack that can catch a bad one.

---

## Repository layout

```text
.
├── README.md
├── brief.md                          # original handoff summary
├── research/
│   ├── agentic-architecture-skills-survey.md
│   ├── raw-landscape-notes.md
│   └── raw-methods-notes.md
├── skills/
│   ├── _shared/
│   │   ├── workspace-convention.md
│   │   ├── traceability-schema.md
│   │   ├── evidence-ledger-schema.md
│   │   └── scripts/
│   │       ├── arch_lint.py
│   │       └── new_workspace.py
│   ├── arch-router/SKILL.md
│   ├── arch-frame/SKILL.md + references/
│   ├── arch-drivers/SKILL.md + references/
│   ├── arch-shapes/SKILL.md + references/
│   ├── arch-stack/SKILL.md + references/
│   ├── arch-decide/SKILL.md + references/
│   └── arch-review/SKILL.md + references/lenses/
├── examples/aurora-notes/            # complete worked example
└── tests/seeded_defects.py
```

---

## Research provenance

The pack implements the recommendations in [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md). The survey covers:

- **The two reference systems**, examined at mechanism level from their installed sources.
- **The wider landscape**: Anthropic's Agent Skills standard and official skills, BMAD, Spec Kit, Kiro, OpenSpec, superpowers, Tessl, agent-os, and the architecture-specific skill long tail.
- **Grounding tools**: Context7, Exa, deps.dev, endoflife.date, OpenSSF Scorecard, ThoughtWorks Radar, vendor docs MCPs, and their limits.
- **Established methods**: ISO/IEC/IEEE 42010, arc42, SEI ATAM/QAW/ADD/CBAM, ISO/IEC 25010, quality-attribute scenarios, MoSCoW, Nygard/MADR ADRs, the Decision Canvas, one-way/two-way doors, weighted-matrix pitfalls, and innovation tokens.
- **The research literature**, including the finding that similar libraries can differ by up to 84% in generated-code quality — the basis for treating AI coding proficiency as a stack-selection criterion.

The raw, URL-cited notes are in [`research/raw-landscape-notes.md`](research/raw-landscape-notes.md) and [`research/raw-methods-notes.md`](research/raw-methods-notes.md). The original [`brief.md`](brief.md) is the starting point; the survey and this pack revise several of its more absolute rules (for example, "no tech naming" becomes "no solution commitment", and the four-stage waterfall becomes artifact types with a router).

---

## Limitations

- **The validator checks structure, not judgement.** It cannot tell whether a driver matters, a weight is defensible, or a TCO range is credible. That is the review lenses' and the architect's job.
- **Live grounding depends on the tools available.** The pack defines the evidence contract and composes registry, EOL, security, docs, and radar sources; it does not bundle MCP servers or vendor access.
- **Cross-skill references require the whole `skills/` tree.** `_shared` must travel with the stage skills.
- **The example is illustrative.** It is a structural reference, not a recommendation for a real stack.
- **Not legal, compliance, or procurement advice.** The compliance lens tells you what to verify and who should own it; it does not replace the owner.
- **Harness metadata is portable but not universal.** `disable-model-invocation` and `metadata` are read by some harnesses and ignored by others. Remove them if your harness rejects unknown frontmatter.

---

## License

MIT. See [`LICENSE`](LICENSE).

The pack reuses ideas, not code, from `mattpocock/skills` (MIT) and Google's Elephant-Goldfish Model (Apache-2.0). The standards it encodes — ISO/IEC/IEEE 42010, ISO/IEC 25010, arc42, SEI ATAM/QAW/ADD/CBAM, MADR — belong to their respective bodies; the pack provides prompts and templates, not reproductions of the standards.
