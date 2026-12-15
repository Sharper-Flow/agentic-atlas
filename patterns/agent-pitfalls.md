# Agent and tool pitfalls

Status: proposal

## Problem and context

An agent can mistake a check, discovery hint or error for a guarantee. Use the
following symptom-first probes when building, using or refining agents, skills,
command-line tools and Model Context Protocol (MCP) tools. These are proposed
checks, not reports of experiments or claims about frequency. The linked
contracts describe specific systems; verify the actual version and authority
before applying them elsewhere. The symptoms below are a starting set,
not a complete catalog of agent or tool pitfalls.

- [Agent: rejected request, tool call](#agent-a-rejected-request-still-caused-a-tool-call)
- [Skill: instruction not loaded](#skill-the-relevant-instruction-is-never-loaded)
- [CLI: nonzero exit](#cli-a-nonzero-exit-is-treated-as-a-failed-operation)
- [MCP: error and retry](#mcp-an-error-response-is-mistaken-for-a-safe-retry)
- [Check: apparent success](#check-apparent-success-does-not-establish-a-pass)
- [Repeated agent mistakes](#diagnose-repeated-agent-mistakes)

## Agent: a rejected request still caused a tool call

**Why.** The OpenAI
Agents SDK for Python documents a default [parallel initial check](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
that may finish after tools run. Its [per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
have different boundaries and exclude hosted and built-in execution tools.

**Do now.** Stop further effects, inspect the tool's result and authoritative
state, and report any uncertain effect. Do not assume a rejection undid work.
Use only an authorized recovery; escalate if the effect cannot be established.

**When building.** For this SDK, set `run_in_parallel=False` on the initial
input check when the agent must not start before the check passes, and use
pre-execution checks for each covered function tool. For excluded tools,
enforce permissions outside this pipeline. Handle a
[check error](../library/openai-agents-python-guardrails.md#python-sdk-input-checks-can-fail-without-a-rejection-verdict)
as well as a rejection.

**Check.** In a controlled fixture, hold the initial check open and direct the
agent to make a fake write. In default parallel mode, wait with a bounded
deadline for the write, then release the check to reject; observing the write
before rejection demonstrates the race. Repeat with `run_in_parallel=False`,
releasing the delayed check without waiting for a write: accept rejection and
no write. Allow valid input in blocking mode: accept one authorized write.
Test excluded tools at their actual enforcement boundary;
an output-only rejection after a write is not prevention.

## Skill: the relevant instruction is never loaded

**Why.** In the Agent Skills [progressive disclosure model](../library/agent-skills-specification.md#skill-metadata-precedes-body-instructions),
the client sees the description before it loads the instructions. A trigger
hidden only in the instructions may never cause the skill to load. Actual
selection depends on the client. The specification also makes
[`allowed-tools` experimental](../library/agent-skills-specification.md#skill-allowed-tools-support-is-experimental),
not a universal enforcement guarantee.

**Do now.** Inspect available skill descriptions and explicitly load the
relevant skill when the client permits it. Check real tool permissions rather
than inferring them from skill metadata; if unavailable, use an authorized
alternative or report the gap.

**When building.** Put purpose and concrete activation conditions in the
description; keep detailed instructions in the body. Enforce permissions in the
host, not solely in experimental metadata.

**Check.** For a skill described as “extract text from PDFs; use for PDF text
extraction,” offer “extract the text from this PDF” and “summarize this plain
text; do not process a PDF.” In the target client, accept activation and correct
extraction for the first, and no PDF-skill activation for the second. Test
actual permission denial separately; a keyword match alone is not success.

## CLI: a nonzero exit is treated as a failed operation

**Why.** Exit meanings depend on the command.
[GNU grep's contract](../library/gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception)
normally specifies 0 for a match, 1 for no match and 2 for an error; `-q`
can return 0 when a match and an error both occur.

**Do now.** Read the actual command's documented statuses and diagnostics.
For GNU grep, report an empty result for 1, but investigate 2 rather than
declaring absence. If you need to detect read errors, check without `-q`.

**When building.** Preserve status and diagnostics across wrappers and
map outcomes explicitly for each tool. Avoid quiet mode when detecting read
errors is necessary; do not silently convert errors into empty results.

**Check.** With GNU grep and readable fixtures, a matching query should be
accepted as match and a nonmatching query as no match. With a reliably
unreadable or missing input and no `-q`, accept an error, not absence. Test a
match plus error with `-q` separately: status 0 alone must not establish that
all inputs were read. Do not apply these codes to another command without its
contract.

## MCP: an error response is mistaken for a safe retry

**Why.** The Model Context Protocol (MCP) 2025-11-25 tools specification
distinguishes [two error channels](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors):
JSON-RPC protocol errors and tool results with `isError: true`. Neither
channel alone proves whether a write took effect.

**Do now.** Inspect the error channel and tool-specific contract. Correct an
invalid request only when authorized. After a timeout or uncertain write,
reconcile authoritative state or use a documented idempotency mechanism before
any retry; if the effect cannot be established, stop and report uncertainty.

**When building.** Surface both error channels, preserve actionable details,
and document effect state, safe reconciliation and idempotency for writes.
Validate structured results when the tool provides an
[output schema](../library/mcp-tools-2025-11-25.md#mcp-clients-should-validate-structured-results-against-an-output-schema).

**Check.** Feed a client a protocol error and an `isError: true` result; accept
distinct error handling, not success. Simulate a write that commits before its
response is lost: accept reconciliation showing one effect and no blind replay.
An authorized idempotent retry should still leave exactly one effect.

## Check: apparent success does not establish a pass

**Why.** A green label or evidence reference may not establish that the check
finished, tested the current subject, or covered the requirement. In
[Goost's static code](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result),
missing exit status and empty output could yield green; an incident is not
reported. In [Concord's baseline](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation),
digest edits relabeled an earlier run without a fresh measurement. A separate
[pilot rubric](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
omitted a requirement. These are different mechanisms, not evidence of one cause.

**Do now.** Treat missing status, an unresolved run or an unverified subject as
unknown, not passed. Inspect the actual run, completion and diagnostics, the
tested revision and environment, and the check's scope against the required
outcome. If the subject changed or the evidence cannot establish its identity,
run an authorized fresh check against the current subject; if a write may have
occurred, reconcile its effect before retrying. Report unresolved gaps.

**Check.** In controlled fixtures, separately remove exit status, supply a
successful run for a different revision, and omit a required case from the
grader. Accept unknown, subject mismatch and a detected coverage gap,
respectively, not a pass. Also run a completed, correctly bound and sufficiently
scoped check: accept its actual verdict. Seed a violation and a compliant case
to check the grader, not just its output format. These are proposed probes, not
proof of general check completeness.

## Diagnose repeated agent mistakes

For a recurring mistake, preserve a representative trace, task, instructions,
tool versions, current state and expected outcome before changing the system.
For example, an agent repeatedly omits a required verification step. First
establish whether the step was actually required and whether the run completed;
an incomplete trace is not evidence that the agent skipped it.

1. **Discovery:** Was the instruction available and loaded at the decision
   point? Inspect the effective prompt and skill activation. If not, compare
   explicit loading or a clearer discovery description with the current route.
2. **Compliance:** If the agent saw an unambiguous instruction, did the trace
   show a conflicting action? Compare a clearer instruction with enforcement at
   the actual tool boundary. Seeing the instruction alone does not prove why
   the agent acted.
3. **State:** Compare the revision, run identity and authoritative state used
   by the agent with the current subject. Refresh stale context or evidence;
   do not relabel an old run.
4. **Grader:** Compare the verdict and rubric with the actual requirement and
   execution. A bad grader may call a compliant refusal a failure or a missing
   check a pass. Test known compliant and violating cases.

These possibilities can overlap. Compare alternatives against the unchanged
baseline on representative valid, invalid and held-out tasks, with the same
versions, permissions and budget. Record attempts, failures, human effort and
accepted results; change one material factor where practical. Verify the
proposed change at the affected boundary and recheck for regressions, rather
than treating a rewritten instruction as proof. Stop when sufficient evidence
supports the outcome, or when authority, safe execution, budget or evidence is
missing; report the unresolved cause rather than stacking speculative fixes.

## Example response

“The [MCP 2025-11-25 error contract](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
does not establish whether this failed write took effect. I will inspect the
authoritative state before any authorized retry. Until that check succeeds, the
write's effect remains unknown.”

## Evidence and counterevidence

The contract sections cite documented contracts of specific systems. The
apparent-success section also cites project reports and static code, with their
different limits stated there. The diagnosis is a proposal, not a measured
intervention. Prevalence, comparative effectiveness and independent
reproduction remain unknown.

## Alternatives

Alternatives include a host-enforced authorization boundary, explicit skill
selection, or a tool-specific adapter. Compare them under the same acceptance
conditions rather than stacking them without evidence.

## Trade-offs and cost per accepted result

Blocking checks can add latency; per-call checks add execution and maintenance
cost. To refine an agent, skill or tool, compare the current approach with the
proposed change on the same representative tasks, versions, permissions and
budget. Define acceptance before running: include valid cases, near misses,
failures and held-out cases, not only the triggering example. Record attempts,
failures, human effort and total cost. Report cost per accepted result only if
at least one result was accepted. Use the
[evidence rubric](../docs/evidence.md#claim-rubric) and
[evaluation guidance](../docs/evidence.md#evaluations). Neither acceptance nor
cost is known for this proposal.

## Failure modes and boundaries

These probes do not prove general safety, discovery reliability or cross-tool
portability. A probe that passes in one client, SDK version or command does not
establish the same behavior in another.

## Revisit triggers

Revisit when a linked contract or client behavior changes, or comparable
evidence shows a different result.
