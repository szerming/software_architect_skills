```markdown
# Handoff Summary: Front-Loaded Software Architecture Skill Pack

## 1. Concept Brief & Problem Statement

### Why Existing Agentic Workflows Fall Short
Current agentic engineering skill ecosystems and design-first methodologies bias heavily toward **converging on code or implementation specs** from an already-formed idea. They lack structured rigor for the high-ambiguity **"front part" of software architecture** (problem maturation, constraint discovery, pattern comparison, and grounded stack selection):

* **`mattpocock/skills`:** Strong on ubiquitous language (`domain-modeling`), assumption interrogation (`grill-me`), and primary-source capture (`research`), but heavily oriented around existing repositories and implementation plans rather than greenfield/upstream architectural discovery.
* **Google Elephant-Goldfish Model (EGM):** Strong on preserving design context (`Elephant`) while using stateless adversarial checks (`Goldfish`) to prevent context rot, but shifts quickly toward concrete file/data-structure specs rather than divergent-to-convergent architectural framing.

### Objective
Build a modular, `SKILL.md`-compatible skill pack (`arch-frontload-pack`) that guides an agent and architect through **four gated, artifact-driven stages** before any implementation spec or code planning begins, then hands off cleanly to downstream tools (EGM, `implement-spec`, PRDs).

---

## 2. Proposed Architecture: 4-Stage Skill Pack (`arch-frontload-pack`)

### Directory & Artifact Contract
Each stage runs as a discrete skill that reads the upstream artifact (`STATUS: READY`) and writes its own versioned Markdown deliverable into `architecture/<slug>/`:

```text
arch-frontload-pack/
├── arch-01-concept-maturation/
│   ├── SKILL.md
│   └── references/problem-brief-template.md      # -> outputs 01-problem-brief.md
├── arch-02-nfr-constraints/
│   ├── SKILL.md
│   └── references/nfr-register-template.md       # -> outputs 02-nfr-register.md
├── arch-03-candidate-shapes/
│   ├── SKILL.md
│   └── references/shape-matrix-template.md       # -> outputs 03-candidate-shapes.md
├── arch-04-stack-research/
│   ├── SKILL.md
│   └── references/
│       ├── stack-dossier-template.md             # -> outputs 04-stack-dossier.md
│       └── adr-template.md                       # -> outputs adr-00X-<decision>.md
└── workspace-convention.md                       # Shared stage gates & stateless review rules

```

### Stage-by-Stage Summary

| Stage | Skill Name | Core Job | Key Guardrails | Output Artifact |
| --- | --- | --- | --- | --- |
| **1. Concept & Problem Maturation** | `arch-01-concept-maturation` | Separate problem/outcomes from premature solutions; establish ubiquitous language and scope boundaries. | **No tech/pattern naming**; max 3–4 high-leverage questions per turn; requires ≥3 explicit non-goals. | `01-problem-brief.md` |
| **2. Requirements & NFR Elicitation** | `arch-02-nfr-constraints` | Convert vague quality goals into quantified metrics, hard constraints, and ranked trade-offs. | **Ban weasel words** ("fast", "scalable"); force trade-off pairs; separate hard constraints from targets. | `02-nfr-register.md` |
| **3. Candidate Shape Exploration** | `arch-03-candidate-shapes` | Compare 3–4 structurally distinct architectural topologies weighted against Stage 2 NFRs. | **Mandatory "boring baseline" (Option A)**; genuine structural diversity; identify where each option breaks first. | `03-candidate-shapes.md` |
| **4. Tech Stack Research & ADRs** | `arch-04-stack-research` | Evaluate 2–3 concrete technologies per stack slot using live verification, TCO, and failure analysis. | **Zero parametric guessing** (live docs/search with dates); Day-2 ops & lock-in analysis; "12-month failure" critique. | `04-stack-dossier.md` + `adr-00X-*.md` |

---

## 3. Core Design Mechanics to Enforce in Implementation

1. **Strict Stage Gates:** Every skill checks that the prior stage's artifact exists and has `STATUS: READY` before proceeding.
2. **Anti-Premature-Convergence:** Frameworks, vendors, databases, and topologies (e.g., microservices, event-driven) are banned during Stages 1–2 unless logged as pre-existing brownfield constraints.
3. **Stateless Adversarial Review ("Goldfish Pass"):** At the end of Stages 2, 3, and 4, trigger an isolated sub-agent/critique pass reading *only* the generated artifacts (no conversation history) to audit for untestable NFRs, strawman options, or unverified claims before marking `READY`.
4. **Live Grounding (Stage 4):** Require web/MCP doc lookups with verification dates for current versions, licensing, quotas, and deprecations.
5. **Downstream Handoff:**
* Feed `01-problem-brief.md`, `02-nfr-register.md`, and `adr-00X-*.md` into **EGM (`egm-draft`)** for implementation design.
* Feed the `Domain Glossary` and `adr-00X-*.md` into **`mattpocock` skills** (`domain-modeling`, `write-a-prd`, `implement-spec`).



---

## 4. Next Implementation Tasks for the Agentic Harness

1. **Scaffold the `arch-frontload-pack/` directory** with the four `SKILL.md` files and `workspace-convention.md`.
2. **Author the remaining reference templates** (`nfr-register-template.md`, `shape-matrix-template.md`, `stack-dossier-template.md`) alongside `problem-brief-template.md` and `adr-template.md`.
3. **Define explicit stateless critique prompts & pass/fail rubrics** for the end-of-stage review gates in Stages 2, 3, and 4.
4. **Validate via dry run** on 2–3 benchmark scenarios (e.g., greenfield B2B data system, legacy workflow modernization, cost-constrained high-throughput service) and score against: *Anti-Premature-Convergence, Trade-Off Accounting, Live Grounding, Artifact Continuity, and Pacing*.



