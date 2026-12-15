+++
id = "charcoal-communicating-with-agents"
title = "Communication: what agents may not ask"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md"
kind = "research synthesis"
date = ""
topics = ["intent", "context"]
related = ["charcoal-planning-decisions"]
+++

# Communication: what agents may not ask

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Request evidence of the full behavior

Charcoal recommends specifying the outcome and an observable check, with the constraints and decisions the code cannot reveal. Anthropic reports agents marking features complete without sufficient end-to-end testing. Practitioner testimony reinforces the distinction between plausible code and exercised behavior. Ask which checks ran and which did not; these reports are not completion-rate estimates.

[Charcoal, lines 9–16](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L9-L16).

### Specificity has task-dependent effects

A small reasoning study found specificity helped smaller models most. A coding study found added detail did not reliably improve correctness, and ambiguity experiments showed mixed model-size effects. These reviewer reports concern different tasks. Charcoal recommends adding detail that resolves consequential ambiguity rather than targeting a length.

[Charcoal, lines 20–20](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L20-L20); [small reasoning study](https://arxiv.org/abs/2512.02246); [code-generation study](https://arxiv.org/abs/2602.15228); [Ambiguity experiments](https://arxiv.org/html/2507.20439).

### Tone and reasoning rituals do not reliably transfer

Reviewer reports describe falling compliance as instructions accumulate. Yin et al. found rudeness often hurt but extra politeness did not reliably help; a GPT-4o quiz study differed. Structured reasoning helped a small base Qwen model but hurt an instruction-tuned variant. Charcoal favors explicit triggers, precedence and behavioral checks over stale exceptions, prestige roles and generic exhortations.

[Charcoal, lines 26–31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L26-L31).

### Coding performance does not predict asking for clarification

On Ambig-SWE, Sonnet 4, Sonnet 3.5 and Haiku 3.5 missed clarification within three turns on 44%, 81% and 97% of underspecified issues under neutral prompting. Strong prompting reduced Sonnet 4’s miss rate to 18% and Haiku’s to 66%. Qwen 3 Coder missed 100% across prompts despite comparable coding performance to Sonnet 4. Charcoal checked these bounded, simulated interactions.

[Charcoal, lines 36–36](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L36-L36); [Ambig-SWE table 2](https://arxiv.org/html/2502.13069v3#S4.T2); [limitations](https://arxiv.org/html/2502.13069v3#S7); [SWE-Clar](https://arxiv.org/html/2610.31854v1#S3.SS3).

extends: [Investigate facts but ask about preferences](07-planning-decisions.md#investigate-facts-but-ask-about-preferences) — The three-turn window measures missed questions under different prompts, not the prevalence of missing requirements.

### Complete requirements beat simulated clarification in SWE-Clar

On 100 greenfield commissions, GPT-5.6 Luna and GLM-5.3 Flash scored about 5–6% without client interaction, 39–49% with simulated clarification and 71–75% with complete requirements. Charcoal checked this comparison. A simulated client is not a human acceptance decision; the result does not establish that every ambiguity warrants interruption.

[Charcoal, lines 36–36](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L36-L36); [Ambig-SWE table 2](https://arxiv.org/html/2502.13069v3#S4.T2); [limitations](https://arxiv.org/html/2502.13069v3#S7); [SWE-Clar](https://arxiv.org/html/2610.31854v1#S3.SS3).
