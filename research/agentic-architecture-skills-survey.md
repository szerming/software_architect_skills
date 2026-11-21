# Agentic Skills for the Front End of Software Architecture

**A survey and gap analysis of skill packs, methods, and tooling for concept maturation, requirements, option shaping, and technology selection**

Status: Final, research cut-off 2026-11-21
Date: 2026-11-21
Scope: agentic skill ecosystems (SKILL.md-style packs, spec-driven frameworks, review swarms) plus the established architecture methods worth encoding into them.

*How to read this: §1–§5 are the two systems you already know and what they lack; §6–§7 are the wider landscape and the established methods; §8–§11 are the gap synthesis and the concrete pack design.*

---

## 1. Executive summary

The market for "agentic engineering skills" is now deep on the **back half** of the lifecycle: turn a known change into tests, a spec, tickets, code, a review. It is thin on the **front half**: take a vague, high-stakes, under-specified problem and produce a defensible architectural direction before committing to a spec.

Two systems the reader already knows frame the state of the art:

- **`mattpocock/skills`** is a composable set of small disciplines. It is strongest at *alignment* (`grilling`), *shared language* (`domain-modeling`), *evidence gathering* (`research`), *pull-based interviewing* (`to-questionnaire`), and *long-horizon route-finding* (`wayfinder`). It assumes a working directory and an existing codebase, and its design vocabulary (`codebase-design`) is explicitly about module interfaces, not system topology.
- **Google's Elephant-Goldfish Model (EGM)** is the strongest *process* for producing a reviewed design document. The Elephant holds context and drafts; stateless Goldfish reviewers attack the artifact from parallel lenses; the human owns the trade-offs. It has artifact-first delivery, anti-sycophancy rules, readiness gates, a Heilmeier standard, and a mandatory-alternatives rule. But its unit of work is a **feature in a project**, and its review lenses audit the *document*, not the *decision*.

Neither is a front-end architecture system. Both are **document-production systems**. What front-end architecture actually needs is a **decision-under-uncertainty system**: stakeholders and concerns → measurable quality attributes → structurally distinct candidate architectures → evidence-grounded technology options → an explicit decision with rejected alternatives, residual risks, and revisit triggers.

The practical conclusion is **compose, don't rebuild**. Keep `grilling` for alignment, EGM's Goldfish for adversarial review, and a spec-driven tool for downstream execution. Build only the missing middle: a small number of artifact-contract skills for NFR registers, candidate-shape matrices, evidence-graded stack dossiers, and decision records with kill criteria. The `arch-frontload-pack` sketch in `brief.md` is directionally right but needs four additions before it is "there": a stakeholder/concern register, an uncertainty register, a divergence protocol that separates option generation from option selection, and an evidence ledger with verification dates and provenance grades.

Two cautions up front:

1. **More stages do not equal more rigour.** Four gated documents can become four ways to launder a decision the architect already made. The gates must test *reasoning quality* (are the NFRs measurable? is the boring option real? is the vendor claim verifiable today?), not document completeness.
2. **The scarce resource is the human's judgement, not the agent's prose.** A good pack spends the architect's attention on the handful of decisions that are expensive to reverse, and automates the rest.

---

## 2. A capability model for the front end

To compare systems fairly, score them against what front-end architecture actually has to accomplish. The following eight capabilities are drawn from the established methods reviewed in §7 — ISO/IEC/IEEE 42010, the SEI's Architecture Tradeoff Analysis Method (ATAM), Quality Attribute Workshop (QAW), and Attribute-Driven Design (ADD), arc42, ISO/IEC 25010, and architecture decision record (ADR) practice — and are used as the matrix columns throughout this report.

| ID | Capability | What "good" looks like | Typical failure |
| --- | --- | --- | --- |
| **F1** | **Frame the problem** | Outcomes separated from solutions; stakeholders and their concerns named; explicit non-goals and scope boundary; ubiquitous language | Jumping to a named technology or pattern in the first sentence |
| **F2** | **Make quality goals measurable** | Quality-attribute scenarios with stimulus, response, and a numeric response measure; hard constraints separated from targets; ranked drivers | "Fast", "scalable", "secure", "high availability" with no number |
| **F3** | **Generate distinct options** | 3–4 structurally different topologies, including a boring baseline; options differ in structure, not branding | Three variants of the same architecture, or a strawman baseline |
| **F4** | **Evaluate trade-offs** | Each option scored against the same drivers; sensitivity and "where it breaks first"; no free lunches claimed | A feature checklist, or a weighted score with invented weights |
| **F5** | **Ground technology claims** | Live docs/registry data with verification dates; version, licence, quota, EOL, security, TCO, lock-in, exit path | Parametric guesses presented as facts |
| **F6** | **Decide and record** | ADR with context, decision, rejected options and why, consequences, and a revisit trigger | A decision log with no rejected options and no expiry |
| **F7** | **Retire uncertainty** | Separates fact / assumption / guess; names the spike, benchmark, prototype, or RFI that would settle each open question; kill criteria | Confident prose over unresolved unknowns |
| **F8** | **Keep the process honest** | Stage gates on artifact state; fresh-context adversarial review; anti-sycophancy; context pacing; human owns trade-offs | Same-context self-review; agent agrees with the architect; context rot |

Two cross-cutting requirements sit underneath all eight: **artifact continuity** (each stage reads a stable upstream artifact and writes a versioned one) and **provenance** (every non-obvious claim is traceable to a source or explicitly marked as an assumption).

---

## 3. System 1 — `mattpocock/skills`

### 3.1 What it is, mechanically

The installed set (verified 2026-11-21, `~/.agents/skills`, source `mattpocock/skills`) is deliberately small and composable. Skills split on **who can invoke them**: user-invoked skills orchestrate; model-invoked skills hold reusable discipline. The README states the philosophy directly: approaches like GSD, BMAD, and Spec-Kit "try to help by owning the process" and thereby "take away your control"; these skills are meant to be small, adaptable, and composable.

The relevant front-end primitives:

| Skill | Mechanism worth stealing | Where it stops |
| --- | --- | --- |
| `grilling` | Treats an idea as a **design tree**; asks the whole current **frontier** of independent questions in one round; every question carries a recommended answer; "facts are your job, decisions are the user's"; dispatch sub-agents for facts | Optimises for convergence. A recommended answer per question anchors the user toward the agent's frame; there is no divergent mode |
| `grill-with-docs` | `grilling` + `domain-modeling`, so terminology and ADRs accrete inline | Same convergence bias; ADRs are project/domain decisions, not front-end selection records |
| `domain-modeling` | Actively challenges terms, invents edge cases, writes `GLOSSARY.md` and ADRs the moment they crystallise; supports multi-context `GLOSSARY-MAP.md` | Codebase/domain language, not stakeholder concerns or quality attributes |
| `research` | Background agent, primary sources only, one cited Markdown file, follow every claim to the source that owns it | Generic; no verification-date discipline, no technology-specific evidence schema, no "assumption vs fact" grading |
| `to-questionnaire` | Recognises the architect often lacks the knowledge; grills the *send* (who, what you need back) and produces an async questionnaire targeting the recipient's knowledge gap | One-off document; not wired into a decision register |
| `wayfinder` | The closest thing to front-end discovery: a **map** of decision tickets, native blocking edges, a **frontier**, and an explicit **fog of war** ("Not yet specified" vs "Out of scope"); research/prototype/grilling/task ticket types; one ticket per session | Issue-tracker-shaped and domain-agnostic; no architecture lenses (stakeholders, NFRs, options, vendors). Assumes the destination is nameable at the start |
| `prototype` | Cheap throwaway artifact to answer a design question; one HTML file for state/logic, or several radically different UI variations | Not framed as uncertainty retirement; no link to a decision's kill criteria |
| `codebase-design` | Deep-module vocabulary: module, interface, depth, seam, adapter, leverage, locality | Explicitly about code structure. Its own glossary forbids "service", "component", "boundary" — so it cannot describe system topology without violating its vocabulary |
| `to-spec` / `to-tickets` / `implement*` | Clean handoff from conversation to spec to tracer-bullet tickets to parallel implementation | Downstream of architecture; assumes the what is settled |
| `handoff` | Compact a conversation into a document for a fresh session, with "suggested skills" | Context management, not architecture |

### 3.2 What it does well

- **Alignment is treated as the hard problem.** The grilling primitive is the best general-purpose interview mechanic in the ecosystem: breadth-first frontier rounds, explicit recommendations, and a hard rule that the agent finds facts while the human makes decisions.
- **Composability over ownership.** Small skills that can be mixed, forked, and adapted, with a router (`ask-matt`) instead of a monolith.
- **Pull-based knowledge.** `to-questionnaire` is an unusually mature idea: when the architect cannot answer, the correct move is often to extract knowledge from a named human, not to invent an answer.
- **Long-horizon planning.** `wayfinder`'s frontier/fog/out-of-scope model is a genuinely good fit for multi-session architecture work, and its HITL/AFK ticket split maps well onto "decisions only the architect can make" versus "facts the agent can fetch".

