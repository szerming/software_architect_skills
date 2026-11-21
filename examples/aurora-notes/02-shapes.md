---
status: READY
schema_version: 1
slug: aurora-notes
updated: 2026-11-21
upstream: [00-frame.md, 01-drivers.md]
---

# Aurora Notes — Candidate Shapes

## 1. Option set

| ID | Name | One-line shape | Innovation tokens | Boring baseline? |
| --- | --- | --- | --- | --- |
| OPT-A | Modular monolith | One application, one database, one managed search cluster | 0 | yes |
| OPT-B | Service-based | Document, search, and identity-adapter services with separate data ownership | 1 | no |
| OPT-C | Event-driven CQRS | Ingest pipeline, event bus, and read models for search and audit | 2 | no |

## 2. Structural difference table

| Axis | OPT-A | OPT-B | OPT-C |
| --- | --- | --- | --- |
| Deployment units | One app plus one search cluster | Three services, independently deployed | Ingest workers, broker, query and audit services |
| Data ownership | One relational database, tenant schemas | One database per service; search index per region | Event log is the source of truth; read models per query |
| Consistency model | Strong | Strong within a service; eventual index | Eventual across all read models |
| Failure domain | The whole application | One service at a time | Broker or a consumer group |
| Scaling axis | Whole application and read replicas | Search scales independently | Ingestion partitions and consumer count |
| Team ownership (Conway) | One squad | Three squads | Two platform squads |

## 3. Option details

### OPT-A — Modular monolith

- **Topology:** One deployable application with document, search-adapter, and audit modules; one managed relational database; one managed search cluster.
- **Deployment units:** The application ships as one unit; the search cluster is managed separately.
- **Data ownership / consistency:** The application owns all data in one database, with tenant schemas; search is a derived index; strong consistency in the database.
- **Failure domains:** The whole application fails together; the search cluster is an external dependency with a degraded mode.
- **Scaling axis:** The application scales vertically or by read replicas; search scales by adding nodes.
- **Innovation tokens spent on:** None. The stack is deliberately conventional.
- **What would force us off this:** A requirement that search scale independently of document writes, or a residency rule that cannot be met by one database deployment.
- **Sensitivity points:** Index size → query latency; tenant count → connection pool pressure; document volume → backup window.
- **Trade-off points:** Tenant isolation ↑ with separate schemas, but cost and operational surface ↑.
- **Risks:** A noisy tenant can saturate the shared application; the search cluster is a single shared failure domain.
- **Non-risks:** Operational simplicity; one deployment; one on-call surface.
- **Where it breaks first:** Search latency at 3× document volume, because indexing and query share the same cluster.
- **12-month reversibility:** Type 2. Extracting the search adapter is a known refactor; no data migration outside the database.

### OPT-B — Service-based

- **Topology:** Document service (metadata and permissions), search service (index and query), identity adapter (SSO/roles); an API gateway; a shared audit stream.
- **Deployment units:** Three services deployed independently; the search index is regional.
- **Data ownership / consistency:** Each service owns its store; the document service is the source of truth for metadata and permissions; the search index is eventually consistent with a 60 s lag target; the audit stream is append-only.
- **Failure domains:** A failure in one service degrades one capability; search failure leaves document retrieval available; identity failure blocks new sessions but not existing ones.
- **Scaling axis:** Search scales independently of document writes; ingestion scales with the number of index workers.
- **Innovation tokens spent on:** One managed search service; everything else is conventional.
- **What would force us off this:** Fewer than two squads available to own the services (`ASM-02`), or a cost model where three services exceed the run budget.
- **Sensitivity points:** Index lag → search freshness; service count → on-call surface; tenant count → permission-check fan-out.
- **Trade-off points:** Independent scaling ↑ search performance, but operational surface ↑ and consistency becomes eventual.
- **Risks:** Staffing (`ASM-02`); permission checks spanning services can become a latency hotspot; the audit stream becomes a critical dependency.
- **Non-risks:** Managed services reduce undifferentiated operations; the boundaries follow the three existing squads.
- **Where it breaks first:** Operational capacity, because three services need three runbooks and a shared on-call rotation.
- **12-month reversibility:** Migration. Merging services is possible but costly; the data stores would need consolidation.

### OPT-C — Event-driven CQRS

