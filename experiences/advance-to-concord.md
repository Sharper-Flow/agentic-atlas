# From Advance to Concord

Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Verification](../TOPICS.md#verification), [Orchestration](../TOPICS.md#orchestration)

## Context

Concord's [provenance](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/docs/provenance.md#L32-L36) dates its initial design to July 25, 2026 and its public bootstrap to August 7. Later Advance reports informed the design; their dates do not support treating them as the sole trigger for the initial design. The full alternatives and acceptance criteria for replacing Advance are unknown.

## Choices and rationale

Concord's [agent tool-surface decision](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/decisions/CD-0005-concord-agent-tool-surface.md#L10-L27) sought to avoid command sprawl, target paths, repair internals, false success and unbounded context. Its [bootstrap decision](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/decisions/CD-0007-concord-repository-bootstrap.md#L23-L34) describes a standalone product. The initial [README](https://github.com/Sharper-Flow/concord/blob/4a4f7cf2a19637e298492e655795946d03ddbfd9/README.md#L3-L14) describes a minimal CLI without a runtime and prohibits early self-hosting.

## Example: conflicting archive views informed a new authority

### Situation

An Advance archive operation reported success while other views disagreed, blocking cleanup. The specific reports and limits are recorded in [Advance archive state and terminal proof](advance-archive-state.md).

### Action

The Concord [postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interpreted the July 31 archive-status report and the later acknowledgement report as design input for a single authority and durable acknowledgement.

### Observed consequence

The postmortem records a design interpretation of reports, not independent reproduction or proof that Concord fixed the reported sessions. The later reports informed the design after its July 25 start; they cannot alone explain that start.

## Example: an unresolvable test ID informed proof attribution

### Situation

In Advance, a report consumer could not resolve an identifier returned by a test producer, blocking acceptance and release in the reported case. [Advance test evidence handoff](advance-evidence-handoff.md) records the report and recurring workaround failure.

### Action

The Concord [postmortem](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-postmortem.md#L14-L50) interpreted the attribution problem as input for proof tied to a subject and producer. It also considered cross-project burdens, discussed with recovery in [Advance workflow state and recovery](advance-workflow-store.md).

### Observed consequence

The linked cases show why proof attribution and project identity became design concerns. They do not independently establish the effectiveness of the resulting Concord design or distinguish every implementation failure from a broader architectural limitation.

## Outcome and cost

A later [Concord pull request](https://github.com/Sharper-Flow/concord/pull/621) made self-hosting conditional on bootstrap proof; that is a later condition, not evidence of early self-hosting. An October 8 [Advance commit](https://github.com/Sharper-Flow/Advance/commit/c10573e6d3ad771159ea1872f5b477f3c06934a2) recommended the successor, not a record of blanket migration. Acceptance, number of attempts, human effort, total cost and cost per accepted result are unknown.

## Uncertainty and follow-up

The reports and postmortem are project-authored and share underlying incidents; they are not independent reproductions. Human costs, the full set of alternatives and a definitive transition trigger remain unknown. Source summaries were supplied as checked on December 15, 2026 UTC; the original links were not independently fetched for this note. Revisit if original session outcomes, independent reproductions or acceptance evidence become available.

## Derived lessons

None linked yet: comparison with other recorded experiences is needed before selecting a transferable lesson.
