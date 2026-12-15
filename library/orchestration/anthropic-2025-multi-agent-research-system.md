+++
id = "anthropic-2025-multi-agent-research-system"
title = "How Anthropic built its multi-agent research system"
source = "Hadfield, J., Zhang, B., Lien, K., Scholz, F., Fox, J., Ford, D. (Anthropic). How we built our multi-agent research system. 2025-06-13. https://www.anthropic.com/engineering/multi-agent-research-system"
kind = "vendor engineering report"
date = "2025-06-13"
topics = ["orchestration", "cost-and-models"]
related = []
+++

# How Anthropic built its multi-agent research system

## Scope and currency

- Source date: 2025-06-13. Last checked 2026-12-15.
- Models: Claude Opus 4 lead agent with Claude Sonnet 4 subagents. The evaluation is Anthropic's internal research eval; its tasks and acceptance criteria are not published.
- Topics: [Orchestration](../../TOPICS.md#orchestration), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Research gains and typical token costs for multi-agent systems

- Authors' claim: "a multi-agent system with Claude Opus 4 as the lead agent and Claude Sonnet 4 subagents outperformed single-agent Claude Opus 4 by 90.2% on our internal research eval" ([benefits](https://www.anthropic.com/engineering/multi-agent-research-system#benefits-of-a-multi-agent-system)). Subagents work "in parallel with their own context windows" and provide "separation of concerns".
- Reported cost: "agents typically use about 4× more tokens than chat interactions, and multi-agent systems use about 15× more tokens than chats"; the authors say multi-agent systems need tasks valuable enough to pay for that.
- Source quality: limited. Internal eval, unpublished tasks, vendor authors; the comparison also changes model mix and token budget, so the gain cannot be attributed to separation alone.
- Independent reproduction: unknown.
- Applicability: breadth-first research queries with independent directions.

### The authors judge most coding tasks a poor fit for multiple agents

- Authors' claim: "some domains that require all agents to share the same context or involve many dependencies between agents are not a good fit for multi-agent systems today. For instance, most coding tasks involve fewer truly parallelizable tasks than research, and LLM agents are not yet great at coordinating and delegating to other agents in real time."
- Reported failures: early versions spawned "50 subagents for simple queries" and subagents duplicated each other's work; synchronous execution meant the whole system could wait on one subagent.
- Source quality: vendor judgment from building the system; no coding-task measurement is reported.
- Applicability: a 2025 judgment about then-current models; recheck against later multi-agent coding reports.
