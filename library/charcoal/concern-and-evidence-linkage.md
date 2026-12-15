+++
id = "charcoal-concern-and-evidence-linkage"
title = "How a cited finding can miss the decision it should inform"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md"
kind = "research report"
date = ""
topics = ["decision-governance", "context", "information-organization"]
related = ["charcoal-tool-surface"]
+++

# How a cited finding can miss the decision it should inform

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Decision governance](../../TOPICS.md#decision-governance), [Context](../../TOPICS.md#context), [Information organization](../../TOPICS.md#information-organization).

## Evidence

### Choosing a transport left a second question open

Charcoal’s report traces a decision to use typed MCP rather than a CLI. The research also discussed small interfaces and deferred definitions, yet the earlier build review found no explicit tool-count or context budget choice. The authors infer evidence reached one decision but not its neighbor. This case does not establish that a different presentation would have changed the result.

[Charcoal, lines 11–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md#L11-L35); [merged install](https://github.com/Sharper-Flow/charcoal/blob/e59dd5e5da064952d2c5b27060faa9045355a660/INSTALL.md#L51-L53).

extends: [The engine did not require a tool per operation](charcoal-tool-surface.md#the-engine-did-not-require-a-tool-per-operation) — The follow-up uses the same 23-tool case to examine when the design guidance reached the planner.

### Disposition does not guarantee discovery

The later three-tool revision cited in the report seeded seven concerns and allowed updating existing entries. The skill placed review after design. A late review may catch omissions but cannot guarantee a risk shaped the original choice. This describes the specific linked revision, not a claim about later engine versions.

[Charcoal, lines 37–45](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md#L37-L45); [three-tool implementation](https://github.com/Sharper-Flow/charcoal/blob/e59dd5e5da064952d2c5b27060faa9045355a660/server/src/server.ts#L66-L153); [seeds seven concerns](https://github.com/Sharper-Flow/charcoal/blob/e59dd5e5da064952d2c5b27060faa9045355a660/server/src/engine.ts#L8-L25); [concern operation](https://github.com/Sharper-Flow/charcoal/blob/e59dd5e5da064952d2c5b27060faa9045355a660/server/src/engine.ts#L168-L175); [/sear skill](https://github.com/Sharper-Flow/charcoal/blob/e59dd5e5da064952d2c5b27060faa9045355a660/skills/sear/SKILL.md#L75-L99).

### A fixed checklist misses risks outside its scope

Charcoal compares adding one baseline concern, assigning reading by phase, matching findings to decisions, and searching the whole corpus. Phase reading can arrive at the wrong time; broad searches cost attention. Targeted links still miss untagged findings and misclassified choices. These are design trade-offs rather than measured retrieval rates.

[Charcoal, lines 47–61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md#L47-L61).

### Match a versioned finding before committing to a design

The proposed pilot pairs baseline review with subject-specific concerns. For an agent-facing interface, compare at least two surfaces on count, exposed size and deferral. Preserve the finding reference, limits and reason separately from the user’s answer. Revalidate changed evidence rather than silently replacing decisions. A missing match does not establish no risk.

[Charcoal, lines 63–89](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md#L63-L89).

### Replay must check what the agent actually shows

Charcoal proposes replaying the choice with an existing transport preference, then trying an unrelated decision, a stale source, a new concern and a resumed or revisited choice. Engine tests can cover stored state and confirmation. Only observing the interaction tests whether evidence arrived in time. The report does not demonstrate prevention of the earlier design.

[Charcoal, lines 91–106](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/concern-and-evidence-linkage.md#L91-L106).
