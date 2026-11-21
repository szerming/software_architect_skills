---
status: DRAFT
schema_version: 1
slug: <slug>
updated: <YYYY-MM-DD>
upstream: [00-frame.md, registers/concerns.md]
---

# <System> — Drivers

## 1. Hard constraints

Constraints eliminate options. They are never scored, weighted, or traded away.
If a candidate violates one, the candidate is out.

| ID | Constraint | Source | Applies to | Verification | Consequence of violation |
| --- | --- | --- | --- | --- | --- |
| CST-01 | <regulatory, contractual, organisational, technical, budget, or deadline boundary> | <link or document> | <system / data / region> | <how compliance is checked> | <what happens if violated> |

## 2. Targets (negotiable)

Targets are desired levels. They have a baseline and a measurement method so
"improve latency" is falsifiable.

| ID | Quality attribute | Current | Target | Best | Worst | Measure | Window | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TGT-01 | <attribute> | <baseline> | <desired> | <best case> | <worst tolerable> | <metric and method> | <time window> | <name or role> |

## 3. Quality-attribute scenarios

Every scenario has all six fields. The response measure must contain a number, a
unit, and a window. Use the attribute short names in the ID: `PERF`, `AVAIL`,
`SEC`, `SAFE`, `COMPAT`, `MAINT`, `FLEX`, `FUNC`, `INTER`, `CHANGE`, `FAULT`.

Types: `usage` (normal operation), `change` (cost of a modification), `fault`
(detection and recovery), `growth` (behaviour as load or data grows).

| ID | Source | Stimulus | Artifact | Environment | Response | Response measure | Type | Drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QAS-PERF-01 | <who or what initiates> | <event or condition> | <affected element> | <conditions> | <required behaviour> | <p95 ≤ 5 s; p99 ≤ 8 s; no timeout> | usage | DRV-1 |
| QAS-FAULT-01 | <component> | <failure> | <affected element> | <conditions> | <recovery behaviour> | <detected ≤ 60 s; recovered ≤ 5 min; zero acknowledged loss> | fault | DRV-2 |
| QAS-CHANGE-01 | <developer> | <adds a new tenant-specific rule> | <domain module> | <steady state> | <change lands without touching other domains> | <≤ 2 files changed; ≤ 1 day; no schema migration> | change | DRV-3 |
| QAS-GROWTH-01 | <load generator> | <3× month-end traffic> | <ingest + query path> | <peak> | <system remains within target> | <error rate < 0.1%; p95 ≤ 2× baseline> | growth | DRV-1 |

## 4. Ranked drivers

Rank the top five. Use the ATAM utility-tree pair `(importance, risk)` to justify
the order: importance to the business, and risk that the architecture will fail
to satisfy it.

| Rank | ID | Driver | Why it matters | Weight | Linked QAS |
| --- | --- | --- | --- | --- | --- |
| 1 | DRV-1 | <driver name> | <business consequence> | <whole number> | QAS-PERF-01, QAS-GROWTH-01 |
| 2 | DRV-2 | | | | |

## 5. ISO/IEC 25010 coverage

Use the nine characteristics as a coverage checklist, not a score. Mark each
`addressed` or `N/A` with a reason and a QAS link.

| Characteristic | Status | QAS / reason |
| --- | --- | --- |
| Functional suitability | addressed / N/A | <QAS-FUNC-01 or reason> |
| Performance efficiency | | |
| Compatibility | | |
| Interaction capability | | |
| Reliability | | |
| Security | | |
| Maintainability | | |
| Flexibility | | |
| Safety | | |

## 6. Trade-off pairs

Name the tensions. A trade-off pair is a parameter that moves two attributes in
opposite directions. It is not a risk; it is a known cost.

| ID | Attribute A | Attribute B | Tension | Resolution / open |
| --- | --- | --- | --- | --- |
| TP-01 | <e.g. consistency> | <e.g. availability> | <what pulls against what> | <how the architect will decide, or Q-id> |

## 7. Elicitation record

- **Interviewed:** <names/roles, and the skill used: `grilling`, `egm-brainstorm`, ...>
- **Questionnaires sent:** <recipient, date, `to-questionnaire` path>
- **Sources read:** <links or `EVD` ids>
- **Assumptions left open:** <ASM ids>

## 8. Gate

- [ ] Every constraint cites a source and a verification method.
- [ ] Every target has a baseline and a measurement method.
- [ ] Every QAS has all six fields and a numeric response measure.
- [ ] At least one fault and one growth scenario exist.
- [ ] Every top-5 driver has at least one QAS.
- [ ] All nine ISO/IEC 25010 characteristics are addressed or waived with a reason.
- [ ] At least one trade-off pair is named.
- [ ] Every assumption has an owner and a resolution method.
