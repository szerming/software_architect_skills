# User Guide

**Audience:** software architects and senior developers who want an agent to help them turn a vague, high-stakes system problem into a defensible architecture decision and an implementation-ready handoff.

This guide is the practical companion to [README.md](README.md) (why the pack exists) and [INSTALL.md](INSTALL.md) (agent-driven installation). It covers when to use the pack, how to run an engagement, what artifacts you should expect, and where you — the architect — must stay in the loop.

---

## 1. What this pack does for you

The pack covers the **front half** of software architecture: the work before implementation design. It moves an engagement through five stateful artifacts:

```text
arch-frame ──► arch-drivers ──► arch-shapes ──► arch-stack ──► arch-decide
  scope,          measurable       distinct         dated          traceable
  concerns,       quality goals    options          evidence       handoff
  verdict                          + trade-offs     + ADRs         (ARCH-CONTEXT.md)
```

The output is not a prose architecture essay. It is a workspace of linked artifacts with stable IDs that trace a stakeholder concern through a testable scenario, a ranked driver, a chosen shape, a stack slot, a technology, an ADR, and a revisit trigger:

```text
CON-01 → QAS-PERF-01 → DRV-1 → OPT-B → SLOT-2 → TEC-3 → AD-002 → REV-2
```

When the chain is `READY`, you hand `ARCH-CONTEXT.md` to a downstream design or spec tool (`egm-draft`, `to-spec`, or Spec Kit `plan`). The downstream agent gets the decision, rejected options, evidence, and open risks — not a chat transcript.

What changes in practice:

- Quality goals become testable scenarios with numeric measures, not adjectives.
- Options are generated in isolated contexts with a mandatory boring baseline, then compared.
- Technology claims carry a primary source, retrieval date, and expiry.
- Every decision has a negative consequence, an owner, and a trigger that would reopen it.
- A review runs in fresh context, so it cannot be captured by the conversation that produced the document.

---

## 2. When to use it

Reach for this pack when the **architecture decision is not yet settled** and the cost of being wrong is meaningful.

| Situation | Use this pack? | Route |
| --- | --- | --- |
| New system or platform, high ambiguity, one-way-door choices | Yes — Type 1 | Full chain: `arch-frame` → `arch-drivers` → `arch-shapes` → `arch-stack` → `arch-decide` |
| Major redesign where boundaries or quality attributes change | Yes | Full chain, treating the current system as the status quo baseline |
| Vendor, database, or stack selection that must survive scrutiny | Yes | Full chain or lighter Migration path |
| Reversible decision within a sprint or quarter at modest cost | Yes — Type 2 | `arch-frame` + `decisions/MEMO-<slug>.md`; skip the dossier |
| Reversible but costly, needs a planned migration | Yes — Migration | Frame, drivers, shapes, a lighter stack dossier, and an ADR with a migration budget |
| Adding a feature inside an existing project | Usually no | Use `egm-brainstorm` for feature-scoped concept work |
| The decision is already made and you only need a spec | No | Use `to-spec` or `egm-draft` directly |
| Bug fix, code review, or implementation of a settled design | No | Use downstream engineering skills |
| You want to kill a bad idea cheaply | Yes | `arch-frame` can return `kill`; stopping early is a successful outcome |

**Classify up when unsure.** Type 2 is only for decisions reversible within a sprint or quarter at modest cost. If reversal is expensive beyond a quarter, treat it as Migration; if it is expensive or impossible within 12 months (data ownership, vendor contract, security boundary, public API), treat it as Type 1. A six-month expensive reversal is Type 1.

A Type 2 decision inside a Type 1 engagement still rides the full dossier, but its decision record can be a one-page memo rather than a full ADR. Reversibility belongs to the decision, not the workspace.

---

## 3. Before you start

