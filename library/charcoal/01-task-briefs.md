+++
id = "charcoal-task-briefs"
title = "Task briefs: name the outcome and its proof"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md"
kind = "research synthesis"
date = ""
topics = ["intent", "verification", "cost-and-models"]
related = ["charcoal-architecture-documentation"]
+++

# Task briefs: name the outcome and its proof

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Verification](../../TOPICS.md#verification), [Cost and models](../../TOPICS.md#cost-and-models).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Binding interfaces helped on SWE-bench Pro

In SWE-bench Pro v2, resolution rose from 8.4% to 25.9% for GPT-5 (high) and from 8.2% to 22.7% for Opus 4.1 when briefs added requirements and interfaces. Charcoal checked table 3. The additions were bundled and tests sometimes expected specific signatures. Name observable behavior, edge cases and caller obligations rather than specifying every internal signature.

[Charcoal, lines 9–9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L9-L9); [SWE-bench Pro v2, table 3](https://arxiv.org/html/2509.16941v2).

### Give a runnable check

Charcoal recommends naming the working directory, fixture, command and expected result. For a defect, confirm failure before repair and success afterward. Lint alone cannot establish runtime behavior. Vendor accounts describe tests expecting unstated criteria and more checking at a token cost with explicit verification prompts. They do not isolate the value of each field.

[Charcoal, lines 10–10](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L10-L10); [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/); [Anthropic's Haiku 5.5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5).

### A starting file is not a write limit

SWE-bench Pro reports a wider gap between smaller and frontier models beyond three changed files. Charcoal recommends one checkable outcome and explicit exclusions, not a file cap. Label examples as illustrative or mandatory, explain unusual setup and resolve conflicting instructions before dispatch. Vendor guidance supports using a few examples, not an exhaustive catalogue.

[Charcoal, lines 11–15](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L11-L15).

### Repository inventories can add little

Gloaguen et al. found that overviews did not speed relevant-file discovery in their tested tasks. Charcoal would omit exhaustive inventories, obsolete history, prestige personas and duplicated rules while keeping decisions that still constrain the assignment. This ranking is judgment; an unusual entry point or live constraint can still matter.

[Charcoal, lines 19–24](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L19-L24); [Anthropic's prompting guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices); [Cognition's account of multi-agent context](https://cognition.ai/blog/dont-build-multi-agents); [Codex's AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md); [Gloaguen et al.](https://arxiv.org/html/2602.11988v3).

supports: [Map recommendations and the overview null result conflict in application](06-architecture-documentation.md#map-recommendations-and-the-overview-null-result-conflict-in-application) — Both chapters rely on Gloaguen et al.; faster discovery is not an established benefit of loading an overview.

### Define what a blocked handoff returns

Charcoal’s proposed brief names what should change and what must stay true, a normal and failure example, scope, mandatory patterns, verification and escalation. Distinguish an empty result from an error when callers rely on it. If a required service is missing, report the evidence gap. The template itself was not evaluated.

[Charcoal, lines 28–38](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L28-L38).

### A bundled harness helped one model but not both

Jain reports accepted runs on one greenfield Java service rising from 3/10 to 10/10 for a cost-optimized model. A frontier model scored 10/10 with or without the harness. This reviewer-reported practitioner experiment combined contracts, examples and executable feedback. Ten runs per condition do not isolate any one component or establish savings per accepted result.

[Charcoal, lines 42–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L42-L46); [Jain's October 2026 harness experiment](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html).
