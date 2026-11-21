---
status: accepted
adr: AD-002
door: Type 2
date: 2026-11-21
deciders: [CTO, Platform lead]
consulted: [Security lead, IT Ops manager]
informed: [Head of Consulting Operations]
revisit_trigger: REV-2
supersedes:
superseded_by:
---

# AD-002 — Amazon OpenSearch Service for the search slot

## Context and problem statement

The search service must return ranked results at p95 ≤ 800 ms, scale
independently of document writes, and keep regional indexes for EU and US
clients. The current SharePoint search has poor ranking, no independent scaling,
and a legacy PHP integration that bypasses part of the permission model. The
search engine is a Type 2 decision because the index is derived and can be
rebuilt.

## Decision drivers

- DRV-1: Findability at speed.
- DRV-2: Client isolation and residency.
- DRV-5: Cost at 3× volume.
- QAS-PERF-02: 3× volume, p95 ≤ 1.2 s, index lag ≤ 60 s.
- QAS-SEC-01: zero successful cross-tenant reads.

## Considered options

- **TEC-3:** Amazon OpenSearch Service.
- **TEC-4:** Elastic Cloud.
- **TEC-5:** Keep the current SharePoint search.
- **Do nothing:** keep the current integration and accept the audit finding.

## Decision outcome

Chosen option: **TEC-3**, because it meets the regional and isolation
requirements at the lowest three-year TCO, and its open-source API keeps the exit
path credible. The team accepts a less polished managed experience than Elastic
Cloud and takes on index-template and shard-strategy ownership.

## Consequences

### Positive

- Independent search scaling addresses the primary user driver.
- Regional domains support the EU/US residency constraint.
- The open-source API and snapshot export keep a move to Elastic Cloud feasible.

### Negative

- The team must own index templates, shard strategy, and reindex runbooks.
- OpenSearch's fine-grained access control must be mapped to the firm's SSO
  groups; a mismatch is a security finding.
- The index-lag target is not yet proven at 3× volume (`RSK-01`).

### Neutral

- The managed service is priced by instance and storage; the range depends on the
  final shard count.

## Confirmation

- A load test at 3× volume shows p95 ≤ 1.2 s and index lag ≤ 60 s for two
  consecutive monthly runs.
- The security review shows zero successful cross-tenant reads in the adversarial
  test suite.
- The quarterly restore test rebuilds the index from a snapshot within four
  hours.

## Pros and cons of the options

### TEC-3 — Amazon OpenSearch Service

- **Good:** Lowest TCO, regional domains, open-source API, managed operations.
- **Neutral:** Less polished than Elastic Cloud; the team owns index strategy.
- **Bad:** Index-lag risk at 3×; fine-grained access control needs careful
  mapping.

### TEC-4 — Elastic Cloud

- **Good:** Mature managed experience; strong query features; the team has used
  Elasticsearch.
- **Neutral:** Higher cost; the extra features are not required by the drivers.
- **Bad:** Subscription cost growth at renewal; the premium is hard to justify
  for the current driver set.

### TEC-5 — Keep the current SharePoint search

- **Good:** Low marginal licence cost; familiar to users.
- **Neutral:** The existing integration continues to operate.
- **Bad:** Poor ranking, no independent scaling, and the legacy PHP integration
  bypasses part of the permission model; it fails the isolation and audit drivers.

### Do nothing

- **Good:** No migration effort.
- **Neutral:** The current system continues.
- **Bad:** The audit finding and the framework-contract risk remain.

## Links

- Frame: `00-frame.md`
- Drivers: `01-drivers.md`
- Shape: `02-shapes.md`
- Evidence: `EVD-02`, `EVD-03`, `EVD-05`, `EVD-06`, `EVD-09`
- Traceability: `CON-01 → QAS-PERF-01 → DRV-1 → OPT-B → SLOT-2 → TEC-3`

## Revisit trigger

- **REV-2:** Reopen this decision if index lag exceeds 60 s at 3× volume for two
  consecutive monthly tests, or if the OpenSearch version support window becomes
  a risk. Owner: Platform lead. Review: 2027-06-30. If reopened, the question is
  whether Elastic Cloud or a different shard strategy meets the lag target.
