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

This 2026-12-11 Advance survey covers enforcement, measurement, routing and validation; this record keeps its coding-context retrieval measurements. This record checked the pinned survey on 2026-12-14. The survey's author fetched retrieved copies of the sources, dated September to December 2026, and states that nothing in it is a decision. New benchmark versions, models or direct paper checks could change the findings. Topics: [context](../../../TOPICS.md#context), [information organization](../../../TOPICS.md#information-organization), [verification](../../../TOPICS.md#verification).

## Evidence

### Agents sometimes never open a gold file

The survey reports that Agent Retrieval Bench (arXiv 2607.24882; 427 samples, 25 repositories) logged agents that opened no gold file, meaning no file in the benchmark's annotated relevant context, on 27–35% of samples. No retrieval method dominated: embeddings reached Recall@20 of 0.70, structural RepoMap 0.63 and lexical BM25 0.45–0.49, and fusing them improved results. The pilots were single runs without confidence intervals. The benchmark measures issue localization in open-source repositories, not mandatory-rule delivery or accepted changes. Model versions, human effort, total cost, independent reproduction and artifact functionality are unknown. [Survey, Agent Retrieval Bench](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L35); [transfer limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L45).

This **extends** [the graph-retrieval review's account of task-dependent failure modes](../retrieval/graph-retrieval.md#retrieval-families-have-different-failure-modes): missed gold files add a measured navigation failure, without showing which retrieval method wins on another task. The [graph-retrieval report, line 37](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md#L37) summarizes the same Agent Retrieval Bench results, so the two records are not independent.

### Retrieval recall and downstream correctness are separate outcomes

The survey describes ContextBench (arXiv 2602.05892; 1,136 tasks, 66 repositories, 8 languages, expert-annotated gold contexts). It scores retrieval recall, precision and F1 at file, block and line level, plus efficiency and context retrieved but unused, alongside task success. Higher recall correlated with higher pass@1; the survey rates recall as a predictor of correctness at medium confidence because the link is correlational and benchmark-specific. Agents over-retrieved, with high recall and low precision, and elaborate scaffolds did not reliably beat a simple baseline. The survey flags internal table inconsistencies in the paper, so exact numbers need caution. Versions, attempts, acceptance beyond benchmark tests, human effort, total cost, independent reproduction and artifact functionality are unknown. [Survey, ContextBench](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L34); [confidence](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L40); [transfer limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-research/03-enforcement-measurement-routing-validation.md#L45).

This **supports** [the proposed separation of rule delivery from obedience](seeded-constraint-evaluation.md#a-rule-being-delivered-and-a-rule-being-obeyed-are-different-measurements) as an evaluation design, not as proof of rule compliance. The proposal cites ContextBench second-hand through this survey, so it is not independent support.
