# One writer per fact is not enough to know the effect

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Insight and context

Give each mutable fact an authoritative writer and make other views
reconstructible, but treat authority, durability and knowledge of [effect](../concepts/glossary.md#effect) as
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
[issue 354](https://github.com/Sharper-Flow/Advance/issues/354) reported a task
update that returned `success: true` while later reads returned old values; a
follow-up found a partial write. A
[July 28 summary of a read change](../experiences/advance-workflow-store.md#action),
which predates the July 31 archive report, reports disk projections for routine
reads and verified disk commits for writes. Whether the archive build included
that change is unestablished.

In [Concord's durability case](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint),
the [repair report](https://github.com/Sharper-Flow/concord/pull/1558) describes
a write committed before a checkpoint failed. Its new test, with a reader
holding a snapshot, reportedly failed on the base commit and passed after the
repair; the report still names an `fsync` failure path not reported as a
possible effect. Conflicting views and an uncertain committed effect are
different problems. Neither case establishes that a particular storage
technology is inherently at fault.

## Applying the lesson

Identify the writer, durability boundary and caller-visible effect status for
each fact. During [parallel migration](../experiences/concord-parallel-migration.md#example-replay-and-ownership-conflict),
[the importer](https://github.com/Sharper-Flow/concord/pull/700) treated an
unchanged replay as a no-op and refused conflicting edits before writing. The
importer's evidence is tests, not deployment, and it was retired on October 31.
We infer that [refusal](../concepts/glossary.md#refusal) protects ownership but requires reconciliation, while a
freeze offers simpler ownership at the cost of interrupting predecessor writes.

Two checks follow. Test a committed write whose acknowledgement fails: the next
caller must reconcile a possible effect before retrying. [Concord](../concepts/glossary.md#goost-advance-and-concord)'s durability
repair reports such a test. Separately test a stale projection: rebuild it from
the authority and check the terminal proof, not just the reply. Advance's
August 6 change required a matching archive bundle as terminal proof, but no
cited report shows this rebuild test being run.

## Evidence and confidence

The incident and repair reports are direct project accounts, not independent
reproductions. Migration evidence concerns tests, not deployed cutover.
Applicability to other storage designs is conditional; costs and several
original outcomes remain unknown.

## Related research and revision

Compare the [proposed MCP retry check](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry):
an error alone cannot establish whether a write took effect.
This extends the [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
and bears on, without testing, the
[system-owned control hypothesis](../README.md#working-hypotheses).
Revisit with reproducible failure injection, cutover outcomes or changed write
and acknowledgement semantics.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from duplicate truth.
