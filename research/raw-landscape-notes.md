# Raw landscape notes — agentic skills for the *front end* of software architecture

Verified **2026-11-21** against primary sources (repo files via GitHub API/raw, official docs, arXiv API). All URLs below were fetched that date. Branches move fast; snapshots are `main` unless noted.

Stage codes: **S1** concept maturation (problem vs solution, scope, non-goals) · **S2** requirements/NFRs (quantified quality attributes, constraints, trade-offs) · **S3** candidate architecture (structurally distinct shapes, compared, failure modes) · **S4** stack research/selection (grounded comparison, TCO, day-2 ops, ADRs).

---

## 1. Agent Skills standard + official Anthropic surface

**Standard.** A skill is a folder with `SKILL.md` (YAML + Markdown) plus optional `scripts/`, `references/`, `assets/`. Frontmatter requires `name` and `description` (plus optional `license`, `compatibility`, `metadata`, experimental `allowed-tools`). Spec: https://agentskills.io/specification. It defines packaging and progressive disclosure only — no architecture semantics. Repo: https://github.com/agentskills/agentskills.

**Governance.** Anthropic donated the standard (name, logo, GitHub org, domain) to the **Agentic AI Foundation** under the Linux Foundation on **2026-10-22**: https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation. Post claims 70+ platforms and ~1M skills. Packaging is vendor-neutral; quality is not.

**anthropics/skills.** https://github.com/anthropics/skills — 19 skills across documents, creative/design, MCP building, and web testing. **No architecture, requirements, ADR, or stack-selection skill.** `frontend-design` is UI aesthetics. Repo doubles as plugin marketplace (`anthropic-agent-skills`; plugins `document-skills`, `example-skills`).

**Claude Code plugins.** https://code.claude.com/docs/en/plugins — bundles skills, subagents, hooks, MCP servers; installed from marketplaces. Enabled plugins put every auto-invocable skill/agent description into context every turn, even unused. Official marketplace: https://github.com/anthropics/claude-plugins-official (directory, not curation).

**Anthropic's own architecture skills (easy to miss).** In https://github.com/anthropics/knowledge-work-plugins/tree/main/engineering/skills: `architecture/SKILL.md` creates/evaluates an ADR with Options A/B, a dimension table (complexity, cost, scalability, team familiarity), trade-offs and consequences; `system-design/SKILL.md` runs requirements (functional/non-functional/constraints) → high-level design → deep dive → scale/reliability → trade-off analysis. Better than average community ADR skills, but a **template + generic checklist**: no gates, mandatory divergent options, NFR quantification, or live lookups.

---

## 2. Community frameworks and skill packs

Install counts from the public skills.sh search API (`https://skills.sh/api/search?q=...`, 2026-11-21); demand signal only.

| Project | URL | Front-end mechanism | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|---|
| obra/superpowers | https://github.com/obra/superpowers | `brainstorming` (one question at a time, approaches, design doc), `writing-plans`, TDD/subagents | Strong | Weak | Weak | None |
| github/spec-kit | https://github.com/github/spec-kit | SDD + `assess` extension (intake→research→define→shape→decide) | Good | Partial | Partial | Partial |
| BMAD-METHOD | https://github.com/bmad-code-org/BMAD-METHOD | `bmad-architecture`: spine, AD IDs, memlog, coaching/fast, reviewer gate | Good | Good | Good | Partial |
| OpenSpec | https://github.com/Fission-AI/OpenSpec | `/opsx:explore` conversation; proposal/specs/design/tasks | Good | Weak | Weak | None |
| Kiro (AWS) | https://kiro.dev/docs/specs/ | requirements.md → design.md → tasks.md; requirements- or design-first | Partial | Partial | Partial | Weak |
| Tessl | https://docs.tessl.io/ | skill registry, governance, evals, observability | None | None | None | None |
| agent-os | https://github.com/buildermethods/agent-os | standards discovery/deployment, "shape spec" | Weak | Weak | None | None |
| mattpocock/skills | https://github.com/mattpocock/skills | `wayfinder`, `grilling`, `domain-modeling`, `research`, `to-spec` | Strong | Weak | Partial | Weak |

