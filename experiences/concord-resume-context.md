# Concord resume context

Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

From August to November 2026 and in subsequent amendments, [Concord](../concepts/glossary.md#goost-advance-and-concord) changed what agents could recover when
resuming work, balancing bounded context against access to evidence, plans
and next actions. Acceptance criteria and who applied them are unknown. The
pull-request examples describe Concord at the time of each change; the
decision example identifies the later revision it cites.

## Choices and rationale

Concord first made a context limit explicit, then simplified overlapping agent
reads into one resume view. The simplification retired some reads without
replacement; its pull request cites an external planning system's ownership of
planning as the reason.
About three weeks later, a documents view restored on-demand access to some of
those documents without changing the default step view. The follow-up plan
format change then had to stop revalidating stored plans against the new
schema so that older plans stayed readable.

## Example: An over-limit resume refuses a dispatch packet

### Situation

Over-limit context was silently absent.

### Action

On October 16, [PR 1719](https://github.com/Sharper-Flow/concord/pull/1719)
made over-limit context explicit rather than silently absent. It retained
valid terminal evidence and refused to build the dispatch packet when context
was marked unavailable.

### Observed consequence

The PR reports a targeted run of 120 adapter tests
passing. The report addresses behavior at the limit, not how often users
encountered it or whether a human accepted a particular result.

## Example: One resume view retires overlapping agent reads

### Situation

Agent reads overlapped.

### Action

On November 5, [PR 2317](https://github.com/Sharper-Flow/concord/pull/2317)
consolidated overlapping reads around one resume view. Agent reads of plans,
clarification answers and other facts retired without replacement. Gates kept
internal reads, mutations supplied next actions, and resume supplied steps.

### Observed consequence

The PR reports passing store and adapter suites. This was a deliberate
simplification; the evidence does not establish that it caused a user-visible
failure or how frequently missing facts mattered.

## Example: Authorized readers request stored documents on demand

### Situation

Earlier diagnoses retained only an exit marker, so they read as absent.

### Action

On November 28, [PR 2498](https://github.com/Sharper-Flow/concord/pull/2498)
added an on-demand documents view for authorized readers. It returns stored
plan, clarification and diagnosis documents with their recorded versions,
while retaining the default step view and boot shape. The view did not serve the
removal-scope document.

Later that day, [PR 2500](https://github.com/Sharper-Flow/concord/pull/2500)
changed the recorded plan format to structured outcomes with evidence and
dependencies, touched paths and decisions. Its step gate stopped revalidating
stored plans against the new schema, so plans recorded earlier still completed
their step and read back as stored. It also amended the law from PR 2317 that
said Concord read back no plan, clarification or diagnosis document.

### Observed consequence

PR 2498 reports regressions failing before and passing
after the change for the documents view and diagnosis, and 272 local adapter
tests. Those reports do not establish independent reproduction.

## Example: Core-derived boot replaces summary-carried authority

### Situation

[CD-0016](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0016-context-continuity.md#L24-L41),
dated August 11, 2026 and subsequently revised, states: “Product and workflow
authority is never carried by a model summary. Summaries are advisory and lossy.”
The inferred pressure was to resume current work without trusting a lossy
summary as authority.

### Action

The current decision retires continuity snapshots, `checkpoint_context`,
`cross_context_boundary` and their two context tables.
[CD-0252](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0252-session-boot-renders-the-resume-plan-and-handoff.md#L19-L79)
specifies a core-derived boot packet for explicitly selected work, containing
the resume plan and addressed handoff frontier from one store revision.

### Observed consequence

The packet must fit 65,536 bytes; oversized documents become references to
canonical reads rather than truncated text. References must be reconstructed
and checked, and consequential actions reread current state. These are current
decision requirements, not a measured resumption success rate.

## Outcome and cost

The PRs report test results, not a count of human-accepted outcomes. Acceptance
criteria and who applied them, total attempts, human effort and total cost are
unknown. The access changes do not establish adoption or user impact.

## Uncertainty and follow-up

These are author-reported changes and tests, not independently reproduced
results. The [planning store case](concord-planning-store-choice.md#example-retain-the-authority-and-repair-the-planning-path)
records the reported reason for restoring access: implementers and reviewers
could not read stored plans and clarification answers. The records do not
establish how often missing access caused a user-visible failure.

## Derived lessons

The step view, explicit over-limit refusal, later documents view and
core-derived boot packet illustrate [the distinction between bounded next
steps and accessible working state](../lessons/restore-working-state.md#observations-and-explanation).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places the core-derived boot packet under the pressure toward state outside the
chat.
