# Architecture Frontload Skills

**Small, composable skills for the front half of software architecture: from a vague, high-stakes problem to a defensible decision, before implementation design.**

- **Installing with an agent:** [INSTALL.md](INSTALL.md) — a permission-gated, bootstrap-ready installation guide for agentic harnesses.
- **Using the pack:** [USER_GUIDE.md](USER_GUIDE.md) — when to use it, how an engagement runs, what it produces, and where the architect stays in the loop.
- **Worked example:** [`examples/aurora-notes/`](examples/aurora-notes/)
- **Research behind it:** [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md)

---

## Why this pack exists

Agentic engineering tools are good at turning a settled idea into code, specs, or tickets. They are much weaker on the work before that: bounding an ambiguous problem, making quality goals measurable, widening the option space, grounding technology claims in current evidence, and handing off a decision traceable enough that a fresh agent can act on it.

When that front half is skipped, teams do not usually fail because they lack documents. They fail because of four recurring decision defects:

1. **Unmeasured quality goals.** "Fast", "scalable", "secure", and "high availability" are goals, not measures. Without a scenario and a numeric response, every trade-off is aesthetic.
2. **Collapsed option space.** Three variants of the first idea, with the weakest labelled "Option A" to make the favourite look considered. The boring baseline is missing or fake.
3. **Undated technology claims.** A correct fact from two years ago presented as current, or a vendor claim with no URL and no retrieval date.
4. **Narrative archaeology.** When someone asks "why did we choose X?", the answer is a search through chat, not a chain from concern to evidence to decision.

Each is a decision defect, not a formatting defect: a missing measure, a missing alternative, a missing date, or a missing link. A document that looks complete but cannot answer these questions is not finished.

## What this pack addresses

This pack adds the **missing middle** between problem framing and implementation design: one coherent artifact chain with stable IDs and stage gates.

```text
arch-frame ──► arch-drivers ──► arch-shapes ──► arch-stack ──► arch-decide
     │              │               │               │               │
  scope and      measurable       distinct         dated          traceable
  concerns       quality goals    options          evidence       handoff
  verdict                          + trade-offs     + ADRs         (ARCH-CONTEXT.md)
```

| Skill | What it adds |
| --- | --- |
| `arch-frame` | Bounds the engagement: stakeholders, concerns, non-goals, decision charter, and a `go` / `needs-clarification` / `kill` verdict. |
| `arch-drivers` | Turns vague NFRs into testable quality-attribute scenarios with numeric measures, ranked drivers, and constraints separated from targets. |
| `arch-shapes` | Generates structurally distinct options in isolated contexts, forces a defensible boring baseline, and compares trade-offs and failure modes. |
| `arch-stack` | Resolves stack slots with dated evidence, TCO ranges, day-2 operations, exit paths, and ADRs with revisit triggers. |
| `arch-decide` | Builds the concern-to-vendor traceability matrix, retires uncertainty, and produces the `ARCH-CONTEXT.md` handoff. |
| `arch-review` | Runs fresh-context decision lenses: stakeholder coverage, NFR testability, divergence quality, day-2 economics, falsification, compliance/lock-in. |
| `doc-coherence` | Audits a human-facing document's argument in fresh context — thesis, premise chain, section jobs, terms. |
| `arch-router` | Reads the workspace and gate results and routes a returning session to the next action. |

The design rules are deliberately small: decisions under uncertainty, not document production; divergence before convergence; dated evidence, not memory; traceability from concern to vendor; reversibility sets ceremony depth; fresh-context review; compose rather than rebuild; `kill` is a successful outcome; coherence before polish.

### It composes with tools you already use

The pack does not reimplement interviewing, research, review machinery, or downstream design. It delegates to:

- `mattpocock/skills` for `grilling`, `domain-modeling`, `research`, `to-questionnaire`, `prototype`, `wayfinder`, and `to-spec` / `to-tickets`;
- Google's [Elephant-Goldfish Model (EGM)](https://github.com/google/elephant-goldfish-model) for the fresh-context Goldfish review engine and `egm-draft` / `egm-brainstorm`;
- your downstream spec tool of choice (`egm-draft`, `to-spec`, or Spec Kit `plan`) for implementation design.

It works without the companions using inline fallbacks, but the full workflow is smoother with them. [INSTALL.md](INSTALL.md) tells an installing agent exactly what the dependencies are and asks for permission before installing anything.

## When to reach for this pack

Use it when an architecture decision is still open and being wrong is expensive:

