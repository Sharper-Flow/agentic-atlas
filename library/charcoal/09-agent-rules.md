+++
id = "charcoal-agent-rules"
title = "Agent rules: what deserves standing attention"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md"
kind = "research synthesis"
date = ""
topics = ["context", "security-and-trust", "verification"]
related = ["charcoal-task-briefs", "zhang-2026-agent-rules", "jaroslawicz-2025-ifscale"]
+++

# Agent rules: what deserves standing attention

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report and the primary texts of Zhang et al. and IFScale, not the other underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Context](../../TOPICS.md#context), [Security and trust](../../TOPICS.md#security-and-trust), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### One negative constraint stood out in one configuration

Charcoal reports Zhang et al.'s experiment with Claude Code and Opus 4.6 on Python SWE-bench Verified tasks. In the [35-task ablation](../zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate), removing the prohibition on unrelated refactoring cut the pass rate by 20 percentage points (nominal p = 0.016). It was the only individually significant rule and would not survive strict multiple-comparison correction. Each rule with a beneficial point estimate above the authors' threshold was a negative constraint. In a separate [58-task comparison](../zhang-2026-agent-rules.md#curated-and-random-rules-tied-in-a-screened-comparison), random and curated rules both scored 13.8 points above baseline, but no condition differed significantly from another; context priming is the authors' hypothesis. Charcoal and Atlas checked the same primary text.

[Charcoal, line 9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L9); [Zhang et al.](https://arxiv.org/abs/2604.11088).

### Commands should lead to observed results

Charcoal recommends naming actual check commands and requiring observed results before a completion claim. It would put repeatable controls in CI or hooks and tell agents not to skip, delete or weaken failing tests; review and CI cannot prove a test stays meaningful. Codex guidance recommends command-shaped instructions, and Aider reports less capable models failing an edit protocol despite returning code. Neither shows that prompts prevent false completion claims.

[Charcoal, lines 10–11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L10-L11); [Codex](https://developers.openai.com/codex/agent-configuration/agents-md); [Aider](https://aider.chat/docs/llms.html).

extends: [Give a runnable check](01-task-briefs.md#give-a-runnable-check) — Charcoal, lines 10–11. Standing controls can require evidence even when the brief already supplies a command.

### Some positive directives had negative but inconclusive estimates

Zhang et al. found lower pass rates with some positive instructions, including
following code style and handling edge cases. None of those harmful estimates
was individually significant. Charcoal checked the study. The 35-task ablation
used Claude Code with Opus 4.6 on Python SWE-bench Verified tasks; it does not
show that positive instructions generally hurt.

[Charcoal, lines 9–19](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L9-L19); [Zhang et al.](https://arxiv.org/abs/2604.11088).

### Instruction counts do not define a safe budget

Zhang et al. saw no degradation up to 50 rules in their Opus configuration. Reviewer-reported VeyraBench results put perfect responses at zero by 80 instructions across tested models on synthetic tasks. Different tasks, models and measures preclude a common threshold. Charcoal would omit generic best-practice advice, rules tooling already enforces, aspirational architecture and repeated emphasis. Anthropic warns that all-caps emphasis may cause over-application in current Claude models; Charcoal does not generalize that across vendors.

[Charcoal, lines 19–22](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L19-L22); [Zhang et al.](https://arxiv.org/abs/2604.11088); [VeyraBench](https://arxiv.org/abs/2607.19257); [Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts).

### Keep weaker models focused on local constraints

For local 7–35B coding models, Charcoal proposes fewer, higher-priority rules, a short checklist, one canonical example and scripts or hooks for mechanical work. It would load subsystem procedures on demand through scoped instruction mechanisms that Anthropic and Codex document, with client-dependent behavior. IFScale reports faster instruction-count degradation for Llama 4 Scout but did not test coding agents. Mistral's report that 24B Devstral beat much larger models under one scaffold does not isolate instruction volume. Treat this as a starting point, not a measured recipe for local coding models.

[Charcoal, lines 28–34](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L28-L34); [IFScale](https://arxiv.org/abs/2507.11538); [Mistral](https://mistral.ai/news/devstral); [Anthropic](https://code.claude.com/docs/en/memory); [Codex](https://developers.openai.com/codex/agent-configuration/agents-md).

The [primary IFScale record](../jaroslawicz-2025-ifscale.md#keyword-inclusion-declined-at-high-instruction-counts-in-report-generation) describes the same study, not an independent result: Appendix A reports mean keyword inclusion in synthetic business reports, not coding-rule adherence.

### Enforcement and wording have not been compared directly

Charcoal’s central judgment is to enforce what must not slip: Anthropic’s guidance, as relayed by a reviewer, calls `CLAUDE.md` instructions non-deterministic, while hooks and permission rules apply regardless of the model’s choice. Charcoal would therefore enforce secret access, protected paths and irreversible operations with permissions, hooks or CI, and use prose to explain exceptions. It found no comparison of the same rule as prose, a hook and a path-scoped instruction, or of these rules on local 7–35B coding models. The individual-rule result comes from one frontier setup. This gap limits transfer; it is not evidence that enforcement and prompts are equally reliable.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L3); [line 9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L9); [line 55](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L55); [Anthropic](https://code.claude.com/docs/en/best-practices).
