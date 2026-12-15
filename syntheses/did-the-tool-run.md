# When does a tool denial mean the action did not run?

## Best-supported answer

A denial alone does not establish that an intended effect did not occur. The
answer depends on which check rejected what, when it ran and which execution
paths it covered. A **turn** is the model's continuing interaction; an
**invocation** is one tool call; an **effect** is a change or action produced
by execution. These boundaries can differ: a turn can continue after a denied
invocation, and a check can reject after an effect.

## A veto stopped tested calls, not the turn

In [Charcoal's OpenCode 2.4.1 report](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn),
nine loopback mock runs covered baseline, veto and input rewrite for each of
write, edit and shell. The authors report that vetoes left the new file absent,
the edit fixture unchanged and the sentinel command unexecuted, as checked
through file bytes and process traces. Rewrites changed the input executed.
Every CLI run exited zero, including denials, because the model turn continued.
For this fixture, process exit status alone did not distinguish the effects.

The report also describes [rejection becoming a tool error](../library/charcoal/opencode-v2-tool-hook.md#the-model-received-a-tool-error)
in the next model request; that encoding is specific to the tested adapter.
Atlas checked the report, not the underlying runs; independent reproduction is
unknown. The mock requested one direct call per session, not a live model's
choice or recovery. The fixture was [not a complete sandbox audit](../library/charcoal/opencode-v2-tool-hook.md#the-repeat-was-not-a-complete-sandbox-audit).

## Check timing and coverage change the inference

The [OpenAI Agents Python SDK documentation](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
says the default initial input check runs in parallel and tools may already
have run when it trips. With `run_in_parallel=False`, the check completes
before the agent starts. The same documentation describes
[per-invocation checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
for guarded function tools, output checks after execution, and excludes hosted
and built-in execution tools from the tool-guardrail pipeline. This is a
documented contract, not an observed run; the SDK version and independent
reproduction are unknown.

The [MCP tools specification](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
distinguishes protocol errors from tool execution errors reported with
`isError: true`, but does not establish whether a failed write had an effect.
The versioned specification is not evidence that a particular server conforms.

These sources concern different systems and boundaries, not one stack or a
comparative trial. The OpenCode observation and SDK timing documentation do
not contradict each other: a before-execution veto on a tested invocation and
a parallel check that can finish later answer different questions. Together
they support the inference that a rejection's timing and coverage, plus an
effect-specific check, matter more than the word “denied” or a process status.

## Open question and discriminating test

[How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open. A discriminating test would use a named implementation and
version with a controlled sentinel effect and independent effect inspection.
Compare a forced rejection before a covered invocation with rejection after
execution and, separately, an uncovered execution path. Record invocation
traces, effect state, returned error and turn exit status for each case. If the
pre-execution case shows the sentinel effect, the expected veto boundary needs
investigation. If later and uncovered cases produce effects despite rejection,
the error alone cannot establish absence of effects. This is a proposed test,
not evidence that any implementation has those outcomes.

Topics: [Verification](../TOPICS.md#verification) and
[Security and trust](../TOPICS.md#security-and-trust).

Last checked: 2026-12-15 against the linked Atlas notes. Revisit after changes
to the tested OpenCode version or adapter, SDK guardrail behavior, MCP
specification or relevant effect-boundary evidence. Shared underlying runs
across these separate sources are not established.
