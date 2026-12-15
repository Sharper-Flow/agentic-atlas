+++
id = "charcoal-agent-rules"
title = "Agent rules: what deserves standing attention"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md"
kind = "research synthesis"
date = ""
topics = ["context", "security-and-trust", "verification"]
related = ["charcoal-task-briefs"]
+++

# Agent rules: what deserves standing attention

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Context](../../TOPICS.md#context), [Security and trust](../../TOPICS.md#security-and-trust), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### One negative constraint stood out in one configuration

Zhang et al. tested Claude Code with Opus 4.6 on 58 Python SWE-bench Verified tasks. Removing the prohibition on unrelated refactoring cut pass rates by 20 points (p = 0.016), not significant under strict multiple-comparison correction. Random and curated rules both helped by 13.8 points. Charcoal checked this study. Attention priming rather than rule meaning remains a possible explanation.

[Charcoal, lines 9–9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L9-L9); [Zhang et al.](https://arxiv.org/abs/2604.11088).

### Commands should lead to observed results

Charcoal recommends giving agents runnable checks and requiring observed outcomes. Put repeated controls in CI, permissions or hooks and name unusual project boundaries. Vendor guidance illustrates command-shaped instructions but does not establish that prompts prevent false completion claims. Guard against skipping, deleting or weakening failing tests rather than counting a green suite alone.

[Charcoal, lines 10–12](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L10-L12); [Codex](https://developers.openai.com/codex/agent-configuration/agents-md); [Aider](https://aider.chat/docs/llms.html); [Claude memory](https://code.claude.com/docs/en/memory).

extends: [Give a runnable check](01-task-briefs.md#give-a-runnable-check) — Standing controls can require evidence even when the brief already supplies a command.

### Instruction counts do not define a safe budget

Zhang et al. saw no degradation up to 50 rules in their Opus configuration. Reviewer-reported VeyraBench results put perfect responses at zero by 80 instructions across tested models on synthetic tasks. Different tasks, models and measures preclude a common threshold. Charcoal would omit generic style advice, duplicated checks and aspirational architecture.

[Charcoal, lines 19–22](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L19-L22); [Zhang et al.](https://arxiv.org/abs/2604.11088); [VeyraBench](https://arxiv.org/abs/2607.19257); [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts).

### Keep weaker models focused on local constraints

Charcoal proposes shorter priorities, a canonical example and automatic checks for smaller models. IFScale used synthetic tasks, and vendor comparisons of Devstral with larger models do not isolate instruction volume. Treat this as a starting point, not a measured recipe for local coding models.

[Charcoal, lines 28–34](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L28-L34); [IFScale](https://arxiv.org/abs/2507.11538); [Mistral](https://mistral.ai/news/devstral); [Anthropic](https://code.claude.com/docs/en/memory); [Codex](https://developers.openai.com/codex/agent-configuration/agents-md).

### Enforcement and wording have not been compared directly

Charcoal found no comparison of the same rule as prose, a hook and a path-scoped instruction, or of these rules on local 7–35B coding models. The individual-rule result comes from one frontier setup. This gap limits transfer; it is not evidence that enforcement and prompts are equally reliable.

[Charcoal, lines 55–55](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L55-L55).
