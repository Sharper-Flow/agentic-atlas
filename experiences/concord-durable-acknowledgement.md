# Concord durable write acknowledgement

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Context

[Concord](../concepts/glossary.md#goost-advance-and-concord) stores workflow state in SQLite and must tell a caller whether a failed
operation had an [effect](../concepts/glossary.md#effect). In October 2026,
[the worker abandonment repair](https://github.com/Sharper-Flow/concord/pull/1553)
reported that one exit code, 1, covered both a refused abandonment and a
durability failure after the abandonment had committed. The adapter reported no
effect for both, so a coordinator could believe that an attempt the core had
already closed was still open. That repair reported a possible effect for the
post-commit case. Evidence was checked on 2026-12-15 UTC.

## Choices and rationale

According to [the store repair report](https://github.com/Sharper-Flow/concord/pull/1558),
Concord decision CD-0050 had made consequential acknowledgements durable with a
post-commit write-ahead log (WAL) checkpoint in `TRUNCATE` mode. CD-0050
rejected switching each transaction to `synchronous=FULL` on the assumption
that a concurrent writer could share the connection. The report states that
the connection pool has exactly one connection, held by the transaction until
commit or rollback, so that assumption did not hold.

## Example: A reader blocked a post-commit checkpoint

### Situation

The [store repair report](https://github.com/Sharper-Flow/concord/pull/1558)
states that a `TRUNCATE` checkpoint cannot finish while another process holds a
WAL read snapshot, and that on a host running many Concord sessions one almost
always does. The checkpoint then failed after the write had committed, with
`store: sync_durable: unavailable: durability checkpoint did not complete`.
An earlier change had already removed the checkpoint from writes outside
CD-0050's consequential list; consequential writes still failed this way.

### Action

The repair sets `synchronous=FULL` before `BEGIN` for consequential writes,
confirms the setting, and restores `NORMAL` on commit or rollback, discarding
the connection if the reset fails. It removes the post-commit checkpoint and
its 20 call sites. The operator chose to merge the repair before amending
CD-0050, whose text still named the old mechanism.

### Observed consequence

The report says the earlier WAL-size test passed even when the WAL file was
absent, so it could not detect the failure. A new test with a reader holding a
snapshot failed on the base commit after 5.8 seconds with the production error
and passed with the change. The report names a remaining gap: if `fsync` fails
during a durable commit, SQLite returns an error but the frames may be
recovered on the next open, and Concord does not report that error as a
possible effect, as the old checkpoint did.

## Outcome and cost

The project reports the regression test and the store and adapter suites
passing after the change. Operational acceptance, total attempts, human effort
and cost are unknown.

## Uncertainty and follow-up

In November 2026, a separate
[installation-key repair](https://github.com/Sharper-Flow/concord/pull/2264)
reported that a fault fixture can make the driver commit a revision while the
rollback reports an error. The earlier code told callers there was no possible
effect and that retry was safe. The repair reports a possible effect and
instructs callers to reconcile database state before retrying. The report
states that a reviewer within the project reproduced the test and saw it fail
40 of 40 times with the fix disabled. This is a different path from the
checkpoint failure. Both paths could return an error after a commit, but
the old checkpoint marked a possible effect while the installation-key path
incorrectly ruled one out. Revisit when transaction durability or failure reporting
changes, or when the `fsync` gap is resolved.

## Derived lessons

The post-commit checkpoint failure supports [separating a fact's authority, durability and known effect](../lessons/one-writer-per-fact.md#observations-and-explanation). The repair report still identifies an uncertain-effect gap for failed durable commits. The abandonment and installation-key paths, which ruled out an effect after a possible commit, illustrate the risk in [overclaiming an acknowledgement](../anti-patterns/overclaiming-an-acknowledgement.md#a-failed-response-did-not-rule-out-a-committed-write); the old checkpoint is its countercase. Neither repair report describes an observed operational incident.
