# One writer per fact is not enough to know the effect

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Insight and context

Give each mutable fact an authoritative writer and make other views
reconstructible, but treat authority, durability and knowledge of effect as
separate properties. A single authority resolves who decides a fact; it does
not guarantee that a committed change is durable or that a caller knows
whether a failed operation changed anything. These cases describe historical
2026 boundaries, not current implementations.

## Observations and explanation

In [Advance's archive case](../experiences/advance-archive-state.md#example-archive-success-conflicted-with-show-and-list),
[issue 348](https://github.com/Sharper-Flow/Advance/issues/348) reports archive
success while subsequent show and list views disagreed and cleanup refused.
The original items' eventual convergence is unknown. A later purge terminated
49 of 49 archived changes with live workflows, while 10 archived, open changes
without workflows remained outside the two repair tools' reach. A separate
[issue 354](https://github.com/Sharper-Flow/Advance/issues/354) reported a
partial write, not an established absence of a write. A later
[read change](../experiences/advance-workflow-store.md#action) reports disk
projections for routine reads and verified disk commits for writes; its
applicability to that archive build is unestablished.

In [Concord's durability case](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint),
the [repair report](https://github.com/Sharper-Flow/concord/pull/1558) describes
a write committed before a checkpoint failed. Conflicting views and an
uncertain committed effect are different problems. Neither case establishes
that a particular storage technology is inherently at fault.

## Applying the lesson

Identify the writer, durability boundary and caller-visible effect status for
each fact. During [parallel migration](../experiences/concord-parallel-migration.md#example-replay-and-ownership-conflict),
[the importer](https://github.com/Sharper-Flow/concord/pull/700) treated an
unchanged replay as a no-op and refused conflicting edits before writing.
Refusal protects ownership but requires reconciliation; a freeze offers simpler
ownership at the cost of interrupting predecessor writes.

Test a committed write whose acknowledgement fails: the next caller must
reconcile a possible effect before retrying. Separately test a stale projection:
rebuild it from the authority and check the terminal proof, not just the reply.

## Evidence and confidence

The incident and repair reports are direct project accounts, not independent
reproductions. Migration evidence concerns tests, not deployed cutover.
Applicability to other storage designs is conditional; costs and several
original outcomes remain unknown.

## Related research and revision

This extends the [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and tests the [system-owned control hypothesis](../README.md#working-hypotheses).
Revisit with reproducible failure injection, cutover outcomes or changed write
and acknowledgement semantics.
