---
status: READY
schema_version: 1
slug: aurora-notes
updated: 2026-11-21
upstream: [00-frame.md, registers/concerns.md]
---

# Aurora Notes — Drivers

## 1. Hard constraints

| ID | Constraint | Source | Applies to | Verification | Consequence of violation |
| --- | --- | --- | --- | --- | --- |
| CST-01 | Client data and derived indexes remain in the client's region (EU or US). | Firm data residency policy v4, clause 7 | Documents, indexes, backups, logs | Region tag inventory at each review | Contract breach; client notification |
| CST-02 | Use the firm's SSO and role model. | IT standard IT-SEC-12 | All user access | IdP integration test | Access blocked; audit finding |
| CST-03 | Migration complete before 2027-06-30. | Contract renewal calendar | Delivery plan | Milestone review | Renewal at risk |
| CST-04 | No processor without a signed DPA. | Procurement policy | All external processors | DPA register | Procurement block |

## 2. Targets (negotiable)

| ID | Quality attribute | Current | Target | Best | Worst | Measure | Window | Owner |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TGT-01 | Time to find | 4 min median (survey) | 30 s p80 | 15 s p80 | 60 s p80 | Task-based usability test | Monthly sample | Head of Consulting Ops |
| TGT-02 | Query latency | 3.5 s p95 | 800 ms p95 | 400 ms p95 | 1.5 s p95 | Search service histogram | 28-day rolling | Platform lead |
| TGT-03 | Run cost | $410k/year | ≤ $410k at 3× volume | −20% | +10% | Three-year TCO range | Annual | Finance delegate |
| TGT-04 | On-call pages | 9/week (current app) | ≤ 2/week | ≤ 1/week | 4/week | Pager log | 8-week rolling | IT Ops manager |

## 3. Quality-attribute scenarios

| ID | Source | Stimulus | Artifact | Environment | Response | Response measure | Type | Drivers |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| QAS-PERF-01 | Consultant | Searches for a prior deliverable by topic and client | Search service and index | 4,000 users, 30 TB, month-end peak | Ranked results returned; top 10 contains a relevant item | p95 query ≤ 800 ms; p80 time-to-find ≤ 30 s in the usability test | usage | DRV-1 |
| QAS-PERF-02 | Load generator | Document volume triples over 18 months | Ingest, index, and query path | 3× documents, 2× concurrent users | System stays within target; index lag bounded | p95 query ≤ 1.2 s; index lag ≤ 60 s; error rate ≤ 0.1% | growth | DRV-1, DRV-5 |
| QAS-SEC-01 | Engagement team member | Attempts to read another client's document by ID or search | Authorisation layer and index | Normal operation, 12 offices | Request denied; attempt recorded; no content leaked | 0 successful cross-tenant reads in 10,000 adversarial requests; detection ≤ 5 min | usage | DRV-2 |
| QAS-SEC-02 | Auditor | Requests the access history for a client's material | Audit store | Seven-year retention window | Complete, attributable record returned | 100% of reads attributable; 0 gaps; retained 7 years | usage | DRV-3 |
| QAS-AVAIL-01 | Search node | Loses one index node during business hours | Search cluster and query path | Peak load | Degraded results served; node replaced; no data loss | degraded mode ≤ 60 s; p95 ≤ 2× baseline; zero acknowledged loss | fault | DRV-1, DRV-2 |
| QAS-CHANGE-01 | Platform engineer | Adds a client-specific retention rule | Policy and ingestion modules | Steady state | Rule lands without touching other domains or causing downtime | ≤ 3 files changed; ≤ 2 days; 0 minutes downtime | change | DRV-3, DRV-4 |
| QAS-MAINT-01 | On-call engineer | Receives a page at 03:00 | Monitoring, runbooks, platform | Normal week | Page is actionable and resolved from the runbook | ≤ 2 pages/week; restore test ≤ 4 h; upgrade ≤ 4 h/quarter | usage | DRV-4 |
| QAS-MAINT-02 | Finance delegate | Reviews the three-year run cost at 3× volume | Platform and vendor contracts | 3× documents, 3× storage | Cost within budget with a visible model | 3-year TCO ≤ current baseline; unit cost ≤ $103 per active consultant/year | growth | DRV-5 |
| QAS-COMPAT-01 | EU engagement lead | Searches an EU client's material | Documents, index, backups | Normal operation | Results served from EU regions only | 100% of EU artifacts in EU regions; 0 cross-region copies | usage | DRV-2 |

