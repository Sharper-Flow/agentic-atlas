+++
id = "charcoal-communicating-with-agents"
title = "Communicating with agents: outcomes, proof and what agents may not ask"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md"
kind = "research synthesis"
date = ""
topics = ["intent", "context"]
related = ["charcoal-planning-decisions"]
+++

# Communicating with agents: outcomes, proof and what agents may not ask

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Request evidence of the full behavior

Charcoal recommends telling an agent the user outcome, a way to check the result, and the decisions and failed attempts the repository cannot reveal, and asking it to report what was and was not verified. In reviewer-reported vendor material, Anthropic’s long-running-agent experiments found that even Opus 4.5 marked features done without adequate end-to-end testing. Willison’s practitioner writing distinguishes code produced from code exercised. These accounts are not completion-rate estimates. Charcoal also separates a requirement from a preference, and permission to edit locally from permission to push, migrate production data or deploy. It puts limits that cannot have exceptions in a sandbox, deny rules or branch protection, as reviewer-reported Claude Code guidance does.

[Charcoal, lines 9–16](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L9-L16); [Anthropic's long-running-agent experiments](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents); [Claude Code enforcement guidance](https://code.claude.com/docs/en/best-practices#enforce-the-rules-that-cant-have-exceptions); [Willison's red/green advice](https://simonwillison.net/guides/agentic-engineering-patterns/red-green-tdd/); [Willison's working-code account](https://simonwillison.net/2025/dec/18/code-proven-to-work/).

### What senior engineers can supply before anyone asks

Charcoal ranks inputs by the cost of guessing wrong: invariants and compatibility,
production conditions and rollback authority, budgets with measurement methods,
proof beyond passing tests, and exclusions or stop conditions. It puts invariants,
runbook links and escalation triggers in standing context, and affected
consumers, current rollout conditions and required proof in the task. This
partition is Charcoal’s judgment, not a comparison tested by the clarification
benchmarks.

[Charcoal, lines 38–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L38-L46).

### Specificity has task-dependent effects

Charcoal cites a small reasoning study in which specificity helped smaller models more, a code-generation study in which added specificity did not reliably improve correctness, and ambiguity experiments with mixed model-size effects. Its register marks all three as reviewer-reported. The studies measure different tasks, so Charcoal declines to average them into a rule and recommends adding detail that removes a consequential ambiguity rather than targeting a length.

[Charcoal, line 20](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L20); [small reasoning study](https://arxiv.org/abs/2512.02246); [code-generation study](https://arxiv.org/abs/2602.15228); [Ambiguity experiments](https://arxiv.org/html/2507.20439).

### Tone and reasoning rituals do not reliably transfer

Charcoal cites reviewer-reported results: IFScale reports declining compliance as requirements accumulate; Zheng et al. found no general factual-accuracy gain from personas; Yin et al. found rudeness often hurt and extra politeness did not reliably help, while Dobariya and Kumar found the reverse on one GPT-4o quiz set; a 2026 coding study found a reasoning prompt helped a small base Qwen model but hurt its instruction-tuned counterpart. Vendor advice on emphasis also changed: Anthropic recommended it in 2025, but its later system-prompt guidance warns that Opus 4.5/4.6 may overuse tools and skills under such instructions. Charcoal favors stated triggers and precedence, roles that define authority, and concrete checks over stale exceptions, prestige personas and generic advice. The ordering is Charcoal’s judgment.

[Charcoal, lines 24–31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L24-L31); [IFScale](https://arxiv.org/abs/2507.11538); [Zheng et al.](https://aclanthology.org/2024.findings-emnlp.888/); [Yin et al.](https://aclanthology.org/2024.sicon-1.2/); [Dobariya and Kumar](https://arxiv.org/abs/2510.04950); [2026 coding study](https://aclanthology.org/2026.acl-srw.13/); [Anthropic's 2025 advice](https://www.anthropic.com/research/claude-code-best-practices); [Anthropic's system-prompt guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/system-prompts).

### Coding performance does not predict asking for clarification

Charcoal reports that in Ambig-SWE table 2, under a neutral prompt, Sonnet 4, Sonnet 3.5 and Haiku 3.5 missed the need to clarify within the first three turns on 44%, 81% and 97% of underspecified issues. With strong encouragement to ask, Sonnet 4’s miss rate fell to 18% and Haiku 3.5’s to 66%. Qwen 3 Coder missed 100% under every prompt despite SWE-bench performance comparable to Sonnet 4. Charcoal’s register records the primary text as read; GPT-4o simulated the user, and miss rates change with prompt wording.

[Charcoal, line 36](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L36); [Charcoal register, line 14](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L14); [Ambig-SWE table 2](https://arxiv.org/html/2502.13069v3#S4.T2); [Ambig-SWE limitations](https://arxiv.org/html/2502.13069v3#S7).

extends: [Investigate facts but ask about preferences](07-planning-decisions.md#investigate-facts-but-ask-about-preferences) — Charcoal, line 36; Ambig-SWE adds model- and prompt-dependent miss rates to HumanEvalComm’s report that responses often produced code rather than questions. The three-turn window measures missed questions, not how often requirements are missing.

### Complete requirements beat simulated clarification in SWE-Clar

Charcoal reports that on SWE-Clar’s 100 paid greenfield commissions, GPT-5.6 Luna and GLM-5.3 Flash scored about 5–6% without client interaction, 39–49% with simulated clarification and 71–75% with complete requirements. The chapter does not name the score’s measure. Charcoal’s register records the primary text as read. A simulated client is not a human acceptance decision, and the result does not establish that every ambiguity warrants a question.

[Charcoal, line 36](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L36); [Charcoal register, line 15](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L15); [SWE-Clar](https://arxiv.org/html/2610.31854v1#S3.SS3).
