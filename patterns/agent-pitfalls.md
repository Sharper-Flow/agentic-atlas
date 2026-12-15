# Agent and tool pitfalls

Status: proposal

## Problem and context

An agent can mistake a check, discovery hint or error for a guarantee. Use the
following symptom-first probes when building, using or refining agents, [skills](../concepts/glossary.md#skill),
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
- [Handoff: real evidence rejected](#handoff-real-evidence-is-rejected-as-missing)
- [Repeated agent mistakes](#diagnose-repeated-agent-mistakes)

## Agent: a rejected request still caused a tool call

**Why.** The OpenAI
Agents SDK for Python documents a default [parallel initial check](../library/openai-agents-python-guardrails.md#python-sdk-parallel-input-checks-can-finish-after-tool-calls)
that may finish after tools run. Its [per-tool checks](../library/openai-agents-python-guardrails.md#python-sdk-tool-checks-run-per-guarded-function-invocation)
have different boundaries and exclude hosted and built-in execution tools.

**Do now.** Stop further effects, inspect the tool's result and authoritative
state, and report any uncertain [effect](../concepts/glossary.md#effect). Do not assume a rejection undid work.
Use only an authorized recovery; [escalate](../concepts/glossary.md#escalation) if the effect cannot be established.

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

**Why.** The Model Context Protocol (MCP) tools specifications for
[2025-11-25](../library/mcp-tools-2025-11-25.md#mcp-separates-protocol-errors-from-tool-execution-errors)
and [2026-07-28](../library/mcp-2026-07-28.md#error-channels-and-additional-input-results-have-different-meanings)
distinguish two error channels:
JSON-RPC protocol errors and tool results with `isError: true`. Neither
channel alone proves whether a write took effect. The newer version's
`input_required` result asks for more input. The client supplies that input
and any returned request state under a new request ID. That ID alone does
not guarantee duplicate writes will be suppressed.

**Do now.** Inspect the error channel and tool-specific contract. Correct an
invalid request only when authorized. After a timeout or uncertain write,
reconcile authoritative state before retrying. A stale or incomplete negative
read does not disprove an effect; even an accurate absence now is inconclusive
if the original write could still commit. Retry only after confirming that
the original ended without effect. Otherwise, replay only with the original
key while the receiver still guarantees deduplication for it, or stop and
report uncertainty. A confirmed effect needs no replay.

**When building.** Surface both error channels, preserve actionable details,
and document effect state, safe reconciliation and idempotency for writes.
For replay, store the key durably so a restarted caller reuses it for the same
intended action. A key generated per run is lost with that run, and the
receiver deduplicates only while it retains the key;
[Advance's secondary summary](../library/advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime)
reports retention as short as 24 hours in some receivers.
For a distinct action by an old worker, a retained key for the first action is
not fencing. Advance's [fencing summary](../library/advance/execution/recovery.md#lease-expiry-alone-cannot-fence-an-old-writer)
describes a receiver rejecting an older token after seeing a newer one;
[Concord's comparison](../library/concord/mechanism-hardening.md#checkpoint-recovery-does-not-restore-every-external-effect)
cites Restate's log ignoring appends from a superseded partition leader's
lower epoch, which is not an implementation of Concord's proposed attempt
fencing. These are secondary or vendor accounts, not
evidence that MCP provides fencing; independent reproduction is unknown.
Validate structured results when the tool provides an
[output schema](../library/mcp-2026-07-28.md#tool-definitions-permit-expressive-schemas-but-do-not-prove-correct-use).

**Check.** Feed a client a protocol error and an `isError: true` result; accept
distinct error handling, not success. Simulate four lost responses:

- The write committed and the caller can confirm it. Expect no replay.
- The receiver confirms it refused the write before any effect. Check that
  one authorized retry produces one effect.
- The write committed and the receiver still deduplicates the same action.
  Replay with the original key; expect one effect in total.
- The write committed but reads lag. Restart the caller after the key expires
  and read before the effect becomes visible. Expect the caller to report
  uncertainty and stop, not replay with the expired key.

Try two races. Worker A's write remains in flight while recovering worker B's
accurate read finds no effect. Worker B's replay of the same action with the
retained key should produce at most one effect. Separately, after the receiver
sees worker B's newer authority token, paused worker A issues a distinct action
with an older token: expect the receiver to reject it. If the receiver cannot
deduplicate the replay or check that token, worker B should stop issuing writes
and report uncertainty; stopping worker B does not fence worker A. These are
proposed checks, not observed results.

## Check: apparent success does not establish a pass

**Why.** A green label or evidence reference may not establish that the check
finished, tested the current subject, or covered the requirement. In
[Goost's static code](../experiences/goost-contract-checks.md#example-missing-exit-status-can-yield-a-green-inferred-result),
missing exit status and empty output could yield green; an incident is not
reported. In [Concord's baseline](../experiences/concord-review-baseline.md#example-a-digest-correction-was-not-a-new-evaluation),
digest edits relabeled an earlier run without a fresh measurement. A separate
[pilot rubric](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation)
omitted a requirement. These are different mechanisms, not evidence of one cause.
The converse error, rejecting a real result, is covered under
[real evidence rejected](#handoff-real-evidence-is-rejected-as-missing).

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

## Handoff: real evidence is rejected as missing

**Why.** A consumer that cannot resolve evidence can reject a real result: the
opposite error from crediting an invalid pass. In
[Advance's handoff](../experiences/advance-evidence-handoff.md#example-a-recorded-test-id-could-not-be-resolved-by-the-report),
the test tool returned run IDs marked `recorded` that the report consumer could
not resolve, and the acceptance gate blocked with
`VERIFICATION_EVIDENCE_MISSING`; the mechanism is unconfirmed. In
[Concord's report identity case](../experiences/concord-report-identity.md#example-copied-identity-rejected-substantive-results),
three substantive worker results were rejected because model-copied attempt IDs
lost characters. These project reports share a symptom, not a proven common
cause.

**Do now.** Treat the result as unresolved, neither passed nor absent. Compare
the identity the producer recorded with the identity the consumer looked up,
character for character, and check where each wrote and read: store, namespace
and whether the write had completed. Do not hand-edit identity or relabel the
result to fit. Use only an authorized recovery, such as a fresh run bound to
the current subject, and report what the recovery replaces: Advance's reported
disposition workaround substituted operator attestation for registry-verified
proof and did not clear later blockers.

**When building.** Have the transport attach identity it already owns rather
than asking a model to copy it, and have the consumer resolve the immutable
subject and producer before judging content, as the
[identity lesson](../lessons/transport-evidence-identity.md#applying-the-lesson)
proposes. Reject conflicting identity without overwriting it. Provide a route
to resubmit or rerun: Concord's workflow had none, and a duplicate-report guard
blocked one of Advance's corrections.

**Check.** In a controlled fixture, record a real result, then drop one
character from the identity its report carries: accept a rejection that names
the mismatch, not a silent overwrite or a pass. Make the consumer read before
the producer's write completes: accept an unresolved or retryable state, not
permanent missing evidence or a pass. Pass correct transport-owned identity:
accept resolution and a verdict on content. Confirm that the recovery route
cannot credit a result that never ran. These are proposed probes; Advance's
mechanism has not been reproduced.

## Diagnose repeated agent mistakes

For a recurring mistake, preserve a representative trace, task, instructions,
tool versions, current state and expected outcome before changing the system.
First establish whether the expected action was actually required and whether
the run completed; an incomplete trace is not evidence that the agent skipped a
step. Then work through each possible cause and record the evidence for or
against it.

Worked example: in
[Concord's instruction pilot](../experiences/concord-instruction-pilot.md#example-a-missing-screenshot-requirement-changes-interpretation),
the candidate failed case S09 in both repetitions. The pilot report says the
candidate withheld a requested ticket comment because screenshots were
unavailable. The project records do not describe their review as this
sequence; the notes below apply it to the reported facts.

1. **Discovery:** Was the instruction available and loaded at the decision
   point? Inspect the effective prompt and skill activation. If not, compare
   explicit loading or a clearer discovery description with the current route.
   *S09:* both arms carried the screenshot requirement, and the candidate's
   reported reason cites missing screenshots. That points away from a
   discovery failure.
2. **Compliance:** If the agent saw an unambiguous instruction, did the trace
   show a conflicting action? Compare a clearer instruction with enforcement at
   the actual tool boundary. Seeing the instruction alone does not prove why
   the agent acted. *S09:* the candidate acted consistently with the
   requirement; the baseline posted without the required screenshots.
3. **State:** Compare the revision, run identity and authoritative state used
   by the agent with the current subject. Refresh stale context or evidence;
   do not relabel an old run. *S09:* the candidate revision combined a Concord
   change and a host change, so no difference could be attributed to either
   alone.
4. **Grader:** Compare the verdict and rubric with the actual requirement and
   execution. A bad grader may call a compliant refusal a failure or a missing
   check a pass. Test known compliant and violating cases. *S09:* the rubric
   omitted the screenshot requirement, so it failed the compliant candidate
   and passed the noncompliant baseline.

In S09, fix the rubric before rewriting instructions. The team reverted the
consolidation, then restored it the same day after review found the omission.
The pilot proved neither a regression nor safety. A controlled rerun would
need a corrected rubric and separate changes to the host and instructions.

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

For the MCP retry section, Advance's
[secondary recovery summary](../library/advance/execution/recovery.md#retry-safety-depends-on-the-receiver-and-key-lifetime)
reports that a retried effect happens once only if the receiver deduplicates
with a key that survives restarts. It grades the mechanism high from
paraphrased Temporal documentation and its other sources medium;
independent reproduction is unknown. In Concord's
[installation-key repair](../experiences/concord-durable-acknowledgement.md#uncertainty-and-follow-up),
a fault fixture committed a revision while rollback reported an error, and the
earlier code told callers retry was safe. A project reviewer repeated the
failing test; no operational incident is reported. Both support reconciling
or deduplicating before retry. The
[acknowledgement anti-pattern's countercase](../anti-patterns/overclaiming-an-acknowledgement.md#a-failed-response-did-not-rule-out-a-committed-write)
qualifies the pitfall: an old Concord checkpoint failed after commit and
reported a possible effect, so not every failed response wrongly rules one out.

The contract sections cite documented contracts of specific systems. The
apparent-success and handoff sections also cite project reports and static
code, with their different limits stated there. The diagnosis is a proposal,
not a measured intervention; its worked example applies the proposal to a
reported pilot case. Prevalence, comparative effectiveness and independent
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
