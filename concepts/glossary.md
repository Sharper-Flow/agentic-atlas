# Glossary

These are working terms for this collection, grounded in its
[charter](../README.md#what-this-is). Preserve an author's own term and meaning
at its source; explain a difference rather than silently translating it into a
local definition. Add aliases only when their meaning is supported.

Record a supported alias under its term as a shape like this, not a claim:
`Alias: source term — [source record](../library/record.md#claim-heading); meaning difference`.

## Term template

Copy into this glossary; replace prompts with supported details and omit an
unsupported alias.

```markdown
## [Term]

[Working meaning and scope; distinguish nearby concepts.]

- Grounding: link the charter section or specific source claim heading and
  locator that supports the meaning.
- Alias, if supported: author's term, source claim and any difference in meaning.
```

## Agent

An AI system doing work toward a goal; distinguish the agent from the model and
from the harness around it.

## Harness

The surrounding system that directs, informs, coordinates and checks agent
work; not the model itself.

## Context

Information an agent has for a task, including its relevance and correctness,
not merely its size.

## Evidence

Source material supporting or challenging a claim; distinct from a finding,
hypothesis, proposal or approved decision.

## Independent verification

Checking a result separately from the agent that produced it; distinct from
self-attestation.

## Accepted result

The outcome accepted for the work, against which cost and quality are judged,
rather than an attempted result.

## Fan-out

A model's estimate of how many systems one person can supervise under its
assumptions, not a universal capacity or a safe agent count.

- Grounding: [Crandall and Cummings](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness), equations 4–5 and comparison.

## Neglect time

In supervisory-control models, the time a robot can be left without
interaction before its performance falls below a threshold. Measured time
between interactions need not represent this capability.

- Grounding: [Perkins et al.](../library/human-supervision/perkins-fan-out-revisited.md#separating-robot-capability-from-human-return-time-changes-the-model), §§II–III.

See the [subject map](../TOPICS.md) and [evidence guide](../docs/evidence.md).
