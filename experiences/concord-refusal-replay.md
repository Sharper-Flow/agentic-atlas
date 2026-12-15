# Concord native subtask refusal replay

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In October 2026, Concord refused a native subtask when no dispatch window was
open. The intended boundary kept an unauthorized subtask from starting; the
original implementation's alternatives are unknown.

## Example: Refusal left a replayable pending task

### Situation

[The repair report](https://github.com/Sharper-Flow/concord/pull/1865)
describes a refused subtask that left a running assistant and a pending user
task. The next prompt repeated the task and the session became stuck.

### Action

The cleanup marks matching failed replays first, then replaces the matching
pending part. It preserves the refusal and any in-flight worker.

### Observed consequence

The project ran a synthetic provider probe on OpenCode 1.18.35 against both a
fresh and an already-stuck session. The next prompts finished without child
tasks. This probe is project test evidence, not independent reproduction. The
local full suite timed out after 300 seconds, so the report does not establish
that the full suite passed.

## Outcome and cost

The reported probe passed for both stated conditions; full-suite completion,
operational acceptance, total attempts, human effort and cost are unknown.

## Uncertainty and follow-up

Evidence was supplied as checked on 2026-12-15 UTC. The synthetic provider
probe does not establish behavior for every provider or session state. Revisit
if native subtask replay or refusal handling changes.

## Derived lessons

Compare refusal cleanup with other replay and session recovery cases before
linking a lesson.
