# Workspace Convention

This is the contract every skill in the pack reads and writes. It exists so a
fresh agent session can pick up an architecture engagement from the files alone,
and so the stage gates can be checked mechanically rather than argued about.

## 1. Workspace layout

One directory per architecture engagement, under `architecture/<slug>/` in the
project root unless the user names another location.

```text
architecture/<slug>/
├── 00-frame.md                 # arch-frame
├── 01-drivers.md               # arch-drivers
├── 02-shapes.md                # arch-shapes
├── 03-stack.md                 # arch-stack
├── ARCH-CONTEXT.md             # arch-decide
├── decisions/
│   ├── AD-001-<slug>.md
│   └── AD-002-<slug>.md
├── registers/
│   ├── concerns.md             # STK / CON
│   ├── uncertainty.md          # ASM / RSK / Q / REV
│   └── evidence.jsonl          # EVD ledger, one JSON object per line
└── reviews/
    └── <YYYY-MM-DD>-<stage>-<lens>.md  # arch-review or doc-coherence output
```

A skill may create a missing directory. It must never overwrite an existing
artifact with `status: READY`; it appends, supersedes, or asks.

## 2. Stage pipeline

```text
arch-frame ──► arch-drivers ──► arch-shapes ──► arch-stack ──► arch-decide
     │              │               │               │               │
  concerns       NFR register    option set      evidence ledger   handoff
  charter        ranked drivers  ATAM-lite       ADRs              traceability
```

The stages are **artifact types, not a forced waterfall**. A real engagement
loops. What is mandatory is that an artifact's upstream artifacts exist and are
`READY` before it is marked `READY`.

| Stage | Reads | Writes | Gate |
| --- | --- | --- | --- |
| `arch-frame` | user, existing docs | `00-frame.md`, `registers/concerns.md` | stakeholders, concerns, non-goals, charter, verdict |
| `arch-drivers` | frame | `01-drivers.md` | measurable QAS, constraints vs targets, ranked drivers |
| `arch-shapes` | frame, drivers | `02-shapes.md` | ≥3 structurally distinct options, boring baseline, ATAM-lite |
| `arch-stack` | drivers, shapes | `03-stack.md`, `decisions/AD-*.md`, `registers/evidence.jsonl` | dated evidence per load-bearing claim, ADR per decision |
| `arch-decide` | all upstream | `ARCH-CONTEXT.md` | traceability matrix, uncertainty plan, revisit triggers |

`arch-review` reads any artifact plus a `GoldfishContext` reading list and
writes findings under `reviews/`. It never edits the artifact under review.

## 3. Frontmatter

Every artifact starts with this block. Only the first five keys are required.

```yaml
---
status: DRAFT            # DRAFT | READY | KILLED | SUPERSEDED
schema_version: 1
slug: <slug>
updated: 2026-11-21
upstream: []             # files this artifact depends on
review_lenses: []        # lenses that reviewed it
open_questions: []       # Q- ids that block READY
---
```

Rules:

- `DRAFT` means it may be incomplete. `READY` means its stage gate passed.
- `KILLED` is a terminal, successful outcome for `arch-frame`. Do not continue
  the pipeline on a killed frame unless the user explicitly reopens it.
- `SUPERSEDED` is for an artifact replaced by a later version; keep the old file
  and link forward.
- A downstream stage refuses to mark itself `READY` while an upstream artifact is
  `DRAFT`, `KILLED`, or missing.

## 4. Identifier spine

IDs are stable for the life of the engagement. Never renumber; supersede.

```text
STK-n          stakeholder
CON-n          concern
CST-n          hard constraint          (eliminates options; never scored)
TGT-n          target                   (negotiable; has baseline + measure)
QAS-<ATTR>-nn  quality-attribute scenario
DRV-n          ranked driver
OPT-n          candidate shape
SLOT-n         stack slot
TEC-n          technology candidate
EVD-n          evidence item
ASM-n          assumption
RSK-n          risk
AD-n           architecture decision
REV-n          revisit trigger
Q-n            open question
```

The traceability chain to preserve end to end:

```text
CON-n ──► QAS-<ATTR>-nn ──► DRV-n ──► OPT-n ──► SLOT-n ──► TEC-n ──► AD-n ──► REV-n
              │                                                    │
              └──── CST-n constrains ───────────────────────────────┴──── EVD-n supports
```

Every gate in the pack is a question about this chain: does each concern have a
scenario, does each driver have a scenario, does each option address the
drivers, does each load-bearing technology claim have evidence, does each
decision name its options and its revisit trigger?

## 5. Status and gate mechanics

In the commands below, `skills/_shared/scripts/...` means the path inside the
installed pack. Run from the directory containing `skills/`, or substitute the
pack's absolute path.

A stage skill follows the same five-step close-out:

1. Write the artifact from its template.
2. Run the structural check:
   `python <pack>/skills/_shared/scripts/arch_lint.py <workspace> --stage <stage>`
   If the script is unavailable, walk the checklist in the skill's **Gate**
   section by hand.
3. Run the stage's review lens(es) via `arch-review`, in fresh context. Pass the
   artifact, its upstream artifacts, and `registers/evidence.jsonl` as the
   `GoldfishContext`. For a human-facing artifact, also run the `doc-coherence`
   audit and save the record under `reviews/`.
