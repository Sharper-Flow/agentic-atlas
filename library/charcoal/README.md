+++
id = "charcoal-context-index"
title = "Charcoal’s guide to agentic coding context"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md"
kind = "research report"
date = ""
topics = ["context", "intent", "the-landscape"]
related = ["charcoal-repository-structure"]
+++

# Charcoal’s guide to agentic coding context

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Context](../../TOPICS.md#context), [Intent](../../TOPICS.md#intent), [The landscape](../../TOPICS.md#the-landscape).

## Find a report

- **Describe the work:** [task briefs](01-task-briefs.md), [communication](02-communicating-with-agents.md), [research and elicitation loops](08-research-and-elicitation-loops.md), [interview methods](11-elicitation-methods.md).
- **Decide what must be fixed early:** [greenfield context](03-greenfield-context.md), [foundation order](04-foundation-order.md), [planning decisions](07-planning-decisions.md), [constraints by role](12-constraints-by-role.md).
- **Organize knowledge:** [repository structure](05-repository-structure.md), [architecture](06-architecture-documentation.md), [plans and durable docs](14-plans-versus-durable-docs.md), [context quality](17-context-quality-cafes.md).
- **Check the work:** [agent rules](09-agent-rules.md), [tooling](10-agent-tooling.md), [static checks](13-static-checks.md), [test strategy](15-test-strategy.md).
- **Carry work across boundaries:** [compaction](16-session-compaction.md), [multi-agent failures](18-multi-agent-failures.md).
- **Inspect the separate technical reports:** [tool surface](charcoal-tool-surface.md), [getting evidence to decisions](concern-and-evidence-linkage.md), [OpenCode hook experiment](opencode-v2-tool-hook.md).

Use the [source register](sources.md) to distinguish what Charcoal read from what reviewers reported. For an Atlas comparison of feedback, passing checks and accepted results across these reports, see [feedback and acceptance](../../syntheses/feedback-and-acceptance.md).

## Evidence

### Choose what the agent must know before a decision

Charcoal recommends giving agents an observable outcome, binding constraints and fast executable feedback. Keep a short map in always-loaded context and fetch detail on demand. Include what the repository cannot supply: intent, invariants, consumers, failed attempts and risk boundaries. Settle a constraint before the first choice it could invalidate. These are recommendations, not a controlled comparison of prompt lengths.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md#L3); [lines 47–57](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md#L47-L57).

extends: [Put mandatory constraints in mechanisms and a map at the root](05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root) — The index applies the same division to assignments and decisions, not only repository files.

### Different kinds of evidence answer different questions

The November 2026 review groups 18 chapters around working with agents, planning, repository architecture and tools. It distinguishes measurements in a tested population from observational associations, vendor guidance, practitioner experience and the reviewers’ judgment. A benchmark can inform a choice without testing the proposed workflow.

[Charcoal, lines 3–45](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md#L3-L45).

### No universal budget follows from this review

The authors gathered evidence through reviewers rather than a systematic search. Much concerns frontier models or existing repositories. The collection cannot establish an optimal prompt length or the same benefit on another model. Check the source coverage before transferring a result.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md#L3); [lines 59–61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/README.md#L59-L61).
