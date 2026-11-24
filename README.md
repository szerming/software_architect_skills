# Architecture Frontload Skills

**Small, composable skills for the front half of software architecture: from a vague, high-stakes problem to a defensible decision, before implementation design.**

The front half is the work before implementation design: bound the problem, make the quality goals measurable, widen the option space, ground the technology, and hand off a decision a fresh agent can act on. The full front half ends at `ARCH-CONTEXT.md`; implementation design starts there. Type 2 and Migration stop earlier, at a memo or a migration ADR. It does not fail because teams lack documents. It fails because quality goals stay unmeasured, options collapse into one, technology claims go stale, and the decision cannot be traced from a stakeholder concern to a vendor choice (the selected technology and its supplying organization).

This pack adds the four artifacts that close those gaps — measurable drivers, structurally distinct shapes, dated stack evidence, and a concern-to-vendor trace — plus the frame that bounds the engagement and the gates that keep them honest, without replacing the interview, research, and review tools you already use. It sits beside [`mattpocock/skills`](https://github.com/mattpocock/skills) and Google's [Elephant-Goldfish Model (EGM)](https://github.com/google/elephant-goldfish-model). It delegates the interview to `grilling`, the fact-finding to `research`, the review engine to EGM's Goldfish machinery, and the downstream design to `egm-draft` or `to-spec`. What it adds is the **missing middle**: the decision chain between a framed problem and an implementation-ready handoff.

The landscape survey behind that claim is in [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md). The survey carries the URL-cited evidence; this README is the argument and the guide.

---

## The problem

A front-half engagement usually starts with a vague problem and ends with a decision someone must defend. Four failure modes recur:

1. **Unmeasured quality goals.** "Fast", "scalable", "secure", and "high availability" are goals, not measures. Without a scenario and a numeric response, every trade-off is aesthetic.
2. **Collapsed option space.** Three variants of the first idea, with the weakest labelled "Option A" to make the favourite look considered. The boring baseline is missing or fake.
3. **Undated technology claims.** A correct fact from two years ago presented as current, or a vendor claim with no URL and no retrieval date.
4. **Narrative archaeology.** When someone asks "why did we choose X?", the answer is a search through chat, not a chain from concern to evidence to decision.

The artifact is a by-product; the decision is the product. A document that looks complete but cannot answer the questions these failures raise is not finished. The survey documents the pattern across the tools it examines. Each failure mode is a decision defect, not a documentation defect: a missing measure, a missing alternative, a missing date, or a missing link.

## What existing tools cover

The ecosystem is not empty. It is strong at the jobs adjacent to the decision chain:

| Need | Existing tool | What it does well |
| --- | --- | --- |
| Relentless interview | `grilling` | Surfaces constraints, stakeholders, and the decision tree |
| Domain language | `domain-modeling` | Keeps terms stable; reuses `GLOSSARY.md` and existing ADRs |
| Concept exploration | `egm-brainstorm`, `wayfinder` | Widens the problem before a shape is chosen |
| Facts and prior art | `research`, `to-questionnaire` | Produces cited notes and answers from absent stakeholders |
| Adversarial review | `egm-review-loop` | Fresh-context Goldfish review of a document |
| Downstream design | `egm-draft`, `to-spec`, Spec Kit | Turns a settled direction into a design or spec |

The gap is not any one of these jobs. It is the chain between them. No single one of these tools does all four: makes quality attributes measurable, forces structurally distinct shapes, dates every load-bearing technology claim, and traces a concern to a vendor as one artifact set. The survey examines each tool at mechanism level; this table is the summary, not the evidence.

The test is not whether a tool can produce one artifact. It is whether the four artifacts share one ID spine and one gate. Composition of separate tools does not give you that; you have to connect them yourself. A team could build that spine itself; this pack is one implementation, not the only possible one.

| Still missing | What the artifact must contain | Skill |
| --- | --- | --- |
| Measurable quality goals | A scenario with source, stimulus, artifact, environment, response, and a numeric measure | `arch-drivers` |
| A real option space | Three to four structurally distinct shapes, a defensible boring baseline, and a comparison of sensitivity and trade-off points | `arch-shapes` |
| Grounded technology | A per-claim evidence ledger, a TCO range, day-2 operations, an exit path, and an ADR | `arch-stack` |
| A traceable decision | A concern-to-vendor chain with a revisit trigger | `arch-decide`, `arch-review` |

That chain is what this pack adds.

## The intervention

The pack adds a frame, four artifacts, and the gates that connect them:

| Artifact | Question it answers | Skill |
| --- | --- | --- |
| Frame and concerns | Whose problem is this, what is in scope, and what would kill it? | `arch-frame` |
| Measurable drivers | Which quality goals matter, and how would we test them? | `arch-drivers` |
| Structurally distinct shapes | What are the real alternatives, including the boring one? | `arch-shapes` |
| Dated stack dossier and ADRs | Which technology, on what evidence, with what exit? | `arch-stack` |
| Traceability and handoff | Why does this decision follow from that concern? | `arch-decide` |

The three **load-bearing** skills for a Type 1 decision are `arch-drivers`, `arch-shapes`, and `arch-stack`. A skill is load-bearing when a Type 1 decision would be unsound without its artifact: the drivers, the option set, and the evidence. Load-bearing is about the claims a decision rests on, not the authority to stop. A `kill` verdict ends the chain before those claims are needed; that is why the frame is thin but consequential. `arch-decide` is assembly and handoff: it makes the chain visible rather than creating a new claim. The **decision chain** is the set of artifacts and links that connect a concern to a decision. `doc-coherence` is a separate document-quality track; it checks whether a human-facing document's argument composes.

### Design rules

1. **Decision under uncertainty, not document production.** The gate exists to improve the decision, not to fill the template.
2. **Divergence before convergence.** Generate options in isolated contexts before the architect chooses.
3. **Evidence with dates, not memory.** A claim without a primary source and a retrieval date is an assumption.
4. **Traceability from concern to vendor.** If the chain breaks, the decision is narrative archaeology.
5. **Reversibility sets depth.** Ceremony proportional to the cost of being wrong.
6. **Fresh-context review, with a blind paraphrase.** Fresh context means no shared conversation or state. A reviewer that can see the conversation can be captured by it; a reviewer that sees only a fluent document can be captured by the document. A Goldfish reviewer is a fresh-context, read-only reviewer. For prose, reconstruct the argument before showing the reviewer the author's map.
7. **Compose, don't rebuild.** Delegate the interview, the fact-finding, the review engine, and the downstream design. Add the missing artifact and the gate.
8. **Kill is a successful outcome.** Stopping a bad idea early is cheaper than four more artifacts.
9. **Coherence before polish.** A document that reads well but does not compose is not finished. Test the argument with a cold reader, not a grammar check.

## How the chain works

The stages are **artifact types, not a forced waterfall**. A first pass is usually linear. A review can send you back: a falsifier finding reopens the frame, a missing evidence line reopens the stack, a failed load test reopens the shape. What is mandatory is that an artifact's upstream artifacts are `READY` before it is marked `READY`.

`DRAFT` means the artifact may be incomplete. `READY` means its stage gate passed and its upstream artifacts are `READY`. If a review reopens an upstream artifact, the downstream artifact returns to `DRAFT`. A review is a gate: a `BLOCKER` or `MAJOR` keeps the artifact `DRAFT`; a `MINOR` finding is recorded and does not block.

IDs are stable across the engagement: `CON` concern, `QAS` quality-attribute scenario, `DRV` driver, `OPT` shape, `SLOT` stack slot, `TEC` technology, `AD` decision, `REV` revisit trigger. The full ID and edge rules are in [`skills/_shared/traceability-schema.md`](skills/_shared/traceability-schema.md).

```text
arch-frame ──► arch-drivers ──► arch-shapes ──► arch-stack ──► arch-decide
     │              │               │               │               │
  concerns       scenario register  option set      evidence ledger   handoff
  charter        ranked drivers     trade-offs      ADRs              traceability
     │              │               │               │               │
     └──────────────┴──── arch-review lenses ──────┴───────────────┘
                    doc-coherence (document track)
```

`arch-router` is not a stage. It reads the frontmatter and gate results and names the next action; it does not write artifacts. That is how a returning session re-enters the chain.

A workspace:

```text
architecture/<slug>/
├── 00-frame.md
├── 01-drivers.md
├── 02-shapes.md
├── 03-stack.md
├── ARCH-CONTEXT.md             # arch-decide
├── decisions/
│   ├── AD-001-<slug>.md
│   ├── AD-002-<slug>.md
│   └── MEMO-<slug>.md          # Type 2 decision, if used
├── registers/
│   ├── concerns.md
│   ├── uncertainty.md
│   └── evidence.jsonl
└── reviews/
    └── <YYYY-MM-DD>-<stage>-<lens>.md
```

### arch-frame — bound the engagement

Uses the ISO/IEC/IEEE 42010 stakeholder categories as a checklist ([concerns register template](skills/arch-frame/references/concerns-register-template.md)), separates the problem from a proposed solution, and writes at least three non-goals. The decision charter names the destination, deciders, consulted, reversibility class (see [Choosing depth](#choosing-depth)), and definition of done. The verdict can be `kill`.

Key rule: a named technology may be recorded as a **constraint** or an **assumption**, never as a decision.

### arch-drivers — make the quality goals measurable

Produces a constraint register (eliminates options; never scored), a target register (negotiable; has a baseline), and quality-attribute scenarios (QAS) with source, stimulus, artifact, environment, response, and a numeric response measure. A QAS is a testable scenario; a driver is a ranked quality goal supported by one or more QAS. Covers usage, change, fault, and growth scenarios. Ranks the top five drivers with the ATAM (Architecture Tradeoff Analysis Method) `(importance, risk)` pair — importance is how much the driver matters, risk is how much is still uncertain — and checks ISO/IEC 25010 coverage ([checklist](skills/arch-drivers/references/iso25010-checklist.md)).

Key rule: "fast", "scalable", "secure", and "high availability" are not measures. The validator rejects those words in a response measure.

### arch-shapes — widen the option space before comparing

Spawns three fresh-context generators with different biases — boring-first, decomposition-first, data/constraint-first — then applies a structural-difference test (options must differ on real axes such as deployment units, data ownership, consistency, failure domain, scaling axis, or team ownership, not branding), a strawman test (a competent advocate must be able to defend each option; the test is whether the option is a strawman), and a mandatory boring baseline (the status quo or simplest defensible option). Every option records its sensitivity points (parameters that move one response), trade-off points (parameters that move two responses in opposite directions), risks, non-risks, where it breaks first, and 12-month reversibility. A divergence critic reviews the set in fresh context for branding variants and strawmen.

Key rule: three options that differ only in branding are one option.

### arch-stack — ground the technology

Derives slots (the technology roles the chosen shape requires, such as document store or search) from the chosen shape, applies must-have gates before scoring, and compares two to three candidates including the status quo. Must-have gates are the constraints and non-negotiables from the frame and drivers; a candidate that fails one is eliminated before scoring. Every load-bearing claim becomes an evidence-ledger line with a primary URL, retrieval date, source type, confidence, and expiry; the expiry rule is in [`skills/_shared/evidence-ledger-schema.md`](skills/_shared/evidence-ledger-schema.md). The dossier includes a three-year total cost of ownership (TCO) range, day-2 operations (on-call, recovery, upgrades), lock-in and exit, AI coding proficiency (how well coding agents use the technology), a 12-month pre-mortem, and a kill criterion. Every accepted choice gets an architecture decision record (ADR) with alternatives, a negative consequence, a door type (one-way or two-way), and a revisit trigger.

Key rule: if you compute a score or a TCO, the calculator may read only the evidence ledger. No parametric guessing.

### arch-decide — make the chain visible

Builds the traceability matrix:

```text
CON-01 → QAS-PERF-01 → DRV-1 → OPT-B → SLOT-2 → TEC-3 → AD-002 → REV-2
```

Consolidates assumptions, risks, open questions, and revisit triggers. Produces `ARCH-CONTEXT.md` (contents in [the template](skills/arch-decide/references/arch-context-template.md)), a compact handoff that links to the artifacts instead of retelling the conversation. The falsifier lens asks what evidence would change the decision.

Key rule: no `READY` with a `DRAFT` upstream, no orphan ID, no decision without a revisit trigger.

### arch-review and doc-coherence

`arch-review` runs six **decision lenses** in fresh context: stakeholder coverage, NFR (non-functional requirement) testability, divergence quality, day-2 economics, falsification, and compliance/lock-in. It does not review prose. Each stage runs its own lens(es) before `READY`; the full set runs by the end of a Type 1 engagement. The mapping is frame → stakeholder-concern; drivers → NFR-auditor; shapes → divergence-critic and day2-economist; stack → day2-economist and compliance-lockin; decide → falsifier.

`doc-coherence` runs a separate **document-quality track**. A cold reviewer reconstructs the thesis, premise chain, section jobs, and inferred terms from a human-facing document, then diffs that reconstruction against the author's argument map ([template](skills/doc-coherence/references/argument-map-template.md)). A **link warrant** is the reason one premise supports the next; a **grounded term** is defined, linked, or explicitly assumed; an **inferred term** is one the reviewer had to guess because the document did not ground it. The review-record contract is the thesis, premise-chain, section-roles, and diff structure in the audit protocol ([protocol](skills/doc-coherence/references/audit-protocol.md)). The track checks whether the argument composes, not whether the decision is right. Run it on the frame, the dossier, `ARCH-CONTEXT.md`, a memo, or this README; it is not a stage.

Run both for a Type 1 artifact. A document can pass every decision lens and still not make sense; a document can be coherent and still recommend the wrong thing.

### A worked example

[`examples/aurora-notes/`](examples/aurora-notes/) is a complete fictional engagement for a 200-person consultancy replacing SharePoint plus a custom PHP search application. One chain shows the method:

`CON-01` (consultants cannot find prior work) → `QAS-PERF-01` (p95 query ≤ 800 ms; p80 time-to-find ≤ 30 s) → `DRV-1` (findability at speed) → `OPT-B` (service-based, because search scales independently) → `SLOT-2` (search service) → `TEC-3` (OpenSearch, because it meets residency and isolation at the lowest TCO) → `AD-002` (search decision, Type 2) → `REV-2` (reopen if index lag exceeds 60 s at 3× volume).

The point is not the IDs. It is that each arrow has a reason, and the last arrow says what would reopen the decision. The full comparison is in [`02-shapes.md`](examples/aurora-notes/02-shapes.md) and [`03-stack.md`](examples/aurora-notes/03-stack.md); this paragraph shows the chain, not the case. The example compares a modular monolith (the boring baseline), a service-based shape (chosen), and event-driven CQRS. Its costs are illustrative, its URLs are real vendor pages, and its structure is the reference, not a recommendation.

## Choosing depth

Not every decision deserves the full pack. Classify the decision before choosing ceremony:

| Decision type | Test | What you produce | How to validate |
| --- | --- | --- | --- |
| **Type 1 — one-way door** | Expensive or impossible to reverse in 12 months; data ownership, vendor contract, security boundary, public API | Full chain and `ARCH-CONTEXT.md` | `--stage all`; all six lenses; `doc-coherence` on the handoff |
| **Type 2 — two-way door** | Reversible within a sprint or quarter at modest cost | `arch-frame` plus `decisions/MEMO-<slug>.md`: two options, a recommendation, the two or three drivers that decide it, and a review date | `--stage frame`; the architect reviews the memo |
| **Migration** | Reversible but costly; needs a planned migration | Frame, drivers, shapes, a lighter stack dossier, and an ADR with a migration budget | Validate the stages you produced; do not use `--stage all` unless you produced every artifact |

The Type 2 memo template is [`skills/arch-frame/references/type-2-memo-template.md`](skills/arch-frame/references/type-2-memo-template.md). The drivers come from the frame's concerns; the memo names the two or three that decide the reversible choice. It does not run `arch-drivers`, and the architect validates the named drivers.

A Type 2 decision inside a Type 1 engagement still rides the full dossier, but its decision record can be a one-page memo rather than a full ADR. Reversibility is per decision, not per workspace.

Classify up when the boundary is unclear. Type 2 is only for a decision reversible within a sprint or quarter at modest cost. If reversal is expensive at any horizon beyond a quarter, it is a Migration. If it is expensive or impossible within 12 months, it is Type 1. A six-month expensive reversal is Type 1, not Migration.

A Migration workspace stops at `03-stack.md` plus an ADR with a migration budget. "Lighter" means a smaller candidate set and a coarser TCO range; the evidence ledger and the ADR remain. It does not produce `ARCH-CONTEXT.md` unless the decision is also Type 1.

Three clocks are different: a Type 2 memo has a **review date**, an ADR has a **revisit trigger**, and an evidence line has an **expiry**. Do not use one word for all three.

## Using it

### 1. Install the skills

Install the **whole `skills/` tree**, including `_shared/`. The skills reference shared contracts and scripts at `../_shared`, so copying a single skill folder breaks those links.

For OpenCode, link or copy `skills/*` into the skills directory:

```bash
ln -sfn "$PWD/skills/"* ~/.agents/skills/
```

For Claude Code, use `~/.claude/skills/` (or `.claude/skills/` in a project). For another harness, use the directory it reads. If you publish this repository, a skills installer such as `npx skills add <org>/<repo>` can copy the tree.

### 2. Scaffold a workspace

```bash
python3 skills/_shared/scripts/new_workspace.py aurora-notes --title "Aurora Notes"
```

This creates `architecture/aurora-notes/` from the templates. Existing files are left alone unless you pass `--force`.

### 3. Choose depth

Use the table in [Choosing depth](#choosing-depth). A Type 2 decision needs a frame and a memo, not a five-stage dossier.

### 4. Run the stage

Ask for `arch-router` if you are returning to an engagement, or `arch-frame` if you are starting one. The router reads the files, not the conversation, and names the next action.

### 5. Validate the stage

Run the validator for the stage you are closing:

```bash
python3 skills/_shared/scripts/arch_lint.py architecture/aurora-notes --stage drivers
python3 skills/_shared/scripts/arch_lint.py architecture/ --stage status
```

Use `--stage all` only for a full Type 1 workspace. The validator checks structural and schema proxies, not whether the argument holds. It fails closed on missing concerns, NFRs with no numeric measure or a weasel word, branding-variant options, unsourced or expired evidence, ADRs without a negative consequence or revisit trigger, and traceability gaps.

### 6. Review in fresh context

Run `arch-review` with the relevant decision lens, or let the stage skill invoke it. A review in the same context is not a Goldfish review.

For a human-facing artifact, also run `doc-coherence`. The six decision lenses do not check whether the argument composes. Write the argument map, then run `python3 skills/_shared/scripts/argument_lint.py <doc>.argument.md`; it checks the map and review-record contract, not the argument.

If a review reopens an upstream artifact, mark the downstream artifact `DRAFT` and re-run the gate. That is the loop, not a failure.

### 7. Hand off

When `ARCH-CONTEXT.md` is `READY`, feed it to `egm-draft`, `to-spec`, or Spec Kit `plan`. The downstream tool gets the decisions and the rejected options, not a transcript.

## Evidence and limits

The pack ships two seeded-defect suites, not a demo.

`tests/seeded_defects.py` seeds 12 structural defects and runs 13 checks. It proves the validator catches a dropped non-goal, a weasel-word measure, the removal of fault and growth scenarios, a branding variant disguised as an option, an option with no failure mode, a candidate with no evidence, expired evidence, an ADR with no negative consequence, a concern missing from the traceability matrix, an unfilled placeholder, an approval still marked `DRAFT`, and a `READY` stage with a `DRAFT` upstream.

`tests/coherence_defects.py` seeds 12 argument-map and review-record defects and runs 13 checks. It proves the coherence review cannot silently omit a thesis, a link warrant, a section job, a grounded term, a falsifier, or a finding location. The thirteenth check in each suite is the clean case passing.

Run them with `python3 tests/seeded_defects.py` and `python3 tests/coherence_defects.py`.

The structural seeds cover the unmeasured, undated, and untraceable failures; the branding-variant and missing-failure-mode seeds cover the collapsed option space. The tests do not cover the decision's correctness.

What the tests do **not** prove:

- They do not prove the six decision lenses are applied well. The lenses are a review protocol, not a deterministic gate.
- They do not prove the prose is coherent. `doc-coherence` uses a fresh-context reconstruction; a human reconstruction is the oracle for a high-stakes document.
- They do not prove the decision is right. A structurally valid, coherent document can still recommend the wrong thing.

The quality model has three axes. A proxy is a mechanical check that stands in for a judgement.

| Axis | Checked by | Limit |
| --- | --- | --- |
| **Structure** | `arch_lint.py`, `argument_lint.py` | Presence and links, not judgement |
| **Decision quality** | The six `arch-review` lenses | Judgement, not deterministic |
| **Argument coherence** | `doc-coherence` | Reconstruction, not truth |

Limitations:

- **The example is illustrative.** It is a structural reference, not a recommendation for a real stack.
- **Live grounding depends on the tools available.** The pack defines the evidence contract and composes registry, EOL, security, docs, and radar sources; it does not bundle MCP (Model Context Protocol) servers or vendor access.
- **Cross-skill references require the whole `skills/` tree.** `_shared` must travel with the stage skills.
- **Not legal, compliance, or procurement advice.** The compliance lens tells you what to verify and who should own it; it does not replace the owner.
- **Harness metadata is portable but not universal.** `disable-model-invocation` and `metadata` are read by some harnesses (agent runtimes) and ignored by others. Remove them if your harness rejects unknown frontmatter.

## Reference

### Workspace layout

The workspace tree is in [How the chain works](#how-the-chain-works).

### Repository layout

```text
.
├── README.md
├── brief.md                           # original handoff summary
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
│   │       ├── argument_lint.py
│   │       └── new_workspace.py
│   ├── arch-router/SKILL.md
│   ├── arch-frame/SKILL.md + references/
│   ├── arch-drivers/SKILL.md + references/
│   ├── arch-shapes/SKILL.md + references/
│   ├── arch-stack/SKILL.md + references/
│   ├── arch-decide/SKILL.md + references/
│   ├── arch-review/SKILL.md + references/lenses/
│   └── doc-coherence/SKILL.md + references/
├── examples/aurora-notes/             # complete worked example
└── tests/
    ├── seeded_defects.py
    ├── coherence_defects.py
    └── fixtures/coherence/
```

### Research provenance

The pack implements the recommendations in [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md). The survey covers:

- **The two reference systems**, examined at mechanism level from their installed sources.
- **The wider landscape**: Anthropic's Agent Skills standard and official skills, BMAD, Spec Kit, Kiro, OpenSpec, superpowers, Tessl, agent-os, and the architecture-specific skill long tail.
- **Grounding tools**: Context7, Exa, deps.dev, endoflife.date, OpenSSF Scorecard, ThoughtWorks Radar, vendor docs MCPs, and their limits.
- **Established methods**: ISO/IEC/IEEE 42010, arc42, SEI ATAM/QAW/ADD/CBAM, ISO/IEC 25010, quality-attribute scenarios, MoSCoW, Nygard/MADR ADRs, the Decision Canvas, one-way/two-way doors, weighted-matrix pitfalls, and innovation tokens.
- **The research literature**, including the finding that similar libraries can differ by up to 84% in generated-code quality ([arXiv:2509.11132](https://arxiv.org/abs/2509.11132)) — the basis for treating AI coding proficiency as a stack-selection criterion.

The raw, URL-cited notes are in [`research/raw-landscape-notes.md`](research/raw-landscape-notes.md) and [`research/raw-methods-notes.md`](research/raw-methods-notes.md). The original [`brief.md`](brief.md) is the starting point; the survey and this pack revise several of its more absolute rules. The revised rule is "no solution commitment", enforced in [`arch-frame`](#arch-frame--bound-the-engagement): a named technology may be a constraint or an assumption, never a decision. The brief is historical, not the current spec.

### License

MIT. See [`LICENSE`](LICENSE).

The pack reuses ideas, not code, from `mattpocock/skills` (MIT) and Google's Elephant-Goldfish Model (Apache-2.0). The standards it encodes — ISO/IEC/IEEE 42010, ISO/IEC 25010, arc42, SEI ATAM/QAW/ADD/CBAM, MADR — belong to their respective bodies; the pack provides prompts and templates, not reproductions of the standards.
