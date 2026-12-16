+++
id = "tufano-2024-assisted-review"
title = "Deep Learning-based Code Reviews: A Paradigm Shift or a Double-Edged Sword?"
source = "Rosalia Tufano et al., arXiv:2411.11401v3, https://arxiv.org/abs/2411.11401v3"
kind = "preprint"
date = "2024-11-29"
topics = ["code-review", "human-supervision"]
related = ["vijayvergiya-2024-autocommenter"]
+++

# Deep Learning-based Code Reviews: A Paradigm Shift or a Double-Edged Sword?

## Scope and currency

Tufano et al., [version 3](https://arxiv.org/html/2411.11401v3), checked
2026-12-15. Topics: [code review](../../TOPICS.md#code-review) and
[human supervision](../../TOPICS.md#human-supervision).
Revisit for different models, interfaces or larger repository tasks.
The authors link replication materials; functionality and independent
reproduction are unknown.

## Evidence

### Median detection was 50% with or without upfront ChatGPT comments

In a [controlled experiment](https://arxiv.org/html/2411.11401v3#S2),
29 professional developers submitted 72 reviews, 24 per condition. The
authors injected 48 issues across 12 small Java and Python programs.
Developers reviewed from scratch, started from ChatGPT Plus comments or
started from a constructed review covering all injected issues.

The [median share of injected issues found per review](https://arxiv.org/html/2411.11401v3#S3.SS2)
was 50% in both the manual and ChatGPT-assisted conditions. That does not
establish equivalence. Known issues give a common denominator but need not
represent real changes. The experiment varied what a human reviewer saw
before inspection, not when a contributor received feedback.

### The experiment detected no significant review time reduction

[Mean times](https://arxiv.org/html/2411.11401v3#S3.SS3) were 42 minutes
manual, 56 with ChatGPT comments and 57 with the constructed review.
The authors excluded 13 of 72 timing observations for measurement problems.
Their regression found no significant treatment effect on total time.
That **extends** [the AutoCommenter time comparison](vijayvergiya-2024-autocommenter.md#the-randomized-rollout-detected-no-significant-change-in-review-time-or-iterations)
to a different intervention and population, not a replication. Neither the
timing analysis nor detection establishes the cost of an accepted repair.
