# Concord dispatch timeout and replay

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Cost and models](../TOPICS.md#cost-and-models)

## Context

In October 2026, Concord used OpenCode's native subtask mechanism to start a
research worker. The model-routing plugin used a 60-second time-to-first-token
(TTFT) timeout to trigger model fallback. The aim was to recover from a stalled
model response, while Concord's dispatch guard prevented an unauthorized worker
from starting. The incident record is private; evidence was checked on
2026-12-15. The full host configuration and original rationale for the timeout
are unknown.

## Choices and rationale

A timeout and fallback can limit waiting for a model that does not respond;
a dispatch window ties a worker to an authorized attempt. Both controls had
plausible purposes, but the timeout was attached to a message that did not
necessarily request model output, and replay carried executable subtask input.
The record does not establish what alternatives were considered when those
controls were introduced.

## Example: A timeout replayed an already-consumed native subtask

### Situation

The private incident record reports two native dispatches on the affected host
shard in the preceding week, both on the same day; both were cancelled around
the 60-second timeout and followed by repeated subtask refusals. Both were
authorized research dispatches for Concord's
[effect-aware retry investigation](concord-effect-aware-retry.md#example-host-cancellations-exhausted-the-investigations-own-limit).
The record details the second: the dispatch started a worker, and about 59
seconds later the parent was cancelled and the attempt was recorded as failed. A fallback message then included the same subtask part.
Later prompts repeatedly hit the dispatch guard and failed rather than reaching
the conversation. This is a small, selected observation, not a failure rate for
other hosts.

### Action

The investigation initially attributed the failure to Concord alone, then
corrected that diagnosis after finding the routing timeout in the logs. The
record attributes the cancellation to a TTFT timer armed at message admission:
the subtask-only message had no text to clear it while the worker ran. Fallback
aborted the parent and replayed the subtask. The guard correctly refused the
replay outside its original dispatch window; unfinished host state then caused
the same refusal on later prompts. The
[related refusal case](concord-refusal-replay.md#example-refusal-left-a-replayable-pending-task)
describes that same wedge and its Concord repair, not an independent incident.

The [routing repair](https://github.com/Sharper-Flow/opencode-model-routing/pull/21)
started the V1 timer at the first conversation model request rather than message
admission, prevented tool-loop rearming, removed subtask parts from replay, and
blocked destructive timeout recovery for native-subtask-only targets. It kept
the authorization guard intact. A separate
[Concord repair](https://github.com/Sharper-Flow/concord/pull/1865) retained the
refusal while retiring matching replayable parts; the related case describes
its mechanism and host probe.

### Observed consequence

The routing repair reports four defect regressions failing before the fix;
independent review found two further risks that were reproduced and fixed. The
project reports 631 plugin tests passing and lint passing. Its repository had
no configured CI checks for that change. The private incident record reports
that the merged routing plugin was deployed, but running sessions needed a
restart to load it. Deployment alone did not repair persisted replayed parts.
The Concord repair merged separately; the private record reports required PR
checks and main CI passing, but no independent review of that repair.

## Outcome and cost

The two repairs address distinct parts of the chain. The reported tests and
probe establish bounded repair evidence, not an observed successful rerun of
the original research task. The incident was closed. The investigation those
dispatches served closed on reports the operator accepted, but its managed
workflow was cancelled after its attempt limit was exhausted. Attempts beyond those reported above,
human effort, total cost and cost per accepted result are unknown.

## Uncertainty and follow-up

The incident's detailed logs are private and its causal account is first-hand,
not independently reproduced. The public fixes and project test reports are
available, but do not establish the prevalence of the incident or recovery of
actual persisted histories. The routing repair deliberately suppresses TTFT
recovery for native-only targets even for a genuine continuation stall; a
missing agent identity can also leave a conversation round without TTFT
coverage. A later entry in the incident record attributes further worker
cancellations, about 61 seconds after each worker started, to a separate
timeout path in the same plugin that deliberately aborts a subagent session.
The routing repair did not address that path, so it does not establish that
60-second worker cancellations stopped. Revisit on host or plugin changes and
with real recovery outcomes.
Undo can revert file changes as well as session messages, so it is not a
routine, risk-free recovery.

## Derived lessons

This case **extends** [recovery after refusal](../lessons/recover-after-refusal.md#observations-and-explanation): the same refusal wedge had an upstream timeout and replay trigger. Fixing the trigger does not by itself repair persisted history; the linked refusal case supplies the repair evidence.

It **qualifies the scope of** [rechecking harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md#applying-the-lesson): a timeout's actual event boundary also matters when a new message type is introduced. This incident is not evidence that a major upgrade caused the defect.

It **extends** the proposed [error and retry check](../patterns/agent-pitfalls.md#mcp-an-error-response-is-mistaken-for-a-safe-retry) beyond MCP writes: replaying stored executable input can repeat an operation after a timeout. This native-subtask replay was not an MCP retry and does not establish a write effect.
