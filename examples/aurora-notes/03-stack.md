---
status: READY
schema_version: 1
slug: aurora-notes
updated: 2026-11-21
upstream: [01-drivers.md, 02-shapes.md]
---

# Aurora Notes — Stack Dossier

> Costs are illustrative and the claims are limited to stable vendor facts. A
> real dossier would replace the ranges with a cost model and a dated quote.

## 1. Slots

| ID | Slot | Required by | Driver IDs | Must-have gates |
| --- | --- | --- | --- | --- |
| SLOT-1 | Document store | OPT-B | DRV-2, DRV-3, DRV-5 | CST-01, CST-04 |
| SLOT-2 | Search service | OPT-B | DRV-1, DRV-2, DRV-5 | CST-01, CST-04 |

## 2. Evaluation criteria

| ID | Criterion | Weight | Anchor 1 | Anchor 3 | Anchor 5 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| CRIT-1 | Regional residency | 5 | No regional option | Regional with manual proof | Regional by default and auditable | CST-01 |
| CRIT-2 | Tenant isolation model | 5 | Shared everything | Row-level security | Separate ownership boundary | DRV-2 |
| CRIT-3 | Query performance at 3× | 4 | Degrades past 2× | Meets at 3× with tuning | Meets at 3× with headroom | DRV-1, QAS-PERF-02 |
| CRIT-4 | Operational burden | 3 | Bespoke cluster ops | Managed with runbooks | Fully managed, low pager load | DRV-4 |
| CRIT-5 | Three-year TCO | 3 | > 150% of baseline | 100–150% | ≤ baseline | DRV-5 |
| CRIT-6 | Lock-in and exit | 3 | No usable export | Export with effort | Standard format, tested export | DRV-5 |
| CRIT-7 | Audit integration | 3 | No append-only path | Application-level log | Native immutable audit | DRV-3 |

## 3. Candidates per slot

### SLOT-1 — Document store

| ID | Candidate | Status quo? | Gate result | Score | TCO 3y (range) | Day-2 ops | Lock-in / exit | AI coding proficiency | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TEC-1 | PostgreSQL 17 on Amazon RDS | no | pass | 4.2 | $180k–$260k | managed, Multi-AZ | standard SQL export | high; widely represented in training data | EVD-01, EVD-04 |
| TEC-2 | SQL Server 2022 on Azure SQL MI | yes | pass | 3.1 | $310k–$420k | managed, familiar to team | T-SQL, export with effort | high; existing team expertise | EVD-07 |

#### TEC-1 — PostgreSQL 17 on Amazon RDS

- **Version / release:** PostgreSQL 17 on managed RDS (`EVD-01`).
- **Licence:** PostgreSQL licence; no per-seat fee; managed service priced by instance and storage.
- **Support / EOL:** RDS manages minor upgrades; the major-version support window must be rechecked at contract time (`EVD-01`).
- **Managed options / quotas:** Multi-AZ, read replicas, automated backups; storage and IOPS limits depend on the instance class (`EVD-04`).
- **Security posture:** Encryption at rest and in transit; IAM and database roles; the firm's SSO maps to database roles through the identity adapter.
- **TCO model and assumptions:** $180k–$260k over three years at 3× volume; assumes two Multi-AZ instances, 30 TB growing to 90 TB, and existing platform staff. Egress and backup storage are included in the range.
- **Day-2 operations:** Managed patching and backups; the team owns schema migrations and query tuning; restore test is quarterly.
- **Lock-in and exit:** Standard SQL and logical replication; exit is a dump and restore to another PostgreSQL-compatible service.
- **AI coding proficiency:** High; PostgreSQL is widely represented in model training data and the team already uses it on two projects.
- **12-month pre-mortem:** The most likely failure is a tenant with a pathological query saturating the shared instance. Leading indicator: p95 query latency by tenant; mitigation: per-tenant connection limits and a read replica for reporting.
- **Kill criterion:** If p95 query latency exceeds 1.5 s at 3× volume for two consecutive monthly load tests, reopen the document-store decision.
- **Rejected because (if not chosen):** Not chosen? It is chosen.

#### TEC-2 — SQL Server 2022 on Azure SQL Managed Instance