- **Topology:** Ingest workers write documents to object storage and emit events; an event bus fans out to search-index and audit read models; a query service reads the models.
- **Deployment units:** Ingest workers, broker, search-index consumer, audit consumer, query service.
- **Data ownership / consistency:** The event log is the source of truth; search and audit are read models; consistency is eventual.
- **Failure domains:** Broker failure stops ingestion; a consumer failure stalls one read model; replay is possible.
- **Scaling axis:** Ingestion partitions and consumer count; query scales with read-model replicas.
- **Innovation tokens spent on:** The event bus and the CQRS read models; this is the differentiator if audit replay is a product requirement.
- **What would force us off this:** A requirement for strong consistency on permission changes, or a team without streaming-operations experience.
- **Sensitivity points:** Partition count → ingest throughput; consumer lag → search freshness; replay window → audit completeness.
- **Trade-off points:** Replayability and audit ↑, but operational complexity and debugging cost ↑.
- **Risks:** Dual-write between object storage and the event log; replay storms; schema evolution in events.
- **Non-risks:** The audit read model can be rebuilt from the log; ingestion is naturally buffered.
- **Where it breaks first:** Operational complexity, before it breaks on volume; the team has no streaming on-call experience.
- **12-month reversibility:** Type 1. Removing the event log would require rebuilding the audit capability and the read models.

## 4. Driver-by-option assessment

| Driver | Weight | OPT-A | OPT-B | OPT-C | Evidence / rationale |
| --- | --- | --- | --- | --- | --- |
| DRV-1 Findability at speed | 5 | partial | meets | meets | OPT-A shares indexing and query capacity; B and C scale search independently |
| DRV-2 Client isolation and residency | 5 | partial | meets | partial | B gives per-service data ownership and regional indexes; C's read models complicate residency proof |
| DRV-3 Auditability | 4 | meets | meets | partial | A and B can write an append-only audit record; C's replay is powerful but the audit path is more complex |
| DRV-4 Operability by current team | 3 | meets | partial | fails | A has one on-call surface; B has three; C needs streaming operations the team does not have |
| DRV-5 Cost at 3× volume | 3 | meets | partial | fails | A has the lowest fixed cost; B adds managed-service and people cost; C adds broker and consumer cost |

## 5. Sensitivity analysis

- **Weight set A (as ranked):** OPT-B 4.1, OPT-A 3.6, OPT-C 2.8.
- **Weight set B (operability weighted 5, cost 4):** OPT-A 4.2, OPT-B 3.7, OPT-C 2.5.
- **Weight set C (auditability 5, isolation 5):** OPT-B 4.0, OPT-C 3.4, OPT-A 3.8.
- **Near-ties:** OPT-A and OPT-B flip when operability and cost outweigh search scaling.
- **Decision sensitivity:** The staffing assumption `ASM-02`. If fewer than two squads are available, OPT-A wins.

## 6. Divergence review

- **Structural difference test:** pass — three options differ on all six axes (deployment units, data ownership, consistency, failure domain, scaling axis, team ownership).
- **Strawman test:** pass — a competent advocate can defend each option; OPT-A is the operational-simplicity argument, OPT-C is the audit-replay argument.
- **Boring baseline:** yes — OPT-A uses one application, one database, one managed search cluster, and zero innovation tokens.
- **Findings addressed:** The first draft of OPT-B shared the document database with the search service; the divergence critic flagged it as a branding variant of OPT-A. Search was split out with its own index and scaling axis. The first draft of OPT-C claimed strong consistency; corrected to eventual.

## 7. Recommendation (provisional)

- **Recommended option:** OPT-B, conditional on `ASM-02` (at least two squads).
- **Why:** It is the only option that meets DRV-1 (independent search scaling) and DRV-2 (per-service data ownership and regional indexes) without the streaming-operations burden of OPT-C.
- **What would change it:** Fewer than two squads → OPT-A; a strict strong-consistency requirement for audit → OPT-A; an audit-replay product requirement → reconsider OPT-C.
- **What remains for `arch-stack`:** Choose the document store and the search service; decide whether the audit stream is a separate product or part of the document service; confirm the regional deployment model.

## 8. Gate

- [x] At least three options, one of them a defensible boring baseline.
- [x] Options differ on at least two structural axes.
- [x] Every option names sensitivity points, trade-off points, risks, non-risks, where it breaks first, and reversibility.
- [x] Every top-5 driver is assessed against every option.
- [x] Sensitivity analysis shows at least three defensible weight sets.
- [x] A fresh-context divergence critic has checked for strawmen and branding variants.
