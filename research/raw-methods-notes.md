# Raw methods notes: established standards for front-end software architecture

**Purpose.** Extract checkable mechanics — templates, gates, question sets, criteria — from non-AI standards for S1 concept maturation, S2 NFR constraints, S3 candidate shapes, S4 stack research & ADRs.

**Source note.** Primary sources are standards bodies, SEI/CMU, arc42, and vendor docs. ISO 42010/25010 full texts are paywalled; official abstracts and the ISO 42010 community site are used, with clause detail from the public "nutshell" summary. TOGAF ADM chapters are login-gated; phase names come from the public overview and Phase E page. "Architecture Decision Canvas" is an emerging practitioner template, not a standard.

---

## 1. Architecture description standards

### 1.1 ISO/IEC/IEEE 42010 — description as a reasoning contract

42010 prescribes the **contents and consistency of an architecture description (AD)**, not a process or notation. Model: **stakeholder → concern → viewpoint → view → view component/model → correspondence → rationale** (https://www.iso.org/standard/74393.html; http://www.iso-architecture.org/42010/cm/).

Normative mechanics (Clause 5; public summary: http://grahamberrisford.com/AM%204%20System%20theory/DescriptionAndReality/ISO42010/ISO%2042010%20in%20a%20nutshell.htm):

- Identify the system-of-interest and fundamental stakeholders: users, operators, acquirers, owners, suppliers, developers, builders, maintainers.
- Identify fundamental concerns and **associate each with its stakeholders**: purpose, suitability of the architecture, feasibility of construction/deployment, lifecycle risks/impacts, maintainability/evolvability.
- Include every viewpoint used; **each concern framed by ≥1 viewpoint**. A viewpoint specifies concerns, typical stakeholders, model kinds, conventions, sources.
- Include **exactly one view per viewpoint**; each view addresses all framed concerns, covers the whole system, and records known issues.
- Version every model/view component; record known inconsistencies; state correspondence rules and whether each holds or is violated.
- Record **rationale for each viewpoint and key decision**: ID, statement, linked concerns, owner, affected elements, constraints/assumptions, alternatives + consequences, consequences relative to other decisions, timestamps, citations.

The viewpoint template (http://www.iso-architecture.org/42010/templates/42010-vp-template.pdf) slots: name; overview; concerns; typical stakeholders; optional "anti-concerns"; model kinds; conventions; correspondence rules; evaluation methods; sources.

- **Artifact:** stakeholder/concern register, viewpoint catalog, view index, decision log, consistency record.
- **Gate:** every concern has an owner and ≥1 framing viewpoint; one view per viewpoint; known issues listed; key decisions have rationale + alternatives + consequences.
- **Commonly bad:** "viewpoint theater" (diagrams first, concerns retrofitted); missing rationale; ignored cross-view inconsistencies; treating 42010 as a document outline rather than a coverage test.

### 1.2 arc42 — pragmatic 12-section template

Tailorable template (https://arc42.org/overview; https://docs.arc42.org/): 1 Introduction & Goals (requirements, top 3–5 quality goals with scenarios, stakeholders); 2 Constraints; 3 Context & Scope; 4 Solution Strategy; 5 Building Block View (hierarchical white/black boxes, L1 mandatory; black-box: purpose, interfaces, quality, code location, requirements, risks); 6 Runtime View; 7 Deployment View; 8 Crosscutting Concepts; 9 Architecture Decisions (ADRs, rejected alternatives); 10 Quality Requirements (quality tree + usage/change/fault scenarios); 11 Risks & Technical Debt; 12 Glossary.

Checkable rules: §1.2 holds ≤5 quality goals; §10 has measurable scenarios, not adjectives; §5 has a Level-1 view; §9 records rejected alternatives (https://docs.arc42.org/section-1/, https://docs.arc42.org/section-10/, https://docs.arc42.org/section-9/). §6 requires architectural relevance, not completeness; §7 maps blocks to each environment (https://docs.arc42.org/section-6/, https://docs.arc42.org/section-7/).

- **Artifact:** full SAD or stage slice.
- **Gate:** ≤5 goals each with a scenario; every black box has responsibility + interface; runtime view covers top quality scenarios and ≥1 failure path; all blocks mapped to infrastructure; decisions have alternatives/consequences.
- **Commonly bad:** mechanically filling all 12 sections; stale docs; §10 as "scalable, secure, fast"; decisions as assertions; glossary unused.

---

## 2. SEI evaluation and design methods

### 2.1 ATAM — Architecture Tradeoff Analysis Method

A **risk-identification** method, not a precision predictor (https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/; report: https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf).

**Four phases:** 0 Partnership/Preparation; 1 Initial Evaluation (steps 1–6, architecture-centric); 2 Complete Evaluation (steps 7–9, stakeholder-centric); 3 Follow-up (https://www.informit.com/store/evaluating-software-architectures-methods-and-case-9780201704822). **Nine steps:** present method, business drivers, architecture, approaches, generate **utility tree**, analyze, brainstorm/prioritize scenarios, re-analyze, report.

**Utility tree:** Utility → quality attributes → sub-factors → leaf scenarios; each leaf ranked `(importance, risk)` H/M/L, e.g. `(H,M)` (report §5.3). Architects/decision-makers build it top-down; stakeholder brainstorming validates bottom-up.

**Outputs:** **risk** = problematic or unmade decision + affected response + rationale; **non-risk** = good decision resting on assumptions; **sensitivity point** = parameter correlated with a response (encryption→confidentiality); **tradeoff point** = sensitivity for >1 attribute in different directions (encryption ↑ security, ↓ performance); **risk theme** = synthesis threatening a business driver.

Artifact: report with tree, scenarios, risks/non-risks, sensitivity/tradeoff points, themes. Gate: top scenarios mapped; every sensitivity/tradeoff classified; themes trace to drivers; decision-makers attend. Bad: post-freeze; no business stakeholders; unmeasured scenarios; slideware with no owners; sensitivity treated as risk; only risks recorded.

### 2.2 QAW — Quality Attribute Workshop

Pre-architecture companion to ATAM (https://www.sei.cmu.edu/library/quality-attribute-workshop-collection/; CMU/SEI-2003-TR-016, https://doi.org/10.1184/r1/6582656.v1).

**8 steps:** presentation; business/mission; architectural plan; facilitator-consensus **drivers**; round-robin scenarios (≥2 passes); consolidation; prioritization; refine top 4–5. 5–30 people. Voting: ~30% of scenario count per stakeholder, rounded even, two passes. Types: use-case, growth, exploratory. Refinement = six parts + affected goals/QAs + questions.

Artifact: driver list, raw/prioritized scenarios, refined top. Gate: ≥1 per driver; all three types; six-part top. Bad: attribute names instead of scenarios; no consolidation; loudest voice; no follow-up.

### 2.3 ADD 3.0 — Attribute-Driven Design

Turns drivers into structures (https://www.sei.cmu.edu/library/attribute-driven-design-create-software-architectures-using-architecturally-significant-requirements/; https://www.sei.cmu.edu/library/add-30-rethinking-drivers-and-decisions-in-the-design-process/).

Inputs: purpose, functional requirements, QA scenarios, constraints, concerns. **7 steps, repeat:** review inputs; set goal + drivers; choose elements; choose concepts (patterns, tactics, reference architectures, frameworks); instantiate elements/responsibilities/interfaces; sketch views + record decisions; analyze vs goal; refine. Concepts chosen by pros/cons table, prototypes if needed. Structures: module, component-and-connector, allocation. Stop when drivers covered or top risks mitigated.

Artifact: sketches + per-iteration decisions. Gate: each iteration names drivers, element, concepts, decisions, analysis. Bad: pattern-first; skip input review; no analysis; one giant iteration.

### 2.4 CBAM — Cost Benefit Analysis Method

Adds economics (https://www.sei.cmu.edu/library/cost-benefit-analysis-method-cbam/; https://doi.org/10.21236/ada408740). **9 steps:** top-third scenarios; refine worst/current/desired/best; prioritize (100 votes; top 50%; normalize); utility 0–100; strategies + expected responses; interpolate; benefit = Σ(weight × Δutility); ROI = benefit/cost until budget; sanity check. Iteration II = ranges + risk categories (cost, response, side effects, schedule). Utility-response curves are non-linear: a small gain in a steep region can beat a large gain in a flat one.

Artifact: ROI-ranked portfolio with ranges/assumptions. Gate: cost model; utility curves; side effects; ranges; intuition check. Bad: point ROI as fact; no cost model; ignored side effects; ROI over constraints.

### 2.5 TOGAF ADM and cloud frameworks (light)

**TOGAF ADM:** Preliminary; **A Vision**; **B Business**; **C Information Systems** (Data + Application); **D Technology**; **E Opportunities & Solutions**; **F Migration Planning**; **G Implementation Governance**; **H Change Management**; **Requirements Management** central (https://www.opengroup.org/togaf; Phase E: https://pubs.opengroup.org/architecture/togaf90-doc/arch/chap13.html). A = scope/stakeholders/constraints/vision; B–D = baseline→target + gaps; E = transition architectures; F–H = migration/governance/change. Artifact: Architecture Definition Document, Requirements Specification, roadmap. Gate: Phase A approval; gap per domain; transition architectures; requirements impact statement. Bad: phase theater; requirements afterthought; repository rot.

**Cloud WAFs:** AWS six pillars + a question bank (57 questions in the 2024 revision) (https://docs.aws.amazon.com/wellarchitected/latest/framework/definitions.html), reviewed as "a conversation and not an audit" at design/pre-go-live (https://docs.aws.amazon.com/wellarchitected/latest/framework/the-review-process.html); Azure five pillars + explicit trade-offs (https://learn.microsoft.com/en-us/azure/well-architected/pillars); GCP six pillars + perspectives + assessment questions (https://cloud.google.com/architecture/framework). Artifact: review report + trade-off record. Gate: every "none apply" becomes an owned risk; trade-offs explicit. Bad: checklist without context; equal pillar weighting; one-time audit.

---

## 3. Requirements and NFR elicitation

### 3.1 Quality-attribute scenario (QAS) template

The most reusable mechanic in the pack. Long form (SEI/Bass–Clements–Kazman; arc42 §10.2, https://docs.arc42.org/section-10/):

| Field | Answers | Good example |
|---|---|---|
| ID | stable reference | `QAS-PERF-03` |
| Source | who/what initiates | "remote authenticated user" |
| Stimulus | event/condition | "requests a 12-month transaction report" |
| Artifact | affected element | "reporting service + read replica" |
| Environment | conditions | "peak month-end, 3× normal traffic" |
| Response | required behaviour | "report generated and returned" |
| Response measure | success metric | "p95 ≤ 5 s; p99 ≤ 8 s; no timeout" |

Short form (arc42/Q42): context; source/stimulus; metric/acceptance criteria. **Types:** usage, change (effort/duration), fault (detection/recovery).

- **Artifact:** numbered QAS register linked to quality characteristics and stakeholder concerns.
- **Gate:** all six fields; numeric measure + unit + window; every top-5 goal has ≥1 scenario.
- **Commonly bad:** missing environment; missing artifact; no percentile/window; quality-attribute names substituted for scenarios.

### 3.2 ISO/IEC 25010:2023 quality model

Nine characteristics, 40 sub-characteristics (https://www.iso.org/standard/78176.html): functional suitability; performance efficiency; compatibility; interaction capability (formerly usability); reliability; security; maintainability; flexibility (formerly portability; includes scalability); safety. Key sub-characteristics: availability, fault tolerance, recoverability; confidentiality, integrity, authenticity, resistance; modularity, analysability, modifiability, testability; adaptability, scalability, replaceability. Use as a **coverage checklist**, not a score: mark addressed/N/A with reason and link QAS IDs.

- **Artifact:** 9×sub-characteristic matrix with QAS links/N/A reasons.
- **Gate:** every characteristic covered or waived with rationale; no orphan QAS.
- **Commonly bad:** checklist bingo; outdated names; assigning weights/scores.

### 3.3 Prioritisation: MoSCoW, Kano, cost of delay

**MoSCoW** (DSDM; https://www.agilebusiness.org/resource/what-is-moscow-prioritization/): Must = Minimum Usable SubseT (no point deploying without it; or illegal/unsafe/non-viable); Should = painful to omit, workaround exists; Could = desirable contingency; Won't = explicit out-of-scope. DSDM: **≤60% of effort as Must**, ~20% Could; a Must cannot depend on a non-Must; every Must passes "would we cancel the deployment?".

**Kano** (https://www.microsoft.com/en-us/research/articles/lots-of-ideas-but-not-sure-how-to-prioritize-the-kano-model-can-help/): must-be, performance, attractive/delighter, indifferent, reverse; measured by paired functional/dysfunctional five-point questions. Use for feature/value bets, not architecture evaluation; categories decay (today's delighter is tomorrow's must-be).

**Cost of Delay / CD3** (https://framework.scaledagile.com/wsjf): `CD3 = CoD ÷ Duration`; use to *sequence*, not to decide worth; state assumptions and beware false precision.

- **Artifact:** MoSCoW list, Kano tags, CD3 sequencing with assumptions.
- **Gate:** Must ≤60%; explicit Won't; Kano evidence; CD3 assumptions visible and not used as go/no-go.
- **Commonly bad:** everything Must; Kano as sole decision; CD3 false precision.

### 3.4 Hard constraints vs targets

Keep two registers. **Constraint:** non-negotiable boundary (regulatory, contractual, organizational, technical, budget, deadline) with source, owner, verification method, consequence of violation. It eliminates options; it is not a score. **Target:** desired level with current/desired/best/worst values, measurement window, owner; negotiable. This prevents a weighted matrix from letting usability offset a legal dealbreaker.

- **Artifact:** linked constraint + target registers.
- **Gate:** every constraint cites source + verification; every target has a baseline + method; no constraint appears as a weighted criterion.
- **Commonly bad:** calling preferences constraints; no baseline, so "improve latency" is unfalsifiable; regulatory requirements inside a scoring matrix.

---

## 4. Trade-off and decision records

**Nygard ADR** (https://cognitect.com/blog/2011/11/15/documenting-architecture-decisions): **Title** (short noun phrase), **Context** (value-neutral forces), **Decision** ("We will …", active), **Status** (proposed/accepted/deprecated/superseded with link), **Consequences** (positive, negative, neutral — all). One–two pages; sequential numbering; supersede, never delete.

**MADR 4.0** (https://adr.github.io/madr/): front matter (status, date, decision-makers, consulted, informed); Context and Problem Statement; Decision Drivers; Considered Options; Decision Outcome ("Chosen option … because …"); Consequences (Good/Bad); Confirmation (how compliance is verified); Pros/Cons per option (Good/Neutral/Bad); More Information.

**Architecture Decision Canvas** (https://www.workingsoftware.dev/introducing-the-software-architecture-decision-canvas/): Problem & Context; **Risk if not decided**; Decider(s); Consulted; Affected; Considered Options; Quality Goals & Decision Drivers; Decision Outcome; Consequences. Its additions are risk-of-inaction and the deciders/consulted/affected split.

**Architecture haiku** (Fairbanks; https://keeling.dev/essays/architecture-haiku/): one page with solution description, constraints, functional summary, **prioritized** quality attributes, decisions + rationale/trade-offs, styles/patterns, only meaningful diagrams. Rules: explore first, *then* record; living document; outline for fuller docs before the team disbands. Failure: imposing the one-page constraint too early.

**One-way vs two-way doors** (Bezos 2015, https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm): **Type 1** consequential/irreversible → methodical, deliberate, consultative. **Type 2** reversible → fast, high-judgment individual/small group. Classify every ADR; classification sets review depth.

- **Artifact:** ADR set + decision index + optional haiku + door classification.
- **Gate:** ≥2 genuine alternatives including "do nothing"; ≥1 negative consequence; owner/date/status/supersession; revisit trigger; linked QAS/constraint IDs; door type; rejected options retained.
- **Commonly bad:** **dummy alternative** (strawman); **sales pitch** (superlatives, no evidence); **free-lunch coupon** (only positives); **mega-ADR** (design doc in disguise); post-hoc rationalisation; no supersession trail; one-way door misclassified.

---

## 5. Technology selection

### 5.1 Weighted scoring matrices

Method: derive 6–10 criteria from requirements; apply **must-have gates first**; set weights *before* scores and record rationale; define anchored 1–5 meanings; score from evidence (trial, docs, reference calls); run **sensitivity analysis** with ≥3 defensible weight sets; treat near-ties as judgment. Pitfalls (https://www.sim.ovgu.de/sim_media/downloads/publications/horton/hicss16_horton.pdf; https://centra.work/tool-selection/scoring-matrices-for-comparing-options/): weights are value judgments and get gamed; overlapping criteria double-count; compensatory averaging hides dealbreakers; false precision; cost as one criterion understates TCO; criteria rarely independent. Mitigate with gates, whole numbers, evidence notes, sensitivity, separate TCO, written rationale. Artifact: scored matrix + sensitivity appendix. Gate: gates before scores; weights documented; near-ties flagged. Bad: false precision; gamed weights; averaged dealbreakers. Use the cloud WAF question banks (§2.5) to populate criteria.

### 5.2 ThoughtWorks Technology Radar

Rings (https://www.thoughtworks.com/radar/faq): **Adopt** (proven/mature; irresponsible not to use where it fits); **Trial** (ready but less proven; production trial); **Assess** (worth exploring, not necessarily trialling); **Caution** (accepted but bad experience; flawed or misused). Trial requires production experience; Adopt is context-dependent. It is **not** an approved list. Record **ring, volume, date**. Artifact: radar entry per candidate. Gate: ring + volume + date; Adopt backed by production evidence. Bad: ring treated as approval; context ignored.

### 5.3 Boring technology and innovation tokens

"Choose Boring Technology" (https://mcfunley.com/choose-boring-technology): ~**three innovation tokens** per company for a long while. Boring ≠ bad; boring-and-good tech has well-understood **failure modes**, not just capabilities. Process: optimize globally (new tech imposes operations + cognitive overhead system-wide); **ask how to solve the problem without adding anything new** (detects technology-seeking-a-problem); **write down what makes the current stack prohibitively expensive**; if replacing, commit to a migration timeline; count tokens and reserve them for the core differentiator.

- **Artifact:** stack dossier per slot + scoring appendix + ADRs.
- **Gate:** 2–3 candidates including status quo; live verification with version/date; gates first; TCO + exit cost; day-2 ops; 12-month failure pre-mortem; token count; sensitivity analysis.
- **Commonly bad:** resume-driven development; cherry-picked benchmarks; ignored operational toil; no exit/lock-in plan; Radar ring treated as proof; matrix treated as the decision; "boring" absolutism blocking a justified differentiator.

---

## 6. Mapping: method → stage → mechanic

| Method / standard | Stage(s) | Mechanic worth encoding (check embedded) |
|---|---|---|
| ISO/IEC/IEEE 42010 | S1–S4 | Stakeholder→concern→viewpoint→view register; every concern framed, one view per viewpoint, rationale + alternatives, inconsistencies listed. |
| arc42 | S1–S4 | 12-section skeleton; ≤5 quality goals; L1 block view; runtime/deployment views; ADRs; measurable scenarios. |
| ATAM | S2, S3 | Utility tree `(importance, risk)`; classify risk/non-risk/sensitivity/tradeoff; risk themes trace to drivers. |
| QAW | S1, S2 | 8 steps; driver list; round-robin; 30% voting; top 4–5 six-part scenarios; ≥1 per driver. |
| ADD 3.0 | S3 | 7-step iteration; each names driver, element, concepts, decisions, analysis result. |
| CBAM | S3, S4 | Utility-response curves; benefit = Σ weight × Δutility; ROI with ranges; cost model + side effects. |
| TOGAF ADM | S1–S4 | Phase A vision/stakeholders/constraints; B–D baseline→target→gap; E transitions; requirements management. |
| AWS/Azure/GCP WAF | S2, S4 | Pillar question bank; explicit trade-off sentences; "none apply" becomes owned risk. |
| QAS template | S2 | Six fields + numeric measure/unit/window/method/owner; no weasel words. |
| ISO/IEC 25010:2023 | S2 | 9-character coverage matrix with QAS links; covered or waived with reason. |
| MoSCoW | S1, S2 | Must ≤60% effort; cancellation test; explicit Won't; no Must depends on non-Must. |
| Kano + CD3 | S1 | Kano tags for value bets; `CD3 = CoD ÷ Duration` for sequencing; assumptions visible. |
| Nygard / MADR ADR | S4 | ≥2 alternatives incl. status quo; negative consequences; confirmation; supersession. |
| Decision Canvas / haiku | S3, S4 | Risk-of-inaction + deciders; one-page shape with QA priorities and trade-offs. |
| One-way/two-way doors | S4 | Type 1 deliberate; Type 2 fast; classification recorded in every ADR. |
| ThoughtWorks Radar | S4 | Ring + volume + date; Adopt requires production evidence; not an approved list. |
| Weighted matrix + boring tech | S3, S4 | Gates first; 6–10 criteria; weights before scores; sensitivity; token budget; "solve without new tech". |

