# Concord's effect-aware retry investigation

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Human supervision](../TOPICS.md#human-supervision)

## Context

In October 2026, Concord investigated whether a successful, evidence-backed
workflow step could govern progress while failed worker attempts retried under
bounded existing authority. A per-attempt prompt gave the operator visibility,
but could also ask for approval of execution mechanics without showing what the
failed worker had done. The investigation was not authority to change law or
implement retries. The report and challenge are in Concord's planning record,
which is not public. Source claims below concern the
[pinned source revision](https://github.com/Sharper-Flow/concord/commit/cbc1018792ac86b5444c5ba028c7f61e7ab777ac)
and installed release v17.1.17, not the current system.

## Choices and rationale

The first report compared per-attempt approval, bounded automatic retries and
effect-aware intervention. Unconditional automatic retries could repeat an
external effect after a lost response. Per-attempt approval offered an
opportunity to intervene, but the report found the prompt did not include
failure attribution or effect evidence. The report recommended automatic retry
below the existing three-attempt limit only for a contained failed attempt:
one that could not have produced effects outside Concord's records. It
recommended reconciliation before repeating an operation with possible external
effects, retaining fresh attempt identities, fencing and the escalation wall.

The proposal required a durable record of operator denial before relaxing retry
approval. It did not treat approval of the research result as approval of that
change. A separate implementation and law amendment needed approval.

## Example: An independent challenge narrowed containment

### Situation

The first report inferred that research, review and verification workers were
read-only from their generated agent frontmatter. It also proposed treating an
attempt as contained if no worker turn had run.

### Action

A separate build-agent session challenged the report outside the managed
workflow. The challenger reported rerunning all nine Go and five Bun baseline
tests successfully at the pinned revision. The tests exercised existing retry
approval, fencing and synthetic uncertain-effect recovery, not the proposed
automatic retry. The challenge was independent of the report's authoring, but
was not the typed review-lane challenge required by the research contract.

### Observed consequence

The challenger found that frontmatter was a denylist, not proof that unlisted
tools were unavailable. The
[adapter capability guard](https://github.com/Sharper-Flow/concord/blob/cbc1018792ac86b5444c5ba028c7f61e7ab777ac/adapter/opencode/lane_capabilities.ts#L125-L138)
enforced the allowlist. Only the research lane lacked all run and edit
capabilities; review and verification could run native controls. Whether those
controls could cause effects outside the worktree was untested. A host failure
after child creation also did not establish that no worker turn had occurred;
that proposed exception needed a new recorded fact.

The challenge therefore narrowed the proposal to recorded, enforced
capabilities and explicitly proven no-turn cases. It proposed keeping the
approval for other retries and adding useful failure and worktree information.
The approval prompt's value and the effect of fewer prompts on trust were not
measured.

## Example: Host cancellations exhausted the investigation's own limit

### Situation

The managed research contract required a typed independent review before
completion. Three research-lane dispatches ended as host-reported cancellations
with cause recorded as unknown.

### Action

All three dispatches counted toward the existing non-progress limit. The
challenge reported that the installed instruction to retry with an unchanged
contract did not work at the wall: the store required a convergence basis, and
approval alone could not open it. The challenger proposed a mechanically
derived host-change basis, not an exemption from the count.

### Observed consequence

The required typed review could not run. The operator accepted the two reports
as the investigation result, and the managed work was cancelled rather than
completed through its workflow. The separate challenge did not replace the
missing workflow evidence.

The private records disagree on the cancellations' cause. The incident record
behind the
[dispatch timeout case](concord-dispatch-timeout-replay.md#example-a-timeout-replayed-an-already-consumed-native-subtask)
attributes two of this investigation's research dispatches to a routing
plugin's 60-second timeout. The investigation's closing record still listed
the cause of all three cancellations as unknown. No record establishes the
third cancellation's cause.

## Outcome and cost

Two reports were accepted as the research result, while the managed workflow
did not meet its own completion path. Three managed research dispatches failed;
the separate challenge reported 14 passing synthetic baseline tests. Those
tests establish behavior in their fixtures, not reduced interruptions or safe
automatic retries in production. Total human effort, runtime, spending, and cost
per accepted report are unknown.

On October 30, Concord
[retired its worker launcher and dispatch surfaces](https://github.com/Sharper-Flow/concord/pull/2168).
That later change removes the historical lane and attempt boundary discussed
here; it does not demonstrate that the proposed effect-aware retry policy
shipped or improved operator outcomes.

## Uncertainty and follow-up

The findings and operator acceptance are reported in a private planning record;
the public pinned source and later pull request do not independently verify
those events. The challenger reproduced baseline tests, not the proposed
policy. The safety of native controls, late results after client revocation,
the third cancellation's cause and retry frequency across the live store were
open. Revisit with evidence from an applicable current execution boundary, a
controlled effect-state probe and measured operator outcomes.

The case **supports** the caution in
[Advance's recovery research](../library/advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime):
a failed response does not establish that an external effect did not happen.
It also illustrates the proposed
[MCP error-and-retry check](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry),
without claiming that this investigation tested MCP error handling. The
[action-approval survey](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
reports supervision demand in another population; it does not measure this
proposal or establish that fewer prompts improve trust.

## Derived lessons

The three cancellations **support**
[recovery that leaves the next ordinary operation usable](../lessons/recover-after-refusal.md#observations-and-explanation):
a safety wall can leave infrastructure failures without an appropriate path
forward. The proposed host-change basis was not implemented or tested in this
investigation, so the case does not establish that it would solve the problem.
