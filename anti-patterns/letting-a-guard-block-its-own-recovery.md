# Letting a guard block its own recovery

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification)

## Temptation and mechanism

A broad refusal can protect a boundary, but it can also prevent the repair
needed to satisfy that boundary. A related dependency arises when recovery
queries the component that has failed. Both leave work unable to proceed,
although the admission rule and failed-component dependency are different
mechanisms.

## Cases and evidence

- In historical Concord, a [stale registry pin](../experiences/concord-refusal-replay.md#example-a-stale-registry-blocked-its-own-recovery)
  blocked the contract replacement needed to update that same pin. The repair
  admitted replacement only for the item's own stale pin, but next actions did
  not advertise it. Its operational outcome is unknown. The same record cites
  a later retrospective whose authors report about 17 similar dead ends in four
  days and attribute them to hand-maintained admission rules; it does not
  establish that this issue was among them.
- An [Advance recovery change](../experiences/advance-workflow-store.md#example-recovery-queried-the-workflow-it-needed-to-recover)
  described recovery hanging while querying the poisoned workflow being
  recovered. The changed branch read disk first; reports do not establish that
  the affected sessions recovered.
- In a historical Concord [retry investigation](../experiences/concord-effect-aware-retry.md#example-host-cancellations-exhausted-the-investigations-own-limit),
  three host cancellations counted toward a non-progress limit. The required
  review could not run, and the prescribed unchanged-contract retry could not
  pass the wall. The proposed host-change basis was not tested.

These are project reports, not independent reproductions or prevalence
estimates. The retry investigation's event reports rely on a private planning
record; the public source does not independently establish those events. The
cases do not establish a common implementation cause.

## Warning signs and costs

Check for a refusal that names a repair the same admission rule rejects, a
recovery read that depends on the failed service, or a retry instruction that
cannot pass the limit it reaches. The reported costs include a blocked contract
replacement, a hanging recovery, and a missing required review. Total effort,
accepted operations and cost per accepted result are unknown.

## Alternatives and exceptions

Preserve the refusal while authorizing a narrowly scoped, discoverable repair
and checking that the next ordinary operation works. Test recovery with the
failed component unavailable; an independent path must not become an unguarded
second mutation route. Reconcile possible external effects and retain approval
for destructive or ambiguous recovery rather than bypassing the boundary. See
[recovery after refusal](../lessons/recover-after-refusal.md#applying-the-lesson).
Operational recovery evidence and tests of the proposed retry basis could change
the assessment.