1. **Install the pack and companions.** Use [INSTALL.md](INSTALL.md). The core pack is required; `mattpocock/skills` and the EGM plugin are recommended but have inline fallbacks.
2. **Confirm your harness can spawn fresh-context sub-agents.** `arch-review` and `doc-coherence` require a cold reviewer that cannot see this conversation. If your harness cannot do that, those skills should stop; do not accept a same-context review as a substitute.
3. **Bring the raw inputs you have:** the brief (or a vague request), existing documents, glossary and ADRs, repository access, constraints (deadline, budget, regulation, contracts), and the names of deciders and people who must be consulted. The agent should look up facts itself; you own the decisions only you can make.
4. **Decide the engagement type** using the table above, or let `arch-frame` classify it and flag if the full pack is disproportionate.
5. **Choose where the workspace lives.** Default: `architecture/<slug>/` in your project root. One directory per engagement.

Throughout this guide, `<pack>` means the path to the installed pack (for example `~/.agents/skills`), and all commands run from your project root.

---

## 4. Quickstart

### 4.1 Start or resume an engagement

Ask your agent:

```text
Use arch-router to see where my architecture engagement stands and what to do next.
```

For a new engagement:

```text
Use arch-frame for a new engagement: <short description of the problem>.
```

Or scaffold the workspace yourself first:

```bash
python3 <pack>/_shared/scripts/new_workspace.py aurora-notes --title "Aurora Notes"
```

This creates `architecture/aurora-notes/` from the pack templates. Existing files are preserved unless you pass `--force`. Then run `arch-frame`.

### 4.2 Typical session flow

1. **Frame** the problem with `arch-frame`. Answer its questions. If the verdict is `needs-clarification`, resolve the named `Q-` ids and rerun. If it is `kill`, stop and keep the frame as evidence.
2. **Make drivers measurable** with `arch-drivers`.
3. **Widen options** with `arch-shapes`. Let it spawn three isolated generators; you review the set and choose.
4. **Ground the stack** with `arch-stack`. Expect dated evidence, TCO ranges, day-2 analysis, exit paths, and ADRs.
5. **Assemble the handoff** with `arch-decide`.
6. **Validate and review at every stage** (see Section 5).

Run one stage per session where possible. The files are the memory; `arch-router` reads the files and gates, not the conversation.

---

## 5. How to use each stage

Every stage follows the same close-out contract:

1. Write the artifact from its template.
2. Run the structural validator for the stage.
3. Run the stage's review lens(es) in fresh context.
4. Resolve findings — fix them or record them as owned risks/questions.
5. Only then mark `status: READY` and report the path.

`DRAFT` means incomplete. `READY` means the stage gate passed and upstream artifacts are `READY`. A downstream stage must refuse to become `READY` while an upstream artifact is `DRAFT`, `KILLED`, or missing. When a review reopens an upstream artifact, mark the downstream artifact `DRAFT` and re-run the gate.

### 5.1 `arch-frame` — bound the engagement

**Purpose:** make scope, stakeholders, concerns, decision rights, and the stopping condition explicit before anyone mentions a topology or vendor.

**What the agent does:**

- Classifies the work as greenfield, major redesign, feature-in-an-existing-project, or "decision already made seeking justification."
- Interviews you (using `grilling` and `domain-modeling` when available) and looks up facts itself.
- Builds a stakeholder/concern register using ISO/IEC/IEEE 42010 categories and translates proposals ("we need Kafka") into concerns (ordering, replay, throughput).
- Records any named technology as a hard constraint (`CST-n`) or assumption (`ASM-n`), never as a decision.
- Writes at least three non-goals and a decision charter (destination, deciders, consulted, deadline/budget, reversibility class, definition of done).
- Returns a verdict: `go`, `needs-clarification`, or `kill`.

**Artifacts:** `00-frame.md`, `registers/concerns.md`; for Type 2 also `decisions/MEMO-<slug>.md`.

**Validate:**

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage frame
```

**Handoff:** `go` → `arch-drivers`; `needs-clarification` → answer the named `Q-` ids and rerun; `kill` → stop.

### 5.2 `arch-drivers` — make the quality goals measurable

**Purpose:** produce the denominator for every later trade-off. "Fast", "scalable", and "secure" are not measures.

**What the agent does:**

- Builds a hard-constraint register (eliminates options; never scored) and a target register (negotiable; has a baseline).
- Converts quality goals into quality-attribute scenarios (QAS) with source, stimulus, artifact, environment, response, and a **numeric** response measure.
- Covers usage, change, fault, and growth scenarios and checks ISO/IEC 25010 coverage.
- Ranks the top five drivers with the ATAM-style importance/risk pair.

**Artifact:** `01-drivers.md`.

**Validate:**

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage drivers
```

