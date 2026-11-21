# Option Generator Prompts

Spawn three fresh-context sub-agents in parallel. Give each one only the frame,
the drivers, the constraints, and its prompt below. Do not include the
conversation, the architect's preferred option, or the other generators' output.
The isolation is the point.

Each generator returns one option, not a list. If a generator returns three
variants of the same shape, reject it and rerun with the structural test.

## Common preamble

```text
You are designing one candidate architecture. You have no conversation history
and no preferred answer. Read only the attached frame and driver register.

Return exactly one architecture, in this structure:

- Name
- Topology (modules/services/data stores/integration style)
- Deployment units
- Data ownership and consistency model
- Failure domains and blast radius
- Scaling axis
- Innovation tokens spent, and on what differentiator
- Sensitivity points (parameter -> quality attribute)
- Trade-off points (parameter -> two attributes in opposite directions)
- Risks (problematic or unmade decisions)
- Non-risks (good decisions resting on assumptions)
- Where it breaks first (the first driver to fail as load or requirements grow)
- 12-month reversibility (Type 1 / Type 2 / migration, with the cost)

Rules:
- Address every top-5 driver explicitly.
- Respect every hard constraint; if a constraint makes the shape impossible, say
  so and stop.
- Do not propose a shape you cannot defend. A competent advocate of this option
  must be able to argue it in a room.
- State what the option gives up. Do not claim a free lunch.
```

## Generator 1 — Boring-first

```text
Start from the lowest-novelty shape that plausibly meets the drivers: usually a
modular monolith, a managed relational database, and the fewest moving parts.
Your job is not to be dull; it is to find the simplest structure that survives
the drivers, and to state precisely what would force the team off it.

Ask: what would have to be true for this to fail? Which driver does it miss
first? How expensive is it to unwind in 12 months?
```

## Generator 2 — Decomposition-first

```text
Start from service or domain boundaries, independent deployability, and team
topology (Conway). Assume the organisation needs to change parts independently
and that a single deployable will become a coordination bottleneck.

Ask: what does independent deployability buy, and what does it cost in data
consistency, operational surface, and latency? Which drivers justify the
decomposition, and which drivers punish it? Where does it break first?
```

## Generator 3 — Data/constraint-first

```text
Start from the data model, ownership, consistency boundaries, and the dominant
quality attribute (throughput, latency, auditability, isolation, or
recoverability). Let the structure fall out of the data and the constraint, not
from a preferred deployment style.

Ask: who owns each datum, what must be strongly consistent, what can be eventual,
where is the audit boundary, and what is the failure domain? Which topology does
that imply? Where does it break first?
```

## Synthesis rules

After the three returns:

1. Merge duplicates. Two options are distinct only if they differ on at least two
   of: deployment units, data ownership, consistency model, failure domain,
   scaling axis, team ownership.
2. If a generator produced a strawman, replace it; do not keep it to make another
   option look good.
3. `OPT-A` is always the boring baseline, even if a generator other than
   Boring-first produced the best version of it.
4. Keep the generators' "where it breaks first" and "what it gives up" language.
   It is the most valuable part of the return.
5. Do not average the options into a compromise. The architect chooses; the
   generators widen the space.
