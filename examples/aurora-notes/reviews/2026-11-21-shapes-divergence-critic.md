# Review — 02-shapes.md — Divergence Critic

- **Target:** `02-shapes.md`
- **Lens:** `divergence-critic`
- **Standard:** structural-difference test + strawman test
- **Context:** `01-drivers.md`, `00-frame.md`, `registers/concerns.md`
- **Reviewer context:** fresh, read-only, no conversation history

## Findings

### Finding 1

- **Severity:** MAJOR
- **Location:** `## 3. Option details` → OPT-B, data ownership
- **Claim:** The first draft of OPT-B shared the document database with the search
  service. On the structural-difference table it differed from OPT-A on deployment
  units and team ownership only; the data-ownership and consistency axes were
  effectively the same. It was a branding variant with a service wrapper.
- **Evidence:** The draft table showed "shared document database" for OPT-B and
  "one relational database" for OPT-A.
- **Why it matters:** The comparison would have recommended a shape that did not
  actually deliver independent search scaling, which is the main driver.
- **Remediation:** Give the search service its own index and scaling axis; record
  the index-lag trade-off explicitly.
- **Category:** ACCEPT — fixed in the current draft.

### Finding 2

- **Severity:** MAJOR
- **Location:** `## 3. Option details` → OPT-C, consistency model
- **Claim:** The first draft claimed strong consistency for the CQRS read models.
  That is not how the proposed event-driven shape works; the read models are
  eventually consistent.
- **Evidence:** The draft said "strong consistency across query and audit" while
  also describing an event bus and separate read models.
- **Why it matters:** The audit driver would appear satisfied by a property the
  shape does not provide.
- **Remediation:** State eventual consistency and name replay as the audit
  mechanism; keep the operational-complexity risk.
- **Category:** ACCEPT — fixed in the current draft.

### Finding 3

- **Severity:** MINOR
- **Location:** `## 1. Option set` → OPT-A
- **Claim:** The boring baseline's "what would force us off this" was initially a
  preference ("if we want to scale") rather than a measurable condition.
- **Evidence:** The draft field read "if we need to scale".
- **Why it matters:** A baseline without a falsifiable exit condition cannot be
  evaluated.
- **Remediation:** Tie it to the search-latency driver at 3× volume.
- **Category:** ACCEPT — fixed in the current draft.

## What changed

- OPT-B now owns its search index and has an independent scaling axis.
- OPT-C states eventual consistency and names replay as the audit mechanism.
- OPT-A's exit condition is tied to `QAS-PERF-02`.

## What remains open

- `RSK-01` — the 60 s index-lag target at 3× volume is still unproven; it is
  carried into `registers/uncertainty.md` and the stack load test.
- `ASM-02` — the staffing assumption is still unverified; it is the condition
  that would send the decision back to OPT-A.