**Review:** `arch-review` with the `nfr-auditor` lens (and `stakeholder-concern` if concerns changed).

### 5.3 `arch-shapes` — widen the option space, then compare

**Purpose:** prevent the default failure where three variants of the first idea are presented as a trade-off analysis.

**What the agent does:**

- Freezes the frame, top drivers, constraints, and non-goals into one generation packet.
- Spawns three fresh-context generators with different biases: boring-first, decomposition-first, and data/constraint-first. Each returns an option with topology, deployment units, data ownership, consistency, failure domains, scaling axis, sensitivity and trade-off points, risks, non-risks, where it breaks first, and reversibility.
- Applies the structural-difference test (options must differ on at least two real axes, not branding) and the strawman test (a competent advocate must be able to defend each option).
- Forces `OPT-A` as the boring baseline (status quo or lowest-novelty defensible option).
- Compares options against the drivers; the divergence critic reviews the set in fresh context.

**Artifact:** `02-shapes.md`.

**Validate:**

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage shapes
```

**Review:** `arch-review` with `divergence-critic` and `day2-economist`.

**Your job:** choose or provisionally choose a shape. If the analysis cannot say why the boring baseline is insufficient, the baseline is the answer.

### 5.4 `arch-stack` — ground the technology

**Purpose:** replace confident recall with dated, checkable evidence.

**What the agent does:**

- Derives stack slots from the chosen shape (for example document store, search service) and applies must-have gates from the constraints before scoring.
- Compares two to three candidates per slot, including the status quo.
- Records every load-bearing claim in `registers/evidence.jsonl` with a primary URL, retrieval date, source type, confidence, and expiry.
- Produces a three-year TCO range, day-2 operations analysis, lock-in and exit path, AI coding proficiency, a 12-month pre-mortem, and a kill criterion.
- Writes an ADR per accepted choice with alternatives, a negative consequence, a door type (one-way or two-way), and a revisit trigger.

**Artifacts:** `03-stack.md`, `decisions/AD-*.md`, `registers/evidence.jsonl`.

**Validate:**

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage stack
```

**Review:** `arch-review` with `day2-economist`, `compliance-lockin`, and `falsifier`.

**Rule:** if a score or TCO is computed, the calculator may read only the evidence ledger. No parametric guessing.

### 5.5 `arch-decide` — make the chain visible and hand off

**Purpose:** turn the upstream artifacts into a traceable decision pack a fresh agent or architect can act on.

**What the agent does:**

- Builds the concern-to-vendor traceability matrix from `CON` through `QAS`, `DRV`, `OPT`, `SLOT`, `TEC`, and `AD` to `REV`.
- Consolidates assumptions, risks, open questions, and revisit triggers in `registers/uncertainty.md`.
- Produces `ARCH-CONTEXT.md`: a compact handoff that links to the artifacts instead of retelling the conversation.
- Runs the falsifier lens: what evidence would change the decision?

**Artifact:** `ARCH-CONTEXT.md` (plus updated registers).

