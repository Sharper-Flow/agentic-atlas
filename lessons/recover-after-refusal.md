# Recovery must leave the next ordinary operation usable

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification)

## Insight and context

A refusal or guard must preserve its safety boundary without trapping the next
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
readiness pending. It does not show reduced operator effort.

In [Goost](../experiences/goost-loop-guard.md#example-a-repetition-guard-gave-way-to-narrower-failure-tracking),
the [removal commit](https://github.com/JRedeker/goost/commit/c82987ec98555b8914fc51034659e01ab2536d3a)
said a guard's tool hook interfered with Bash. The mechanism and whether the
guard idea itself was unsuitable remain unknown.
[Concord's refusal repair](../experiences/concord-refusal-replay.md#example-refusal-left-a-replayable-pending-task)
instead retained the refusal while clearing replayable pending parts; its
[probe](https://github.com/Sharper-Flow/concord/pull/1865) reported that
follow-up prompts completed without creating a worker.

## Applying the lesson

Test both a fresh refusal and an already-stuck session: refuse the unauthorized
operation, preserve its reason, then submit an ordinary follow-up and verify
completion without an unauthorized worker. Concord's repair reports this check
through unit tests and the probe. Also inject partial cleanup failure and check
that a subsequent refusal can retry safely; the repair orders its writes for
that case, but no cited report tests it. Keep destructive or ambiguous
recovery with the operator. Independent recovery paths add maintenance and
must not become an unguarded second mutation route.

## Evidence and confidence

The sources are project reports and commits, not independent reproductions.
Concord's synthetic-provider probe covers one host version; the full local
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
