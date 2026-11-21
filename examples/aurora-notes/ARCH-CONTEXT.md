---
status: READY
schema_version: 1
slug: aurora-notes
updated: 2026-11-21
upstream: [00-frame.md, 01-drivers.md, 02-shapes.md, 03-stack.md]
---

# Aurora Notes — Architecture Context

> Illustrative handoff for the fictional Aurora Notes example. The structure and
> links are the point; the costs and dates are not.

## 1. Problem and scope

Aurora Notes replaces the firm's SharePoint plus custom PHP search application
for 4,000 consultants across 12 offices. Consultants cannot find prior work,
client material is not reliably isolated, and the audit trail is incomplete. The
system of interest covers ingestion, search, permissions, and audit. Authoring,
identity, finance, HR, and CRM are out of scope.

The business outcome is a 30-second p80 time-to-find, zero cross-client access
findings, and a three-year run cost at or below the current spend at 3× document
volume. The hard deadline is the framework-contract renewal on 2027-06-30.

## 2. Stakeholders and concerns

The full register is in `registers/concerns.md`. The constraints that shaped the
architecture are:

- `CON-01` — consultants need fast, relevant search.
- `CON-02` — client material must be isolated; this is a contract condition.
- `CON-03` — every read must be attributable and retained for seven years.
- `CON-04` — the current team must be able to operate the system.
- `CON-05` — the three-year run cost is capped at current spend.
- `CON-06` — EU client data and indexes must remain in the EU.

## 3. Ranked drivers (top 5)

| Rank | ID | Driver | Scenario | Measure |
| --- | --- | --- | --- | --- |
| 1 | DRV-1 | Findability at speed | QAS-PERF-01 | p95 query ≤ 800 ms; p80 time-to-find ≤ 30 s |
| 2 | DRV-2 | Client isolation and residency | QAS-SEC-01, QAS-COMPAT-01 | 0 cross-tenant reads; 100% EU artifacts in EU regions |
| 3 | DRV-3 | Auditability | QAS-SEC-02 | 100% of reads attributable; 0 gaps; 7-year retention |
| 4 | DRV-4 | Operability by the current team | QAS-MAINT-01 | ≤ 2 pages/week; restore ≤ 4 h |
| 5 | DRV-5 | Cost at 3× volume | QAS-MAINT-02 | 3-year TCO ≤ current baseline |

## 4. Chosen shape

- **Option:** OPT-B — service-based.
- **Topology:** document service (metadata and permissions), search service
  (index and query), identity adapter (SSO and roles), API gateway, and an
  append-only audit stream. Each service owns its store; the search index is
  regional and eventually consistent with a 60 s lag target.
- **Why:** It is the only option that meets DRV-1 (independent search scaling) and
  DRV-2 (per-service data ownership and regional indexes) without the streaming
  operations burden of OPT-C.
- **What would force a change:** Fewer than two squads available (`ASM-02`) sends
  the decision back to OPT-A; a strict strong-consistency requirement for audit
  also favours OPT-A.

## 5. Stack decisions

| Slot | Chosen | Rejected | Decision | Door |
| --- | --- | --- | --- | --- |
| SLOT-1 Document store | TEC-1 PostgreSQL 17 on RDS | TEC-2 SQL Server 2022 | AD-001 | Type 1 |
| SLOT-2 Search service | TEC-3 Amazon OpenSearch Service | TEC-4 Elastic Cloud; TEC-5 SharePoint search | AD-002 | Type 2 |

## 6. Rejected options and why

- **OPT-A modular monolith** — rejected because indexing and query share capacity
  and it breaks first on search latency at 3× volume; retained as the fallback if
  staffing falls below two squads.
- **OPT-C event-driven CQRS** — rejected because the team has no streaming
  on-call experience and the audit-replay capability is not a current product
  requirement; reconsider if replay becomes one.
- **TEC-2 SQL Server** — rejected for the document store because its three-year
  TCO is higher and its exit path weaker; the team's familiarity does not offset
  the Type 1 lock-in.
- **TEC-4 Elastic Cloud** — rejected because the premium over OpenSearch is not
  justified by the drivers; it remains the nearest substitute if index lag fails
  the load test.