**Validate:**

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage all
```

Use `--stage all` only for a full Type 1 workspace. For a partial or Migration workspace, validate the stages you produced.

**Review:** `arch-review` with `falsifier`, `stakeholder-concern`, and `compliance-lockin` as applicable.

### 5.6 `arch-review` — fresh-context decision lenses

`arch-review` is not a stage. It is the adversarial review track that gates each stage. It runs read-only lenses in fresh context:

| Lens | Use on | Core question |
| --- | --- | --- |
| `stakeholder-concern` | frame, drivers, decide | Whose concern has no owner, no scenario, or no decision? |
| `nfr-auditor` | drivers, shapes | Is every quality goal testable, and are fault and growth covered? |
| `divergence-critic` | shapes | Are these genuinely different topologies, or branding variants? |
| `day2-economist` | shapes, stack | Who runs this at 3 a.m., and what does year three cost? |
| `falsifier` | stack, decide | What evidence would change this decision, and what is the kill criterion? |
| `compliance-lockin` | stack, decide | Which regulatory or contractual claim is unverified, and what is the exit path? |

Findings are `BLOCKER`, `MAJOR`, or `MINOR`. A `BLOCKER` or `MAJOR` keeps the artifact `DRAFT`; a `MINOR` is recorded and does not block. You categorize each finding as `ACCEPT`, `CONTEST`, or `DEFER` (a `DEFER` needs an owner and a date). Never silently drop a finding. Never apply a Goldfish fix to a Type 1 decision without the architect's approval.

If EGM is installed, the skill delegates to `egm-review-loop`; otherwise it spawns fresh-context sub-agents with the same lens prompts.

### 5.7 `doc-coherence` — the document-quality track

Decision lenses check whether the decision is sound. They do not check whether a human-facing document's argument composes. For a README, frame, dossier, ADR, memo, or `ARCH-CONTEXT.md`:

1. Use `doc-coherence` `shape` mode to write `<doc>.argument.md`: thesis, premises, link warrants, one job per section, load-bearing terms, contradictions, and falsifier.
2. Run `doc-coherence` `audit` in fresh context. The reviewer reads only the document and audience prerequisites, reconstructs the argument blindly, then diffs against the map. It writes `<doc>.coherence-review.md`.
3. Run the structural check:

   ```bash
   python3 <pack>/_shared/scripts/argument_lint.py <doc>.argument.md
   ```

4. Resolve findings. A `BLOCKER` or `MAJOR` keeps the review `FAIL`.

Run both tracks on a Type 1 human-facing artifact: a document can pass all six decision lenses and still not make sense, or be coherent and still recommend the wrong thing.

---

## 6. Where the human comes in

The pack is designed around one split: **the agent finds facts and structures the work; the architect owns decisions and trade-offs.** Human involvement is not a final approval step bolted on at the end. It recurs at every stage.

| Engineering phase | What the agent does | What you (the human) own |
| --- | --- | --- |
| **Problem framing** | Interviews, looks up facts, structures concerns, drafts the charter | State the real problem and scope; name deciders and consulted parties; set non-goals; accept, clarify, or `kill` the engagement |
| **Requirements and NFRs** | Turns concerns into measurable scenarios and rankings | Supply true targets and baselines; confirm authoritative constraints; approve driver priorities and risk tolerance |
| **Option generation and selection** | Generates isolated options, tests for strawmen and branding variants, compares against drivers | Choose the shape or shortlist; reject options that do not reflect reality; make the trade-off call |
| **Technology grounding** | Gathers dated evidence, computes evidenced TCO, analyzes day-2 and exit | Validate legal, compliance, procurement, and contractual constraints; approve the vendor/technology; accept residual risk and lock-in |
| **Decision record and handoff** | Traces concerns to decisions, drafts ADRs and `ARCH-CONTEXT.md` | Approve ADRs; set revisit triggers and review dates; sign off `READY` for one-way-door decisions |
| **Fresh-context review** | Runs independent lenses and returns findings | Adjudicate every finding (`ACCEPT`, `CONTEST`, `DEFER`); decide which fixes to apply; provide a human reconstruction as the oracle on high-stakes documents |
| **Downstream implementation design** | Hands `ARCH-CONTEXT.md` to `egm-draft` / `to-spec` / Spec Kit `plan` | Confirm the handoff reflects your decision; keep the decision closed unless new evidence triggers a revisit |
| **Operations and revisit** | Artifacts retain evidence expiry and revisit triggers | Monitor triggers and expiry dates; reopen the chain when a trigger fires rather than letting a stale decision drift |

Practical implications:

- When the agent asks a question, a recommended answer should come with it. You can accept in a word or redirect. If the agent asks you for a fact it could find in a document, repo, or public source, push it back.
- The agent should not interview you for facts or ask you to decide things outside your authority. It should surface open questions with an owner and a resolution method.
- A `READY` artifact is not proof the decision is right. `READY` means the contract holds; judgement is still yours.
- Reviews are advisory until you categorize them. The agent must not silently apply a reviewer's fix to a Type 1 decision.
- For a Type 1 decision, reserve live debate for the trade-off points; do not let ceremony replace the decision.

---

## 7. Expected output

A complete Type 1 workspace looks like this:

```text
architecture/<slug>/
├── 00-frame.md                 # problem frame, charter, verdict
├── 01-drivers.md               # constraints, targets, QAS, ranked drivers, ISO 25010 coverage
├── 02-shapes.md                # structurally distinct options, boring baseline, ATAM-lite comparison
├── 03-stack.md                 # slots, candidates, dated evidence, TCO, day-2, pre-mortem, ADRs
├── ARCH-CONTEXT.md             # traceable handoff for downstream design
├── decisions/
│   ├── AD-001-<slug>.md        # accepted decisions with negative consequence, door type, revisit trigger
│   ├── AD-002-<slug>.md
│   └── MEMO-<slug>.md          # Type 2 decision, if used
├── registers/
│   ├── concerns.md             # STK / CON
│   ├── uncertainty.md          # ASM / RSK / Q / REV
│   └── evidence.jsonl          # EVD ledger, one dated JSON object per line
└── reviews/
    └── YYYY-MM-DD-<stage>-<lens>.md   # findings, categories, changes, open items
