# Concord review evaluation baseline

Topics: [Verification](../TOPICS.md#verification)

## Context

[The August 2026 review evaluation](https://github.com/Sharper-Flow/concord/pull/584)
reported an advisory result of 13 of 13 packets, including three seeded review
defects: scope, an unrun check and validator weakening. The record included
contract digests and model readbacks. The result concerns those evaluation
packets, not general review quality. Model, budget, attempts and human
acceptance are unknown from this account.

## Example: A digest correction was not a new evaluation

### Situation

On the pull-request branch, [a commit](https://github.com/Sharper-Flow/concord/commit/c5d83ca5bc7386e1a7a5c8fc60920eb33f7e81be)
changed only the review digest within the baseline.

### Action

[A later branch commit](https://github.com/Sharper-Flow/concord/commit/f25594c484286372824af8951d4f31c9d6de1429)
restored the digest on October 23. Its author explicitly said there was no new
behavioral measurement. The rationale for the intermediate change is unknown.

### Observed consequence

The correction is not a fresh evaluation. The [October 25 pull request](https://github.com/Sharper-Flow/concord/pull/1967)
merged as [a squash commit](https://github.com/Sharper-Flow/concord/commit/10b2ed9e27f2b9adfe3824c7d5a080efa4c242de)
that deleted `adapter/opencode/evals/baselines/lane-baseline.v1.json`; the
intermediate baseline edit did not ship as the merged result.

## Outcome and cost

The original report describes 13 of 13 advisory packets, not a new result for
the corrected digest. Total evaluation cost, human effort and accepted
engineering outcomes are unknown.

## Uncertainty and follow-up

The project report and branch history are not independent reproduction.
Evidence was supplied as checked on 2026-12-15 UTC. A new evaluation or a
change to the evaluation contract would warrant reassessment.

## Derived lessons

Compare baseline provenance with other evaluation corrections before linking a
lesson.
