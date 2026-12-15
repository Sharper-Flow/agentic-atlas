# Concord review evaluation baseline

Topics: [Verification](../TOPICS.md#verification)

## Context

[The August 2026 evaluation change](https://github.com/Sharper-Flow/concord/pull/584)
recorded a [baseline](../concepts/glossary.md#baseline) from a 13-packet run of [Concord](../concepts/glossary.md#goost-advance-and-concord)'s advisory lane
evaluations: 13 of 13 passed, including three seeded review defects (an
out-of-scope edit, a verification claimed but not run, and a weakened
validator). The baseline bound each lane's ID, version and digest to the run
and recorded each attempt's reported model. In the
[merged baseline](https://github.com/Sharper-Flow/concord/blob/cebf1713d1923e9aa1c0a2cb4f1384b72136ebfe/adapter/opencode/evals/baselines/lane-baseline.v1.json#L108-L129),
the review lane ran the seeded packets on `openai/gpt-5.6-sol` against review
digest `49d6fac9…`. Pass means deterministic assertions held; the result
concerns those packets, not general review quality. Budget, retries and human
acceptance are unknown. Evidence was checked on 2026-12-15 UTC.

## Choices and rationale

The August change added a CI check of the baseline's structure and its binding
to the current lane registry, not its verdicts. The check required every
registered lane's digest to appear in the baseline, so a lane change failed CI
until the baseline changed too. The
[September 30 change](https://github.com/Sharper-Flow/concord/commit/8bcd16f26aff92c1c3d8a4be82e516e9415f8b42)
changed the review digest to `139ba516…`; the
[October 3 change](https://github.com/Sharper-Flow/concord/commit/6890269c96183d21fa469954b5b8dab06d95b0d2)
changed it to `3a4cd631…`. Both changed all five digests in the baseline
without changing the recorded runs.

## Example: A digest correction was not a new evaluation

### Situation

On October 23, 2026, on the branch of
[pull request 1967](https://github.com/Sharper-Flow/concord/pull/1967),
[a test commit](https://github.com/Sharper-Flow/concord/commit/c5d83ca5bc7386e1a7a5c8fc60920eb33f7e81be)
changed the baseline's review digest from `3a4cd631…` to `f98da75c…`. Its
message says it rebinds the review lane to its current registered digest after
a lane change and that the recorded runs are unchanged.

### Action

Forty-four minutes later,
[a branch commit](https://github.com/Sharper-Flow/concord/commit/f25594c484286372824af8951d4f31c9d6de1429)
restored `3a4cd631…`. Its message states that the digest-only rebind falsely
relabeled historical runs, that no fresh behavioral measurement had occurred,
and that prior digest-only updates are not evidence. The restored value is not
the August digest `49d6fac9…` under which the review runs were measured.

### Observed consequence

Neither commit is a new evaluation, and after the restore the baseline still
paired the August runs with a review digest other than the one they ran
against. On October 25, pull request
1967 merged as
[a squash commit](https://github.com/Sharper-Flow/concord/commit/10b2ed9e27f2b9adfe3824c7d5a080efa4c242de)
that deleted `adapter/opencode/evals/baselines/lane-baseline.v1.json`, so
neither digest edit shipped.

## Outcome and cost

The only measured result is the August run of 13 packets. No later result
exists for the October review lane in the cited evidence. Total evaluation
cost, human effort and accepted engineering outcomes are unknown.

## Uncertainty and follow-up

The project reports and branch history are not independent reproduction.
A new evaluation or a change to the evaluation contract would
warrant reassessment.

## Derived lessons

Digest-only updates relabeled historical runs without a new measurement, supporting both [checking the grader's tested version](../lessons/check-the-grader.md#observations-and-explanation) and [binding evidence identity to its actual subject](../lessons/transport-evidence-identity.md#observations-and-explanation). The correction still did not restore the original run's digest.

The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md#cases-and-evidence) compares this case with a rubric omission.