```

What each artifact is `READY` to support:

| Artifact | A reader can answer |
| --- | --- |
| `00-frame.md` + `concerns.md` | Whose problem is this, what is in scope, who decides, and what would kill it? |
| `01-drivers.md` | Which quality goals matter, how will we measure them, and which constraints eliminate options? |
| `02-shapes.md` | What are the real alternatives, including the boring one, and where does each break first? |
| `03-stack.md` + ADRs + `evidence.jsonl` | Which technology, on what dated evidence, at what cost, with what exit and revisit trigger? |
| `ARCH-CONTEXT.md` | Why does this decision follow from that stakeholder concern, and what would reopen it? |
| `reviews/` | What did independent reviewers challenge, what did we accept, contest, or defer, and why? |

`ARCH-CONTEXT.md` is the handoff boundary. It contains the decision chain, decisions and rejected options, assumptions and open questions, revisit triggers, and links to the underlying artifacts. Feed it to `egm-draft`, `to-spec`, or Spec Kit `plan` once it is `READY`; do not feed the raw conversation.

### Worked example

[`examples/aurora-notes/`](examples/aurora-notes/) is a complete fictional Type 1 engagement: a 200-person consultancy replacing SharePoint and a custom PHP search application. Its chain runs:

`CON-01` (consultants cannot find prior work) → `QAS-PERF-01` (p95 query ≤ 800 ms; p80 time-to-find ≤ 30 s) → `DRV-1` (findability at speed) → `OPT-B` (service-based, because search scales independently) → `SLOT-2` (search service) → `TEC-3` (OpenSearch, meeting residency and isolation at the lowest TCO) → `AD-002` → `REV-2` (reopen if index lag exceeds 60 s at 3× volume).

The costs are illustrative and the URLs are real vendor pages; use it as a structural reference, not a recommendation.

---

## 8. Validation and quality checks

Run the validator as each stage closes:

```bash
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage frame
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage drivers
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage shapes
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage stack
python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage decide
python3 <pack>/_shared/scripts/arch_lint.py architecture/ --stage status
```

The validator checks structural and schema proxies, not whether the argument holds. It fails closed on missing concerns, NFRs with no numeric measure or a weasel word, branding-variant options, unsourced or expired evidence, ADRs without a negative consequence or revisit trigger, unfilled placeholders, and `READY` with a `DRAFT` upstream.

The pack also ships seeded-defect suites you can run from a repository checkout:

```bash
python3 tests/seeded_defects.py      # 12 structural defects, 13 checks
python3 tests/coherence_defects.py   # 12 argument/review-record defects, 13 checks
```

The quality model has three separate axes:

| Axis | Checked by | Limit |
| --- | --- | --- |
| Structure | `arch_lint.py`, `argument_lint.py` | Presence and links, not judgement |
| Decision quality | `arch-review` lenses | Judgement, not deterministic |
| Argument coherence | `doc-coherence` | Reconstruction, not truth |

Tests and validators do not prove the decision is correct, the prose is coherent, or the lenses were applied well. Review the decision yourself.

---

## 9. Returning to an engagement and looping

Architecture work loops. A falsifier finding reopens the frame, a missing evidence line reopens the stack, a failed load test reopens the shape. That is the intended behavior, not process failure.

When a review reopens an upstream artifact:

1. Mark the reopened artifact `DRAFT` and edit or supersede it.
2. Mark every downstream artifact that depends on it `DRAFT`.
3. Re-run the downstream gates in order.

When you return in a later session, ask for `arch-router`. It reads the workspace files and gate results — not the conversation — and reports each artifact's status, the next action, blockers, and whether the decision type justifies the full pack. If a revisit trigger's review date has passed, the router tells you to re-check the decision before relying on it.

Other useful routes:

- A fact blocks progress → `research` or `wayfinder` / `prototype` ticket (whichever retires the uncertainty).
- A stakeholder cannot be interviewed live → `to-questionnaire`, then record the answer as evidence.
- The work is really a feature inside an existing project → `egm-brainstorm`, then return only if system-level drivers change.
- The decision is Type 2 → stop after `arch-frame` and the memo; do not run the full dossier.

---

## 10. Common problems

**`arch_lint.py` fails on a missing or draft upstream artifact.**
That is the gate working. Finish the upstream stage and re-run it. Do not route around the gate or edit `status: READY` by hand.

**A review happens in the same chat context.**
That is not a Goldfish review. Start a fresh sub-agent/session with only the artifact and reading list. If the harness cannot, the review did not happen.

**"Fast" or "scalable" appears in a scenario measure.**
Replace it with a number and unit (for example `p95 ≤ 800 ms at 3× baseline traffic`). The validator rejects weasel words for this reason.

**Evidence is expired or unsourced.**
Re-fetch the source and record a new retrieval date, or record it as an assumption with an owner and resolution method. Do not present memory as evidence.

**A technology is named before the frame is done.**
It is a constraint (`CST-n`) with a source or an assumption (`ASM-n`) with an owner, not a decision. If someone already decided it outside the engagement, record who decided it and when.

**A companion skill is not installed.**
Use the stage skill's inline fallback and say the delegation did not happen. Do not claim `grilling` or `egm-review-loop` ran when it did not. Install companions with [INSTALL.md](INSTALL.md) if the user wants the full workflow.

**The harness rejects unknown frontmatter keys.**
Some skills carry `disable-model-invocation` and `metadata`. Remove those keys only from the installed copy if the harness refuses them, and tell the user.

**You are unsure whether to use the full pack.**
Use `arch-frame` to classify the decision first. If it is Type 2, the memo is the deliverable. If classification is unclear, classify up.

---

## 11. Command cheat sheet

| Goal | Command / prompt |
| --- | --- |
| Route a returning session | `Use arch-router on my architecture workspace.` |
| Start a full engagement | `Use arch-frame for ...` |
| Scaffold a workspace | `python3 <pack>/_shared/scripts/new_workspace.py <slug> --title "<Name>"` |
| Validate a stage | `python3 <pack>/_shared/scripts/arch_lint.py architecture/<slug> --stage <frame\|drivers\|shapes\|stack\|decide\|all>` |
| Check all workspaces | `python3 <pack>/_shared/scripts/arch_lint.py architecture/ --stage status` |
| Validate an argument map | `python3 <pack>/_shared/scripts/argument_lint.py <doc>.argument.md` |
| Run structural tests | `python3 tests/seeded_defects.py` and `python3 tests/coherence_defects.py` |
| Hand off downstream | Feed `architecture/<slug>/ARCH-CONTEXT.md` to `egm-draft`, `to-spec`, or Spec Kit `plan` |

**Limits to keep in mind:** the example is illustrative; live grounding depends on the research tools available to your harness (the pack defines the evidence contract but does not bundle MCP servers or vendor access); cross-skill references require the whole `skills/` tree including `_shared`; and nothing here is legal, compliance, or procurement advice — the compliance lens tells you what to verify and who should own it.
