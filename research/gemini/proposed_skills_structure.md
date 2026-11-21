This specification defines a modular **4-stage skill pack** built on the `SKILL.md` convention. Rather than one monolithic prompt that collapses early ambiguity into premature implementation plans, each stage produces a **versioned Markdown artifact** that acts as the strict input contract for the next stage—combining structured interrogation, grounded live research, and stateless adversarial checks.

---

### 1. Pack Architecture & Directory Layout

Organize the pack as four independent skills plus shared references so an agent loads only the active stage's instructions while reading/writing to a shared `architecture/` workspace directory:

```text
arch-frontload-pack/
├── arch-01-concept-maturation/
│   ├── SKILL.md
│   └── references/
│       └── problem-brief-template.md
├── arch-02-nfr-constraints/
│   ├── SKILL.md
│   └── references/
│       └── nfr-register-template.md
├── arch-03-candidate-shapes/
│   ├── SKILL.md
│   └── references/
│       └── shape-matrix-template.md
├── arch-04-stack-research/
│   ├── SKILL.md
│   └── references/
│       ├── stack-dossier-template.md
│       └── adr-template.md
└── workspace-convention.md   # Shared artifact handoff & stateless review protocol

```

#### Shared Artifact Pipeline (Workspace Output)

Every run creates an isolated `architecture/<slug>/` folder:

1. `01-problem-brief.md` — Problem framing, domain glossary, actors, boundaries, explicit non-goals, and open assumptions.
2. `02-nfr-register.md` — Quantified quality attributes, hard org/compliance constraints, and explicit trade-off sliders.
3. `03-candidate-shapes.md` — 3–4 structurally distinct architectural topologies (always including a "boring/baseline" option) scored against Stage 2 weights.
4. `04-stack-dossier.md` & `adr-001-*.md` — Live-verified technology evaluations, operational/hiring risk checks, and formal Architecture Decision Records ready for downstream design/spec tools.

---

### 2. Core Design Mechanics (Fixing the Gaps in Existing Models)

* **Stage Gate Enforcement:** Each skill begins by checking for the previous stage's artifact. If missing or marked `STATUS: DRAFT`, the agent refuses to advance and routes back to resolve open blockers.
* **Anti-Premature-Convergence Rule:** Stages 1 and 2 explicitly ban naming frameworks, cloud vendors, databases, or microservices/event-driven topologies unless they are **pre-existing hard constraints** from the user's environment.
* **Stateless Adversarial Pass ("Goldfish Check"):** At the end of Stages 2, 3, and 4, the skill instructs the agent to spawn a clean sub-agent (or run an isolated critique pass) reading *only* the generated artifact—with zero conversation history—to flag untestable NFRs, biased option framing, or unverified claims before marking the artifact `READY`.
* **Live Grounding Requirement (Stage 4):** Any claim about release status, licensing, managed service quotas, or ecosystem maturity must be backed by live search/docs retrieval with date stamps—never parametric memory alone.

---

### 3. Concrete `SKILL.md` Specifications

#### Stage 1: `arch-01-concept-maturation/SKILL.md`

```markdown
---
name: arch-01-concept-maturation
description: Mature raw, ambiguous software ideas into a bounded Problem Brief and Domain Glossary before discussing technical solutions. Use at the start of greenfield architecture, major system redesigns, or when a request jumps straight to tech stacks without a validated problem frame.
---

# Stage 1: Concept & Problem Maturation

## Objective
Transform an unrefined idea, feature request, or business goal into `architecture/<slug>/01-problem-brief.md`.

## Hard Guardrails
1. **No Tech Solutions:** Do NOT propose databases, frameworks, cloud services, or architectural patterns (e.g., microservices, event sourcing) in this stage. If the user suggests a technology, log it as an "Unvalidated Assumption" and ask what underlying problem or constraint drove it.
2. **One Question Cluster Per Turn:** Never dump a 15-question questionnaire. Ask 3–4 high-leverage questions per turn targeting the biggest ambiguity first.
3. **Ubiquitous Language First:** Maintain a `Domain Glossary` section inside the brief. Whenever a business term has dual meanings, stop and resolve it.

## Workflow
1. **Extract & Reframe:** Restate the user's prompt separating *Goals (outcomes)*, *Triggers (why now)*, and *Assumed Solutions*.
2. **Interrogate Boundaries:** Probe until you can fill all sections of `references/problem-brief-template.md`:
   - Core Problem Statement (who hurts, how often, cost of inaction)
   - Primary Actors & External Systems
   - In-Scope Capabilities vs. Explicit Non-Goals (at least 3 non-goals required)
   - Existing Brownfield/Org Constraints (team size, existing estate, hard deadlines)
   - Open Assumptions & Riskiest Unknowns
3. **Draft & Gate:** Write `01-problem-brief.md` with `STATUS: READY` only when Non-Goals and Core Problem Statement are unambiguous.

## Handoff
Once `01-problem-brief.md` is marked `READY`, recommend invoking `arch-02-nfr-constraints`.

```

