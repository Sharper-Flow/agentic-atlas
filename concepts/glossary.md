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

- Grounding: [fresh-context seeded-fault study and limits](../library/advance/execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider),
  with its [correction](../library/advance/governance/transfer-screen.md#small-studies-do-not-separate-context-and-model-independence):
  the other-provider model replaced the verifier, confounded by capability;
  [shared-assumption risk](../experiences/advance-hypotheses.md#hypotheses-and-disconfirmers).

## Accepted result

The outcome accepted for the work, against which cost and quality are judged,
rather than an attempted result.

- Grounding: [proposed acceptance and all-attempt cost](../library/advance/briefs/seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts).

## Peak request context

The largest amount of information visible to a model in any one request in a
specified run. It is distinct from total input across requests and attempts,
and a lower peak alone does not establish a lower cost per accepted result.

- Grounding: [Advance's proposed context measures](../experiences/advance-architecture-design.md#context-budget-and-the-cost-of-correctness).

See the [subject map](../TOPICS.md) and [evidence guide](../docs/evidence.md).
