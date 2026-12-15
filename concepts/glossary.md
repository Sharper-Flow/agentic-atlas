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
self-attestation. Separate execution does not by itself ensure independent
requirements, evidence or judgment.

- Grounding: a [seeded-fault study](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
  reports that a fresh-context verifier found more faults than the builder's
  tests. Advance's [later reading](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence)
  notes that the other provider's model only replaced the verifier and was
  also weaker, so the study cannot separate context from model independence.
  Advance's [independent-acceptance hypothesis](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers)
  warns that shared assumptions can still yield false acceptance.

## Accepted result

The outcome accepted for the work, against which cost and quality are judged,
rather than an attempted result.

- Grounding: Advance's [unrun evaluation design](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts)
  defines acceptance by an independent check and counts failed attempts in
  total cost.

## Fan-out

A model's estimate of how many systems one person can supervise under its
assumptions, not a universal capacity or a safe agent count.

- Grounding: [Crandall and Cummings](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness), equations 4–5 and comparison.

## Neglect time

In supervisory-control models, the time a robot can be left without
interaction before its performance falls below a threshold. Measured time
between interactions need not represent this capability.

- Grounding: [Perkins et al.](../library/human-supervision/perkins-fan-out-revisited.md#separating-robot-capability-from-human-return-time-changes-the-model), §§II–III.

## Peak request context

The largest amount of information visible to a model in any one request in a
specified run. It is distinct from total input across requests and attempts,
and a lower peak alone does not establish a lower cost per accepted result.

- Grounding: Advance's [proposed context measures](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness)
  separate the largest request from total input across attempts; the
  [delegation and verification synthesis](../syntheses/advance-delegation-and-verification.md#worked-example-a-scoped-change-with-an-ambiguous-rule)
  notes that a lower peak can coexist with higher total cost.

See the [subject map](../TOPICS.md) and [evidence guide](../docs/evidence.md).