4. Resolve findings. Do not silently drop a blocker; either fix it or record it
   as an open question with an owner in `registers/uncertainty.md`.
5. Only then set `status: READY` and report the artifact path.

A `READY` artifact with a known blocker is a lie. Prefer `DRAFT` plus an open
question.

## 6. Reuse map: do not reimplement what exists

This pack is deliberately thin around capabilities that other skills already do
well.

| Need | Use | How |
| --- | --- | --- |
| Relentless interview / design-tree frontier | `grilling` (mattpocock) | Call the Skill tool for `grilling`; do not rewrite the interview loop |
| Domain language, glossary, ADR habit | `domain-modeling` (mattpocock) | Call it alongside `grilling`; reuse `GLOSSARY.md` and `docs/adr/` if present |
| Concept brainstorming in a feature context | `egm-brainstorm` | Use when the engagement is really "add a feature to this project" |
| Knowledge the architect does not have | `to-questionnaire` (mattpocock) | Send a questionnaire to the named stakeholder; record the answer as `EVD` |
| Background evidence gathering | `research` (mattpocock) | Dispatch a background agent; require primary sources and a cited note |
| Uncertainty retirement | `prototype`, `research`, `wayfinder` tickets | Every `ASM` names the ticket/spike that retires it |
| Stateless adversarial review | `egm-review-loop` / `egm-review` | Pass the artifact as `TargetFile` and the pack's lens prompts as `Reviewers` |
| Argument coherence | `doc-coherence` (this pack) | Run on a human-facing artifact before `READY`; write `<artifact>.argument.md` and a fresh-context review |
| Long-horizon route-finding | `wayfinder` (mattpocock) | Map issue + `research` / `prototype` / `grilling` / `task` tickets |
| Downstream implementation design | `egm-draft`, `to-spec`, Spec Kit `plan` | Feed `ARCH-CONTEXT.md`, not the raw conversation |
| Coding standards, TDD, code review | downstream skills | Out of scope for this pack |

If a referenced skill is not installed, the stage skill describes the fallback
inline. Never claim a review happened in the same context; a same-context review
is not a Goldfish review.

## 7. Review protocol

The pack borrows the Elephant-Goldfish split:

- **Elephant** — the stage skill's own context. It holds the conversation,
  writes the artifact, and resolves findings.
- **Goldfish** — a fresh-context, read-only sub-agent. It sees only the artifact,
  the `GoldfishContext` reading list, and its lens prompt. It has no conversation
  history.
- **You** — the architect. You own the trade-offs and the approval.

`arch-review` defines the six front-end lenses. Use them in parallel when the
harness supports parallel sub-agents; otherwise run them sequentially, one fresh
context each. Goldfish findings are advisory until the Elephant categorises each
as `ACCEPT`, `CONTEST`, or `DEFER`. Never apply a Goldfish fix without the
architect's approval on a Type 1 decision.

### 7.1 Document-coherence track

The six front-end lenses audit decision quality, not prose. A human-facing
artifact also needs an argument-coherence review:

1. Write `<artifact>.argument.md` from `doc-coherence`'s argument-map template.
   It records the thesis, the premises, the warrant for each link, one job per
   section, the load-bearing terms, any contradictions, and the falsifier.
2. Run `doc-coherence` `audit` in fresh context. The reviewer reads only the
   artifact and the audience prerequisites, reconstructs the argument, and diffs
   that reconstruction against the map. It writes
   `<artifact>.coherence-review.md`.
3. Run the structural check:
   `python3 <pack>/skills/_shared/scripts/argument_lint.py <artifact>.argument.md`.
   It checks the map and review-record contract, not whether the argument is good.
4. Resolve each finding. A `BLOCKER` or `MAJOR` keeps the review `FAIL`. A `DEFER`
   needs an owner and a date.

This track is separate from the decision lenses. A document can pass all six
lenses and still fail coherence; a document can pass coherence and still make a
bad decision. Run both for a Type 1 artifact.

## 8. Pacing and reversibility

Not every engagement needs every stage. Classify the decision before choosing
ceremony:

| Decision type | Test | Treatment |
| --- | --- | --- |
| **Type 1 — one-way door** | Expensive or impossible to reverse in 12 months; data ownership, vendor contract, security boundary, public API | Full pack: frame → drivers → shapes → stack → decide, all lenses, architect sign-off |
| **Type 2 — two-way door** | Reversible within a sprint or quarter at modest cost | `arch-frame` + `decisions/MEMO-<slug>.md` from `arch-frame/references/type-2-memo-template.md`: two options, a recommendation, and a review date. Skip the dossier |
| **Migration** | Reversible but costly; needs a planned migration | Frame, drivers, shapes, and a lighter stack dossier; ADR with a migration budget |

Practice:

- One stage per session where possible. The artifacts are the memory.
- Ask the whole independent frontier in one round; put a recommended answer on
  each question so the architect can say "yes" or redirect.
- Reserve live debate for Type 1 decisions.
- A prototype must name the question it answers and the decision it unblocks, or
  it is scope creep.
