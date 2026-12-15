# Transferable patterns

This index holds proposals, not established findings or owner-approved decisions.
Link a pattern here when evidence warrants a transferable proposal.
For first-hand experience from our own prior work, use
[retrospective ingestion](../docs/retrospectives.md).
Link relevant [lessons](../lessons/lessons.md) and
[anti-patterns](../anti-patterns/anti-patterns.md); keep cautions in lessons
or patterns.

- [Agent and tool pitfalls](agent-pitfalls.md): symptoms, safe recovery and
  proposed regression probes for agents, skills, CLI and MCP tools.
- [Capability design](capability-design.md): choose and shape agents, skills,
  CLI and MCP tools.
- [Supervising concurrent agents](supervising-concurrent-agents.md): queue
  indicators and proposed ways to protect human judgment.
- [Check the combined change](check-the-combined-change.md): proposal to check
  interactions on the prospective landing state.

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
