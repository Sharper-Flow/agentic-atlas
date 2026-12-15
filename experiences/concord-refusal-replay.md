# Concord native subtask refusal replay

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

Before [Concord retired its worker launcher](https://github.com/Sharper-Flow/concord/pull/2168),
its OpenCode adapter refused a Task call, which would start a worker
session, unless a dispatch window was open. In the
[October 2026 workflow change](https://github.com/Sharper-Flow/concord/pull/1967),
the project describes the window as recording the attempt, packet digest and
claimed worktree before any worker exists; without it, a native Task could
start a worker that no authorization covers. Evidence was checked on
2026-12-15 UTC.

## Choices and rationale

The refusal kept unauthorized workers from starting. Its interaction with
subtasks the user queued directly in OpenCode was not handled until the repair
below; the original alternatives are unknown.

## Example: Refusal left a replayable pending task

### Situation

[The October 2026 repair report](https://github.com/Sharper-Flow/concord/pull/1865)
states that after a refusal, OpenCode left the assistant's Task part marked
`running` and the user's subtask part pending, although the refused Task had
started no worker.
Each later prompt collected the pending subtask again, so the refusal repeated,
the session appeared to have a task running, and the session could not be used.

### Action

On refusal, the adapter marks matching unfinished Task parts after the last
finished assistant message as errors carrying the refusal text. It then
replaces each matching pending subtask part with a text part that keeps the
original subtask in metadata. It writes the errors first, so a partial failure
leaves the source in place for the next refusal to retry. It never edits a
retained in-flight worker or an ordinary model Task call, and it rethrows the
original refusal.

### Observed consequence

The report states that new unit tests, covering fresh and already-stuck
sessions, failed before the fix. A synthetic-provider probe against the
installed OpenCode 1.18.35 passed for both a fresh refusal and an already-stuck
session: follow-up prompts completed and no worker session was created. The
local full adapter suite hit its 300-second budget during a slow test; every
test that reported had passed, and the full suite was left to CI. The repair
leaves the old assistant message without a `finish` field, which no longer
causes a replay once nothing remains to collect.

## Outcome and cost

The project reports the probe passing in both conditions. This note does not
establish the CI result, operational acceptance, total attempts, human effort
or cost; they are unknown.

## Uncertainty and follow-up

The probe and tests are project evidence, not independent reproduction. A
synthetic provider on one OpenCode version does not establish behavior for
every provider, host version or session history. Revisit if OpenCode changes
how it replays pending subtasks or Concord changes refusal handling.

## Derived lessons

No lesson is linked yet. Compare refusal cleanup with other replay and session
recovery cases before linking a lesson.
