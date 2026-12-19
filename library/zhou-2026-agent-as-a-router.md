+++
id = "zhou-2026-agent-as-a-router"
title = "Agent-as-a-Router: Agentic Model Routing for Coding Tasks"
source = "https://arxiv.org/html/2606.22902v3"
kind = "research paper"
date = "2026-06-26"
topics = ["cost-and-models", "orchestration", "verification"]
related = []
+++

# Agent-as-a-Router: Agentic Model Routing for Coding Tasks

## Scope and currency

Zhou et al.'s preprint, version 3, was checked on 2026-12-17. The authors evaluate their own router on a constructed coding benchmark and a 176-task agentic split. New models, prices, cache policies or a revised benchmark can change the comparison. Topics: [cost and models](../TOPICS.md#cost-and-models), [orchestration](../TOPICS.md#orchestration), [verification](../TOPICS.md#verification). Independent reproduction is unknown.

## Evidence

### Adaptive routing scored higher than always choosing Opus on the in-distribution split

On 2,919 single-turn tasks, [Table 3](https://arxiv.org/html/2606.22902v3#S5.T3) reports ACRouter's average score as 49.98% versus 43.83% for Always-Opus 4.6, with performance per dollar 3.79 versus 1.29. The scores mix execution and proxy or model-judge metrics; they are not human acceptance. The routing policy combines a fine-tuned model, prior statistics, nearest-neighbor memory and verification feedback ([method](https://arxiv.org/html/2606.22902v3#S3.SS3)). This comparison does not isolate which component caused the difference.

[Appendix D.5](https://arxiv.org/html/2606.22902v3#A4.SS5) reports modeled total costs of $13.21 for ACRouter, $12.89 for DimensionBest (47.50% average score), $34.02 for Always-Opus and $2.90 for Always-Kimi-K2.5 (36.66%). The cheaper Kimi baseline shows that ACRouter is not the cheapest choice. Costs include router overhead where applicable, including ACRouter's kNN memory and verifier. The paper prices router and selected-model tokens using official rates, with an estimated local GPU rate for local routers; actual provider cache hits are unknown ([metrics](https://arxiv.org/html/2606.22902v3#S5.SS1), [limitations](https://arxiv.org/html/2606.22902v3#S5.SS3)). These are not billed end-to-end costs or human effort.

### The out-of-distribution oracle predates a stronger backend run

On 176 agentic-programming tasks, Table 3 reports ACRouter 62.50% versus Always-Opus 57.14%, and an oracle score of 75.89%. The authors separately report an updated standalone GPT-5.4 run resolving 75.00% on the same split ([results](https://arxiv.org/html/2606.22902v3#S5.SS2)). That updated backend is not the old oracle's complete outcome matrix: the oracle and router comparison therefore do not establish the best current route. The 40-step evaluation limit is below the standard 250 steps, and results are benchmark scores rather than accepted changes.