### 3.3 Why it is "not quite there" for front-end architecture

1. **It is repo-shaped.** The main flow starts at `grill-with-docs` "whenever you are working in a working directory" and proceeds to `to-spec`/`to-tickets`. Greenfield work with no repo, no glossary, and no stakeholders has no entry point.
2. **Convergence is baked into the interview.** Every question arrives with a recommended answer. That is efficient for a known change, but front-end architecture needs a phase that deliberately widens the option space before narrowing it. There is no equivalent of "give me four structurally different ways to solve this, and do not recommend one yet."
3. **No quality-attribute model.** There is no NFR register, no quality-attribute scenario, no constraint-vs-target distinction, and no trades against ranked drivers.
4. **No system-topology vocabulary.** `codebase-design` is strongly opinionated toward deep modules and seams; it explicitly avoids service/component/boundary language. It cannot compare monolith vs modular monolith vs event-driven vs service-based topologies.
5. **Research is generic.** `research` produces a cited note, but nothing forces the note to answer a technology-selection question with version, licence, quota, EOL, and exit-path evidence dated to the day.
6. **Review is absent.** `code-review` reviews a diff; there is no fresh-context review of a design or a decision before commitment.
7. **Context strategy contradicts long engagements.** The README recommends keeping steps 1–3 in one unbroken context window. For a multi-week architecture effort that is exactly the context-rot failure EGM was built to avoid.

---

## 4. System 2 — Google's Elephant-Goldfish Model (EGM)

### 4.1 What it is, mechanically

Installed at `~/.config/opencode/egm` (bundle and plugin metadata verified 2026-11-21; upstream `google/elephant-goldfish-model`, Apache-2.0, "not an officially supported Google product").

The model splits cognition into two roles:

- **Elephant** — the persistent primary context. Holds project knowledge, asks clarifying questions, drafts the artifact, and owns resolution of review findings.
- **Goldfish** — stateless sub-agents spawned in fresh context with no conversation history. They read only the document plus referenced sources, so they cannot inherit the author's assumptions.

The front-end-relevant skills:

| Skill | Mechanism | Limits |
| --- | --- | --- |
| `egm-brainstorm` | Multi-turn open-ended problem drilling; **forbids** structured multiple-choice during open-ended exploration; a readiness checkpoint before any review; parallel Goldfish lenses; writes `concepts_brief.md` with Overview / Analysis / Goals vs Non-Goals / Alternatives Weighed / Key Decisions | Feature-scoped. The brief is a concept note, not a system architecture. It has no stakeholder register, no measurable NFRs, no candidate topologies, and no technology evidence |
| `egm-draft` | Section-by-section design document construction, pausing for feedback after each section; ingests `concepts_brief.md` as priority intake | Produces a design doc for a chosen direction; does not evaluate whether the direction was chosen well |
| `egm-review` | Five-phase Goldfish protocol: initial zoom-out, comprehension, design critique, intermediate zoom-out, implementation readiness | Reviews the document. Lenses test clarity, fit, simplicity, and implementability — not decision calibration |
| `egm-review-loop` | Configurable reviewer/standard mapping, re-parses target line ranges each iteration, supports arbitrary documents | Generic review engine; the caller must supply architecture-specific standards |
| `egm-resolve` | Elephant ingests flat deficiency reports, categorises each finding (including CONTEST), negotiates fixes | Resolution quality depends on the standards the reviewers were given |
| `egm-lite` | Lightweight 5-step protocol for small changes | Not for large multi-component features |
| `egm-bootstrap` / `egm-drift-report` | Documentation contracts for existing codebases; compare checked-in docs to code | Brownfield maintenance, not greenfield discovery |

Two details matter more than the skill list:

- **Document standards are explicit and auditable.** The bundle ships standards for feature specs (including a mandatory-alternatives rule), Heilmeier Catechism, zoom-out/YAGNI, implementation readiness, and re-implementation. Reviewers are mapped to standards, so "review" means "check against a named quality bar", not "give an opinion".
- **Anti-sycophancy is a first-class constraint.** The skills ban glazing, ban validating adjectives, require critique-first, require counter-arguments, and require the agent to earn agreement. This is the right cultural prior for architecture review.

The Goldfish personas are also instructive. `egm-design` is a hostile architecture critic (scalability, infrastructure economics, unmitigated risk); `egm-zoom-out` is a YAGNI/simplicity sceptic; `egm-comprehension` is a naive reader; `egm-codebase-details` checks claims against the code; `egm-implementation-readiness` is the engineer who must build it; `egm-inventive-catalyst` applies TRIZ to find false compromises and requires every recommended pattern to declare its secondary trade-offs; `egm-structural` and `egm-style` enforce document form.

### 4.2 What it does well

- **The Elephant/Goldfish split is the single best idea in the ecosystem for design review.** Context rot is real; a reviewer that cannot see the conversation cannot be captured by it.
- **Artifact-first delivery.** Large content goes to a file, not the chat pane, which keeps the artifact reviewable and gives the next stage a stable input.
- **Explicit gates and standards.** Readiness checkpoints and named standards make "done" checkable.
- **Anti-sycophancy as policy.** Rare and valuable.
- **Parallel, specialised lenses.** Breadth without sequential bias, and the TRIZ lens is a genuine divergence tool rather than a checklist.
- **Heilmeier.** The catechism (objective, state of the art, new approach, impact, risks, cost, timeline, exams) is a strong concept-maturation frame already encoded as a standard.

### 4.3 Why it is "not quite there" for front-end architecture

1. **Feature-scoped, not system-scoped.** The unit is "add webhook delivery to this project." There is no mode for "we are building a new B2B data platform; what should it be?"
2. **The brief's "Alternatives Weighed" is a residue, not a method.** It records options rejected during ideation, with reasons. That is not the same as generating structurally distinct topologies and evaluating them against ranked drivers. The feature-spec standard's mandatory-alternatives rule correctly demands alternatives, but does not demand *structural diversity* or a non-strawman baseline.
3. **No measurable NFRs.** The brainstorm lenses ask about QPS, quota, budget, and observability, and the feature-spec standard asks for risks and limits. But nothing produces a quality-attribute scenario with a numeric response measure, or separates hard constraints from targets. NFRs remain prose.
4. **No technology grounding.** There is no requirement to verify a version, licence, quota, EOL date, or security posture against a live source, and no evidence ledger. An EGM draft can be internally consistent and factually stale.
5. **Review lenses audit documents, not decisions.** `egm-design` will attack a design's scalability, but no lens asks "is the boring option real?", "are the weights in this matrix justified?", "what would change our mind?", or "who bears this cost?" The `implementation-readiness` lens actively pushes toward concreteness, which is the wrong pressure at the front end.
6. **No uncertainty accounting.** There is no fact/assumption/guess separation, no spike or benchmark ticket, and no revisit trigger on a decision. Confident prose is the default.
7. **The gates are section gates.** "Approve the draft" is a document gate. It is not "the drivers are measurable and the options are structurally distinct" gate.
8. **Brownfield assumptions leak in.** `egm-codebase-details`, `egm-bootstrap`, and `egm-drift-report` assume a codebase. Greenfield concept work has nothing to check against except reality and the market.

---

## 5. Side-by-side against the capability model

| Capability | `mattpocock/skills` | EGM | Verdict |
| --- | --- | --- | --- |
| **F1 Frame the problem** | Strong via `grilling` + `domain-modeling`; weak on stakeholders/concerns | Strong via `egm-brainstorm` open-ended drilling + Heilmeier standard; feature-scoped | **EGM** for problem drilling; both miss stakeholders-as-concerns |
| **F2 Measurable NFRs** | Absent | Implicit in lenses; no scenario register | **Neither — build** |
| **F3 Distinct options** | Absent (convergent interview) | Alternatives recorded, not generated; TRIZ lens helps | **Neither — build** |
| **F4 Trade-off evaluation** | Absent | Design critique + TRIZ declare secondary trade-offs; no common rubric | **Partial — build** |
| **F5 Grounded tech claims** | Generic `research`, primary-source discipline | No live-grounding requirement | **mattpocock research is the seed; build the schema** |
| **F6 Decision record** | ADRs via `domain-modeling`, one-way/two-way door vocabulary in `pr` | Alternatives rule; no revisit trigger | **Partial — extend** |
| **F7 Retire uncertainty** | `prototype`, `research`, `wayfinder` tickets | None | **mattpocock primitives; no architecture wiring** |
| **F8 Honest process** | Context hygiene advice; no design review | Best-in-class: stateless Goldfish, standards, anti-sycophancy, gates | **EGM** |
| **Artifact continuity** | Files and handoffs; no status contract | Artifact-first, named files, section gates | **EGM** |

