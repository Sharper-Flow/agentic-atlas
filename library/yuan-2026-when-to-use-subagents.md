+++
id = "yuan-2026-when-to-use-subagents"
title = "When to Use Subagents"
source = "https://arxiv.org/html/2609.19759v3"
kind = "research paper"
date = "2026-11-21"
topics = ["orchestration", "cost-and-models", "context"]
related = ["advance-briefs-budgets-and-stopping"]
+++

# When to Use Subagents

## Scope and currency

Yuan et al.'s preprint v3 was checked 2026-12-17. SAIGE means Semantic-Aware Incremental Graph Evolution; it is the method, not the paper title. The [Advance budgets brief](advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents) summarizes this same study, not an independent replication. Independent reproduction is unknown. The authors evaluate their own mechanism; new models, harnesses or task distributions can change the results. Topics: [orchestration](../TOPICS.md#orchestration), [cost and models](../TOPICS.md#cost-and-models), [context](../TOPICS.md#context).

## Evidence

### Task dependency structure conditions the delegation comparison

A bridge edge is a dependency whose removal separates the trajectory graph. SAIGE predicts such boundaries and retrieves dependencies on demand; the proof assumes a known trajectory and excludes context compression ([theory](https://arxiv.org/html/2609.19759v3#S3), [method](https://arxiv.org/html/2609.19759v3#S4)). In Codex CLI experiments, all multi-agent methods had at most four agents and recursion depth one, using DeepSeek-V4-Pro or GPT-5.6 Luna ([setup](https://arxiv.org/html/2609.19759v3#S5.SS1)).

On DeepSeek, SAIGE scored 75.50 versus single-agent 76.71 on Terminal Bench, 49.23 versus 48.74 on NL2Repo, 55.23 versus 51.49 on Deep Research, and 71.80 versus 53.57 on AgentIF-OneDay ([Table 1](https://arxiv.org/html/2609.19759v3#S5.T1)). On GPT-5.6 Luna, SAIGE trailed on Terminal Bench (75.10 versus 77.11) and NL2Repo (53.25 versus 54.06) and led on Deep Research (55.67 versus 52.75) and AgentIF-OneDay (74.36 versus 62.25) ([Table 2](https://arxiv.org/html/2609.19759v3#S5.T2)). SAIGE therefore beat the single agent on three of four benchmarks with DeepSeek and two of four with GPT-5.6 Luna. The authors interpret code tasks as more coupled and research and daily tasks as more separable, based on post-hoc analysis. That interpretation is not a universal classification of tasks.

### Token overhead and agent-count effects vary by benchmark

On DeepSeek Terminal Bench, SAIGE used 501M input and 10M output tokens versus 475M and 8M for single-agent; on Deep Research it used 2,745M and 20M versus 2,805M and 7M ([Table 1](https://arxiv.org/html/2609.19759v3#S5.T1)). Input and output have different prices, so token totals do not establish a dollar saving. On two benchmarks, the authors' pilot-selected default of four agents and depth one outperformed larger or deeper settings in the reported ablations, but this is not a general optimum ([ablations](https://arxiv.org/html/2609.19759v3#S5.SS4)). Scores, token use and post-hoc dependency annotations do not measure human acceptance, billed cost, or review effort.
