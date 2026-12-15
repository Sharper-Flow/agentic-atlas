# Concord resume context

Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In 2026 Concord changed what agents can recover when resuming work. The
design had to bound context while preserving useful evidence and actions.
The [experience index](experiences.md) explains the record format.

## Choices and rationale

Concord first made a context limit explicit, then simplified overlapping
agent reads into one resume view. Simplification reduced overlapping surfaces
but also removed access to some facts. A later documents view restored access
to stored documents without changing the default step view.

## Example: An over-limit resume refuses a dispatch packet

On October 16, [PR 1719](https://github.com/Sharper-Flow/concord/pull/1719)
made over-limit context explicit rather than silently absent. It retained
terminal evidence and refused the dispatch packet. The PR reports 120 adapter
tests passing. The report addresses behavior at the limit, not how often users
encountered it or whether a human accepted a particular result.

## Example: One resume view retires overlapping agent reads

On November 5, [PR 2317](https://github.com/Sharper-Flow/concord/pull/2317)
consolidated overlapping reads around one resume view. Agent access to plans,
clarification answers and other facts was retired without replacement at that
time. Gates kept internal reads, mutations supplied next actions, and resume
supplied steps. The PR reports passing tests including store and adapter suites.
This was a deliberate simplification; the evidence does not establish that it
caused a user-visible failure or how frequently missing facts mattered.

## Example: Authorized readers request stored documents on demand

On November 28, [PR 2498](https://github.com/Sharper-Flow/concord/pull/2498)
added an on-demand documents view for authorized readers. It returns stored
plan, clarification and diagnosis documents with their recorded versions,
while retaining the default step view and boot shape. Earlier diagnoses retained
only an exit marker; that marker cannot recover the diagnosis document. The
change did not serve removal scope. The PR reports regressions failing before
and passing after the change for documents view and diagnosis, and 272 local
adapter tests. Those reports do not establish independent reproduction.

[PR 2500](https://github.com/Sharper-Flow/concord/pull/2500) changed the new
plan format to structured outcomes, evidence and dependencies, touched paths and
decisions. It retained old documents as stored rather than revalidating them
against the new schema.

## Outcome and cost

The PRs report test results, not a count of human-accepted outcomes. Acceptance
criteria and who applied them, total attempts, human effort and total cost are
unknown. The access changes do not establish adoption or user impact.

## Uncertainty and follow-up

These are author-reported changes and tests, not independently reproduced
results. The public PR links were supplied as checked on December 15, 2026 UTC;
this record did not independently fetch them. Review the PRs and comparable
usage evidence before inferring a causal failure or user rate. Later changes to
resume or document retention could alter the current behavior.

## Derived lessons

No lesson is linked yet; cross-case synthesis is pending.
