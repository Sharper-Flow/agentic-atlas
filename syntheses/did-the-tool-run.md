# When does a tool denial mean the action did not run?

## Best-supported answer

A denial alone does not establish that an intended effect did not occur. The
answer depends on which check rejected what, when it ran, which execution
paths it covered and whether it returned a rejection at all. A **turn** is the
model's continuing interaction; an **invocation** is one tool call; an
**effect** is a change or action produced by execution. These boundaries can
differ: a turn can continue after a denied invocation, a check can reject after
an effect, and a check can fail with an error before it decides anything.

## A veto stopped tested calls, not the turn

In [Charcoal's OpenCode 2.4.1 report](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn),
nine runs against a local mock model provider covered baseline, [veto](../concepts/glossary.md#refusal) and input
rewrite for each of write, edit and shell. A veto here is a plugin hook that
threw an error before the tool executed. The authors report that vetoes left
the new file absent, the edit fixture unchanged and a marker (sentinel) shell
command unexecuted, as checked through file bytes and process traces. Rewrites
changed the input executed. They report that every CLI run exited zero,
including denials, because the model turn continued. For this fixture, process
exit status alone did not distinguish the effects.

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

The [MCP tools specification (2025-11-25)](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
separates two kinds of failure: protocol errors, returned as JSON-RPC errors,
and tool execution errors, which a server reports inside the tool result by
setting `isError: true`. The specification does not say whether a failed
write had an effect. The contract does not establish that a particular
server conforms.

The [2026-07-28 revision](../library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings)
retains those error channels and adds `input_required` results, a separate
result type rather than an error: the client retries with the requested input and any supplied request state using a new
request ID. Use the negotiated protocol version to identify the applicable
contract. Neither revision proves a write's effect or retry safety, and the
new contract does not establish deployed conformance.

These sources concern different systems and boundaries, not one stack or a
comparative trial. The OpenCode observation and SDK timing documentation do
not contradict each other: a before-execution veto on a tested invocation and
a parallel check that can finish later answer different questions. Together
they support the inference that the word “denied”, an error flag or a process
status cannot establish absence of an effect; a reader needs the rejection's
timing and coverage and an effect-specific check.

## A check error is not a rejection

The [OpenAI Agents Python SDK documentation](../library/openai-agents-python-guardrails.md#python-sdk-input-checks-can-fail-without-a-rejection-verdict)
distinguishes an input check that rejects input from one that fails before
returning any verdict, for example when a service it calls returns HTTP 500.
The SDK signals a rejection with `InputGuardrailTripwireTriggered`; the runner
can propagate the check's own failure as a different exception. Code that
catches only the rejection exception misses the failure. An error from a check
therefore does not show that the check rejected the call, and by itself does
not show whether tools ran. This is vendor documentation for one SDK, not an
observed run; the SDK version and independent reproduction are unknown.

By contrast, in the [OpenCode 2.4.1 test](../library/charcoal/opencode-v2-tool-hook.md#the-model-received-a-tool-error)
the deliberate veto was itself a thrown hook error that reached the model as
a tool error. The SDK's distinction cannot be assumed in another system.

## Recovery and retained effects

Safe resumption asks a different question from whether a tool invocation ran.
[Wu et al.](../library/verification/wu-2026-safe-to-resume.md#a-restored-checkpoint-can-preserve-a-result-while-its-dependencies-differ)
report that restored state can omit a persistent external effect or retain a
validation for a different artifact. Their benchmark recovery findings are not
field incidence. Safe resumption and held-out validation answer different
questions; neither substitutes for the other
([SpecBench](../library/verification/zhao-2026-specbench.md#visible-feature-tests-and-held-out-compositions-can-diverge)).

## Open question and discriminating test

[How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open. A discriminating test would use a named implementation and
version with a controlled marker (sentinel) effect and independent effect
inspection. Compare a forced rejection before a covered invocation with
rejection after execution, a check that fails without a verdict, and,
separately, an uncovered execution path. Record invocation traces, effect
state, returned error or exception type and turn exit status for each case. If
the pre-execution case shows the sentinel effect, the expected veto boundary
needs investigation. If later, failed-check and uncovered cases produce effects
despite an error, the error alone cannot establish absence of effects. This is
a proposed test, not evidence that any implementation has those outcomes.

## Scope and currency

Last checked: 2026-12-17 against the linked Atlas notes. Versions: OpenCode
2.4.1 with the tested OpenAI-compatible adapter; OpenAI Agents Python SDK
version unknown; MCP specifications 2025-11-25 and 2026-07-28. Revisit after
changes to the tested OpenCode version or adapter, SDK guardrail behavior, MCP
specification or relevant effect-boundary evidence. The sources describe different systems,
and none reports a run shared with another.

- Outcome measure: whether the denied invocation produced the intended effect.
  Charcoal checks fixture bytes and process traces; exit status is a proxy and
  the SDK and MCP sources document contracts rather than observed effects.

Topics: [Verification](../TOPICS.md#verification) and
[Security and trust](../TOPICS.md#security-and-trust).

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-17: distinguished MCP protocol revisions and additional-input handling.