## 4. Ranked drivers

| Rank | ID | Driver | Why it matters | Weight | Linked QAS |
| --- | --- | --- | --- | --- | --- |
| 1 | DRV-1 | Findability at speed | The core user outcome; the reason to replace the current system | 5 | QAS-PERF-01, QAS-PERF-02, QAS-AVAIL-01 |
| 2 | DRV-2 | Client isolation and residency | A contract condition; failure is existential, not inconvenient | 5 | QAS-SEC-01, QAS-COMPAT-01 |
| 3 | DRV-3 | Auditability | Required by the framework contract and the firm's auditor | 4 | QAS-SEC-02, QAS-CHANGE-01 |
| 4 | DRV-4 | Operability by the current team | A platform the team cannot run becomes shelfware | 3 | QAS-MAINT-01, QAS-CHANGE-01 |
| 5 | DRV-5 | Cost at 3× volume | The budget is capped at current spend; growth must not break it | 3 | QAS-MAINT-02, QAS-PERF-02 |

## 5. ISO/IEC 25010 coverage

| Characteristic | Status | QAS / reason |
| --- | --- | --- |
| Functional suitability | addressed | QAS-PERF-01 |
| Performance efficiency | addressed | QAS-PERF-01, QAS-PERF-02 |
| Compatibility | addressed | QAS-COMPAT-01 (residency/integration) |
| Interaction capability | addressed | QAS-PERF-01 (time-to-find usability test) |
| Reliability | addressed | QAS-AVAIL-01 |
| Security | addressed | QAS-SEC-01, QAS-SEC-02 |
| Maintainability | addressed | QAS-CHANGE-01, QAS-MAINT-01 |
| Flexibility | addressed | QAS-PERF-02 (growth), QAS-CHANGE-01 |
| Safety | N/A — no physical or safety-critical operation | Waived with the business owner's agreement; the system has no actuator path |

## 6. Trade-off pairs

| ID | Attribute A | Attribute B | Tension | Resolution / open |
| --- | --- | --- | --- | --- |
| TP-01 | Tenant isolation | Cost | Separate indexes per region/client raise storage and operations cost | Accept the cost for Type 1 clients; shared index only with row-level enforcement and a tested isolation boundary |
| TP-02 | Search freshness | Ingest cost | Lower index lag requires more frequent indexing and more compute | Target 60 s lag; revisit if ingest cost exceeds 15% of run cost |
| TP-03 | Audit retention | Storage cost | Seven-year attributable logs grow without bound | Tiered retention: hot 90 days, warm 1 year, cold 7 years |

## 7. Elicitation record

- **Interviewed:** CTO, Head of Consulting Operations, Security lead, IT Ops
  manager, Finance delegate; via `grilling`.
- **Questionnaires sent:** Client compliance lead, 2026-11-18, via
  `to-questionnaire`; `Q-001` remains open.
- **Sources read:** Firm policies, current incident log, storage report,
  `registers/evidence.jsonl`.
- **Assumptions left open:** ASM-01 (volume), ASM-02 (staffing).

## 8. Gate

- [x] Every constraint cites a source and a verification method.
- [x] Every target has a baseline and a measurement method.
- [x] Every QAS has all six fields and a numeric response measure.
- [x] At least one fault and one growth scenario exist.
- [x] Every top-5 driver has at least one QAS.
- [x] All nine ISO/IEC 25010 characteristics are addressed or waived with a reason.
- [x] At least one trade-off pair is named.
- [x] Every assumption has an owner and a resolution method.
