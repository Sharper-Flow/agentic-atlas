# Concord durable write acknowledgement

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Context

Concord needed to distinguish refusal before a write from uncertainty after a
write. [The worker abandonment report](https://github.com/Sharper-Flow/concord/pull/1553)
describes exit 1 for both refusal and post-commit synchronization failure. The
adapter initially reported no effect for both, then reported possible effect
for the latter.

## Example: A reader blocked a post-commit checkpoint

### Situation

[The October 2026 repair report](https://github.com/Sharper-Flow/concord/pull/1558)
describes a reader holding a SQLite write-ahead log snapshot. The reader blocked
a post-commit `TRUNCATE` durability checkpoint even though writes had committed.

### Action

For consequential writes, the repair replaced the checkpoint with
`synchronous=FULL` before `BEGIN` and restored `NORMAL` afterwards. The
earlier checkpoint's original rationale and alternatives considered are
unknown.

### Observed consequence

The report says an old WAL-size test passed even when the WAL file was absent.
A pinned-reader predecessor-import test failed on the base after 5.8 seconds
and passed after the change. That comparison tests the stated reader condition;
the report does not establish independent reproduction or all storage failures.

## Outcome and cost

The project reported the regression passing after the change. Operational
acceptance, total attempts, human effort and cost are unknown.

## Uncertainty and follow-up

A separate [fault-injection report](https://github.com/Sharper-Flow/concord/pull/2264)
in November 2026 found rollback uncertainty on an installation-key path: a
revision persisted despite a rollback error, and retry waited for reconciliation.
That later case limits assumptions about failed operations; it is not the same
incident. Evidence was supplied as checked on 2026-12-15 UTC. Revisit when
transaction durability or failure reporting changes.

## Derived lessons

Compare the checkpoint and rollback cases with other uncertain-effect
boundaries before linking a lesson.
