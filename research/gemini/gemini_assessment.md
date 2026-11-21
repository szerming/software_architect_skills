Your assessment hits on a real gap in how agentic engineering workflows are currently shaped. Most agentic skill ecosystems—and even design-first methodologies—still bias toward **turning a formed idea into a plan or code**, rather than doing the messy, high-ambiguity **front-part of architecture** (maturing raw problem statements, surfacing hidden constraints/NFRs, comparing candidate technologies, and stress-testing stack trade-offs before committing to a shape).

### 1. Why Existing Approaches Feel "Close, But Not Quite There"

#### `mattpocock/skills` (Strong on vocabulary & interrogation, light on front-loaded stack/concept discovery)

* **What works well:** Skills like `domain-modeling` (enforcing ubiquitous language, updating glossaries inline, gating ADRs on hard-to-reverse trade-offs), `grill-me` / `grill-with-docs` (relentless questioning to expose fuzzy assumptions), and `research` (capturing primary-source findings in Markdown) bring real discipline to design conversations.
* **Where it falls short for early architecture:** It is heavily oriented around existing repositories, codebase seams, and implementation flows (`improve-codebase-architecture`, `codebase-design`, `implement-spec`). When you are still maturing an ambiguous concept, mapping stakeholder/non-functional requirements, or evaluating competing tech stacks from scratch, it doesn't give you a structured **concept-to-candidate-to-stack funnel**.

#### Google’s Elephant-Goldfish Model / EGM Plugin (Strong on spec clarity & adversarial review, late-shifted toward implementation)

* **What works well:** Separating the stateful **Elephant** (holding context and co-designing) from stateless **Goldfish** sessions (comprehension checks, antagonistic edge-case reviews, and readiness checks) is a sharp antidote to context rot and confirmation bias.
* **Where it falls short for early architecture:** Its workflow (`egm-brainstorm` → `egm-draft` → comprehension, antagonistic review, and implementation readiness down to files, data structures, and signatures) assumes you are already converging on a concrete technical plan to transcribe into code. Early architectural work needs **divergent-to-convergent framing**: exploring problem boundaries, non-functional trade-offs (latency, compliance, team cognitive load, total cost), and multi-option tech evaluations *before* locking in a single design doc.

---

### 2. Taxonomy of "Front-Part" Architecture Skills to Survey

If you are structuring a systematic survey of skills, prompts, or agent workflows for early software architecture, break the front end into **four distinct stages** rather than treating "architecture" as one skill:

| Stage | Core Architectural Job | Typical Failure Mode of Generic Agents | What a Strong Skill Should Enforce |
| --- | --- | --- | --- |
| **1. Concept & Problem Maturation** | Separate *what problem is being solved* and *why now* from premature solutions | Jumping straight to microservices, event buses, or frameworks on a half-baked idea | Structured ambiguity surfacing, scope boundaries, "non-goals," and explicit assumptions log |
| **2. Requirements & NFR Elicitation** | Turn vague wishes ("fast," "scalable," "secure") into measurable constraints & quality attributes | Treating NFRs as bulleted platitudes with no numbers or tension trade-offs | Quantified targets, conflicting NFR trade-offs (e.g., consistency vs. availability vs. cost), regulatory/org constraints |
| **3. Candidate & Pattern Exploration** | Generate genuinely distinct architectural shapes and candidate technologies | Offering 3 minor variations of the same stack or hallucinating current versions/limits | Diverse options (including a "boring/monolith/buy" baseline), explicit evaluation criteria weighted by context |
| **4. Tech Stack Research & Decision** | Ground candidate stacks in real-world maturity, operational burden, and ecosystem fit | Relying on stale training data or ignoring team skills and operational overhead | Primary-source verification (via web/MCP tools), operational/hiring risk check, and decision records (ADRs) |

---

### 3. Practical Evaluation Criteria for Your Survey

When testing or comparing skills across repos and agent harnesses (e.g., `SKILL.md`-based skills, MCP-connected research workflows, or multi-pass critique loops), judge each skill on five dimensions:

1. **Anti-Premature-Convergence:** Does it resist picking a stack or architecture style until problem framing and constraints are tested?
2. **Trade-Off & Constraint Accounting:** Does it force explicit trade-offs (cost, latency, operational complexity, reversibility, team familiarity) rather than producing one-sided pros/cons lists?
3. **Grounding & Freshness:** Does it require live verification of versions, managed service limits, deprecations, and benchmarks rather than trusting parametric memory?
4. **Artifact Continuity:** Does it output durable, composable artifacts (problem brief, NFR/constraint register, candidate comparison matrix, ADRs) that feed downstream design/coding skills cleanly?
5. **Cognitive Load / Pacing:** Does it avoid dumping a 2,000-word "architectural novel" in one turn, instead pacing decisions with crisp checkpoints?

---

### 4. Suggested Way to Run Your Survey

* **Pick 2–3 representative "seed" scenarios** (e.g., a greenfield B2B data/workflow system with strict latency/compliance rules, a modernization of a legacy workflow, and a high-throughput/cost-sensitive service) so you compare skills on identical ambiguity.
* **Score each skill on the 5 criteria above** and note *where* it stops (e.g., stops at brainstorming vs. produces a decision matrix vs. hands off to an ADR/spec).
* **Synthesize a "Front-Loaded Architecture Skill Pack"** by combining the strongest mechanics you find—for example, pairing structured requirements/trade-off matrices and live tech research with glossary discipline and stateless/adversarial review passes.


