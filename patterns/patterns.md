# Transferable patterns

This index holds [proposals](../concepts/glossary.md#proposal), not established findings or owner-approved decisions.
Link a [pattern](../concepts/glossary.md#pattern) here when evidence warrants a transferable proposal.
For first-hand experience from our own prior work, use
[retrospective ingestion](../docs/retrospectives.md).
Link relevant [lessons](../lessons/lessons.md) and
[anti-patterns](../anti-patterns/anti-patterns.md); keep cautions in lessons
or patterns.

- [Agent and tool pitfalls](agent-pitfalls.md): symptoms, safe recovery and
  proposed regression probes for agents, skills, CLI and MCP tools.
- [Capability design](capability-design.md): choose and shape agents, skills,
  CLI and MCP tools, and decide which parts ship together or separately.
- [Supervising concurrent agents](supervising-concurrent-agents.md): queue
  indicators and proposed ways to protect human judgment.
- [Check the combined change](check-the-combined-change.md): proposal to check
  interactions on the prospective landing state.
- [Derive handoffs from the record](handoff-from-the-record.md): preserve
  constraints and retrieve evidence across handoffs.
- [Separate recovery from instruction repair](repair-stale-instructions.md):
  report and verify correction of stale guidance.
- [Name operator checkpoints](operator-checkpoints.md): preserve reserved
  decisions while allowing work between them.
- [Agentic development lifecycle](agentic-development-lifecycle.md): separate
  planning from durable product knowledge through proposed modes and promotion.

## Worked guides

- [Delegate or work directly](delegation.md#worked-decision-two-independent-documentation-repairs): weigh parallel repairs against handoffs and review.
- [Compare cost per accepted result](cost-per-accepted-result.md#worked-decision-compare-two-repair-workflows): count failed attempts and human time.
- [Design AGENTS.md](designing-agents-md.md#worked-example): separate standing rules from guidance for specific tasks.
- [Choose code or model judgment](capability-design.md#worked-decision-deterministic-code-or-model-judgment).
- [Decide whether a tool or skill earns its complexity](capability-design.md#worked-decision-does-a-tool-or-skill-earn-its-complexity).
- [Choose how to customize an agent](capability-design.md#worked-decision-which-customization-surface-earns-its-cost): compare settings, extensions, embedding and forks.
- [Diagnose repeated agent mistakes](agent-pitfalls.md#diagnose-repeated-agent-mistakes).

For verification symptoms, distinguish [apparent success that is not a pass](agent-pitfalls.md#check-apparent-success-does-not-establish-a-pass)
from [real evidence rejected as missing](agent-pitfalls.md#handoff-real-evidence-is-rejected-as-missing).
The [check-label anti-pattern](../anti-patterns/treating-a-check-label-as-sufficient-proof.md)
compares the cases and limits of strict evidence resolution.

## Template

Copy this template into a new Markdown file in `patterns/` and link the
pattern from this index.

```markdown
# [Pattern name]

Status: proposal

## Problem and context

Describe the problem and conditions in which the proposal could help.

## Mechanism

Explain how the proposal addresses the problem; distinguish mechanism from
observed results.

## Evidence and counterevidence

Link specific source claims and syntheses with locators, conditions, comparable
measures and limits, including contrary evidence and gaps.

## Alternatives

Compare plausible alternatives under the same conditions.

## Trade-offs and cost per accepted result

Include attempts, failures, acceptance criteria and total cost when known; give
cost per accepted result only when at least one result was accepted. If acceptance
is unknown or was not applied, say so rather than counting zero accepted.

## Failure modes and boundaries

Name warning signs, exceptions and conditions where the proposal may not apply.

## Revisit triggers

What evidence or changed conditions would alter the proposal?
```
