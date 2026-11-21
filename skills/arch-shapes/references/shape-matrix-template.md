---
status: DRAFT
schema_version: 1
slug: <slug>
updated: <YYYY-MM-DD>
upstream: [00-frame.md, 01-drivers.md]
---

# <System> — Candidate Shapes

## 1. Option set

At least three options. `OPT-A` is always the boring baseline: the lowest-novelty
shape that plausibly meets the drivers. Count innovation tokens; they are a
budget, not a score.

| ID | Name | One-line shape | Innovation tokens | Boring baseline? |
| --- | --- | --- | --- | --- |
| OPT-A | <e.g. modular monolith> | <one line> | 0 | yes |
| OPT-B | <e.g. service-based> | <one line> | 1 | no |
| OPT-C | <e.g. event-driven> | <one line> | 2 | no |

## 2. Structural difference table

Two options are distinct only if they differ on at least two of these axes. If
they differ only in naming, merge them.

| Axis | OPT-A | OPT-B | OPT-C |
| --- | --- | --- | --- |
| Deployment units | | | |
| Data ownership | | | |
| Consistency model | | | |
| Failure domain | | | |
| Scaling axis | | | |
| Team ownership (Conway) | | | |

## 3. Option details

### OPT-A — <name>

- **Topology:** <modules, services, data stores, integration style>
- **Deployment units:** <what ships together and what ships independently>
- **Data ownership / consistency:** <who writes which data; strong or eventual>
- **Failure domains:** <what fails together; blast radius>
- **Scaling axis:** <what scales independently and what does not>
- **Innovation tokens spent on:** <the novel technologies and the differentiator they serve>
- **What would force us off this:** <the measured condition that makes the boring baseline untenable>
- **Sensitivity points:** <parameter → quality attribute>
- **Trade-off points:** <parameter → two attributes in opposite directions>
- **Risks:** <problematic or unmade decisions>
- **Non-risks:** <good decisions resting on assumptions>
- **Where it breaks first:** <the first driver to fail as load or requirements grow>
- **12-month reversibility:** <what it costs to unwind; Type 1 / Type 2 / migration>

### OPT-B — <name>

(Copy the same labels. Do not leave any label empty.)

### OPT-C — <name>

(Copy the same labels. Do not leave any label empty.)

## 4. Driver-by-option assessment

Score against the drivers from `01-drivers.md`, not against a feature checklist.
Use `meets / partial / fails` or a 1–5 anchored scale; define the anchors before
scoring. Every top-5 driver must appear.

| Driver | Weight | OPT-A | OPT-B | OPT-C | Evidence / rationale |
| --- | --- | --- | --- | --- | --- |
| DRV-1 | <weight> | | | | |
| DRV-2 | | | | | |
| DRV-3 | | | | | |
| DRV-4 | | | | | |
| DRV-5 | | | | | |

## 5. Sensitivity analysis

- **Weight set A:** <weights; outcome>
- **Weight set B:** <weights; outcome>
- **Weight set C:** <weights; outcome>
- **Near-ties:** <options whose order flips within a defensible weight range>
- **Decision sensitivity:** <the one weight or assumption that most changes the answer>

## 6. Divergence review

- **Structural difference test:** pass / fail — <how many axes, which options>
- **Strawman test:** pass / fail — <could an advocate defend each option?>
- **Boring baseline:** yes / no — <why this is genuinely the lowest-novelty option>
- **Findings addressed:** <what changed after the divergence critic>

## 7. Recommendation (provisional)

- **Recommended option:** <OPT-x>
- **Why:** <the two or three drivers that decide it>
- **What would change it:** <evidence or condition>
- **What remains for `arch-stack`:** <slots that need a technology decision>

## 8. Gate

- [ ] At least three options, one of them a defensible boring baseline.
- [ ] Options differ on at least two structural axes.
- [ ] Every option names sensitivity points, trade-off points, risks, non-risks,
      where it breaks first, and reversibility.
- [ ] Every top-5 driver is assessed against every option.
- [ ] Sensitivity analysis shows at least three defensible weight sets.
- [ ] A fresh-context divergence critic has checked for strawmen and branding
      variants.
