+++
id = "charcoal-opencode-v2-tool-hook"
title = "OpenCode 2.4.1: what a before-tool hook actually stopped"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md"
kind = "research report"
date = ""
topics = ["security-and-trust", "verification", "the-landscape"]
related = ["charcoal-agent-rules"]
+++

# OpenCode 2.4.1: what a before-tool hook actually stopped

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Security and trust](../../TOPICS.md#security-and-trust), [Verification](../../TOPICS.md#verification), [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### A veto stopped the action but not the turn

Charcoal reports nine runs of an OpenCode 2.4.1 Promise plugin that threw from or edited input in its `execute.before` hook, using a loopback mock provider: baseline, veto and input rewrite for each of write, edit and shell. A veto left the new file absent, retained the edit fixture and prevented the sentinel command. Rewrites changed the executed input. The authors inspected file bytes and process traces. Every CLI run exited zero, including denied calls, because the model turn continued. Process status alone would have missed the difference.

[Charcoal, lines 3–29](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md#L3-L29).

qualifies: [Enforcement and wording have not been compared directly](09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly) — Charcoal lines 3–29; the experiment shows one host mechanism can block direct calls, not how it compares with the same rule in prose.

### The model received a tool error

Charcoal links the versioned dispatcher, Promise adapter and model-history conversion. The hook ran before execution. Resolved changes reached the executor; rejection became a tool error in the following request. The observed encoding belongs to the tested OpenAI-compatible adapter, not every provider.

[Charcoal, lines 33–40](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md#L33-L40); [v2.4.1 dispatcher](https://github.com/anomalyco/opencode/blob/6f0514052a3c859894ad01bb14cc14dda1e44b96/packages/core/src/tool.ts#L388-L417); [Promise adapter](https://github.com/anomalyco/opencode/blob/6f0514052a3c859894ad01bb14cc14dda1e44b96/packages/plugin/src/promise/adapter.ts#L265-L283); [model history conversion](https://github.com/anomalyco/opencode/blob/6f0514052a3c859894ad01bb14cc14dda1e44b96/packages/core/src/session/runner/to-llm-message.ts#L114-L138).

### A mock isolates direct calls from model choices

The procedure used one advertised call per session, controlled markers, file checks and traced shell execution. This is stronger evidence of the specific effect than returned tool text. A mock deliberately requesting a call cannot show whether a live model would select it, understand a denial or recover correctly.

[Charcoal, lines 61–78](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md#L61-L78); [custom OpenAI-compatible provider](https://opencode.ai/docs/providers#custom).

### The repeat was not a complete sandbox audit

The authors observed unrelated local discovery and socket activity in early runs. The repeat restricted local discovery and redirected temporary sockets. The checks did not audit every filesystem write, and the fixture was not an operating-system sandbox. A controlled fixture narrows the experiment without demonstrating general isolation.

[Charcoal, lines 79–89](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md#L79-L89).

### Host capability was not Charcoal policy

Charcoal’s adapter did not add a permission, hook or veto for the agent’s other tools. Its plugin hook restored state after compaction. The engine’s confirmation gate is a separate control. Direct-call evidence does not establish that all paths are covered or that the adapter enforces the tested behavior.

[Charcoal, lines 90–97](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/opencode-v2-tool-hook.md#L90-L97).