---

#### Stage 2: `arch-02-nfr-constraints/SKILL.md`

```markdown
---
name: arch-02-nfr-constraints
description: Elicit, quantify, and prioritize non-functional requirements (NFRs), quality attributes, and architectural trade-offs from a completed Problem Brief. Use after concept maturation and before exploring architecture topologies or tech stacks.
---

# Stage 2: Requirements & NFR Elicitation

## Prerequisites
Read `architecture/<slug>/01-problem-brief.md`. Verify `STATUS: READY`. If missing, instruct the user to run `arch-01-concept-maturation` first.

## Objective
Produce `architecture/<slug>/02-nfr-register.md` containing measurable quality attributes, hard constraints, and ranked trade-offs.

## Hard Guardrails
1. **Ban Weasel Words:** Reject unquantified adjectives ("fast," "highly available," "scalable," "secure," "low cost"). Convert every quality attribute into a measurable target (e.g., `p95 latency < 250ms at 500 RPS`, `RPO < 15m`, `monthly infra budget < $2,000`).
2. **Force Trade-Off Tension:** An architecture cannot maximize everything. Require the user to rank or pair-trade conflicting attributes (e.g., *Consistency vs. Availability*, *Time-to-Market vs. Operational Flexibility*, *Throughput vs. Unit Cost*).
3. **Separate Hard Constraints from Preferences:** Distinguish non-negotiable rules (HIPAA/GDPR residency, existing SSO, 3-engineer team cap) from target goals.

## Workflow
1. **Derive Candidate NFRs:** Based on the actors and domain in `01-problem-brief.md`, propose baseline numbers across 6 lenses: *Performance/Scale, Reliability/Recovery, Data Integrity/Consistency, Security/Compliance, Operability/Team Cognitive Load, Cost Envelope*.
2. **Calibrate with User:** Present the proposed baseline table and ask the user to adjust numbers and resolve the top 2–3 trade-off tensions.
3. **Stateless Critique Pass:** Spawn a clean sub-agent (or run an isolated critique pass without conversation context) using this prompt:
   > "Review `02-nfr-register.md` against `01-problem-brief.md`. Flag any NFR lacking a number/metric, any contradictory constraints, and any missing operational/team constraints."
4. **Finalize:** Incorporate fixes and set `STATUS: READY`.

## Handoff
Once `READY`, recommend invoking `arch-03-candidate-shapes`.

```

---

#### Stage 3: `arch-03-candidate-shapes/SKILL.md`

```markdown
---
name: arch-03-candidate-shapes
description: Generate and compare 3–4 genuinely distinct architectural topologies and system decompositions weighted against quantified NFRs. Use after NFRs are finalized and before selecting specific vendor products or libraries.
---

# Stage 3: Candidate Architecture & Pattern Exploration

## Prerequisites
Read `01-problem-brief.md` and `02-nfr-register.md`. Both must be `STATUS: READY`.

## Objective
Produce `architecture/<slug>/03-candidate-shapes.md` comparing 3–4 distinct architectural approaches at the **topology/component level** (before locking in vendor-specific stacks).

## Hard Guardrails
1. **Mandatory "Boring Baseline":** Option A MUST be the simplest viable architecture (e.g., modular monolith, managed PaaS + single relational DB, batch over streaming) to establish a complexity floor.
2. **Structural Diversity:** Options B, C, and D must differ in fundamental architectural mechanics (e.g., data ownership, sync vs. async coordination, compute model, build vs. buy)—not three superficial variations of the same diagram.
3. **Weighted Scoring Tied to Stage 2:** Every option must be evaluated directly against the prioritized NFRs and team constraints in `02-nfr-register.md`.

## Workflow
1. **Generate 3–4 Candidate Shapes:** For each candidate, document:
   - Core Topology & Component Boundaries (ASCII/Mermaid diagram)
   - Data Flow & State Ownership
   - Primary Failure Modes & Blast Radius
   - Operational & Team Cognitive Load Impact
   - Reversibility / Exit Cost
2. **Build Weighted Comparison Matrix:** Score each candidate against the Stage 2 NFR priorities, highlighting *where each option breaks first* under growth or stress.
3. **Stateless Critique Pass:** Run an isolated check asking:
   > "Is Option A genuinely the simplest viable baseline? Are any candidates strawmen rigged to make one option win? Are Stage 2 hard constraints respected?"
4. **Select Shortlist:** Have the user select 1 primary shape (or 2 finalists) to carry into concrete stack research, then mark `STATUS: READY`.

## Handoff
Once `READY`, recommend invoking `arch-04-stack-research`.

```

---

#### Stage 4: `arch-04-stack-research/SKILL.md`

