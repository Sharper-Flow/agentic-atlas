# Goost planning loops and response guard

Topics: [Orchestration](../TOPICS.md#orchestration), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In January 2026, Goost, an OpenCode plugin and instruction set, tried two
responses to agents that repeated themselves: an automatic guard that aborted
repetitive responses, and instructions for multi-phase commands. Commit dates
are UTC. The environment, acceptance criteria and who applied them are unknown.
Evidence was checked on 2026-12-15 UTC.

## Choices and rationale

The guard aimed to stop runaway responses automatically without interrupting a
running tool. The instruction changes aimed to end planning loops at phase
transitions in sub-agent orchestration. The cited commits do not record
alternatives that were considered.

## Example: A repetition guard gave way to narrower failure tracking

### Situation

On January 12, Goost's
[anomaly detection change](https://github.com/JRedeker/goost/commit/7d9b573fc47e54c6040f182345c0b524f9d8a256)
targeted runaway responses with repetitive content. Less than two hours later,
a [planning change](https://github.com/JRedeker/goost/commit/e04b042780197e5c27c5f6643bf7bbeb3e8a81c7)
targeted planning loops during phase transitions and recorded the failure as
`planning_loop` in the project's catalog of agent mistakes.

### Action

The [detector](https://github.com/JRedeker/goost/blob/7d9b573fc47e54c6040f182345c0b524f9d8a256/plugin/anomaly.ts#L37-L80)
ran once a response reached a
[default threshold of 20,000 characters](https://github.com/JRedeker/goost/blob/7d9b573fc47e54c6040f182345c0b524f9d8a256/plugin/types.ts#L352-L365),
then after each further 2,000 characters. It sampled 80-character windows at a
40-character stride and aborted the session when a sampled window occurred at
least three times, so it could miss repetitions its samples did not cover. The
commit states that it would not abort during a tool call. The planning change
added synthesis-complete markers, a 500-word limit on output without a tool
call in the preparation command, direct aggregation steps in other commands,
and a rule that the apply command's next output after displaying a contract must be a
tool call.

### Observed consequence

On January 14, the
[removal commit](https://github.com/JRedeker/goost/commit/c82987ec98555b8914fc51034659e01ab2536d3a)
states that the detection work called `setState()` in the before-execution
hook for every tool, not only task tools, and that this interfered with Bash
execution. It removed the detector and convergence tracking with their tests,
deleting 1,532 lines, and kept simple sub-agent failure tracking for
repeated-failure warnings. The commit does not describe the interference
mechanism or cite a reproduction. About two hours later, a
[workflow change](https://github.com/JRedeker/goost/commit/c33a53efd11242a806b58e7da5a118c84c1ce4c3)
replaced the mandatory tool call after a contract with a user confirmation
question and an optional one-line statement of intent.

## Outcome and cost

The guard existed for about 33 hours. The cited evidence does not record how
often it aborted a response, how often planning loops occurred, or whether the
instructions alone stopped them. Acceptance, attempts, human effort and cost
are unknown.

## Uncertainty and follow-up

The commits are primary evidence of the changes and the author's stated
reasons, not a controlled evaluation. Whether the failure lay in the guard's
idea or in its hook scope cannot be separated from this evidence: the removal
names hook scope, yet removed the detector too. Independent reproduction is
unknown. Revisit if tool traces or a later evaluation establish the
interference mechanism or loop outcomes.

## Derived lessons

No lesson is linked yet. Compare the guard's interference and the narrower
tracking with other documented loop-control cases before drawing a
transferable lesson.
