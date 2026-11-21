---
name: arch-stack
description: Resolve each stack slot with 2-3 candidates, a dated evidence ledger, three-year TCO ranges, day-2 operations, lock-in and exit analysis, and ADRs with revisit triggers. Use after arch-shapes, when technology choices need to be grounded rather than recalled.
disable-model-invocation: true
license: MIT
metadata:
  pack: arch-frontload
  version: 0.1.0
---

# Ground the Stack

The model's parametric memory is a liability here. Versions, licences, quotas,
EOL dates, and prices change; a confident paragraph is not evidence. This skill
produces a dossier where every load-bearing claim resolves to a dated source, and
every choice resolves to an ADR the architect can defend a year later.

## Preconditions

- `02-shapes.md` exists with `status: READY` and a chosen or provisional shape.
- `01-drivers.md` exists with `status: READY`; the constraints are its must-have
  gates.
- If the shape is still open, stop. Technology selection against an unsettled
  shape is resume-driven development.

## Reuse before you build

| Need | Use | How |
| --- | --- | --- |
| Background evidence gathering | `research` (mattpocock) | Dispatch a background agent; require primary sources, exact URLs, and a cited note |
| Current library/API usage | Context7 MCP or vendor docs MCP | Resolve the library/version first; cite the version in the claim |
| Version, licence, dependency data | deps.dev API; npm/PyPI registries | Prefer the registry that owns the package |
| Support and EOL dates | endoflife.date API | Cite the specific product and date |
| Supply-chain posture | OpenSSF Scorecard | A low score means investigate, not automatically reject |
| Industry maturity | ThoughtWorks Radar | Record ring, volume, and date; it is not an approved list |
| Vendor limits and quotas | AWS/Azure/GCP docs MCP | Single-vendor; cite the page and retrieval date |
| A claim only a vendor or customer can answer | `to-questionnaire` | Send it; record the reply as `reference-call` evidence |
| A bake-off that needs running code | `prototype` | Time-box it; name the question and the decision |
| Vendor market scan | Deep Research or Exa | Treat the output as leads; open the primary sources before citing |

If a tool is unavailable, use a plain web search and open the primary source. Do
not cite a search-results page.

## Inputs

- `01-drivers.md`, `02-shapes.md`, `registers/concerns.md`.
- Any existing contracts, procurement constraints, security policies, and current
  spend.

## Process

### 1. Derive slots from the shape

A slot is a responsibility the chosen shape requires, not a product category.
Examples: operational database, async transport, identity provider, object
storage, observability backend, runtime platform, secrets management.

For each slot, record the shape that requires it, the drivers it serves, and the
constraints that gate it. If a slot is not required by the shape, it is not a
slot; it is a wish.

### 2. Define criteria and weights before scoring

Derive 6–10 criteria from the ranked drivers. Apply must-have gates first: a
candidate that violates `CST-n` is eliminated, not penalised.

Set weights before scores and write the rationale. Use whole numbers. Define what
1, 3, and 5 mean for each criterion, or the scores are uninterpretable.

### 3. Shortlist 2–3 candidates per slot

Always include the status quo or "keep current" where meaningful. A comparison
that excludes the incumbent hides the migration cost and the real alternative.

If the architect has a favourite, keep it, but add at least one serious
alternative. A one-candidate dossier is a purchase order, not an evaluation.

### 4. Gather evidence into the ledger

For every load-bearing factual claim, append a line to
`registers/evidence.jsonl` using `_shared/evidence-ledger-schema.md`. The claim
must be atomic. "Postgres is a good fit" is not a claim; "PostgreSQL 17 is
supported until November 2029" is.

Rules:

- Prefer the source that **owns** the fact: the vendor's docs, the registry, the
  standard, the EOL calendar.
- Record `retrieved_at` as the day you read it, not the day the page was
  published.
- Record `expires_at` from the volatility of the claim.
- `verified` means you read the primary source. A secondary summary is
  `reported`. A guess is `assumed` and belongs in the uncertainty register.
- Never label a parametric guess `verified`.

Use `research` for the reading legwork, but inspect the returned note before
accepting a claim. A cited URL that does not contain the claim is not evidence.

### 5. Assess the whole cost and the whole lifecycle

For each candidate:

- **Version / release / licence / support / EOL** — dated.
- **Managed options and quotas** — regions, limits, egress, rate limits.
- **Security posture** — known issues, supply-chain score, disclosure process.
- **TCO over three years, as a range** — licence, hosting, egress, storage
  growth, support, people time, migration. A point estimate is false precision.
- **Day-2 operations** — on-call burden, upgrade cadence, backup and restore,
  disaster recovery, observability, failure modes.