```markdown
---
name: arch-04-stack-research
description: Research, verify, and select concrete technology stacks for a chosen architectural shape using live primary-source evidence, operational risk analysis, and formal ADRs. Use after an architectural shape is shortlisted.
---

# Stage 4: Tech Stack Research & Decision Records

## Prerequisites
Read `01-problem-brief.md`, `02-nfr-register.md`, and `03-candidate-shapes.md` (`STATUS: READY`).

## Objective
Produce `architecture/<slug>/04-stack-dossier.md` and one or more `architecture/<slug>/adr-00X-<decision>.md` files ready for implementation planning or design-doc drafting (e.g., EGM or `implement-spec`).

## Hard Guardrails
1. **Zero Parametric Guessing:** Do NOT rely on training memory for current versions, licensing changes, managed service limits, or deprecations. Use web search / documentation tools to verify live facts and cite sources with dates.
2. **Total Cost of Ownership (TCO) Lens:** Evaluate every technology across *License/Infra Cost*, *Operational Burden (Day-2 ops, upgrades, observability)*, *Ecosystem/Community Health*, and *Team Ramp-Up/Hiring Risk*.
3. **Explicit Exit Strategy:** For high lock-in choices (databases, workflow engines, cloud-proprietary services), document migration complexity.

## Workflow
1. **Decompose Stack Slots:** Identify the concrete technology slots required by the shortlisted shape from Stage 3 (e.g., Primary Datastore, Async Broker, Compute Runtime, Auth, Observability).
2. **Research 2–3 Contenders per Critical Slot:**
   - Retrieve official docs, pricing/quota tiers, recent release notes, and known production caveats.
   - Map each contender against `02-nfr-register.md` limits (throughput, latency, compliance certifications).
3. **Run Devil's Advocate Failure Analysis:** For the leading stack combination, explicitly answer: *"What is the #1 way this stack fails in production 12 months from now for this specific team?"*
4. **Generate Dossier & ADRs:**
   - Write `04-stack-dossier.md` with comparison tables, verified limits, and cited sources.
   - Draft formal ADRs (`adr-001-*.md`) covering Context, Decision, Alternatives Considered, Consequences, and Reversal Triggers.
   - Run a final stateless verification pass checking that all claims in the ADRs trace back to verified sources and Stage 2 NFRs.

```

---

### 4. Key Artifact Templates (`references/`)

Keeping the templates lean ensures consistent output structure without bloating the `SKILL.md` context window:

#### `problem-brief-template.md` (Stage 1 Output)

```markdown
# Problem Brief: <Project Name>
**Status:** DRAFT | READY

## 1. Core Problem & Trigger
- **Problem Statement:**
- **Why Now / Business Trigger:**
- **Cost of Inaction:**

## 2. Domain Glossary (Ubiquitous Language)
| Term | Definition | Disambiguation / Not To Be Confused With |
| :--- | :--- | :--- |

## 3. Scope & Boundaries
- **In-Scope Capabilities:**
- **Explicit Non-Goals (Out of Scope):**
- **Actors & External Dependencies:**

## 4. Environment & Hard Constraints
- **Team & Skills Context:**
- **Existing Estate / Integration Mandate:**
- **Timeline / Budget Guardrails:**

## 5. Open Assumptions & Riskiest Unknowns
- [ ] Assumption 1...

```

#### `adr-template.md` (Stage 4 Output)

```markdown
# ADR-00X: <Decision Title>
**Status:** Proposed | Accepted
**Date:** YYYY-MM-DD
**Upstream References:** `01-problem-brief.md`, `02-nfr-register.md`, `03-candidate-shapes.md`

## Context & Driving NFRs
Which quantified NFRs or constraints force this decision?

## Decision
What concrete technology/pattern is chosen, and for which scope?

## Alternatives Considered
| Option | Strengths | Why Rejected (Tied to NFRs/Constraints) |
| :--- | :--- | :--- |

## Consequences & Day-2 Risks
- **Positive:**
- **Negative / Operational Tax:**
- **Lock-In & Reversal Trigger:** (What metric or condition would force us to revisit this?)

## Verified Evidence
- [Source Title](URL) — verified YYYY-MM-DD (key quota/version/license fact)

```

---

### 5. Handoff to Downstream Workflows (EGM / `mattpocock` Skills)

Once Stage 4 finishes, your `architecture/<slug>/` folder gives downstream implementation tools a clean, battle-tested foundation:

* **Into Google EGM:** Feed `01-problem-brief.md`, `02-nfr-register.md`, and the `adr-*.md` files directly into `egm-draft` so the Elephant starts with verified architectural decisions instead of brainstorming from scratch.
* **Into `mattpocock/skills`:** Pass the `Domain Glossary` into `domain-modeling` and the `adr-*.md` files into `write-a-prd` or `implement-spec` so code-level plans inherit real NFR targets and non-goals.
