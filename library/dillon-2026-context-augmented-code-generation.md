+++
id = "dillon-2026-context-augmented-code-generation"
title = "Context-Augmented Code Generation: How Product Context Improves AI Coding Agent Decision Compliance by 49%"
source = "https://arxiv.org/html/2605.08112v1"
kind = "research paper"
date = "2026-04-27"
topics = ["cost-and-models", "context", "verification"]
related = []
+++

# Context-Augmented Code Generation

## Scope and currency

Dillon and Varanasi's preprint v1 was checked 2026-12-17. Both authors are affiliated with Brief, the product evaluated. Eight tasks on one clean-room repository compare Claude Code with a Brief-augmented workflow. The authors report three runs per task and configuration; independent reproduction is unknown. Models, harnesses and pricing may change. Topics: [cost and models](../TOPICS.md#cost-and-models), [context](../TOPICS.md#context), [verification](../TOPICS.md#verification).

## Evidence

### A higher merge-readiness denominator lowered reported API cost per rated task

[Tables 2](https://arxiv.org/html/2605.08112v1#S5.T2) and [4](https://arxiv.org/html/2605.08112v1#S5.T4) report $4.13 versus $5.28 total API cost across eight tasks, averaged over three runs, and 2/8 versus 8/8 rated merge-ready. Dividing totals by those reported counts gives $2.07 versus $0.66 per merge-ready task. A single blinded reviewer judged whether a patch could merge as-is; this is not an actual merge or an accepted change ([scoring](https://arxiv.org/html/2605.08112v1#S4.SS4)). Human review effort and the cost of subsequent rework are not included in the stated API cost.

The arms differ in more than retrieval: Brief adds generated specifications, acceptance criteria and mid-build consultations; timeouts are five versus thirty minutes ([configurations](https://arxiv.org/html/2605.08112v1#S4.SS3)). These confounds and the vendor authorship limit attribution. The paper reports 19/41 versus 39/41 weighted decision points in Table 3, while Table 5's per-decision summary says the augmented system achieves 100% across the board; those summaries do not reconcile cleanly. A small, seeded benchmark and one reviewer cannot establish general cost per accepted engineering change.