- **TEC-5 SharePoint search** — rejected because it fails the isolation and audit
  drivers and does not scale search independently.

## 7. Residual risks and assumptions

- `ASM-01` — the 30 TB volume and 20% growth rate are unverified; the TCO range
  and the 3× load test depend on them.
- `ASM-02` — three squads owning three services is unverified; the chosen shape
  depends on at least two.
- `RSK-01` — the 60 s index-lag target is not yet proven at 3× volume.
- `Q-001` — the framework contract's audit format is unknown; the audit store
  design may need to change.

## 8. Uncertainty retirement plan

| ID | Uncertainty | How it is retired | Owner | Due |
| --- | --- | --- | --- | --- |
| ASM-01 | 30 TB volume and 20% growth | Storage report from IT operations | Ops lead | 2026-11-28 |
| ASM-02 | Three squads available | Staffing plan with the engineering director | Eng director | 2026-12-05 |
| RSK-01 | 60 s index lag at 3× | Load test at 3× before stack sign-off | Platform lead | 2026-12-12 |
| Q-001 | Required audit format | Ask the client compliance lead | Commercial lead | 2026-11-30 |

## 9. Decision index

| AD | Title | Status | Door | Revisit |
| --- | --- | --- | --- | --- |
| AD-001 | PostgreSQL 17 on Amazon RDS for the document store | accepted | Type 1 | REV-1 |
| AD-002 | Amazon OpenSearch Service for the search slot | accepted | Type 2 | REV-2 |

## 10. Revisit triggers

| ID | Decision | Trigger | Owner | Review date |
| --- | --- | --- | --- | --- |
| REV-1 | AD-001 | EU residency interpretation changes, or the managed service adds a region outside the EU | CTO | 2027-03-31 |
| REV-2 | AD-002 | Index lag exceeds 60 s at 3× volume for two consecutive months | Platform lead | 2027-06-30 |
| REV-3 | AD-001 | SQL Server enterprise-agreement renewal makes the status quo cheaper than the TCO range | Finance delegate | 2027-09-30 |

## 11. Downstream handoff

- **EGM `egm-draft`:** read this file, `01-drivers.md`, `02-shapes.md`, and the
  ADRs. Treat accepted decisions as constraints. If the design exposes a new
  decision, open a new ADR and return here.
- **mattpocock `to-spec`:** use the glossary, drivers, and decisions as the source
  of truth. The spec is downstream; it does not re-litigate the architecture.
- **Spec Kit `plan` / `tasks`:** treat the slots and decisions as fixed. New
  technical unknowns become `ASM` items and return to the uncertainty register.
- **`arch-review`:** when the design changes, run the `falsifier` and
  `compliance-lockin` lenses against this file and the changed artifact.

## 12. Traceability matrix

| Concern | QAS | Driver | Option | Slot | Technology | Decision | Revisit |
| --- | --- | --- | --- | --- | --- | --- | --- |
| CON-01 | QAS-PERF-01 | DRV-1 | OPT-B | SLOT-2 | TEC-3 | AD-002 | REV-2 |
| CON-02 | QAS-SEC-01 | DRV-2 | OPT-B | SLOT-1 | TEC-1 | AD-001 | REV-1 |
| CON-03 | QAS-SEC-02 | DRV-3 | OPT-B | SLOT-1 | TEC-1 | AD-001 | REV-1 |
| CON-04 | QAS-MAINT-01 | DRV-4 | OPT-B | SLOT-2 | TEC-3 | AD-002 | REV-2 |
| CON-05 | QAS-MAINT-02 | DRV-5 | OPT-B | SLOT-1 | TEC-1 | AD-001 | REV-3 |
| CON-06 | QAS-COMPAT-01 | DRV-2 | OPT-B | SLOT-2 | TEC-3 | AD-002 | REV-1 |

## 13. Approval

- **Architect:** CTO
- **Business owner:** Head of Consulting Operations
- **Date:** 2026-11-21
- **Status:** READY
- **Conditions:** `ASM-02` must confirm at least two squads before delivery
  starts; `RSK-01` must pass the 3× load test before the search decision is
  treated as settled; `Q-001` must be answered before the audit format is
  implemented.
