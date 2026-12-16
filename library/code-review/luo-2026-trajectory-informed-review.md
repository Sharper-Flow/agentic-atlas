+++
id = "luo-2026-trajectory-informed-review"
title = "Diffs Are Cheap, Show Me the Trajectory: An Empirical Study of Trajectory-Informed Code Review"
source = "Zijian Luo et al., arXiv:2611.31316v1, https://arxiv.org/abs/2611.31316v1"
kind = "preprint"
date = "2026-11-23"
topics = ["code-review", "cost-and-models", "context"]
related = ["charoenwet-2026-terminal-agent-review"]
+++

# Diffs Are Cheap, Show Me the Trajectory

## Scope and currency

Luo et al., [version 1](https://arxiv.org/html/2611.31316v1), checked
2026-12-15. Topics: [code review](../../TOPICS.md#code-review),
[cost and models](../../TOPICS.md#cost-and-models) and
[context](../../TOPICS.md#context). Revisit if the reviewers, trajectory
formats, reference generation or API prices change.

## Evidence

### A map of implementation evidence raised mean reference recall at higher cost

Luo et al. paired reviews of the same final changes with different views
of the coding agent's work. They used 339 implementations of 113 DeepSWE
tasks and 882 synthetic reference comments. Three coding models and two
review harnesses, both using GPT-5.6 Sol, gave six configurations
([study design](https://arxiv.org/html/2611.31316v1#S3)).

Mean reference recall rose from 23.03% with the diff alone to 25.87% with
the full development history. Only four configurations improved; both
reviews of GPT-5.6 Sol code scored lower
([Table 3](https://arxiv.org/html/2611.31316v1#S4.T3)).
An [evidence-linked map](https://arxiv.org/html/2611.31316v1#S4.T4)
reached 30.35%. Across configurations, median estimated API costs ranged
from $1.13 to $2.06 per review with the map versus $0.36 to $0.56 with
the diff alone ([Table 10](https://arxiv.org/html/2611.31316v1#S4.T10)).

The paired comparison **extends** [Charoenwet et al.'s comparison of different reviewers](charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision)
by varying information within a reviewer setup. It changes neither review
placement nor the author's opportunity to respond. Matching synthetic
comments does not establish actual defect recall, precision or acceptance.
Human effort, all-attempt cost per accepted change and independent
reproduction are unknown.
