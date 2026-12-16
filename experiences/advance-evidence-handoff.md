# Advance test evidence handoff

Topics: [Verification](../TOPICS.md#verification), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

[Advance](../concepts/glossary.md#goost-advance-and-concord) needed a test result to be consumable by a report before acceptance and release. On July 25, 2026, [issue 325](https://github.com/Sharper-Flow/Advance/issues/325) reported a break between the producer of a test record and the report consumer. The reporter ran Advance built from its trunk that day. Acceptance was applied by Advance's own acceptance and release gates; other acceptance criteria are unknown.

## Choices and rationale

The test tool returned a run ID with status `recorded`, intended to let a later task report cite durable test evidence that the gates could check. The original design rationale and alternatives are unknown. The reported workaround submitted an updated task report citing the run IDs, then recorded a verification-evidence disposition of `fixed` after that final report; recording it before a later report re-raised the concern. The reporter noted that this replaced registry-verified proof with [operator](../concepts/glossary.md#operator) attestation.

## Example: a recorded test ID could not be resolved by the report

### Situation

In [issue 325](https://github.com/Sharper-Flow/Advance/issues/325), the test tool returned run IDs marked `recorded`, but the report consumer warned that no durable evidence existed for them. The acceptance gate then blocked with `VERIFICATION_EVIDENCE_MISSING`. The reporter observed this on every proof-bearing task in two changes.

### Action

On July 25, the reporter used the disposition workaround for each blocked task. A [later comment](https://github.com/Sharper-Flow/Advance/issues/325#issuecomment-5152514811) reported a recurrence on July 31 and August 1 in a different target project. There, recording `fixed` dispositions for three tasks left the same three blockers. Resubmitting typed task reports with fresh run IDs cleared two; the third report again could not resolve a just-recorded run, and a duplicate-report guard blocked its correction.

### Observed consequence

The returned `recorded` status did not guarantee that the consumer could resolve the run. The disposition workaround unblocked the July 25 changes, but did not clear the later blockers. The comment reports that acceptance completed only because an earlier disposition for that task's older run ID was already durable.

## Example: Proof gains persistence and writer attribution

### Situation

Advance's authors sought evidence that survived a session. The
[January 22 change](https://github.com/Sharper-Flow/Advance/commit/9c85d64b2f5bd69ce7da1f667c879f7ab4aff5d9)
added TDD evidence schemas and persistent phase tracking. Its author claimed
an advantage over Goost because TDD evidence persisted across sessions; that
claim is not an independent comparison.

### Action

By July, Advance's report and acceptance gates attempted to consume recorded
test-run IDs, as the handoff example above describes. On August 4,
[archive proof](https://github.com/Sharper-Flow/Advance/commit/48946c863520dd5dbd02492e4ef0ee8186532934)
was changed to require a workflow-writer-attributable projection envelope and
terminal workflow status, rejecting a stale plain-JSON archived stamp as proof.
A [subsequent correction](https://github.com/Sharper-Flow/Advance/commit/b7a54cda4749c2ceb5dbe058dbfe7591f3c7c7fb)
fixed the proof reader's path after review found it would not find the actual
projection.

### Observed consequence

The archive commit reports a regression for the stale-stamp case, while the
path correction shows why a proof rule also needs to reach the real artifact.
Advance's final [README](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/README.md#L60-L73)
still names fake verification as a failure mode. The sources reviewed here
do not establish a reversal toward weaker binding; this limited review is not
proof that no reversal occurred.

## Outcome and cost

The reporter says the two July 25 changes shipped after manual disposition recovery on every proof-bearing task. The later change reached acceptance only through an earlier durable disposition. Total attempts, human effort and cost are unknown. Both reports come from the same reporter, so they are repeated observations, not independent reproduction.

## Uncertainty and follow-up

The mechanism is unconfirmed. The original report asked whether producer and consumer used different stores, mismatched namespaces or an unconverged asynchronous write. The later comment attributes the third failure to a signal and projection race, and infers that the gate read the latest report's warnings rather than the persisted disposition. The [Concord postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interprets issue 325 as a need for proof tied to an immutable subject and producer. That is a design interpretation of the same report, not independent evidence or proof of a general fix. Revisit if a resolved handoff or reproducible test conditions are documented. Cited public sources were read on December 15, 2026 UTC.

## Derived lessons

The unresolvable recorded test IDs and the later writer-attributable archive proof support [binding evidence to a subject and producer at the consumer](../lessons/transport-evidence-identity.md#observations-and-explanation), though the handoff failure's mechanism remains unconfirmed. The `recorded` status that the report could not resolve is one case of [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md#a-recorded-test-run-was-invisible-to-its-consumer).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
counts persisted, attributable proof as a kept change under the pressure away
from "done" that was not done.
