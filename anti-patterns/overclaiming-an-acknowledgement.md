# Overclaiming an acknowledgement

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
[Verification](../TOPICS.md#verification)

## Temptation and mechanism

A short status lets callers proceed without knowing how a tool stores its
results. Trouble starts when `recorded` promises evidence the next reader
cannot retrieve, or when an adapter translates a failed response into a
promise that nothing changed. The recurring mistake is inferring more than
the acknowledgement establishes, not a shared storage defect.

## Cases and evidence

### Archive success did not settle whether cleanup could proceed

In [Advance's archive case](../experiences/advance-archive-state.md#example-archive-success-conflicted-with-show-and-list),
the [reporter](https://github.com/Sharper-Flow/Advance/issues/348) saw archive
return shipped and release done, while `show` reported archived, open and
release pending, and `list` reported draft. Workflow termination refused because the change was archived;
worktree deletion refused because it was not terminal.

The [August 4 cleanup](https://github.com/Sharper-Flow/Advance/issues/348#issuecomment-5180650883)
terminated 49 running workflows for archived changes, but neither repair tool
resolved 10 archived, open changes without workflows. A
[later change](https://github.com/Sharper-Flow/Advance/commit/05907bbc33d57e9e1eb22efdfdfaa7547ea021a3)
required a matching archive bundle and archived state. Whether the original
views ever agreed is unknown.

### A recorded test run was invisible to its consumer

In [Advance's evidence handoff](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report),
the [test tool returned run IDs](https://github.com/Sharper-Flow/Advance/issues/325)
marked `recorded`. The report could not resolve them. The gate blocked
acceptance rather than trusting the label. Two changes shipped after manual
attestation replaced registry checks. On
[recurrence](https://github.com/Sharper-Flow/Advance/issues/325#issuecomment-5152514811),
new attestations did not clear the blockers. The reporter attributed eventual
acceptance to an earlier disposition for an older run, not proof of the new run.

### A failed response did not rule out a committed write

Concord's [abandonment adapter](../experiences/concord-durable-acknowledgement.md#context)
[reported no effect](https://github.com/Sharper-Flow/concord/pull/1553) for
exit code 1, which covered both a refused abandonment and a durability failure
after the abandonment committed. The repair report names the risk that a
coordinator could treat a closed attempt as open; it reports no observed
coordinator harm.

On a separate [installation-key path](../experiences/concord-durable-acknowledgement.md#uncertainty-and-follow-up),
a [fault fixture](https://github.com/Sharper-Flow/concord/pull/2264) made the
driver commit a revision while rollback reported an error, yet callers were told
that nothing changed and retry was safe. A project reviewer saw the fixture
test fail 40 of 40 times with the fix disabled; that is repetition within the
project, not independent reproduction. The abandonment and installation-key
repairs both report a possible effect. These paths illustrate risk in one
project, not two observed operational incidents.

A countercase comes from the same store. Its [old post-commit checkpoint](../experiences/concord-durable-acknowledgement.md#example-a-reader-blocked-a-post-commit-checkpoint)
failed after commit but reported a possible effect instead of ruling one out.
The [replacement](https://github.com/Sharper-Flow/concord/pull/1558) removed
the checkpoint; the report says an `fsync` failure during a durable commit is
no longer reported as a possible effect.

## Warning signs and costs

Look for conflicting reads, manual attestations after apparent success and one
error code covering both refusal and commit. The Advance reports document
blocked cleanup and extra work to reach acceptance; the Concord reports
document a named risk and a fixture failure. None establishes a
common cause, independent reproduction or prevalence. Operational acceptance
of the Concord repairs, total attempts, human effort and cost per accepted
result are unknown.

## Alternatives and exceptions

If the caller only needs to know that a queue accepted a request, a receipt
can suffice. For completion, distinguish [who owns the fact from what the caller knows](../lessons/one-writer-per-fact.md#observations-and-explanation).
Check [which evidence the next reader can resolve](../lessons/transport-evidence-identity.md#observations-and-explanation)
and [reconcile uncertain writes before retrying](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry).
Extra reads cost time and can themselves be stale. Reconsider readback if the
operation demonstrably guarantees the property the next step needs, including
under interruption. When a reader cannot resolve the claimed evidence,
[when to escalate](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open.