- a greenfield system or platform with high ambiguity;
- a major redesign where boundaries or quality attributes change;
- a one-way-door choice (data ownership, vendor contract, security boundary, public API) that must survive scrutiny;
- a vendor, database, or stack selection that needs dated evidence and an exit path;
- a migration that needs a budget and revisit triggers;
- producing a decision pack before implementation design or spec generation;
- killing a bad idea cheaply — `arch-frame` treats `kill` as a successful outcome.

Depth is chosen from reversibility: a **Type 1** one-way-door decision gets the full chain and all lenses; a **Type 2** sprint/quarter-reversible decision gets a frame plus a one-page memo; a **Migration** gets a lighter dossier and an ADR with a migration budget.

### When not to use it

- **A feature inside an existing project** is usually better served by `egm-brainstorm`; this pack is for system-level framing.
- **The decision is already made** and you only need a spec → use `to-spec` or `egm-draft` directly. A frame built to launder a decision is worse than no frame.
- **Implementation, bug fixing, or code review** → use downstream engineering skills.
- **A small, cheaply reversible choice** → skip the dossier; use the Type 2 memo path or just decide.

## What you get

A workspace under `architecture/<slug>/` with a frame, measurable drivers, option set, stack dossier, ADRs, an evidence ledger, review records, and an `ARCH-CONTEXT.md` handoff. Every artifact carries a status (`DRAFT` / `READY` / `KILLED`), upstream dependencies, and stable IDs (`CON`, `QAS`, `DRV`, `OPT`, `SLOT`, `TEC`, `AD`, `REV`) that trace a stakeholder concern to the vendor choice and the trigger that would reopen it.

The [user guide](USER_GUIDE.md) walks through each stage, the expected outputs, validation, and the architect's decision points in the software engineering process.

## Repository layout

```text
.
├── README.md                          # why this pack exists, when to use it
├── INSTALL.md                         # agent-facing installation and permission gate
├── USER_GUIDE.md                      # architect and developer guide
├── skills/
│   ├── _shared/                       # workspace convention, schemas, Python scripts
│   ├── arch-router/
│   ├── arch-frame/
│   ├── arch-drivers/
│   ├── arch-shapes/
│   ├── arch-stack/
│   ├── arch-decide/
│   ├── arch-review/
│   └── doc-coherence/
├── examples/aurora-notes/             # complete worked example (fictional engagement)
├── tests/                             # seeded-defect suites for the validators
├── research/                          # URL-cited landscape and methods survey
├── brief.md                           # original handoff summary (historical)
└── LICENSE
```

Install the **whole `skills/` tree**, including `_shared/`; the stage skills and scripts reference shared contracts at `../_shared`.

## Evidence, limits, and provenance

The pack ships seeded-defect suites (`tests/seeded_defects.py`, `tests/coherence_defects.py`) that prove the validators catch the structural failure modes they target. They do **not** prove the decision is right, the lenses were applied well, or the prose is coherent; see the [user guide](USER_GUIDE.md#8-validation-and-quality-checks) for the three-axis quality model.

The example is illustrative. Live grounding depends on the research tools available in your harness — the pack defines the evidence contract and composes registry, EOL, security, docs, and radar sources, but does not bundle MCP servers or vendor access. Cross-skill references require the whole `skills/` tree. Nothing here is legal, compliance, or procurement advice. Some harnesses ignore or reject extra frontmatter keys; see `INSTALL.md` for the portable workaround.

The pack implements recommendations from [`research/agentic-architecture-skills-survey.md`](research/agentic-architecture-skills-survey.md), which covers `mattpocock/skills`, Google's Elephant-Goldfish Model, the wider agentic skills landscape, grounding tools, and established methods (ISO/IEC/IEEE 42010, ISO/IEC 25010, arc42, SEI ATAM/QAW/ADD/CBAM, quality-attribute scenarios, MADR/Nygard ADRs, one-way/two-way doors). The raw notes are in [`research/raw-landscape-notes.md`](research/raw-landscape-notes.md) and [`research/raw-methods-notes.md`](research/raw-methods-notes.md). The original [`brief.md`](brief.md) is historical, not the current spec.

## License

MIT. See [`LICENSE`](LICENSE).

The pack reuses ideas, not code, from `mattpocock/skills` (MIT) and Google's Elephant-Goldfish Model (Apache-2.0). The standards it encodes — ISO/IEC/IEEE 42010, ISO/IEC 25010, arc42, SEI ATAM/QAW/ADD/CBAM, MADR — belong to their respective bodies; the pack provides prompts and templates, not reproductions of the standards.
