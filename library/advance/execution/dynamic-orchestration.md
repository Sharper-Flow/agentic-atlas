+++
id = "advance-execution-dynamic-orchestration"
title = "Advance research on dynamic orchestration"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md"
kind = "research report"
date = "2026-12-12"
topics = ["orchestration", "cost-and-models"]
related = ["oota-2026-planning-as-routing", "cheng-2026-oopmas", "zhang-2024-aflow", "anthropic-2026-dynamic-workflows"]
+++

# Advance research on dynamic orchestration

## Scope and currency

Checked 2026-12-14 at the pinned revision. The report [labels its content](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md#L3) external evidence and inference only; its new sources were read as summaries. It is not a new evaluation. Revisit when a matched professional-software comparison or a source revision is available. Topics: [Orchestration](../../../TOPICS.md#orchestration), [Cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### Executing and choosing a plan are different problems

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md#L23) summarizes a preprint on whether agents execute the plans they declare (arXiv 2609.38108, summary to about 83%). With three mid-size open models, plans given only as context were preserved in about 22% to 45% of trajectories. Executing the declared structure with a deterministic executor raised success, for example on ALFWorld from 0.48 to 0.92 for one model. The models' own choice of planning mode was [no better than a task-blind default](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md#L8) (Δ −0.025 to +0.009). Part of the execution gain is extra execution budget, and most environments are not software tasks.

A second preprint, [OOPMAS](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md#L24) (arXiv 2610.07787, summary), reports per-query generated workflows beating fixed ones on mixed benchmarks at higher cost: about $35 against $15, and $271 against $25. With a small model, AFlow's fixed workflow won (65.4% against 51.0%). The report grades both preprints L-M; a [vendor post on Claude Code dynamic workflows](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/dynamic-orchestration/01-dynamic-orchestration-evidence.md#L25) gives no measurements. Tasks, models and budgets differ between the studies. Applicability to professional multi-file work is unknown. Artifacts and independent reproduction were not checked.

Atlas now has primary records of the studies summarized here; each records the same study, not independent evidence. [Oota et al.](../../orchestration/oota-2026-planning-as-routing.md#pattern-specific-executors-beat-a-plan-given-as-context-but-the-models-own-choice-of-pattern-did-not) corrects the "0.48 to 0.92" reading: that gain is the strongest single pattern forced on every task and chosen after seeing results, not the model's own routing, which reached 0.721 on ALFWorld for the same model. [OOPMAS](../../orchestration/cheng-2026-oopmas.md#per-query-generated-workflows-scored-higher-than-fixed-per-benchmark-workflows-on-mixed-queries-at-higher-cost) compares its $35 and $271 with ADAS, which also searches workflows, not with a fixed workflow; its small-model result against [AFlow](../../orchestration/zhang-2024-aflow.md) is not reconciled with AFlow's lower score in the paper's main table ([OOPMAS, weak model](../../orchestration/cheng-2026-oopmas.md#with-a-weak-model-a-fixed-searched-workflow-beat-per-query-generation)). The vendor post has its own record: [Anthropic's dynamic workflows](../../orchestration/anthropic-2026-dynamic-workflows.md).

This qualifies [code-held process evidence](model-slots.md#process-compliance-is-not-the-same-as-optimal-task-structure): holding a selected structure does not establish that its selection is good.
