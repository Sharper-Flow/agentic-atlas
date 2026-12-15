# Recovery must leave the next ordinary operation usable

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Insight and context

A [refusal](../concepts/glossary.md#refusal) or guard must preserve its safety boundary without trapping the next
ordinary operation. Recovery needs a route that does not require the failed
component, and must not depend on a bypass of the refusal. These cases describe
historical 2026 boundaries, not current implementations.

## Observations and explanation

[Advance recovery](../experiences/advance-workflow-store.md#action) could hang
querying the poisoned workflow it needed to recover; the
[change](https://github.com/Sharper-Flow/Advance/commit/7df37167b3fceb1bfd289c501a8f25e5948cc74f)
read disk first on that path. Separately, the
[recovery-tool summary](../experiences/advance-recovery-tools.md#example-operators-chose-among-overlapping-repair-tools)
reports ten overlapping tools and a narrower replacement, with operations
readiness pending. It does not show reduced [operator](../concepts/glossary.md#operator) effort.

In [Goost](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking),
the [removal commit](https://github.com/JRedeker/goost/commit/c82987ec98555b8914fc51034659e01ab2536d3a)
said a guard's tool hook interfered with Bash. The mechanism and whether the
guard idea itself was unsuitable remain unknown.
[Concord's refusal repair](../experiences/concord-refusal-replay.md#example-refusal-left-a-replayable-pending-task)
instead retained the refusal while clearing replayable pending parts; its
[probe](https://github.com/Sharper-Flow/concord/pull/1865) reported that
<<<<<<< HEAD
follow-up prompts completed without creating a worker.
The [dispatch timeout case](../experiences/concord-dispatch-timeout-replay.md#example-a-timeout-replayed-an-already-consumed-native-subtask)
adds an upstream trigger: preventing the replay did not itself repair persisted
session history.
=======
follow-up prompts completed without creating a [worker](../concepts/glossary.md#worker).
>>>>>>> ac9af2c (Ground the Atlas glossary and link its reading guides)

In [Concord](../concepts/glossary.md#goost-advance-and-concord)'s [stale-registry case](../experiences/concord-refusal-replay.md#example-a-stale-registry-blocked-its-own-recovery),
[issue 1408](https://github.com/Sharper-Flow/concord/issues/1408) reported a
check that refused every workflow action on a work item, including the contract
replacement its own refusal named as recovery. The
[repair](https://github.com/Sharper-Flow/concord/pull/1411) admitted that
replacement for the item's own stale pin only; the item's next actions still
did not offer it, so callers had to know to request it. A
[later retrospective](https://github.com/Sharper-Flow/concord/blob/e18e7b6be0693652dbc08c572fcf4161bd92e61c/.concord/docs/lessons/2026-10-01-a-recurring-defect-shape-needs-root-cause-analys.md#L3-L22)
reported about 17 such dead ends in four days and traced them to admission
rules maintained by hand in four or more places. It does not establish that
issue 1408 was among them.

In Concord's [retry investigation](../experiences/concord-effect-aware-retry.md#example-host-cancellations-exhausted-the-investigations-own-limit),
three host-cancelled research dispatches exhausted the attempt limit meant to
stop non-progress. The installed instruction to retry with an unchanged
contract no longer worked at that limit. The proposed recovery through a host
change was not tested.

## Applying the lesson

Test both a fresh refusal and an already-stuck session: refuse the unauthorized
operation, preserve its reason, then submit an ordinary follow-up and verify
completion without an unauthorized worker. Concord's replay repair reports this
check through unit tests and the probe. Also inject partial cleanup failure and
check that a subsequent refusal can retry safely; the replay repair orders its
writes for that case, but no cited report tests it. Check that the recovery
route appears where callers look for next actions: an admitted but
unadvertised route still depends on outside knowledge. When fixes keep adding
one exception per report, compare the reports for a shared cause before adding
another. Keep destructive or ambiguous recovery with the operator. Independent
recovery paths add maintenance and must not become an unguarded second
mutation route.

## Evidence and confidence

The sources are project reports and commits, not independent reproductions.
The stale-registry repair reports unit tests, and the retrospective is the
authors' own account of a shared cause. Concord's synthetic-provider probe
covers one host version; the full local
adapter suite timed out. The refusal predates Concord's
[October 30 retirement of its worker launcher](https://github.com/Sharper-Flow/concord/pull/2168),
so the repair describes a historical interface. Whether Advance's affected
sessions recovered, and Goost's interference mechanism, remain unknown.

## Related research and revision

This extends the [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and bears on, without testing, the
[environment-enforced rules hypothesis](../README.md#working-hypotheses).
Revisit with deployed recovery outcomes, host-version changes or traces of
guard interference.
