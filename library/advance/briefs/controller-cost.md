+++
id = "advance-briefs-controller-cost"
title = "Advance research on decision-controller cost"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md"
kind = "research overview"
date = "2026-12-11"
topics = ["cost-and-models", "orchestration", "verification"]
related = ["advance-execution-dynamic-orchestration", "advance-briefs-seeded-constraint-evaluation"]
+++

# Advance research on decision-controller cost

## Scope and currency

The 2026-12-11 report surveys transfer and decision-model studies. This record checked the pinned report on 2026-12-14. The author used fetched page text, sometimes abstracts or stored copies; the report says a full-text audit remained. Model, controller, price, harness or task changes warrant rechecking. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification).

## Evidence

### A decision controller increased cost without increasing pass rate in one test

The report describes Jev as a commercial typed-decision model and summarizes a study using Jev as controller for a Claude agent on 21 Terminal-Bench tasks in 315 trials; the study measures the combined controller-and-agent system. Compared with the study's baseline, cost per attempt rose 19% while the pass rate remained 73.0%; the controller ranked finish requests but was miscalibrated and never chose abandonment. The report does not specify acceptance beyond benchmark pass, human effort, total cost across failures, or controller and agent versions for that experiment. The report calls the tasks mostly easy; the small task set and one host limit transfer to professional engineering. Vendor relationships were not checked; independent reproduction and artifact functionality are unknown. [Report, model and study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L56-L65); [task difficulty](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L13); [access limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L1-L3).

This **extends** [the distinction between choosing and executing a plan](../execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems): adding a controller also needs a cost-and-outcome comparison. It **supports** [counting all attempts against accepted results](seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts), while the Jev report alone does not supply all the proposed accounting.

### Decision delegation had mixed effects across tasks and hosts

The report summarizes a separate study of delegating bounded decisions to Jev, a commercial typed-decision model, in which a Jev combination improved a host on ALFWorld, from 79.85% to 97.01%, but reduced a stronger host's SpreadsheetBench result from 87.86% to 81.07%. Workflow changes often accompanied the gains, so the controller's contribution cannot be isolated. These different tasks and hosts are not a matched comparison. The report does not give attempt counts, evaluation costs, human acceptance or independent replication for these results; artifacts' functionality is unknown. [Report, mixed results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L58-L65).
