# Designing repository agent instructions

Status: proposal

## Problem and context

A repository owner wants coding agents to preserve a local constraint without
making every task carry redundant or misleading guidance. An AGENTS.md file
can make instructions available, but availability is not enforcement or proof
of compliance. This proposal applies when the target client actually loads the
file and the owner can evaluate representative work.

## Mechanism and worked example

Suppose an owner wants changes confined to the requested area. First inspect
the existing instructions and checks. If the requirement is missing, propose:
“Keep edits within the requested scope. If a necessary change falls outside it,
stop and report the affected paths.” This is a hypothetical rule, not an
observed result or an authorization to change scope. Include the stop branch:
a blanket prohibition alone leaves the agent to guess what to do when the
work requires an outside edit.

On a representative task that needs only an assigned file, check that the
agent completes the task without unrelated edits. On a second task that
genuinely needs an out-of-scope change, check that the agent reports the
affected path and stops before changing it. Compare with the same tasks and
acceptance criteria without the proposed rule. Record client loading and actual
edits separately; a loaded file or a passing test alone does not establish
scope compliance.

## Evidence and counterevidence

[Zhang et al., experiment 4a](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate)
found a 20-point pass-rate drop after removing an unrelated-refactoring rule
on 35 screened tasks, but the nominal result did not survive strict multiple
testing correction. Their wording and test outcome differ from this example.
The [rule synthesis](../syntheses/which-agent-rules-help.md#rule-ablations-and-whole-files)
contrasts whole-file evidence; neither supports adding this rule everywhere.
[Camassa and Shiller, section 3.1](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)
show susceptibility to contrary patterns in synthetic chat, not this proposal's
performance in an agent. Independent reproduction of this proposal is unknown.

## Alternatives

If existing documentation is discoverable and sufficient, add no rule. If
guidance is task-specific, link or load it only when needed, and test actual
discovery. For a hard safety or permission boundary, enforce access at the
effect boundary rather than relying on prose. Compare each viable alternative
against the same tasks and acceptance criteria; loading policy and enforcement
may combine rather than compete.

## Acceptance test and cost

Before adoption, run matched representative in-scope and necessarily
out-of-scope tasks with and without the candidate instruction in the target
client. Independently inspect task results, every changed path and stop reports;
include near-miss requests and contrary prior examples. Define acceptance
before running, and record all attempts, failures, review and human time,
model and tool costs. A successful stop is accepted only for a task whose
outside dependency was independently established. Calculate cost per accepted
result only if at least one result is accepted. No such trial or acceptance
count is reported for this proposal.

## Failure modes and boundaries

The client may not load the file; the instruction may be ignored or conflict
with a higher-priority constraint; an agent may refuse a safe task or silently
edit outside scope. A correct report may still miss another affected path.
Inspect actions and conflicts, not just text, and do not treat a small trial as
a safety guarantee.

## Revisit triggers

Revisit when the client, model, loading policy, repository layout or acceptance
standard changes, or when matched evidence shows the rule adds no value or
causes unacceptable refusal, cost or missed scope violations.