- **Version / release:** SQL Server 2022 on Azure SQL Managed Instance (`EVD-07`).
- **Licence:** Commercial SQL Server licensing plus managed-instance compute; the current enterprise agreement may reduce the delta.
- **Support / EOL:** Microsoft support lifecycle; the current agreement's support terms must be checked.
- **Managed options / quotas:** Managed instance with built-in HA; storage and vCore limits depend on the tier.
- **Security posture:** Mature row-level security and auditing; the team already operates it.
- **TCO model and assumptions:** $310k–$420k over three years at 3× volume; assumes the current enterprise agreement does not offset the managed-instance premium.
- **Day-2 operations:** Familiar to the team; existing runbooks and monitoring transfer.
- **Lock-in and exit:** T-SQL and proprietary tooling; export is possible but the application's queries would need rewriting.
- **AI coding proficiency:** High for SQL Server; the team's existing code is already in this dialect.
- **12-month pre-mortem:** The likely failure is cost: the enterprise agreement renews at a higher tier, or the managed-instance premium grows. Leading indicator: annual renewal quote; mitigation: a migration budget to PostgreSQL.
- **Kill criterion:** If the three-year TCO exceeds 150% of the PostgreSQL range, the status quo is not defensible on cost.
- **Rejected because (if not chosen):** Higher three-year TCO and weaker exit path; the operational familiarity does not offset the cost and lock-in for a Type 1 document store.

### SLOT-2 — Search service

| ID | Candidate | Status quo? | Gate result | Score | TCO 3y (range) | Day-2 ops | Lock-in / exit | AI coding proficiency | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| TEC-3 | Amazon OpenSearch Service | no | pass | 4.0 | $90k–$140k | managed, regional | open-source API, snapshot export | medium-high; OpenSearch APIs are well represented | EVD-02, EVD-06 |
| TEC-4 | Elastic Cloud | no | pass | 3.8 | $120k–$190k | managed, regional | Elastic API, snapshot export | high for Elasticsearch APIs | EVD-03, EVD-05 |
| TEC-5 | Keep current SharePoint search | yes | pass | 2.2 | $520k–$650k | existing, but poor ranking | SharePoint export is limited | medium; custom PHP integration is legacy | EVD-08, EVD-09 |

#### TEC-3 — Amazon OpenSearch Service

- **Version / release:** Managed OpenSearch; the exact version is pinned at deployment (`EVD-02`).
- **Licence:** OpenSearch licence; managed service priced by instance and storage.
- **Support / EOL:** AWS manages the service; the OpenSearch version support window must be checked before pinning.
- **Managed options / quotas:** Regional deployments, fine-grained access control, snapshots; shard and instance limits depend on the domain configuration (`EVD-02`, `EVD-06`).
- **Security posture:** Fine-grained access control and VPC options; the role model must map to the firm's SSO groups (`EVD-06`).
- **TCO model and assumptions:** $90k–$140k over three years at 3× volume; assumes three data nodes per region and 90 TB of indexed text.
- **Day-2 operations:** Managed patching and snapshots; the team owns index templates, shard strategy, and reindex runbooks.
- **Lock-in and exit:** Open-source API and snapshot export; a move to Elastic Cloud or self-managed is feasible with reindexing.
- **AI coding proficiency:** Medium-high; OpenSearch APIs are widely represented, though some examples assume Elasticsearch-specific features.
- **12-month pre-mortem:** The likely failure is index lag at month-end, or a shard strategy that cannot keep up with 3× volume. Leading indicator: index lag and shard count; mitigation: a load test at 3× before sign-off.
- **Kill criterion:** If index lag exceeds 60 s at 3× volume for two consecutive monthly tests, reopen the search decision.
- **Rejected because (if not chosen):** Chosen.

#### TEC-4 — Elastic Cloud

- **Version / release:** Managed Elasticsearch; version pinned at deployment (`EVD-03`).
- **Licence:** Elastic subscription; the tier determines support and features.
- **Support / EOL:** Vendor support tied to the subscription; the version support window must be checked.
- **Managed options / quotas:** Regional deployments, snapshots, and managed upgrades (`EVD-03`, `EVD-05`).
- **Security posture:** Role-based access control and private networking; the feature set is mature.
- **TCO model and assumptions:** $120k–$190k over three years at 3× volume; the premium over OpenSearch is the main driver.
- **Day-2 operations:** Managed, with a more polished upgrade experience than the team's current baseline.
- **Lock-in and exit:** Elastic API and snapshot export; a move to OpenSearch requires reindexing and some query changes.
- **AI coding proficiency:** High for Elasticsearch APIs; the team has used Elasticsearch before.
- **12-month pre-mortem:** The likely failure is subscription cost growth at renewal. Leading indicator: renewal quote; mitigation: a tested export to OpenSearch.
- **Kill criterion:** If the three-year TCO exceeds 150% of the OpenSearch range, the premium is not justified by the drivers.
- **Rejected because (if not chosen):** Higher TCO for a capability set the drivers do not require; OpenSearch meets the isolation and regional requirements.

