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

This 2026-12-11 Advance report surveys benchmark transfer, harness evolution and decision-model studies; it states that nothing in it is promoted to an agreement. This record checked the pinned report on 2026-12-14. The report's author read fetched page text, sometimes only abstracts or stored copies, and says a full-text audit is still owed. Model, controller, price, harness or task changes warrant rechecking. Topics: [cost and models](../../../TOPICS.md#cost-and-models), [orchestration](../../../TOPICS.md#orchestration), [verification](../../../TOPICS.md#verification).

## Evidence

### A decision controller increased cost without increasing pass rate in one test

The report identifies Jev as a commercial typed-decision model from TypeSafe AI that answers typed questions rather than generating text. It summarizes "Good Judgment, Bad Advice" (arXiv 2610.24649), which used Jev as controller for a Claude agent on 21 Terminal-Bench tasks in 315 trials. Against the study's baseline, cost per attempt rose 19% while the pass rate stayed at 73.0%. Jev ranked finish requests with AUROC 0.78 but was miscalibrated and never chose to abandon a task. The study measures the combined controller-and-agent system on tasks the report calls mostly easy; one host and few tasks limit transfer to professional engineering. The report gives no acceptance criterion beyond benchmark pass, human effort, total cost across failures, or controller and agent versions. It did not check vendor relationships; independent reproduction and artifact functionality are unknown. [Report, Jev and study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L58-L60); [confidence](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L65); [task difficulty](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L13); [access limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L3).

This **extends** [the distinction between choosing and executing a plan](../execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems): adding a controller also needs a cost-and-outcome comparison. It **supports** [counting all attempts against accepted results](seeded-constraint-evaluation.md#cost-per-accepted-result-must-include-failed-attempts), although the Jev study alone does not supply all the proposed accounting.

### Decision delegation had mixed effects across tasks and hosts

The report summarizes "When Jev Helps and Hurts" (arXiv 2611.39088), a study of delegating bounded decisions to Jev, a commercial typed-decision model. A Jev combination raised one host on ALFWorld from 79.85% to 97.01% but lowered a stronger host on SpreadsheetBench from 87.86% to 81.07%. Workflow changes often accompanied the gains, so the controller's contribution cannot be isolated. The different tasks and hosts do not form a matched comparison. The report rates as medium its confidence that agent-harness benefits are unproven. It gives no attempt counts, evaluation costs, human acceptance or independent replication; artifact functionality is unknown. [Report, mixed results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L61); [confidence](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/05-transfer-evolution-comparators.md#L65).
