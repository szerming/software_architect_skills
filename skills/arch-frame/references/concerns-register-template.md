# Stakeholder and Concern Register

Every concern has a stakeholder, an owner, and a decision right. A concern with
no owner is a risk; a stakeholder with no concern is probably missing from the
frame.

Use the ISO/IEC/IEEE 42010 stakeholder categories as a checklist: users,
operators, acquirers, owners, suppliers, developers, builders, maintainers.
Add regulators, auditors, and the people who pay for the system where relevant.

| ID | Stakeholder | Concern | Owner | Decision rights | Linked QAS |
| --- | --- | --- | --- | --- | --- |
| STK-01 | <role or named person> | CON-01: <what they care about, in their words> | <who answers for it> | <decides / consulted / informed> | <QAS-... or blank> |
| STK-02 | | CON-02: | | | |

## Coverage checks

- [ ] Every stakeholder category that applies is represented.
- [ ] Every concern names the stakeholder who holds it.
- [ ] Every concern has an owner who can answer for it.
- [ ] Decision rights are explicit; "everyone" is not a decider.
- [ ] No concern is a disguised solution ("we need Kafka" is a proposal, not a
      concern).
- [ ] Concerns are written in the stakeholder's language, not the architect's.
