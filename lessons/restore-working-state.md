# Restore working state, not just the next step

Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Insight and context

A compact next-step list helps an agent resume, but a recovery [handoff](../concepts/glossary.md#handoff) also
needs access to the facts, decisions and evidence behind that step. Bounded
context and complete [working state](../concepts/glossary.md#working-state) are different requirements.

## Observations and explanation

In [one Advance session](../experiences/advance-report-truncation.md#example-three-worker-returns-lost-their-middle),
three oversized worker returns lost their middle when the parent kept only
their heads and tails. The [issue](https://github.com/Sharper-Flow/Advance/issues/422)
reports hidden findings, not a measured effect on accepted work.

[Concord](../concepts/glossary.md#goost-advance-and-concord)'s current decisions state that a model summary never carries workflow
authority and specify a bounded boot packet derived from its store
([core-derived boot](../experiences/concord-resume-context.md#example-core-derived-boot-replaces-summary-carried-authority));
these are decision requirements, not a measured resume success rate.
Concord's [step-oriented resume](../experiences/concord-resume-context.md#example-one-resume-view-retires-overlapping-agent-reads)
deliberately retired several agent reads. Later, an
[on-demand documents view](../experiences/concord-resume-context.md#example-authorized-readers-request-stored-documents-on-demand)
returned stored plan, clarification and diagnosis documents while preserving
the default step view; earlier diagnoses kept only an exit marker and read as
absent. Separately,
an [over-limit context path](../experiences/concord-resume-context.md#example-an-over-limit-resume-refuses-a-dispatch-packet)
marked context unavailable and refused dispatch rather than silently treating
it as absent. The [documents PR](https://github.com/Sharper-Flow/concord/pull/2498)
reports regression tests, not user adoption. A
[private planning record](../experiences/concord-planning-store-choice.md#example-retain-the-authority-and-repair-the-planning-path)
names plans unavailable to implementers and reviewers as one gap that
motivated restoring access.

## Applying the lesson

Test a real handoff: interrupt a worker after a decision and a finding in the
middle of its report; resume another agent with the next step and require it to
retrieve and use both facts before acting. Test an absent document separately
from an unavailable or truncated document: neither an unavailable read nor a
truncated result should be reported as a complete absence. On-demand retrieval
saves default context but adds latency and requires authorization,
discoverability and explicit failure handling.

## Evidence and confidence

The issue is a report from one session; Concord's project-authored PRs report
specific tests. Neither independently reproduces end-to-end recovery quality.
Costs, acceptance and frequency are unknown; these examples do not prove that
the step-only view caused a user-visible failure.

## Related research and revision

This qualifies the [structured-records hypothesis](../README.md#working-hypotheses):
structure alone does not guarantee access. Compare accepted handoffs and total
retrieval cost across bounded designs before drawing a broader conclusion.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure toward state outside the chat.

What the writer of a handoff should read is the subject of
[write each handoff from the record](write-handoffs-from-the-record.md).