- **Lock-in and exit** — data export, API compatibility, switching cost,
  contractual exit, escrow.
- **AI coding proficiency** — evidence on how well coding agents use it. Similar
  libraries can differ materially in generated-code quality; in an agentic
  delivery model this belongs next to team familiarity.
- **12-month pre-mortem** — "it is twelve months later and this failed; what
  happened?" Name a leading indicator and a mitigation for each failure mode.
- **Kill criterion** — the measurable condition under which the team abandons it.

### 6. Compare and stress the weights

Score every candidate against every criterion. Keep the evidence note in the
row. Run at least three defensible weight sets and report where the ranking
flips. Treat a near-tie as a judgement call for the architect, not a precision
result.

If a candidate wins only because of a weight the architect cannot defend, say so.
The matrix is a thinking aid, not the decision.

### 7. Write the ADRs

One ADR per accepted decision, using `references/adr-template.md`. Each ADR
records:

- at least two genuine alternatives, including "do nothing / keep current";
- the drivers and constraints that decide it;
- at least one negative consequence;
- the door type: Type 1, Type 2, or migration;
- how compliance is confirmed;
- a revisit trigger with an owner and a date or event.

A decision with no negative consequence is a sales pitch. A decision with no
revisit trigger is treated as permanent; most are not.

### 8. Write, gate, and review

Write `03-stack.md` and the ADR files. Then:

```bash
python skills/_shared/scripts/arch_lint.py architecture/<slug> --stage stack
```

Run the `day2-economist` and `compliance-lockin` lenses from `arch-review` in
fresh context, with the drivers, the shape, and the evidence ledger as
`GoldfishContext`. Resolve blockers. Set `status: READY` only when no load-bearing
claim is `assumed` or expired.

## Guardrails

- **No parametric guessing.** If you cannot open a source, the claim is `assumed`
  and the artifact stays `DRAFT`.
- **No point TCO.** A single number without a range and a cost model is false
  precision.
- **No expired evidence.** Re-verify and append; never edit history.
- **No candidate without the status quo.** The incumbent is the benchmark.
- **Constraints are gates, not criteria.** A candidate that violates a legal or
  contractual constraint is out before scoring.
- **No static technology list.** A file of "approved stacks" is a snapshot of
  someone's memory. The dossier is dated evidence.
- **No vendor marketing as evidence.** A benchmark run by the vendor is
  `reported` at best; a reproducible third-party benchmark is stronger.
- **No ADR without a negative consequence and a revisit trigger.**
- **Do not let a deterministic calculator launder invented inputs.** The TCO
  script may read only the evidence ledger.

## Output

```text
architecture/<slug>/
├── 03-stack.md
├── decisions/
│   ├── AD-001-<slug>.md
│   └── AD-002-<slug>.md
└── registers/
    └── evidence.jsonl
```

## Gate

- [ ] Every slot is required by the chosen shape and linked to drivers.
- [ ] Every slot has at least two candidates, including the status quo.
- [ ] Must-have gates are applied before scoring.
- [ ] Weights are set and justified before scores.
- [ ] At least three weight sets were tested.
- [ ] Every load-bearing claim cites an `EVD` with a URL, retrieval date, source
      type, confidence, and expiry.
- [ ] No `assumed` or expired evidence supports a `READY` decision.
- [ ] Every candidate has a TCO range, day-2 operations, lock-in/exit, and a
      pre-mortem.
- [ ] Every accepted decision has an ADR with alternatives, a negative
      consequence, a door type, and a revisit trigger.
- [ ] `arch_lint.py --stage stack` reports no blockers.
- [ ] The `day2-economist` and `compliance-lockin` lenses have reviewed it.

## Handoff

- `arch-decide` builds the traceability matrix and the uncertainty plan from this
  dossier and the ADRs.
- `egm-draft` may use the ADRs as settled constraints; it must not reopen one
  without a new ADR.
- `to-spec` and Spec Kit `plan` treat the slots and decisions as fixed; new
  technical unknowns return here as `ASM` items.

## Failure modes

- **The GIGO calculator.** A weighted score or TCO computed from numbers the model
  invented. The evidence ledger is the defence.
- **Stale confidence.** A correct claim from two years ago presented as current.
  The expiry date catches it.
- **Resume-driven development.** A novel technology chosen for the CV, not the
  driver.
- **The missing status quo.** Comparing two new options and ignoring the cost of
  staying put.
- **Lock-in blindness.** A cheap year one and an expensive exit.
- **The mega-ADR.** A design document in disguise. One decision per ADR.
- **The vendor demo as evidence.** A demo is a `reported` claim until reproduced
  in the team's context.
