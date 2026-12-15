# Concord worker report identity

Topics: [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Context

Concord required worker results to carry the opaque identity of the authorized
dispatch. The identity let admission associate a result with its dispatch, but
workers had to copy the values exactly. The original choice of that boundary
and alternatives considered are unknown.

## Example: Copied identity rejected substantive results

### Situation

[The incident report](https://github.com/Sharper-Flow/concord/issues/962)
describes three substantive worker results rejected because copied identity did
not match: two omitted suffixes and one dropped a zero. There was no restart.

### Action

In September 2026, [the adapter change](https://github.com/Sharper-Flow/concord/pull/975)
moved four identity fields into the adapter, which obtains them from the
authorized packet. The adapter rejects worker-supplied identity even when the
values are correct.

### Observed consequence

The change reports admission regressions and 314 adapter tests. Previously
rejected results were not accepted retroactively. The tests support the
specified admission boundary; they do not establish that all future worker
results will be accepted.

## Outcome and cost

Three results were rejected in the incident; their subsequent disposition is
unknown. Human effort, total cost and acceptance of later results are unknown.

## Uncertainty and follow-up

The incident and tests are project reports, not independent reproduction.
The evidence was supplied as checked on 2026-12-15 UTC. Revisit the boundary
if dispatch identity or adapter admission changes.

## Derived lessons

Compare this case with other identity and authorization boundaries before
linking a lesson.
