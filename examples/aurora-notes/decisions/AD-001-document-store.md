---
status: accepted
adr: AD-001
door: Type 1
date: 2026-11-21
deciders: [CTO]
consulted: [Security lead, IT Ops manager]
informed: [Head of Consulting Operations]
revisit_trigger: REV-1
supersedes:
superseded_by:
---

# AD-001 — PostgreSQL 17 on Amazon RDS for the document store

## Context and problem statement

Aurora Notes needs a document store that holds client metadata, permissions, and
the canonical document record. The store must support regional residency, a
tenant-isolation model the auditor accepts, and a three-year cost at 3× volume
within the current run budget. The status quo is SQL Server on a managed
instance, operated by the current team.

## Decision drivers

- DRV-2: Client isolation and residency.
- DRV-3: Auditability, including an append-only record of reads.
- DRV-5: Cost at 3× volume.
- CST-01: Client data and derived indexes remain in the client's region.
- CST-04: No processor without a signed DPA.

## Considered options

- **TEC-1:** PostgreSQL 17 on Amazon RDS.
- **TEC-2:** SQL Server 2022 on Azure SQL Managed Instance (status quo).
- **Do nothing:** keep the current application and database for another contract
  cycle.

## Decision outcome

Chosen option: **TEC-1**, because it meets the residency and isolation drivers
with a standard export path, and its three-year TCO range is materially below the
status quo. The team gives up some operational familiarity and accepts a schema
migration from T-SQL to PostgreSQL.

## Consequences

### Positive

- Standard SQL and logical replication make the exit path credible.
- Multi-AZ and managed backups reduce the operational surface.
- The lower TCO range leaves budget for the search load test and the audit work.

### Negative

- The team must migrate the existing schema and queries from T-SQL; this is a
  one-time cost included in the range but not yet estimated in detail.
- PostgreSQL is less familiar to two of the four platform engineers; training is
  required.
- The choice is a Type 1 door: the data model and permissions will be hard to
  unwind after migration.

### Neutral

- The managed service is priced by instance and storage; the exact bill depends
  on the final volume, which is still an assumption (`ASM-01`).

## Confirmation

- The resident-region tag inventory shows 100% of production databases in the
  client's region at each quarterly review.
- A restore test from a production snapshot completes within four hours.
- The security review confirms that the SSO-to-database role mapping satisfies
  `QAS-SEC-01`.
- The audit review confirms that the append-only log satisfies `QAS-SEC-02` and
  the contract format once `Q-001` is answered.

## Pros and cons of the options

### TEC-1 — PostgreSQL 17 on Amazon RDS

- **Good:** Standard SQL, strong exit path, lower TCO, mature managed operations.
- **Neutral:** Requires a schema migration and some retraining.
- **Bad:** Less familiar to part of the team; the managed instance has limits that
  must be monitored at 3× volume.

### TEC-2 — SQL Server 2022 on Azure SQL Managed Instance

- **Good:** The team already operates it; existing queries and runbooks transfer.
- **Neutral:** The enterprise agreement may reduce the delta.
- **Bad:** Higher three-year TCO; weaker exit path; the cost and lock-in are hard
  to justify for a Type 1 document store.

### Do nothing

- **Good:** No migration cost this cycle.
- **Neutral:** The current system continues to operate.
- **Bad:** The audit finding and the framework-contract risk remain; the current
  run cost is the baseline the programme is meant to reduce.

## Links

- Frame: `00-frame.md`
- Drivers: `01-drivers.md`
- Shape: `02-shapes.md`
- Evidence: `EVD-01`, `EVD-04`, `EVD-07`
- Traceability: `CON-02 → QAS-SEC-01 → DRV-2 → OPT-B → SLOT-1 → TEC-1`

## Revisit trigger

- **REV-1:** Reopen this decision if the EU residency interpretation changes, or
  if the managed service adds a region outside the EU that the deployment
  requires. Owner: CTO. Review: 2027-03-31. If reopened, the question is whether
  a region-pinned deployment or a self-managed option is required.