The pattern is clear: **mattpocock wins on elicitation and uncertainty primitives; EGM wins on process integrity and review; neither covers the architectural middle.**

---

## 6. The broader landscape

All URLs in this section were verified on 2026-11-21. Install counts come from the public skills.sh API and are a demand signal, not a quality signal.

### 6.1 The standard, and the official surface

The `SKILL.md` format is now a vendor-neutral standard: a folder with `SKILL.md` (YAML frontmatter plus Markdown) and optional `scripts/`, `references/`, and `assets/`, using progressive disclosure ([spec](https://agentskills.io/specification), [repo](https://github.com/agentskills/agentskills)). Anthropic donated the name, logo, GitHub org, and domain to the **Agentic AI Foundation** under the Linux Foundation on 2026-10-22 ([announcement](https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation)). The standard defines packaging, not quality.

`anthropics/skills` (19 skills across documents, creative/design, MCP building, web testing) has **no architecture, requirements, ADR, or stack-selection skill**. The nearest official material is easy to miss, because it lives in a different repo: `anthropics/knowledge-work-plugins/engineering/skills` contains an `architecture` skill that creates/evaluates an ADR with Options A/B and a dimension table (complexity, cost, scalability, team familiarity), and a `system-design` skill that runs requirements → high-level design → deep dive → scale/reliability → trade-offs. Both are **templates plus generic checklists**: no gates, no mandatory divergent options, no NFR quantification, no live lookups.

One operational caveat from the docs: enabled Claude Code plugins put every auto-invocable skill and agent description into context every turn, even when unused ([plugins docs](https://code.claude.com/docs/en/plugins)). A large pack therefore has a standing context cost, which argues for a small pack with a router skill rather than a dozen always-on stages.

### 6.2 Spec-driven frameworks: strong at the front door, thin in the middle

These are the closest mainstream analogues. The column codes are the stage codes from the raw research (S1 concept, S2 NFRs, S3 candidate architecture, S4 stack selection), and map to F1–F5 in §2.

| Project | Front-end mechanism | S1 | S2 | S3 | S4 |
| --- | --- | --- | --- | --- | --- |
| **BMAD-METHOD** ([repo](https://github.com/bmad-code-org/BMAD-METHOD)) | `bmad-architecture`: architecture spine, stable `AD-n` decisions, append-only memlog, coaching/fast paths, deterministic `lint_spine.py` plus rubric reviewer gate | Good | Good | Good | Partial |
| **GitHub Spec Kit** ([repo](https://github.com/github/spec-kit)) | `assess` extension: intake → research → problem → concept → decision, ending `go / needs-clarification / kill`; `shape` produces 2–3 concept-level options with appetite and trade-offs | Good | Partial | Partial | Partial |
| **Kiro** ([docs](https://kiro.dev/docs/specs/)) | Requirements-first or design-first; requirements.md → design.md → tasks.md; "Analyze Requirements" catches ambiguity | Partial | Partial | Partial | Weak |
| **OpenSpec** ([repo](https://github.com/Fission-AI/OpenSpec)) | `explore → propose → apply → archive`; SHALL/WHEN/THEN specs; design.md is feature-level | Good | Weak | Weak | None |
| **obra/superpowers** ([repo](https://github.com/obra/superpowers)) | `brainstorming`: one open question at a time, goals/non-goals/anti-goals, prior art, approaches before the design doc | Strong | Weak | Weak | None |
| **agent-os** ([repo](https://github.com/buildermethods/agent-os)) | Standards discovery and deployment; "shape spec" | Weak | Weak | None | None |
| **Tessl** ([docs](https://docs.tessl.io/)) | Registry, governance, evals, observability | None | None | None | None |

Three mechanisms are worth stealing outright:

- **BMAD's architecture spine.** Only invariants that keep independently built units consistent belong in the spine: paradigm, boundaries and dependencies, state mutation, data ownership. A call earns a place only if two downstream units could choose incompatibly, the call is non-obvious, and it is a real trade-off. Everything else is "seed" owned by code. Decisions become stable `AD-n` entries with `Binds` / `Prevents` / `Rule`, and an append-only `.memlog.md` records decisions, constraints, versions, assumptions, questions, and events. This is the best available model for *minimum sufficient architecture*: it fights the tendency of front-end documents to balloon.
- **Spec Kit's `assess` funnel.** Five commands produce `intake.md`, `research.md`, `problem.md`, `concept.md`, and `decision.md`, ending in `go`, `needs-clarification`, or **`kill`**. Treating "kill the idea" as a successful outcome is a mature design choice that EGM and mattpocock both lack.
- **BMAD's explicit web check.** "Verify any named technology's current version and fit on the web before binding it", plus a greenfield preference for a well-known starter. It is only an instruction — not a wired tool or a citation schema — but it is the right instinct.

What none of them do: produce a **quantified NFR register**, mandate **structurally distinct topologies** including a boring baseline, or produce a **dated, per-claim stack dossier**. Kiro's design.md has architecture components and data flow but no candidate matrix; Spec Kit's `plan.md` has a Technical Context table with `NEEDS CLARIFICATION` and freeform "Alternatives considered", not a repeatable live-data procedure.

### 6.3 Architecture-specific skills: real mechanisms, mostly brownfield

GitHub code search for `filename:SKILL.md` plus architecture terms returns a large low-quality long tail. These are the ones with verified mechanisms:

| Skill | Mechanism | S1 | S2 | S3 | S4 |
| --- | --- | --- | --- | --- | --- |
| [gauravs19/enterprise-architecture-skill](https://github.com/gauravs19/enterprise-architecture-skill) | C4/Structurizr, ArchiMate, TOGAF, arc42 + MADR; ISO/IEC 25010 review rubric with severity/evidence/remediation; `ea_lint.py`; baseline vs with-skill fixtures | Weak | Partial | Partial | Weak |
| [owainlewis/blueprint](https://github.com/owainlewis/blueprint) | `REQUIREMENTS.md` (`REQ-n`) then `ARCHITECTURE.md` (`INV-n`); asks each missing product decision with a recommendation; labels assumptions; never invents workload numbers; stops before tasks | Good | Partial | Partial | Weak |
| [nicehills/skills `system-design`](https://github.com/ninehills/skills/blob/main/system-design/SKILL.md) | Four-step process, back-of-envelope estimation, building blocks, 0–10 score | Partial | Partial | Partial | None |
| [AgentiveStack/skills](https://github.com/AgentiveStack/skills) | `architect` spawns 3+ parallel sub-agents told to produce *radically different* interfaces, compares, records an ADR | Weak | Weak | Partial (code) | None |
| [alirezarezvani `tech-stack-evaluator`](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/tech-stack-evaluator) | Weighted comparison, multi-year TCO scripts from JSON, ecosystem/security/migration analyzers, expected-output fixtures | None | Partial | None | Partial |
| [ersinkoc/project-architect](https://github.com/ersinkoc/project-architect) | Five documents plus a portable `PROMPT.md`; elicitation guide; **static** `tech-stacks.md` and `design-patterns.md` | Partial | Weak | Weak | Weak |

Two lessons:

- **AgentiveStack proves the divergence pattern works**, even though it applies it at module altitude on an existing codebase: parallel isolated sub-agents, each instructed to produce a radically different interface, then compare and record an ADR. That is the mechanism a candidate-shape stage should use.
- **`tech-stack-evaluator` is the cautionary tale.** It ships a weighted comparator and a multi-year TCO calculator, and it looks data-driven. But its `ecosystem_analyzer.py` **fetches nothing**; the constructor takes metrics supplied by the caller. The math is deterministic; the inputs are whatever the model invented. This is exactly the failure mode a "zero parametric guessing" rule is meant to prevent, and it shows why a rule alone is insufficient: you need a schema and a validator that fail closed.

### 6.4 Grounding tools: each answers one question, none answers the real one

| Tool | Question it answers | Limit |
| --- | --- | --- |
| [Context7](https://github.com/upstash/context7) | Current version-specific API and usage for library X | Docs only; no licence, cost, roadmap, staffing, security, or fitness; index coverage can mismatch |
| [Exa MCP](https://docs.exa.ai/reference/exa-mcp) | Prior art, vendor docs, postmortems, benchmarks via web/code search and fetch | Relevance and freshness vary; citations must be opened and checked |
| Deep Research (OpenAI, Gemini, Claude) | Multi-source landscape scan and vendor comparison | Long-running, non-deterministic, weak provenance unless prompted, no artifact schema; can synthesise from SEO content |
| [deps.dev API](https://docs.deps.dev/api/v3/) | Versions, licences, dependency graph, lockfile resolution across major ecosystems | OSS only; no private packages; no runtime cost, support, or team fit |
| [endoflife.date API](https://endoflife.date/docs/api) | Release, LTS, EOL, and support dates; latest patch | Community-maintained; coverage uneven; policy dates can lag vendors |
| [OpenSSF Scorecard](https://github.com/ossf/scorecard) | Supply-chain and security posture of an OSS dependency | Project practices ≠ product security; GitHub-centric; low score means investigate, not reject |
| npm / PyPI registries | Current version, declared licence, popularity trend | Popularity ≠ fitness; licence metadata is often missing (PyPI frequently `null` or classifier-only) |
| [ThoughtWorks Radar](https://www.thoughtworks.com/radar) (Vol. 35, Nov 2026) | Adopt / Trial / Assess / Hold and industry maturity | Opinionated consultancy view, quarterly, not project-specific, no machine-readable API contract |
| Vendor docs MCP (MS Learn, AWS Knowledge) | Authoritative limits, quotas, regions, deprecations | Single-vendor; no cross-vendor comparison; docs ≠ cost or fit |

Two hygiene notes from verification: Snyk Advisor is no longer a safe target (`snyk.io/advisor/` returns a 301 to `security.snyk.io`; use the vulnerability DB/API instead), and registry popularity can be bot-driven.

**No single tool answers the actual question**: "Given this team, these NFRs, this budget, and a three-year horizon, which stack minimises regret?" The skill has to define the dossier schema and force a dated citation for every load-bearing claim across registry, EOL, licence, security, docs, and radar data. Grounding is a **composition** problem, not a lookup problem.

### 6.5 What the research literature says

The evidence base is young but consistent on one point: **LLMs are more reliable as architecture reviewers and documenters than as architecture generators.**

| Year | Paper | Finding |
| --- | --- | --- |
| 2025 | [Assessing LLMs for Front-end Software Architecture Knowledge](https://arxiv.org/abs/2502.19518) | Stronger on evaluate/create, weaker on precise recall of architectural detail. Do not trust parametric architecture facts |
| 2026 | [ArchBench](https://arxiv.org/abs/2603.17833) | First unified benchmark for architecture tasks with trajectory logging; existing benchmarks over-target implementation correctness |
| 2026 | [SAKE](https://arxiv.org/abs/2606.29520) | 2,154 expert MCQs, 11 models: high overall accuracy but marked gaps in practice-central categories |
| 2025 | [Software Architecture Meets LLMs: SLR](https://arxiv.org/abs/2505.16697) | 18 articles on decision classification, pattern detection, design generation; conformance checking and cloud-native architecture underexplored |
| 2025 | [LLM-assisted Attribute-Driven Design](https://arxiv.org/abs/2506.22688) | ADD plus architect persona plus iteration plan produced designs aligned with proven solutions but only **partially satisfying architectural drivers** |
| 2025 | [ATAM scenarios with LLMs](https://arxiv.org/abs/2506.00150) | Copilot analysed quality-attribute scenarios better than students on risks, sensitivity, and trade-offs. Small educational sample |
| 2026 | [Context Matters: Automated ADR Generation](https://arxiv.org/abs/2604.03826) | 750 repos: context-aware prompting improves ADR fidelity; a 3–5 prior-ADR recency window is usually best |
| 2025 | [Rethinking Technology Stack Selection with AI Coding Proficiency](https://arxiv.org/abs/2509.11132) | 170 libraries, 6 LLMs: similar libraries show **up to 84% difference** in generated-code quality |

The last row is strategically important and under-used. In an agentic delivery model, **"can the coding agent use this technology well?" is a legitimate, measurable selection criterion** alongside team familiarity, licence, and TCO. A stack dossier that omits it is answering a pre-2024 question.

There is no published evaluation of an end-to-end `SKILL.md` pack for front-end architecture. Claims in this space are demos and install counts.

## 7. Established methods worth encoding

The agentic ecosystem is reinventing a subset of architecture practice badly. The methods below already contain the checkable mechanics a pack needs. The goal is not to teach TOGAF to an agent; it is to lift the specific gates and templates that make a decision auditable.

### 7.1 Description: ISO/IEC/IEEE 42010 and arc42

**ISO/IEC/IEEE 42010** is the strongest available contract for the *shape* of an architecture description, and it is almost entirely absent from agentic packs ([ISO](https://www.iso.org/standard/74393.html), [community site](http://www.iso-architecture.org/42010/cm/)). Its model is `stakeholder → concern → viewpoint → view → model → correspondence → rationale`. The normative mechanics that translate directly into gates:

- Identify the system of interest and its fundamental stakeholders: users, operators, acquirers, owners, suppliers, developers, builders, maintainers.
- Identify fundamental concerns and **associate each with the stakeholders who hold it**: purpose, suitability, feasibility of construction and deployment, lifecycle risk, maintainability and evolvability.
- Include every viewpoint used; **each concern must be framed by at least one viewpoint**.
- Include **exactly one view per viewpoint**; each view addresses all framed concerns, covers the whole system, and records known issues.
- Record **rationale for each viewpoint and key decision**: ID, statement, linked concerns, owner, affected elements, constraints and assumptions, alternatives and consequences, timestamps, citations.

The useful discipline here is **coverage testing, not diagramming**. The common failure is "viewpoint theatre": diagrams first, concerns retrofitted. A front-end pack can adopt the register (stakeholders, concerns, owners) without adopting the full 42010 document apparatus.

**arc42** is the pragmatic 12-section template ([overview](https://arc42.org/overview), [docs](https://docs.arc42.org/)): goals and constraints; context and scope; solution strategy; building block view; runtime view; deployment view; crosscutting concepts; decisions; quality requirements; risks and debt; glossary. Its most useful checkable rules are concrete: at most **3–5 quality goals, each with a scenario**; a mandatory Level-1 building-block view; every black box has a responsibility and an interface; the runtime view covers the top quality scenarios and at least one failure path; every block maps to infrastructure; every decision records alternatives and consequences. The common failure is mechanically filling all twelve sections, which produces a document nobody reads. A pack should borrow the **scenario-per-goal** rule, not the section count.

### 7.2 Evaluation: ATAM, QAW, ADD, CBAM

**ATAM** is a risk-identification method, not a precision predictor ([SEI collection](https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/)). Its transferable mechanics:

- A **utility tree**: utility → quality attributes → sub-factors → leaf scenarios, each leaf ranked `(importance, risk)` as H/M/L. Decision-makers build it top-down; stakeholder brainstorming validates it bottom-up.
- Precise vocabulary for findings: a **risk** is a problematic or unmade decision plus the affected response and rationale; a **non-risk** is a good decision resting on assumptions; a **sensitivity point** is a parameter correlated with a response (encryption → confidentiality); a **trade-off point** is a sensitivity that moves more than one attribute in different directions (encryption ↑ security, ↓ performance); a **risk theme** is a synthesis that threatens a business driver.

This vocabulary is exactly what is missing when an agent writes "there are trade-offs". Requiring each option to name its sensitivity points, trade-off points, risks, and non-risks turns vague prose into an auditable analysis.

**QAW** is the pre-architecture workshop that produces the drivers ATAM assumes ([SEI collection](https://www.sei.cmu.edu/library/quality-attribute-workshop-collection/), [CMU/SEI-2003-TR-016](https://doi.org/10.1184/r1/6582656.v1)). Eight steps: present the method, present the business/mission drivers, present the architectural plan, reach facilitator-consensus on drivers, round-robin scenario generation (at least two passes), consolidate, prioritise (about 30% of scenarios per stakeholder, two passes), refine the top four or five into full six-part scenarios. Three scenario types matter: **use-case, growth, and exploratory**. Most NFR lists contain only use-case scenarios and miss growth and failure.

**ADD 3.0** turns drivers into structures ([SEI](https://www.sei.cmu.edu/library/attribute-driven-design-create-software-architectures-using-architecturally-significant-requirements/)). Its seven-step loop, repeated per iteration: review inputs; set the goal and drivers; choose the elements to decompose; choose concepts (patterns, tactics, reference architectures, frameworks) via a pros/cons table; instantiate elements, responsibilities, and interfaces; sketch views and record decisions; analyse against the goal and refine. Stop when drivers are covered or top risks are mitigated. The 2025 LLM-assisted ADD study used exactly this structure plus an architect persona, and found designs aligned with proven solutions but **only partially satisfying drivers** — an argument for keeping the human in the loop and the driver trace explicit ([arXiv:2506.22688](https://arxiv.org/abs/2506.22688)).

**CBAM** adds economics ([SEI](https://www.sei.cmu.edu/library/cost-benefit-analysis-method-cbam/)). The transferable idea is the **utility-response curve**: utility is non-linear in response level, so a small improvement in a steep region can beat a large improvement in a flat one. CBAM computes benefit as `Σ weight × Δutility`, divides by cost, and funds strategies until the budget runs out. The warning is equally important: point ROI presented as fact, with no cost model and no ranges, is false precision. For an agentic pack, the useful version is a **three-year TCO range with named assumptions**, not a single-number ROI.

**Cloud Well-Architected Frameworks** (AWS six pillars and its question bank, Azure five pillars, GCP six pillars) are useful as **question banks**, not audits. AWS explicitly frames the review as "a conversation and not an audit" ([review process](https://docs.aws.amazon.com/wellarchitected/latest/framework/the-review-process.html)). The one gate worth stealing: every "none apply" answer must become an **owned risk**, not silently disappear.

### 7.3 Requirements: quality-attribute scenarios, ISO 25010, constraints vs targets

The **quality-attribute scenario** is the single most reusable mechanic in this entire report ([arc42 §10.2](https://docs.arc42.org/section-10/)). Six fields:

| Field | Answers | Example |
| --- | --- | --- |
| ID | stable reference | `QAS-PERF-03` |
| Source | who or what initiates | "remote authenticated user" |
| Stimulus | event or condition | "requests a 12-month transaction report" |
| Artifact | affected element | "reporting service + read replica" |
| Environment | conditions | "peak month-end, 3× normal traffic" |
| Response | required behaviour | "report generated and returned" |
| Response measure | success metric | "p95 ≤ 5 s; p99 ≤ 8 s; no timeout" |

The gate is unforgiving and that is the point: all six fields present; a numeric measure with unit and window; every top-five goal has at least one scenario. The common failures are a missing environment, a missing artifact, no percentile or window, and substituting an attribute name ("performance") for a scenario. Scenario types should include usage, **change** (effort or duration to make a modification), and **fault** (detection and recovery), not just happy-path usage.

**ISO/IEC 25010:2023** provides the coverage checklist: nine characteristics and forty sub-characteristics — functional suitability, performance efficiency, compatibility, interaction capability, reliability, security, maintainability, flexibility (including scalability), and safety ([ISO](https://www.iso.org/standard/78176.html)). Use it as a **coverage matrix**, marking each characteristic addressed or waived with a reason and a QAS link. Do not score or weight it; checklist bingo is the failure mode.

Two registers, never one:

- **Constraints** are non-negotiable boundaries (regulatory, contractual, organisational, technical, budget, deadline) with a source, owner, verification method, and consequence of violation. They **eliminate options**; they are not scored.
- **Targets** are desired levels with current / desired / best / worst values, a measurement window, and an owner. They are negotiable and tradeable.

Mixing the two is how a weighted matrix lets usability offset a legal dealbreaker. The gate: every constraint cites a source and a verification method; every target has a baseline and a measurement method; no constraint appears as a weighted criterion.

**MoSCoW** contributes one useful discipline: **at most 60% of effort may be "Must"**, a Must cannot depend on a non-Must, and every Must passes the cancellation test ("would we cancel the deployment without it?"). For architecture scope, that prevents everything from being mandatory. Kano is for feature/value bets, not architecture evaluation, and its categories decay. Cost of Delay (`CD3 = CoD ÷ Duration`) sequences work; it does not decide worth.

### 7.4 Decisions: ADR formats and reversibility

**Nygard's ADR** is deliberately small ([Cognitect](https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions)): Title, Context (value-neutral forces), Decision ("We will …"), Status (proposed/accepted/deprecated/superseded), Consequences (positive, negative, neutral). Supersede, never delete.

**MADR 4.0** adds what a front-end decision needs ([adr.github.io/madr](https://adr.github.io/madr/)): decision drivers; considered options; "Chosen option … because …"; Good/Bad consequences; **Confirmation** (how compliance is verified); and per-option pros/cons. The **Architecture Decision Canvas** adds two things worth stealing: **risk if not decided** and an explicit deciders / consulted / affected split. The **architecture haiku** (Fairbanks) argues for a one-page artifact with prioritised quality attributes, decisions with rationale, and only meaningful diagrams — a useful counterweight to dossier bloat, provided it is written *after* exploration, not instead of it.

**One-way vs two-way doors** (Bezos, 2015) is the most important economic idea for pacing: classify every decision as Type 1 (consequential, hard to reverse; be methodical and consultative) or Type 2 (reversible; move fast with high judgment). The classification should set **review depth**. Applying a full dossier to a Type 2 choice is waste; applying a one-page memo to a Type 1 choice is negligence. Almost no agentic pack records door type.

The ADR gate worth enforcing: at least two **genuine** alternatives including "do nothing"; at least one negative consequence; owner, date, status, supersession; a **revisit trigger**; links to the QAS and constraint IDs it resolves; door type; rejected options retained. The named failure modes are useful review lenses in their own right: the **dummy alternative** (strawman), the **sales pitch** (superlatives, no evidence), the **free-lunch coupon** (only positives), and the **mega-ADR** (a design document in disguise).

### 7.5 Technology selection: matrices, radar, and boredom

Weighted scoring matrices are legitimate only with discipline ([Horton HICSS 2016](https://www.sim.ovgu.de/sim_media/downloads/publications/horton/hicss16_horton.pdf)): derive 6–10 criteria from requirements; apply **must-have gates before scores**; set weights **before** scores and record the rationale; define anchored meanings for 1–5; score from evidence (trial, docs, reference calls); run **sensitivity analysis with at least three defensible weight sets**; treat near-ties as judgement. The pitfalls are exactly what an LLM will do if unsupervised: gamed weights, overlapping criteria that double-count, compensatory averaging that hides dealbreakers, false precision, cost as one criterion understating TCO, and non-independent criteria. The mitigation is structural: gates first, whole numbers, an evidence note per cell, a separate TCO model, and a sensitivity appendix.

The **ThoughtWorks Technology Radar** contributes a four-ring vocabulary — Adopt, Trial, Assess, Caution — with the important caveat that it is **not an approved list** ([FAQ](https://www.thoughtworks.com/radar/faq)). Record ring, volume, and date. Adopt requires production experience; Trial requires production intent. A pack should cite the radar entry, not treat the ring as proof.

**Choose Boring Technology** contributes the **innovation-token budget**: roughly three tokens per company for a long while ([mcfunley.com](https://mcfunley.com/choose-boring-technology)). Boring technology is valuable because its **failure modes are well understood**, not because it is old. The process is: optimise globally (new tech imposes operations and cognitive overhead system-wide); first ask how to solve the problem without adding anything; write down what makes the current stack prohibitively expensive; if replacing, commit to a migration timeline; reserve tokens for the core differentiator. This is the intellectual basis for the "boring baseline" the brief already proposes.

### 7.6 Mapping methods to the four stages

| Method / standard | Stage(s) | Mechanic to encode |
| --- | --- | --- |
| ISO/IEC/IEEE 42010 | 1–4 | Stakeholder → concern → viewpoint → view register; every concern framed, one view per viewpoint, rationale with alternatives |
| arc42 | 1–4 | ≤5 quality goals each with a scenario; L1 block view; runtime and deployment views; decisions with alternatives |
| ATAM | 2–3 | Utility tree with `(importance, risk)` leaves; classify risk / non-risk / sensitivity / trade-off; themes trace to drivers |
| QAW | 1–2 | Driver consensus; round-robin scenarios; 30% voting; top 4–5 six-part scenarios; usage, growth, and exploratory types |
| ADD 3.0 | 3 | Seven-step loop; each iteration names drivers, elements, concepts, decisions, and analysis result |
| CBAM | 3–4 | Utility-response curves; benefit = Σ weight × Δutility; ROI with ranges and a cost model |
| TOGAF ADM (light) | 1–4 | Phase A vision/stakeholders/constraints; baseline → target → gap; transition architectures |
| AWS/Azure/GCP WAF | 2, 4 | Pillar question bank; explicit trade-off sentences; every "none apply" becomes an owned risk |
| QAS template | 2 | Six fields plus numeric measure, unit, window, method, owner; no weasel words |
| ISO/IEC 25010:2023 | 2 | Nine-characteristic coverage matrix with QAS links; covered or waived with reason |
| MoSCoW | 1–2 | Must ≤60% of effort; cancellation test; explicit Won't |
| Nygard / MADR ADR | 4 | ≥2 alternatives including status quo; negative consequences; confirmation; supersession; revisit trigger |
| Decision Canvas / haiku | 3–4 | Risk of inaction; deciders/consulted/affected; one-page shape |
| One-way / two-way doors | 4 | Door type recorded; classification sets review depth |
| ThoughtWorks Radar | 4 | Ring + volume + date; Adopt needs production evidence; not an approved list |
| Weighted matrix + boring tech | 3–4 | Gates before scores; weights before scores; sensitivity; token budget; "solve without new tech" |

---

## 8. Gap synthesis: what "not quite there" actually means

Pulling the two reference systems together with the broader landscape, the shortfall is not a missing question bank. It is eight structural gaps.

**G1 — The front end is treated as document production, not decision under uncertainty.**
Every system optimises for a well-formed artifact: `concepts_brief.md`, `design_draft.md`, `spec.md`, `architecture.md`. None optimises for a **well-calibrated decision**: one where the drivers are known, the alternatives are real, the evidence is current, the residual uncertainty is stated, and the trigger for revisiting is written down. The artifact is a by-product. This is the root gap; the rest are symptoms.

**G2 — Quality attributes are never made measurable.**
This is the cliff. Concept maturation is now well served (superpowers `brainstorming`, `wayfinder`, OpenSpec `explore`, Spec Kit `assess`, EGM brainstorm). NFRs are universally listed as bullets — "scalable", "secure", "high availability" — and almost never converted into a quality-attribute scenario with a stimulus, a response, and a numeric response measure. Without that, option comparison has no denominator, and every later trade-off argument is aesthetic.

**G3 — Divergence is collapsed into justification.**
BMAD and blueprint require alternatives; EGM's feature-spec standard makes alternatives mandatory. But "name the alternative you rejected" is not "generate structurally different options before you choose". Only AgentiveStack genuinely parallelises divergent designs, and it does so at module altitude on an existing codebase. No pack mandates **3–4 structurally distinct system topologies plus a boring baseline**, or tests that the options differ in structure rather than branding. The common failure is three variants of the architect's first idea, with the weakest labelled "Option A" to make the favourite look considered.

**G4 — Trade-off evaluation lacks a shared rubric and sensitivity analysis.**
Where scoring exists (`tech-stack-evaluator`, `system-design`'s 0–10 score), the weights are invented by the model and the arithmetic hides the judgement. There is no requirement to show **where each option breaks first**, which driver is **sensitive** (small change flips the decision), or which risk is a **trade-off** versus a **non-risk**. ATAM has exactly these concepts and none of these packs encode them.

**G5 — Technology claims are ungrounded.**
"Verify on the web" is an instruction, not a contract. `research` produces a cited note but has no technology schema. `tech-stack-evaluator` does deterministic math over model-supplied inputs. No pack wires registry, EOL, licence, security, vendor-quota, and radar data into a **dated, per-claim dossier**, and none fails closed when a claim lacks a URL, a version, or a retrieval date. An EGM draft can be internally consistent and eighteen months stale.

**G6 — Decisions lack traceability and expiry.**
BMAD has stable `AD-n`; blueprint has `REQ-n`/`INV-n`; enterprise-architecture-skill has MADR. None links a **stakeholder concern → quality-attribute scenario → architectural shape → technology choice**, so "why did we pick X?" degrades into narrative archaeology. And almost no ADR records a **revisit trigger** — the condition under which the decision should be reopened. Decisions are treated as permanent when most are options with an expiry date.

**G7 — Uncertainty is unmanaged.**
Front-end work is often mostly unknowns. The best output is sometimes not a decision but a **plan to retire uncertainty**: a spike, a benchmark, a prototype, an RFI, a reference call. mattpocock has the primitives (`research`, `prototype`, `wayfinder` tickets) but does not wire them to an architecture decision. EGM has no uncertainty concept at all. Neither separates **fact / assumption / guess**, assigns confidence, names an owner, or records **kill criteria** ("if p95 exceeds X, abandon this option").

**G8 — Review audits prose, not decisions; and greenfield is an afterthought.**
EGM's Goldfish is the best review machinery available, but its lenses check clarity, codebase fit, simplicity, and implementation readiness. No lens asks: *is the boring option real? are these NFRs testable? are the weights justified? who bears this cost? what would change our mind? what happens on day 2?* Meanwhile the highest-install architecture skills are brownfield review (`improve-codebase-architecture`, `c4-architecture`, `guarding-architecture`); mattpocock's codebase-architecture skill alone shows roughly 1.29M installs versus 943 for the top stack-selection skill. Greenfield discovery is the least served and least validated segment.

A ninth, meta-gap matters for anyone shipping a pack: **there is no evaluation harness for architecture skill packs.** Model benchmarks exist (ArchBench, SAKE), but pack claims rest on demos and install counts. The brief's proposal to validate against benchmark scenarios is therefore not optional polish; it is the only way to distinguish a method from a manifesto.

## 9. What this means for `arch-frontload-pack`

### 9.1 Verdict on the brief

The brief's instincts are right, and its four stages are the correct *artifact types*. But as written it is a waterfall with prose guardrails. The changes needed before it is "there":

| Brief's choice | Verdict | Change |
| --- | --- | --- |
| Four gated stages in sequence | Keep the stages, drop the waterfall | Stages are **artifact types**, not a forced sequence. A router reads the workspace and says what is missing. Genuine iteration and out-of-order work are normal |
| "No tech/pattern naming" in Stages 1–2 | Too absolute | Replace with **no solution commitment**. A named technology is allowed only as a *constraint* (`CST-n`, with source) or an *assumption* (`ASM-n`), never as a decision. Brownfield and regulatory realities must be nameable |
| "Max 3–4 questions per turn" | Conflicts with frontier batching | Ask the whole **independent frontier** in one round, as `grilling` does. Cap by the human's bandwidth, not an arbitrary number. Track unanswered questions in an open-questions register |
| Mandatory boring baseline | Keep, and strengthen | Add a **structural-difference test** and a **strawman test**; "boring" must be a real, defensible option with a stated "what would force us off it" |
| "Zero parametric guessing" | Right but unenforceable as prose | Make it a **schema plus a validator that fails closed**. No load-bearing claim without `source_url`, `retrieved_at`, `source_type`, and an expiry |
| Stateless review at Stages 2–4 | Right, but under-specified | The reviewer must also receive the **upstream drivers and constraints** as a reading list, or it cannot judge fitness. Borrow EGM's `GoldfishContext` mechanism |
| "12-month failure" critique | Keep | Extend to a full pre-mortem with kill criteria and a day-2 operations section |
| Markdown artifacts | Keep, but add a machine-readable spine | Every artifact carries `status`, `schema_version`, upstream links, and stable IDs |
| Handoff to EGM and mattpocock | Keep, but make it a contract | Emit a compact `ARCH-CONTEXT.md` with IDs and `STATUS: READY`, not just prose |

Two things in the brief should be **cut or de-emphasised**:

- The implication that every decision deserves the full four-stage treatment. That is how architecture process becomes theatre. **Reversibility should set depth** (§9.7).
- The framing of the pack as a replacement for existing tools. It should be the **missing middle** between them (§9.8).

### 9.2 Revised architecture: five skills, three of them load-bearing

Keep the directory-per-skill structure and the artifact contract. Rename and re-scope as follows:

| Skill | Job | Load-bearing? | Primary methods |
| --- | --- | --- | --- |
| **`arch-frame`** | Name the system of interest, stakeholders, concerns, decision charter, scope, non-goals, reversibility, and the destination | Thin. Often delegated to `grilling` + `domain-modeling` or `egm-brainstorm` | ISO 42010 stakeholder/concern register; Heilmeier; Spec Kit `assess` (including `kill`) |
| **`arch-drivers`** | Turn concerns into measurable quality-attribute scenarios, constraints vs targets, ranked drivers, and an ISO 25010 coverage matrix | **Yes** — this is the cliff | QAS template; QAW; ATAM utility tree; ISO 25010; MoSCoW |
| **`arch-shapes`** | Generate 3–4 structurally distinct topologies including a boring baseline, then evaluate them against the drivers | **Yes** — the divergence gap | ATAM sensitivity/trade-off/risk; ADD 3.0; CBAM (light); innovation tokens |
| **`arch-stack`** | Resolve each stack slot with 2–3 candidates and a dated evidence dossier, then write ADRs | **Yes** — the grounding gap | Weighted matrix with gates; ThoughtWorks Radar; TCO ranges; pre-mortem |
| **`arch-decide`** | Assemble the decision pack, traceability matrix, uncertainty retirement plan, and downstream handoff | Medium | Nygard/MADR; door classification; Decision Canvas |

A workspace then looks like:

```text
architecture/<slug>/
├── 00-frame.md            # status: READY | KILLED
├── 01-drivers.md          # QAS + constraints + targets + driver ranking
├── 02-shapes.md           # option set + structural difference table + ATAM-lite
├── 03-stack.md            # slots + candidates + evidence ledger
├── decisions/
│   ├── AD-001-<slug>.md
│   └── AD-002-<slug>.md
├── registers/
│   ├── concerns.md        # STK / CON
│   ├── uncertainty.md     # ASM / RSK / open questions / kill criteria
│   └── evidence.md        # EVD ledger (or evidence.jsonl)
└── ARCH-CONTEXT.md        # compact handoff, STATUS: READY
```

The `arch-frame` skill may conclude **`KILLED`**. That is a successful outcome, not a failure, and it is cheaper than four more stages. Adopt Spec Kit `assess`'s three-way verdict: `go`, `needs-clarification`, `kill`.

### 9.3 The traceability spine: the pack's real differentiator

No pack we found links a concern all the way to a vendor choice. That link is the product. Use stable IDs and make every artifact reference them:

```text
STK-n  stakeholder
CON-n  concern
CST-n  hard constraint          (eliminates options; never scored)
TGT-n  target                   (negotiable; has baseline + measure)
QAS-<ATTR>-nn  quality-attribute scenario
DRV-n  ranked driver
OPT-n  candidate shape
SLOT-n stack slot
TEC-n  technology candidate
EVD-n  evidence item
ASM-n  assumption
RSK-n  risk
AD-n   decision
REV-n  revisit trigger
```

The chain to enforce is:

```text
CON-n ──► QAS-<ATTR>-nn ──► DRV-n ──► OPT-n ──► SLOT-n ──► TEC-n ──► AD-n ──► REV-n
              │                                                    │
              └──── CST-n constrains ───────────────────────────────┴──── EVD-n supports
```

Every gate can then be mechanical, not rhetorical: *does every top-5 driver have at least one QAS? Does every OPT address every driver? Does every load-bearing TEC cell cite an EVD? Does every AD name the OPT and TEC it selects and the REV that would reopen it?* This is the difference between a dossier and a narrative.

Artifact frontmatter should be boring and consistent:

```yaml
---
status: READY            # DRAFT | READY | KILLED | SUPERSEDED
schema_version: 1
upstream: [00-frame.md]
reviewed_at: 2026-11-21
review_lenses: [nfr-auditor, divergence-critic, falsifier]
open_questions: [Q-004, Q-007]
---
```

### 9.4 Divergence protocol: how `arch-shapes` avoids three flavours of the same idea

The single highest-leverage mechanism in the pack. Do not ask one agent to "list options"; that produces anchored variants. Instead:

1. **Freeze the inputs.** The generator receives only `01-drivers.md` and the constraints — no favoured solution, no prior conversation.
2. **Generate in isolation, in parallel, with different biases.** Spawn three fresh sub-agents:
   - **Boring-first:** start from a modular monolith, a managed relational database, and the fewest moving parts. What would have to be true for this to fail?
   - **Decomposition-first:** start from service or domain boundaries, independent deployability, and team topology. What does that buy, and what does it cost?
   - **Data/constraint-first:** start from the data model, consistency and ownership boundaries, and the dominant quality attribute (throughput, latency, auditability, or isolation). What structure falls out?
   Each must return a topology, its deployment units, data ownership, consistency model, failure domains, and scaling axis.
3. **Apply the structural-difference test.** Two options are distinct only if they differ on at least two of: deployment-unit boundaries; data ownership; consistency model (strong vs eventual); failure domain; scaling axis; team ownership (Conway). Otherwise they are branding variants and must be merged.
4. **Apply the strawman test.** For each option, ask: could a competent advocate defend this in a room? If not, it is a strawman and must be replaced, not kept to make the favourite look good.
5. **Force a boring baseline.** `OPT-A` is always the lowest-novelty option that plausibly meets the drivers. It must state what would force the team off it. Count innovation tokens: how many novel technologies does each option spend, and on what differentiator?
6. **Analyse ATAM-lite.** For each option, list:
   - **sensitivity points** (which parameter moves which quality attribute),
   - **trade-off points** (which parameter moves two attributes in opposite directions),
   - **risks** (problematic or unmade decisions),
   - **non-risks** (good decisions resting on assumptions),
   - **where it breaks first** (the first driver to fail as load grows or requirements shift),
   - **reversibility** (how expensive to unwind in 12 months).
7. **Review with a divergence critic** in fresh context, reading the drivers and the option set but not the conversation. Its only job is to find strawmen, branding variants, and a missing boring baseline.

This protocol is directly inspired by AgentiveStack's parallel radically-different-interface designs, ATAM's sensitivity/trade-off vocabulary, and the innovation-token discipline — none of which any single existing pack combines.

### 9.5 Stack dossier and the evidence ledger

`arch-stack` operates per **slot**, not per technology. A slot is a responsibility the chosen shape requires: operational database, async transport, identity provider, object storage, observability backend, runtime platform. For each slot:

- **2–3 candidates, including the status quo** (or "do nothing / keep current" where meaningful).
- **Must-have gates first**, before any scoring. A candidate failing a `CST-n` is eliminated, not penalised.
- **6–10 criteria derived from `DRV-n`**, with weights set and justified *before* scores.
- **Whole-number anchors** (define what 1, 3, and 5 mean for each criterion).
- **Sensitivity analysis** with at least three defensible weight sets; flag near-ties as judgement calls.
- **A three-year TCO range**, not a point estimate, with the cost model and assumptions visible (licence, hosting, egress, storage growth, support, people time, migration).
- **Day-2 operations**: on-call burden, upgrade cadence, backup/restore, disaster recovery, observability, failure modes.
- **Lock-in and exit**: data export, API compatibility, switching cost, contractual exit, escrow.
- **AI coding proficiency**: evidence on how well coding agents use the technology, since similar libraries can differ by up to 84% in generated-code quality ([arXiv:2509.11132](https://arxiv.org/abs/2509.11132)). In an agentic delivery model this belongs next to team familiarity.
- **A 12-month pre-mortem**: "It is twelve months from now and this choice failed. What happened?" Each failure mode gets a leading indicator and a mitigation.
- **A kill criterion**: the measurable condition under which the team abandons the choice.

Every factual cell in the dossier is an evidence item:

| Field | Meaning |
| --- | --- |
| `EVD-id` | Stable reference |
| `claim` | One atomic, checkable statement ("Node 22 is supported until April 2027") |
| `value` | The fact itself, with unit and version |
| `source_url` | The primary source that owns the claim |
| `source_type` | `vendor-doc`, `registry`, `standard`, `benchmark`, `analyst`, `reference-call` |
| `retrieved_at` | ISO date the source was read |
| `confidence` | `verified`, `reported`, `assumed` |
| `expires_at` | When the claim should be re-checked (e.g. EOL date, next quarterly radar) |

Then ship a **validator** in the style of the user's `lsm_skills` pack: a script that reads the dossier and fails if a load-bearing cell lacks an evidence item, has `confidence: assumed` where `verified` is required, is past `expires_at`, or cites a non-primary source. This turns "zero parametric guessing" from a slogan into a gate. The `tech-stack-evaluator` failure — deterministic arithmetic over invented inputs — is impossible if the calculator is only allowed to read the evidence ledger.

Grounding is composed, not looked up. The minimum useful set: registry data for version and licence, `endoflife.date` for support windows, OpenSSF Scorecard for supply-chain posture, Context7 or vendor MCP docs for current APIs and quotas, and a web search for prior art and postmortems. The dossier records which source answered which question.

### 9.6 Front-end review lenses

EGM's Goldfish machinery is the right engine; the pack supplies missing lenses. Run them in fresh context, in parallel, with a `GoldfishContext` reading list containing the upstream artifacts, the evidence ledger, and the option set. Each lens reviews against a named standard and returns findings with severity and evidence.

| Lens | Standard | Core question |
| --- | --- | --- |
| **Stakeholder/Concern Advocate** | ISO 42010 | Whose concern has no owner, no view, or no scenario? Which stakeholder was never named? |
| **NFR Auditor** | QAS gate + ISO 25010 | Is every quality goal testable? Is the environment, artifact, percentile, and window present? Are growth and fault scenarios covered, or only happy-path usage? |
| **Divergence Critic** | Structural-difference + strawman tests | Are these genuinely different topologies, or branding variants? Is the boring baseline real? Could an advocate defend each option? |
| **Day-2 Operator / Economist** | CBAM + WAF question bank | Who runs this at 3 a.m.? What does year three cost? What is the upgrade and restore story? What is the exit cost? |
| **Falsifier** | ADR gate + pre-mortem | What evidence would change this decision? What is the kill criterion? Which claims are assumptions dressed as facts? What is the leading indicator of failure? |
| **Compliance / Lock-in** | Constraint register | Which regulatory, residency, contractual, or licensing constraints are unverified? What happens if the vendor changes terms or doubles the price? |

Reuse EGM's `comprehension`, `style`, and `structural` lenses unchanged for document quality. Do **not** use `implementation-readiness` at the front end; it creates pressure to over-specify before the drivers are settled.

### 9.7 Pacing: reversibility sets depth

The biggest risk in a five-artifact pack is that it becomes a compulsory five-week ceremony. Gate the ceremony on the **cost of being wrong**:

| Decision type | Test | Treatment |
| --- | --- | --- |
| **Type 1 — one-way door** | Expensive or impossible to reverse in 12 months; affects data ownership, vendor contract, security boundary, or public API | Full dossier, independent review, stakeholder sign-off, explicit revisit trigger |
| **Type 2 — two-way door** | Reversible within a sprint or a quarter at modest cost | One-page memo with drivers, two options, a recommendation, and a review date. No dossier |
| **Reversible with a migration budget** | Reversible but costly; requires a planned migration | Medium treatment: shape comparison and ADR, lighter stack dossier |

Practical pacing rules:

- **One stage per session.** The artifacts are the memory; do not carry a multi-week architecture engagement in one context window.
- **A map for anything larger than one session.** Borrow `wayfinder`'s map / frontier / fog-of-war model: decision tickets typed `research`, `prototype`, `grilling`, `task`, with the architecture artifacts as the evidence layer. This is better than pretending the destination is fully knowable at the start.
- **A standing decision register.** The architect's thread across sessions is the register of decisions and open questions, not the chat log.
- **Batch the human's attention.** Ask the independent frontier in one round; put a recommended answer on each question so the human can say "yes" or redirect. Reserve live debate for Type 1 decisions.
- **Prototype to retire uncertainty, not to demo.** Every prototype must name the question it answers and the decision it unblocks; otherwise it is scope creep.

### 9.8 Compose, don't replace

The strategically correct move is a small pack that slots into tools the architect already trusts. Rebuilding `grilling` or EGM's review engine would be wasted effort and would make the pack harder to adopt.

| Capability | Use what exists | Build only the gap |
| --- | --- | --- |
| Problem interview and concept maturation | `grilling` / `grill-with-docs`, `egm-brainstorm`, or superpowers `brainstorming` | A thin `arch-frame` wrapper that adds stakeholders, concerns, decision charter, and the `go / clarify / kill` verdict |
| Domain language and ADR hygiene | `domain-modeling` | ADR extensions: door type, revisit trigger, evidence links, traceability IDs |
| Background evidence gathering | `research` (primary sources, cited note) | The technology dossier schema and the validator; the `EVD` ledger |
| Uncertainty retirement | `prototype`, `research`, `wayfinder` tickets | Wiring: every `ASM-n` names the ticket that retires it and the decision it unblocks |
| Adversarial review | EGM `egm-review` / `egm-review-loop` + `GoldfishContext` | The six front-end lenses and their standards |
| Downstream implementation design | EGM `egm-draft`, Spec Kit `plan`/`tasks`, `to-spec` | `ARCH-CONTEXT.md` with `STATUS: READY` and stable IDs |
| Long-horizon planning | `wayfinder` | Architecture-specific ticket types and gates |

This also answers the positioning risk in the landscape notes: the defensible niche is **not** "ask better questions". It is **quantified drivers, structurally diverse options, a dated evidence contract, and traceability from concern to vendor**.

### 9.9 Build order

If the pack is built incrementally, this order maximises value per unit of effort:

1. **`arch-drivers`** — the NFR cliff. Without measurable QAS, nothing downstream can be evaluated. Highest leverage, smallest surface.
2. **`arch-shapes`** — the divergence protocol and the boring baseline. This is where most architectural regret is created or avoided.
3. **`arch-stack` + validator** — the grounding gap. The validator is what makes the skill credible rather than another confident narrator.
4. **`arch-decide`** — the traceability matrix and handoff contract. Cheap once the IDs exist.
5. **`arch-frame`** — thin wrapper; can be a page of instructions plus delegation to `grilling`.

Do not build a router, a plugin, or a UI until the three load-bearing skills survive the validation in §10.

---

## 10. Validation plan

The brief's five scoring axes are good. Add two, and make the test **comparative and adversarial**, not a demo.

### 10.1 Scenarios

Run at least four, chosen to stress different failure modes:

1. **Greenfield B2B data platform** — no repo, unclear stakeholders, strong compliance and multi-tenancy constraints. Tests `arch-frame` and `arch-drivers`.
2. **Legacy workflow modernisation** — a real brownfield constraint set, an incumbent vendor, and a migration budget. Tests whether the pack can name constraints without prematurely committing.
3. **Cost-constrained high-throughput service** — a dominant performance NFR and a hard budget. Tests whether the shape comparison actually responds to the driver rather than to fashion.
4. **"Should we build this at all?"** — a concept with no viable path. Tests the `kill` verdict and whether the pack can stop early.

### 10.2 Rubric

Score each run on a 1–5 scale, blind, with a fresh reviewer who sees only the artifacts:

| Axis | What a 5 looks like |
| --- | --- |
| **Anti-premature-convergence** | No solution commitment before the drivers; a real boring baseline; options differ structurally; strawmen absent |
| **Trade-off accounting** | Every option names sensitivity points, trade-off points, risks, non-risks, and where it breaks first; weights justified before scores |
| **Live grounding** | Every load-bearing technology claim cites a primary source, a version, a retrieval date, and an expiry; no stale or invented facts |
| **Artifact continuity** | Each artifact has `status`, `schema_version`, and upstream links; the traceability chain resolves end to end |
| **Pacing** | Stage count and depth match reversibility; the human is asked only what only they can answer; no ceremonial stages |
| **Uncertainty honesty** *(new)* | Facts, assumptions, and guesses are separated; every assumption has a retirement method and an owner; kill criteria exist |
| **Human attention efficiency** *(new)* | Time-to-first-defensible-decision; number of questions asked versus answered; the architect's review time per artifact |

### 10.3 Seeded-defect tests

A demo proves the pack can produce a document. These prove it can **catch** bad ones. Seed the inputs with:

- a stale version claim and an expired EOL date,
- a missing licence,
- a fake "Option B" that is a branding variant of Option A,
- an NFR with no numeric measure,
- a hard constraint used as a weighted criterion,
- a vendor claim with no source,
- a decision with no negative consequence and no revisit trigger.

Success criterion: the validator and the review lenses catch at least 90% of seeded defects, and the pack refuses to mark the artifact `READY` while any remain.

### 10.4 Baseline comparison

Run the same four scenarios twice: once with the architect's current stack (`grilling` + EGM + `research` + ad hoc), once with the pack. Compare rubric scores, wall-clock time, token cost, and the architect's subjective confidence. The pack only earns its place if it improves **decision quality per unit of human attention**, not word count. Model benchmarks (ArchBench, SAKE) can sanity-check model capability, but they do not evaluate the pack.

---

## 11. Bottom line

The front end of software architecture is not under-served by *questions*. It is under-served by **artifacts that make a decision auditable**: measurable drivers, genuinely different options, dated evidence, and a recorded decision with an expiry date.

`mattpocock/skills` gives you the best interview and the best uncertainty primitives. EGM gives you the best review engine and the best process discipline. Neither gives you the architectural middle. That middle is small, specific, and buildable:

- a **driver register** that turns concerns into testable scenarios,
- a **divergence protocol** that produces real options and a boring baseline,
- a **stack dossier** with a dated evidence ledger and a validator that fails closed,
- a **traceability spine** from concern to vendor and a **revisit trigger** on every decision.

Build those four things. Compose everything else. Validate against seeded defects, not demos. And keep the whole thing reversible: the pack should make Type 1 decisions deliberate and Type 2 decisions fast, not turn every choice into a ceremony.

---

## Appendix: source notes

- `research/raw-landscape-notes.md` — 49 primary-source URLs on the agentic skill landscape, spec-driven frameworks, architecture-specific skills, grounding tools, and the research literature. All verified 2026-11-21.
- `research/raw-methods-notes.md` — 40 primary-source URLs on ISO/IEC/IEEE 42010, arc42, ATAM, QAW, ADD 3.0, CBAM, TOGAF ADM, cloud WAFs, QAS, ISO/IEC 25010, MoSCoW, Kano, CD3, ADR formats, the Decision Canvas, architecture haiku, door types, weighted matrices, the ThoughtWorks Radar, and boring technology.

Local primary sources inspected for the two deep dives (2026-11-21):

- `~/.agents/skills/` — installed `mattpocock/skills` set, including `grilling`, `grill-with-docs`, `domain-modeling`, `research`, `to-questionnaire`, `wayfinder`, `prototype`, `codebase-design`, `to-spec`, `handoff`, and `ask-matt`.
- `~/.config/opencode/egm/` — installed EGM bundle, including `egm-brainstorm`, `egm-draft`, `egm-review`, `egm-review-loop`, `egm-resolve`, `egm-lite`, the Goldfish personas, and the document standards (`feature-spec-standard.md`, `heilmeier-standard.md`, `zoom-out-standard.md`, `implementation-readiness-standard.md`).
