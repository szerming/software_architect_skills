# Evidence Ledger Schema

Every load-bearing technology claim in `03-stack.md` resolves to one line in
`registers/evidence.jsonl`. The ledger is append-only; supersede an entry by
adding a new one with the same `claim_id` and a later `retrieved_at`.

## 1. One JSON object per line

```json
{"id":"EVD-01","claim":"Node.js 22 is in active LTS until 2026-10-28","value":"22.x","source_url":"https://endoflife.date/nodejs","source_type":"standard","retrieved_at":"2026-11-21","confidence":"verified","expires_at":"2026-12-21","note":"EOL calendar; recheck quarterly"}
```

Required fields:

| Field | Type | Rule |
| --- | --- | --- |
| `id` | string | `EVD-nn`, unique |
| `claim` | string | One atomic, checkable statement |
| `value` | string | The fact, with version/unit where applicable |
| `source_url` | string | `https://` or `http://` URL that owns the claim |
| `source_type` | enum | `vendor-doc`, `registry`, `standard`, `benchmark`, `analyst`, `reference-call`, `internal` |
| `retrieved_at` | date | `YYYY-MM-DD`, the day the source was read |
| `confidence` | enum | `verified`, `reported`, `assumed` |
| `expires_at` | date | `YYYY-MM-DD`; when the claim should be rechecked |

Optional fields: `note`, `claim_id` (for supersession), `owner`.

## 2. Confidence rules

- `verified` — the source states the claim directly and the agent read it.
- `reported` — a credible secondary source reports it; the primary source was not
  read. Acceptable for market/analyst context, not for version, licence, quota,
  or EOL.
- `assumed` — not sourced. Allowed only in `DRAFT`. A `READY` stack dossier may
  not contain `assumed` evidence for a claim that drives a decision.

Never label a parametric guess `verified`. If the agent cannot open a source, the
claim is `assumed` and belongs in the uncertainty register.

## 3. Source hierarchy

Prefer, in order:

1. The vendor's own documentation, pricing page, or changelog.
2. A registry: npm, PyPI, Maven Central, deps.dev, endoflife.date.
3. A standard or specification: ISO, IETF, W3C, CNCF.
4. A reproducible benchmark or paper, with the method visible.
5. A named reference customer or a documented reference call.
6. An analyst report or the ThoughtWorks Radar, clearly labelled as opinion.

The source that *owns* the fact wins. A blog post summarising an EOL policy is
not the EOL policy. Open the primary source.

## 4. Expiry

`expires_at` is not decorative. Set it from the volatility of the claim:

| Claim kind | Suggested expiry |
| --- | --- |
| EOL / support date | The next known milestone, or 90 days |
| Latest version / release | 30 days |
| Licence terms | 180 days, or the vendor's next terms update |
| Quota / limit | 90 days |
| Pricing | 30–90 days |
| Benchmark | 180 days, and re-run if the workload changes |
| Analyst opinion | The report's publication cycle (e.g. Radar volume) |

`arch-lint` fails a `READY` dossier when a load-bearing claim is past
`expires_at`. Re-verify and append a new line; do not edit history.

## 5. Using the ledger

- In `03-stack.md`, the Evidence column lists `EVD` IDs, e.g. `EVD-01, EVD-04`.
- The detail block for each `TEC` states which claim each ID supports when it is
  not obvious.
- When evidence contradicts a preference, the evidence wins. Record the
  disagreement in the ADR rather than quietly dropping the claim.
- `arch-decide` copies the residual evidence gaps into the uncertainty plan, each
  with an owner and a due date.
