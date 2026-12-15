+++
id = "advance-briefs-retrieval-errors"
title = "Advance research on coding-context retrieval errors"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md"
kind = "research overview"
date = "2026-12-11"
topics = ["context", "information-organization", "verification"]
related = ["advance-briefs-seeded-constraint-evaluation", "advance-retrieval-graph-retrieval"]
+++

# Advance research on coding-context retrieval errors

## Scope and currency

The 2026-12-11 survey reports coding-context retrieval measurements. This record checked the pinned report on 2026-12-14. New benchmark versions, models or direct paper checks could change the findings. Topics: [context](../../../TOPICS.md#context), [information organization](../../../TOPICS.md#information-organization), [verification](../../../TOPICS.md#verification).

## Evidence

### Agents sometimes never open a gold file

The report says Agent Retrieval Bench logged agents that opened no gold file, meaning no file in the benchmark's annotated relevant context, on 27–35% of 427 samples across 25 repositories. It reports complementary retrieval methods and improved fusion, but no consistently dominant method. The pilots were single-run and lacked confidence intervals. This is issue localization, not a measurement of mandatory-rule delivery or accepted changes; model versions, human effort, total cost and independent reproduction are unknown. The survey is secondary evidence; artifact functionality was not checked. [Report, retrieval findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L29-L40); [transfer limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L42-L45).

This **extends** [the graph-retrieval review's account of task-dependent failure modes](../retrieval/graph-retrieval.md#retrieval-families-have-different-failure-modes): missed gold files add a measured navigation failure, without proving which retrieval method wins on another task. The graph-retrieval report summarizes the same Agent Retrieval Bench results, so the two records are not independent.

### Retrieval recall and downstream correctness are separate outcomes

The report describes ContextBench, with 1,136 tasks in 66 repositories and expert-annotated gold contexts, as measuring retrieval precision and recall at file, block and line levels alongside task success. Higher recall correlated with pass@1, but the correlation does not establish causation. The report says agents over-retrieved, with high recall and low precision, and elaborate scaffolds did not reliably beat a simple baseline; it flags internal table inconsistencies, so exact numbers need caution. Versions, attempts, acceptance outside benchmark tests, human effort and total cost are unknown; independent reproduction and artifact functionality are unknown. [Report, ContextBench and limitations](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L33-L45).

This **supports** [the proposed separation of rule delivery from obedience](seeded-constraint-evaluation.md#a-rule-being-delivered-and-a-rule-being-obeyed-are-different-measurements) as an evaluation design, not as proof of rule compliance. The proposal cites ContextBench second-hand through this report, so it is not independent support.
