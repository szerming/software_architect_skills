---
status: READY
schema_version: 1
slug: aurora-notes
updated: 2026-11-21
upstream: []
verdict: go
---

# Aurora Notes — Frame

> Illustrative example. Aurora Notes is fictional; the evidence URLs are real
> vendor and registry pages, but the costs and dates are illustrative.

## 1. System of interest

Aurora Notes is the internal knowledge base for a 200-person consultancy with
12 offices and roughly 4,000 consultants. It holds client deliverables, research
notes, proposals, and reusable methods. The system of interest covers ingestion,
search, permissions, and the audit trail. It does not cover the firm's finance,
HR, or CRM systems, though it integrates with them.

## 2. Problem statement

Consultants cannot find prior work. Search is slow and ranks poorly, permissions
are inconsistent across client folders, and there is no reliable audit trail of
who read which client material. The current SharePoint plus custom PHP search
application costs a disproportionate amount to operate and still fails the
firm's client-confidentiality review. If nothing is done, the firm risks losing
a framework contract that requires demonstrable tenant isolation and audit.

## 3. Outcomes and success signals

- **Outcome 1:** A consultant finds the relevant prior deliverable in under 30
  seconds for 80% of searches.
  - Signal: task-based usability test, p80 time-to-find.
- **Outcome 2:** Client material is isolated and auditable by default.
  - Signal: zero cross-client access findings in the next security review.
- **Outcome 3:** Run cost is at or below the current spend at 3× the document
  volume.
  - Signal: three-year TCO range and unit cost per active consultant.

## 4. Non-goals (minimum 3)

- **NG-1:** We will not build a general-purpose document editor; Microsoft 365
  and Google Workspace remain the authoring tools.
- **NG-2:** We will not migrate historical client material older than seven
  years; it stays in the archive with read-only access on request.
- **NG-3:** We will not expose Aurora Notes to clients or external parties in
  this phase.
- **NG-4:** We will not replace the firm's identity provider.

## 5. Stakeholders and concerns

The canonical register is [`registers/concerns.md`](registers/concerns.md).
Summary: six stakeholder groups, six concerns. The constraints that most shape
the architecture are `CON-02` (tenant isolation), `CON-03` (audit), and `CON-06`
(data residency).

## 6. Constraints already known

| ID | Constraint | Source | Applies to | Verification | Consequence of violation |
| --- | --- | --- | --- | --- | --- |
| CST-01 | Client data must remain in the region of the client engagement (EU or US). | Firm data residency policy v4, clause 7 | All client documents and derived indexes | Region inventory at review; automated tag check | Contract breach; client notification |
| CST-02 | The system must use the firm's SSO and role model. | IT standard IT-SEC-12 | All user access | Integration test with the IdP | Access cannot be granted; audit finding |
| CST-03 | The migration must complete before the framework contract renewal on 2027-06-30. | Contract renewal calendar | Delivery plan | Milestone review | Contract renewal at risk |
| CST-04 | No new vendor may hold client data without a signed data-processing agreement. | Procurement policy | All external processors | DPA register | Procurement block |

## 7. Assumptions and open questions

| ID | Statement | Confidence | How to resolve | Owner |
| --- | --- | --- | --- | --- |
| ASM-01 | The current document volume is 30 TB and grows 20% a year. | medium | Storage report from IT operations | Ops lead |
| ASM-02 | Three squads can own three services without new hires. | low | Staffing plan with engineering director | Eng director |
| Q-001 | Does the framework contract require a specific audit format? | — | Ask the client compliance lead | Commercial lead |

## 8. Decision charter

- **Destination:** A signed-off target architecture, a stack selection for the
  search and document-store slots, and ADRs sufficient to start delivery.
- **Decisions in scope:** System topology, search technology, document store,
  tenant-isolation model, migration approach.
- **Decisions out of scope:** Authoring tools, identity provider, CRM, finance.
- **Decider(s):** CTO (accountable), Head of Consulting Operations (business
  owner).
- **Consulted:** Security, Procurement, Client Compliance, two office leads.
- **Informed:** All consultants, IT service desk.
- **Deadline / budget:** Architecture sign-off 2026-12-19; migration budget
  capped at the current three-year run cost.
- **Reversibility:** Type 1 for the tenant-isolation model and the document
  store; Type 2 for the search engine, provided export is tested.
- **Definition of done:** `ARCH-CONTEXT.md` is READY; the CTO and business owner
  approve; every Type 1 decision has an ADR and a revisit trigger.

## 9. Verdict

- **Verdict:** go
- **Rationale:** The problem is real, bounded, owned, and tied to a contract
  deadline. The constraints are specific enough to eliminate options, and the
  business owner is engaged.
- **If kill, what would change it:** A decision to outsource the knowledge base
  entirely, or a contract change that removes the audit requirement.

## 10. Handoff

Next stage: `arch-drivers`. It reads this frame and
`registers/concerns.md`. The open question `Q-001` does not block driver
elicitation, but it must be resolved before the audit scenario is marked READY.
