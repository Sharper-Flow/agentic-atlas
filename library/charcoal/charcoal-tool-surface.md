+++
id = "charcoal-tool-surface"
title = "Charcoal’s tool surface: server payload versus loaded context"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md"
kind = "research report"
date = ""
topics = ["the-landscape", "context", "cost-and-models"]
related = ["charcoal-agent-tooling"]
+++

# Charcoal’s tool surface: server payload versus loaded context

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [The landscape](../../TOPICS.md#the-landscape), [Context](../../TOPICS.md#context), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### The engine did not require a tool per operation

Charcoal counted 23 Model Context Protocol tools on the [earlier branch](https://github.com/Sharper-Flow/charcoal/pull/3) at commit `8c6973b`: six subject operations, 13 registrations through a helper, one confirmation check and three output operations. The helper exposed separate tools over shared dispatch. The report found a transport choice but no requirement for this mapping or a context budget. This is historical, not the current tool count.

[Charcoal, lines 8–29](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L8-L29); [PR #3 branch](https://github.com/Sharper-Flow/charcoal/pull/3).

### The server returned 11670 serialized characters

The author measured 11,670 characters for the earlier 23-tool list, including 9,596 for input schemas and 780 for descriptions. At four characters per token the estimate is roughly 2,900 tokens. The report includes a measurement procedure. These are serialized server results, not a tokenizer reading, model context measurement or bill.

[Charcoal, lines 38–48](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L38-L48).

### Host configuration changes what loads

Charcoal reports that Claude Code can defer definitions subject to settings, deployment and model. The measured branch selected direct OpenCode exposure rather than default Code Mode, so OpenCode sessions loaded all 23 definitions. The author reports an OpenCode 2.4.1 run in which tool results showed only `Completed.` and the model scripted the server directly; the transcript was not supplied for verification. Neither vendor behavior nor that account quantifies actual context savings.

[Charcoal, lines 50–67](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L50-L67); [Claude Code tool search](https://code.claude.com/docs/en/mcp#scale-with-mcp-tool-search); [OpenCode](https://opencode.ai/docs/mcp-servers/#permissions).

qualifies: [Expose a small task-shaped surface](10-agent-tooling.md#expose-a-small-task-shaped-surface) — Charcoal lines 50–58; definition count alone does not establish how many definitions reach the model.

### Changing transport moves costs and checks

Charcoal compares typed MCP, a command line and a hybrid over the same engine. A CLI avoids loading MCP definitions but requires argument checks and shell access. A hybrid adds another surface to maintain. The author argues the engine must enforce its rules in all cases, because skills alone cannot. No route removes the risk that an agent with shell or file access reaches state outside the intended tool route; a hybrid adds a route rather than closing one. The report adds that returning JSON in text content after the `Completed.` incident does not show the model can no longer go around the host, and that Charcoal registers no hook on the agent’s other tools. This design analysis is not a measured comparison of acceptance rates or of bypass resistance.

[Charcoal, lines 60–67](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L60-L67); [Charcoal, lines 69–89](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L69-L89).

### Three effect families trade permission granularity for fewer tools

The report proposes read-only subject operations, state changes through record, and a separate output flow. Grouping cleanup and abandonment with routine writes loses a dedicated permission boundary. Selection accuracy, schema size and Code Mode cost were unmeasured. This report describes a proposal, not an approval or a before-and-after experiment; the author calls it their decision, not an operator approval or enacted law change.

The author locates the missed check in two places: Charcoal’s law for this engine’s surface, and the general design methods that shaped the plan. The report proposes that each tool cover one effect family, that a plan adding tools state their count and loaded size, and that a host run measure both OpenCode modes before the Code Mode setting is chosen. The report itself amends no law.

[Charcoal, lines 3–6](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L3-L6); [Charcoal, lines 21–29](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L21-L29); [Charcoal, lines 91–132](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/charcoal-tool-surface.md#L91-L132).
