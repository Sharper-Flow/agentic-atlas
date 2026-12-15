+++
id = "advance-briefs-seeded-constraint-evaluation"
title = "Advance proposed evaluation of constraint delivery and compliance"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md"
kind = "research overview"
date = "2026-12-11"
topics = ["verification", "context", "cost-and-models"]
related = []
+++

# Advance proposed evaluation of constraint delivery and compliance

## Scope and currency

The 2026-12-11 report proposes a seeded evaluation of coding-agent constraint delivery and compliance; the proposed evaluation was not run. This record checked the pinned report on 2026-12-14. The report inherits benchmark descriptions from earlier research rather than re-fetching them. New benchmark methods, model versions or a completed evaluation could change its assessment. Topics: [verification](../../../TOPICS.md#verification), [context](../../../TOPICS.md#context), [cost and models](../../../TOPICS.md#cost-and-models).

## Evidence

### A rule being delivered and a rule being obeyed are different measurements

The report proposes a human-reviewed gold set of applicable rules for each edit, measuring rule-present recall and precision separately from compliance conditional on presence. It also proposes separate delivery and behavioral measures for superseded rules. Controls include oracle delivery, a no-rules baseline, equal-length irrelevant content and held-out tasks. These are a research design, not observed results. Mechanical checks cover only a subset of real rules and require their own validation; inherited benchmark claims are second-hand, independent reproduction of this design is unknown, and no functional evaluation artifact is established here. [Report, measures](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L34-L44); [controls](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L46-L60); [validity and unrun status](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L77-L89).

### Cost per accepted result must include failed attempts

The proposed evaluation defines acceptance as an independent check passing without mandatory-rule violation or hidden-test or protected-file tampering. It counts selection, injection, failed attempts, rework and escalation in total cost. This is a proposed combined-system evaluation measure, not an observed cost saving. The report proposes paired comparisons, task-level clustering, interval estimates and predefined stop rules; sample sizes are illustrative rather than validated for a particular deployment. A real evaluation must record human effort and distinguish no accepted results from a calculable cost per accepted result. [Report, acceptance and cost](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L37-L44); [statistical proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/round3-c-eval-spec-and-concord-lessons.md#L62-L75).
