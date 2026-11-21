# ISO/IEC 25010:2023 coverage checklist

Use this as a prompt for elicitation, not as a score. For each characteristic,
either link a quality-attribute scenario or write `N/A` and a reason. Do not
weight the characteristics; weights belong to the ranked drivers.

## Functional suitability

- Functional completeness, correctness, appropriateness.
- Ask: which outcomes are table stakes, and which are out of scope?

## Performance efficiency

- Time behaviour, resource utilisation, capacity.
- Ask: what is the p95 and p99 at peak? What is the unit cost per request or per
  tenant? What is the growth curve?

## Compatibility

- Co-existence, interoperability.
- Ask: what must this integrate with, and which versions are non-negotiable?

## Interaction capability

- Appropriateness, recognisability, learnability, operability, user error
  protection, user engagement, inclusivity, user assistance, self-descriptiveness.
- Ask: who operates this under time pressure, and what does a mistake cost?

## Reliability

- Faultlessness, availability, fault tolerance, recoverability.
- Ask: what is the recovery time and recovery point? What happens when a
  dependency is down? Is the failure visible?

## Security

- Confidentiality, integrity, non-repudiation, accountability, authenticity,
  resistance.
- Ask: what is the threat model, who is trusted, what is the audit trail, and
  which regime applies?

## Maintainability

- Modularity, reusability, analysability, modifiability, testability.
- Ask: what change is most likely in the next year, and what does it touch?

## Flexibility

- Adaptability, scalability, installability, replaceability.
- Ask: what must scale independently? What must be replaceable without a
  rewrite? What is the exit path?

## Safety

- Operational constraint, risk identification, fail-safe, hazard warning,
  safe integration.
- Ask: can this system cause harm, and what are the fail-safe requirements?

## Common failures

- Treating the characteristic name as a requirement ("must be secure").
- Covering only usage scenarios; omitting change, fault, and growth.
- Assigning weights to characteristics instead of drivers.
- Marking `N/A` without a reason that a regulator or operator would accept.
- Ignoring the operational and economic characteristics because they are not in
  the software-quality model; capture them as constraints or targets.