**obra/superpowers** (15 skills). `brainstorming/SKILL.md` is genuinely good at S1: forbids jumping to code, asks **one** open question at a time, insists on goals/non-goals/anti-goals and prior art, lays out approaches before the design doc. No NFR register, topology comparison, or technology research; `writing-plans` goes to implementation tasks. General product/feature method, not architecture.

**github/spec-kit.** README describes `constitution → specify → clarify → plan → tasks → implement → converge`, plus `bug` and `assess` extensions, presets, bundles, catalogs. `assess` (https://github.com/github/spec-kit/tree/main/extensions/assess) is the most relevant piece: five commands produce `intake.md`, `research.md`, `problem.md`, `concept.md`, `decision.md`, ending `go | needs-clarification | kill`; `shape` produces "2–3 concept-level options with appetite and trade-offs". Closest mainstream analogue to S1 + early S3, and killing an idea counts as success. Limits: concept-level, no NFR register. `plan.md` (https://github.com/github/spec-kit/blob/main/templates/commands/plan.md) fills a **Technical Context** table with `NEEDS CLARIFICATION`; Phase 0 resolves unknowns and records "Alternatives considered" in `research.md`. Stack research exists, but as freeform agent work, not a repeatable live-data procedure.

**BMAD-METHOD.** v6.12 stable, v7 alpha (ETA mid-Nov 2026). The architecture skill exists on both lines (`src/bmm-skills/plan/bmad-architecture/` on `V6.12`; `skills/method/bmad-architecture/` on `main`). **Most sophisticated architecture mechanism found:**

- **Architecture spine**: only invariants keeping independently built units consistent (paradigm, boundaries/dependencies, state mutation, data ownership). A call belongs only if two downstream units could choose incompatibly, it is non-obvious, and it is a real trade-off. Everything else is "seed" owned by code.
- **Memlog** (`.memlog.md`): append-only decision/constraint/version/assumption/question/event log; the spine is distilled from it. Decisions become stable `AD-n` with `Binds`/`Prevents`/`Rule`.
- **Coaching path default**; "Fast path" tags assumptions. Load-bearing calls must show realistic alternatives with a recommendation.
- "Verify any named technology's current version and fit on the web before binding it"; greenfield prefers a well-known starter.
- **Reviewer gate**: deterministic `lint_spine.py`, rubric walker, parallel subagent lenses. Works from a ticket/spec, raw idea, or codebase; inherits parent spines read-only.

Gaps: downstream of requirements/spec (routes thin input to `bmad-spec`), so S1–S2 are delegated; stack verification is an instruction, not a wired tool; rationale lives in the memlog, not the spine (good for builders, weak as a dossier); v7 churn.

**OpenSpec.** https://github.com/Fission-AI/OpenSpec — `explore → propose → apply → archive`; `proposal.md`, `specs/` (SHALL + WHEN/THEN), `design.md`, `tasks.md`. `docs/explore.md` is a strong S1 stance (conversation, not generator), but design.md is feature-level with no architecture or stack procedure.

**Kiro.** https://kiro.dev/docs/specs/ and https://kiro.dev/docs/specs/feature-specs/tech-design-first/ — requirements-first or design-first (start from architecture/pseudocode, derive feasible requirements); "Analyze Requirements" catches ambiguity. `design.md` covers architecture, components, sequence diagrams, data flow, errors. Proprietary; no candidate matrix, NFR quantification, or grounded stack evidence.

**Tessl / agent-os / awesome lists.** Tessl (https://docs.tessl.io/) is registry + governance + evals + observability — "context as code" with **no architecture method**. agent-os (https://github.com/buildermethods/agent-os) is brownfield standards capture. Awesome lists (https://github.com/travisvn/awesome-claude-skills, https://github.com/hesreallyhim/awesome-claude-code) are link directories with no architecture taxonomy.

**mattpocock/skills (context).** Tree now includes `wayfinder`, `grill-with-docs`, `domain-modeling`, `research`, `to-spec`, `codebase-design`, `improve-codebase-architecture`, `implement-spec`. `wayfinder/SKILL.md` matters more than the brief assumed: it plans work larger than one session as a **map issue** plus child **decision tickets** (`research`, `prototype`, `grilling`, `task`), with tracker-native blocking, a frontier, and a **fog of war** ("not yet specified"); each ticket fits one ~100K-token session. That is a real S1/S3 engine. Missing: quantified NFR artifact, mandatory diverse-shape comparison, stack dossier with live evidence, and an "architecture ready" gate. `to-spec` synthesises without interviewing, so it is downstream.

---

## 3. Skills specifically about architecture, ADRs, NFRs, or stack selection

Found via GitHub code search (`filename:SKILL.md` + terms; huge low-quality long tail) and skills.sh. Only mechanisms verified by reading files.

| Repo / skill | URL | Mechanism | S1 | S2 | S3 | S4 |
|---|---|---|---|---|---|---|
| gauravs19/enterprise-architecture-skill | https://github.com/gauravs19/enterprise-architecture-skill | C4/Structurizr, ArchiMate, TOGAF, arc42+MADR; ISO 25010 review rubric; lint + eval fixtures | Weak | Partial | Partial | Weak |
| owainlewis/blueprint (`requirements`, `architecture`) | https://github.com/owainlewis/blueprint | `REQUIREMENTS.md` (REQ-n) then `ARCHITECTURE.md` (INV-n); strongest alternative; stop before tasks | Good | Partial | Partial | Weak |
| ninehills/skills `system-design` | https://github.com/ninehills/skills/blob/main/system-design/SKILL.md | 4-step process, back-of-envelope estimation, building blocks, 0–10 score | Partial | Partial | Partial | None |
| ersinkoc/project-architect | https://github.com/ersinkoc/project-architect | 5 docs + portable `PROMPT.md`; elicitation guide; static `tech-stacks.md`/`design-patterns.md` | Partial | Weak | Weak | Weak |
| AgentiveStack/skills | https://github.com/AgentiveStack/skills | DDD docs; `architect` spawns 3+ parallel interface designs | Weak | Weak | Partial (code) | None |
| alirezarezvani tech-stack-evaluator | https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/tech-stack-evaluator | Weighted comparison, TCO scripts, ecosystem/security/migration analyzers | None | Partial | None | Partial |

**gauravs19/enterprise-architecture-skill** — strongest *documentation/review* skill: C4, ArchiMate, TOGAF, arc42, MADR references; `references/review-rubric.md` assesses ISO/IEC 25010 attributes plus EA principles (reversibility, single source of truth, Conway fit, YAGNI) with severity + evidence + remediation. Ships templates, `ea_lint.py`, and baseline/with-skill example pairs — unusually evidence-oriented. But it assumes a design exists: it can write "Kafka vs SQS" options, yet has no NFR elicitation, candidate discovery, or live technology data.

**owainlewis/blueprint** — `requirements/SKILL.md` asks about each missing product decision with a recommended answer, writes `REQ-n` stories with checkable "Done when", labels assumptions, refuses to invent targets. `architecture/SKILL.md` asks boundaries/data ownership/dependencies/hard limits, chooses the simplest design, requires naming the strongest alternative, never inventing workload/latency numbers, and stopping before tasks. No metrics register, shape matrix, or evidence standard.

**ersinkoc/project-architect** — advertises "interactive tech stack selection" and "trade-off analysis", but its mechanism is an elicitation guide plus static `tech-stacks.md`/`design-patterns.md` references, ending in a single-shot `PROMPT.md`. Real interview, frozen knowledge, no verification or evidence capture.

**AgentiveStack/skills** — DDD workflow. `architect` surfaces "architectural friction", frames constraints, then runs **3+ parallel sub-agents** told to produce *radically different* interfaces (minimal, maximal flexibility, common-caller, ports & adapters), compares, and records an ADR. Exactly the S3 divergence pattern — but on an existing codebase at module altitude, not greenfield topology.

**alirezarezvani tech-stack-evaluator** (943 installs) — weighted `stack_comparator.py`, multi-year `tco_calculator.py` from JSON, plus ecosystem/security/migration analyzers, sample inputs, and an expected-output fixture. Critical caveat: `ecosystem_analyzer.py` **fetches nothing** — its constructor takes metrics supplied by the caller. "Data-driven" holds only if the agent gathers the data; otherwise GIGO with a confidence score. The deterministic TCO/scoring math is useful.

---

## 4. Tools that can ground technology selection in live data

| Tool | URL | Question it answers | Limits |
|---|---|---|---|
| Context7 | https://github.com/upstash/context7 | Current version-specific API/usage for library X (`resolve-library-id` + `get-library-docs`; CLI `ctx7 library/docs`; MCP or skill) | Docs only. No licence, TCO, roadmap, staffing, security, fitness. Index coverage/resolution can mismatch; version must be stated. |
| Exa MCP | https://docs.exa.ai/reference/exa-mcp | Prior art, vendor docs, postmortems, benchmarks; web/code search, fetch, Agent/Connect | Relevance/freshness vary; no structured registry facts; citations must be opened and checked. |
| Deep Research | OpenAI https://platform.openai.com/docs/guides/deep-research · Gemini https://support.google.com/gemini/answer/15719111 · Claude https://support.anthropic.com/en/articles/11088861-using-research-on-claude-ai | Multi-source landscape scan, vendor comparison, market/prior art | Long-running, non-deterministic, weak provenance unless prompted, no artifact schema; can synthesise from SEO content. |
| deps.dev API | https://docs.deps.dev/api/v3/ | Versions, licences, dependency graph/count, lockfile resolution (NPM, PyPI, Maven, Go, Cargo, NuGet, RubyGems) | OSS only; no private packages; no runtime performance, cost, support, team fit; licence completeness varies. |
| endoflife.date API | https://endoflife.date/docs/api (e.g. https://endoflife.date/api/nodejs.json) | Release/LTS/EOL/support dates and latest patch | Community-maintained; coverage uneven; policy dates can lag vendors; no commercial terms. |
| OpenSSF Scorecard | https://github.com/ossf/scorecard | Supply-chain/security posture of an OSS dependency (checks, REST API, MCP, CLI) | Project practices ≠ product security; GitHub-centric; false positives; low score means investigate, not reject. |
| npm / PyPI | https://registry.npmjs.org/react/latest · https://api.npmjs.org/downloads/point/last-week/react · https://pypi.org/pypi/fastapi/json | Current version, declared licence/engines, popularity trend | Popularity ≠ fitness; metadata varies; PyPI licence often `null`/classifier-only (observed); npm downloads can be bot-driven. |
| ThoughtWorks Radar | https://www.thoughtworks.com/radar (Vol. 35, Nov 2026; PDF: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf) | Adopt/Trial/Assess/Hold and industry maturity/sentiment | Opinionated consultancy view; quarterly; not project-specific; no machine-readable API contract. |
| Vendor docs MCP | MS Learn `https://learn.microsoft.com/api/mcp` · AWS Knowledge https://github.com/awslabs/mcp/tree/main/src/aws-knowledge-mcp-server | Authoritative limits, quotas, regions, deprecations | Single-vendor; no cross-vendor comparison; docs ≠ cost or fit. |

**Snyk Advisor** is no longer a safe target: on 2026-11-21 `https://snyk.io/advisor/` returned **301 → https://security.snyk.io**. Use the vulnerability DB/API instead.

**No single tool answers:** "Given this team, these NFRs, budget and 3-year horizon, which stack minimises regret?" The skill must define a dated dossier schema and force per-claim citations across registry, EOL, licence, security, docs and radar data.

---

## 5. Research and evaluations (primary sources)

| Year | Paper | URL | Finding |
|---|---|---|---|
| 2025 | *Assessing LLMs for Front-end Software Architecture Knowledge* | https://arxiv.org/abs/2502.19518 | ChatGPT-4 Turbo on VIPER/iOS via Bloom's taxonomy: stronger on evaluate/create, **weaker on precise recall of architectural details**. Don't trust parametric architecture facts. |
| 2026 | *ArchBench* | https://arxiv.org/abs/2603.17833 | First unified benchmark/CLI/leaderboard for architecture tasks with trajectory logging; existing benchmarks over-target implementation correctness. |
| 2026 | *SAKE* | https://arxiv.org/abs/2606.29520 | 2,154 expert MCQs, 8 categories, 11 models: overall accuracy high but **marked category gaps** in practice-central areas. |
| 2025 | *Software Architecture Meets LLMs: SLR* | https://arxiv.org/abs/2505.16697 | 18 articles: decision classification, pattern detection, design generation; mostly simple prompting; **conformance checking and cloud-native architecture underexplored**. |
| 2025 | *LLM-assisted ADD* | https://arxiv.org/abs/2506.22688 | ADD description + architect persona + iteration plan: designs align with proven solutions but only **partially satisfy architectural drivers**. |
| 2025 | *ATAM scenarios with LLMs* | https://arxiv.org/abs/2506.00150 | Copilot analysed student quality-attribute scenarios better than students on risks/sensitivity/trade-offs. Small educational sample, not proof. |
| 2026 | *Context Matters: Automated ADR Generation* | https://arxiv.org/abs/2604.03826 | 750 repos: context-aware prompting improves ADR fidelity; a 3–5 prior-ADR recency window is usually best. |
| 2025 | *Rethinking Technology Stack Selection with AI Coding Proficiency* | https://arxiv.org/abs/2509.11132 | 170 libraries, 6 LLMs: similar libraries show **up to 84% difference** in generated-code quality. Add "can the agent use it well?" as a selection criterion. |

Takeaway: literature supports LLMs as **reviewers/documenters** of architecture more than reliable **generators**; benchmarks are young (2026) and MCQ/task-based, not longitudinal outcomes. No paper evaluates an end-to-end SKILL.md pack for front-end architecture.

---

## 6. Gaps vs. front-end architecture needs

1. **S1 is served; S2 is the cliff.** `superpowers:brainstorming`, `wayfinder`, OpenSpec `explore`, Spec Kit `assess` mature a vague idea well. None produces a **quantified NFR register** (metric, target, measurement method, hard constraint vs target, trade-off pair). Anthropic's `system-design` lists NFRs as a bullet; BMAD flags missing quality goals. That is not elicitation.
2. **S3 is "pick one and justify", not divergent search.** BMAD and blueprint require alternatives; AgentiveStack genuinely parallelises interface designs. But only BMAD works at system altitude, and it optimises for a *convergent consistency contract*, not 3–4 structurally distinct topologies with "where does each break first?". No pack mandates a boring baseline plus genuinely different shapes.
3. **S4 has no reproducible evidence contract.** Best mechanisms are a static reference file, deterministic calculators fed by the model, or "verify on the web". None wires Context7 + deps.dev + endoflife.date + Scorecard + radar into a dated per-claim dossier, and none treats **licence, EOL, quota, support, egress cost, lock-in, day-2 ops** as first-class dimensions.
4. **Artifacts and decisions don't compose.** Each framework invents files (spine + memlog; `REQUIREMENTS.md`/`ARCHITECTURE.md`; `proposal/design/tasks`; `problem/concept/decision`). No shared stage-gate contract (`STATUS: READY`, schema version, traceability IDs) lets S1→S4 hand off without re-reading prose. BMAD has stable `AD-n`, blueprint `REQ-n`/`INV-n`, but neither links a quality attribute to a shape decision and then a vendor choice, so "why X?" degrades to narrative. The proposed `arch-frontload-pack` artifact contract is genuinely differentiated.
5. **Grounding is asserted, not enforced.** Skills say "use the web"; none fail closed when a claim lacks URL/date/version. `tech-stack-evaluator` is the clearest case: impressive scoring over caller-supplied numbers. A real pack needs a citation schema and validator.
6. **Greenfield is an afterthought.** Almost every framework assumes an existing repo, spec, or ticket. The strongest skills are brownfield (`improve-codebase-architecture`, `c4-architecture`, AgentiveStack `architect`, `guarding-architecture`); skills.sh shows ~1.29M installs for mattpocock's codebase-architecture skill vs 943 for the top tech-stack skill.
7. **Skill-level evaluation is absent.** Model benchmarks exist (ArchBench, SAKE), but no harness for architecture *skill packs*; claims are demos and install counts. Any new pack should ship scenario fixtures and a scored dry run (anti-premature-convergence, trade-off accounting, live grounding, artifact continuity, pacing).
8. **Positioning risk.** The brief's premise is now only partly true: `wayfinder` + `grilling` + `domain-modeling` cover much of S1/S3 framing. The defensible opening is narrower: **quantified NFRs, structurally diverse architecture comparison, and a live, dated stack dossier with ADR traceability** — not "ask better questions".
