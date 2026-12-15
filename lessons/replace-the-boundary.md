# Replace the boundary when local repair cannot protect the result

Topics: [Intent](../TOPICS.md#intent), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Adoption](../TOPICS.md#adoption)

## Insight and context

Repeatedly fighting a [harness](../concepts/glossary.md#harness) is a reason to examine its boundaries, not proof
that a replacement will work. Compare a local repair with a new boundary around
the actual failure: state ownership, proof attribution or concurrent edits.
Keep useful safeguards and make cutover a separate decision.

## Observations and explanation

[Goost to Advance](../experiences/goost-to-advance.md#example-stale-proposals-prompted-a-refactor-command)
shows a local repair followed by a broader redesign proposal. [Goost](../concepts/glossary.md#goost-advance-and-concord) added a
refactor command for stale proposals; a subsequent
[Advance proposal](https://github.com/JRedeker/goost/blob/61a334493baf8b06a589fe780b3284bd72f200e5/advance/proposal.md#L3-L24)
proposed structured facts, a cache and prose for rationale. The record does not
show that stale proposals motivated the redesign. The artifacts show proposed
approaches and a scaffold, not improved accepted work.

In [Advance to Concord](../experiences/advance-to-concord.md#example-conflicting-archive-views-informed-a-new-authority),
an archive operation reported success while views disagreed. A
[postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50)
treated that report and a later acknowledgement report as input for one
authority and durable acknowledgement. It also treated an
[unresolvable test ID](../experiences/advance-to-concord.md#example-an-unresolvable-test-id-informed-proof-attribution)
as a proof-attribution concern. The archive and acknowledgement reports postdate
Concord's July 25 initial design, and the test-ID report is dated the same day,
so none is shown to have triggered that design. Neither proves a fix.

During [parallel migration](../experiences/concord-parallel-migration.md#example-replay-and-ownership-conflict),
[PR 700](https://github.com/Sharper-Flow/concord/pull/700) made unchanged
replay a no-op and refused conflicting writes. Import covered active work, not
every surface; cutover remained separate. Tests do not establish deployment.

## Applying the lesson

Try a local fix when the owning boundary can detect and repair the failure
without transferring hidden work to users. Consider replacement when repeated
repair still cannot identify authoritative state or connect proof to its
producer. Specify what survives: criteria, rationale, readable records and
required checks. Inventory data, test replay and conflicts, preserve the
predecessor, and define a stop or rollback path before an explicit cutover.
Parallel operation costs maintenance and introduces conflicting ownership;
replacement can reproduce the same fault at a new boundary.

## Evidence and confidence

The project-authored proposals, reports and tests support design history, not
independent reproduction, complete migration or accepted-result savings.
Alternatives and total costs remain unknown.

## Related research and revision

The [evaluation guide](../docs/evidence.md#evaluations) calls for accepted
outcomes and total effort. Revisit when deployment, rollback exercises or
comparable local-fix and replacement outcomes are available.