#### TEC-5 — Keep current SharePoint search

- **Version / release:** Current SharePoint search service (`EVD-09`).
- **Licence:** Covered by the existing Microsoft agreement; the marginal licence cost is low.
- **Support / EOL:** Microsoft support lifecycle; the current tenant is supported.
- **Managed options / quotas:** Tenant-level search; no independent scaling or regional index control.
- **Security posture:** SharePoint permissions, but the current PHP integration bypasses some of them; this is the audit finding.
- **TCO model and assumptions:** $520k–$650k over three years at 3× volume; includes the existing custom integration maintenance and the audit remediation.
- **Day-2 operations:** Familiar, but the custom integration is a single-maintainer risk.
- **Lock-in and exit:** Limited export and ranking control; the current integration is legacy PHP.
- **AI coding proficiency:** Medium; the legacy integration is poorly represented and hard for an agent to change safely.
- **12-month pre-mortem:** The likely failure is the audit finding recurring, or the custom integration losing its maintainer. Leading indicator: audit findings and bus factor; mitigation: a migration plan.
- **Kill criterion:** If the audit finding is unresolved at the next review, the status quo is not viable.
- **Rejected because (if not chosen):** It fails the isolation and audit drivers and does not provide independent search scaling; the low marginal licence cost does not offset the remediation and maintenance cost.

## 4. Weighted comparison and sensitivity

- **Gate results:** All candidates pass the residency and DPA gates; the status quo passes only with the existing integration, which is the audit finding.
- **Weight set A (as ranked):** TEC-1 4.2, TEC-2 3.1; TEC-3 4.0, TEC-4 3.8, TEC-5 2.2.
- **Weight set B (operability weighted 5, cost 4):** TEC-2 3.7, TEC-1 4.0; TEC-4 4.1, TEC-3 3.9.
- **Weight set C (audit and isolation weighted 5):** TEC-1 4.4, TEC-2 3.3; TEC-3 4.1, TEC-4 4.0.
- **Near-ties:** TEC-3 and TEC-4 flip when operability outweighs cost. The team's existing Elasticsearch experience is the reason TEC-4 stays close.
- **Decision sensitivity:** The index-lag load test (`RSK-01`). If OpenSearch cannot hold 60 s at 3×, Elastic Cloud or a different shard strategy becomes the answer.

## 5. Decisions

| AD | Slot | Chosen | Rejected | Door type | Revisit trigger |
| --- | --- | --- | --- | --- | --- |
| AD-001 | SLOT-1 | TEC-1 | TEC-2 | Type 1 | REV-1: EU residency interpretation changes, or the managed service adds a region outside the EU |
| AD-002 | SLOT-2 | TEC-3 | TEC-4, TEC-5 | Type 2 | REV-2: index lag exceeds 60 s at 3× volume for two consecutive months |

## 6. Open evidence gaps

| ID | Claim | Why it matters | Owner | Due |
| --- | --- | --- | --- | --- |
| ASM-01 | Current volume is 30 TB and grows 20% a year. | The TCO range and the 3× load test depend on it. | Ops lead | 2026-11-28 |
| Q-001 | The framework contract's audit format. | The audit store design and the AD-001 confirmation depend on it. | Commercial lead | 2026-11-30 |

## 7. Gate

- [x] Every slot is required by the chosen shape and linked to drivers.
- [x] Every slot has at least two candidates, including the status quo.
- [x] Must-have gates are applied before scoring.
- [x] Weights are set and justified before scores.
- [x] At least three weight sets were tested.
- [x] Every load-bearing claim cites an `EVD` with a URL, retrieval date, source type, confidence, and expiry.
- [x] No `assumed` or expired evidence supports a `READY` decision.
- [x] Every candidate has a TCO range, day-2 operations, lock-in/exit, and a pre-mortem.
- [x] Every accepted decision has an ADR with alternatives, a negative consequence, a door type, and a revisit trigger.
