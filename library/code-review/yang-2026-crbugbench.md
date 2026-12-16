+++
id = "yang-2026-crbugbench"
title = "(When) Should a Software Factory be Lights-off? Benchmarking Code Review Agents on Bug Detection"
source = "Chenyang Yang et al., arXiv:2610.13668v1, https://arxiv.org/abs/2610.13668v1"
kind = "preprint"
date = "2026-10-09"
topics = ["code-review", "cost-and-models"]
related = ["charoenwet-2026-terminal-agent-review"]
+++

# CRBugBench: when humans found the bug

## Scope and currency

Yang et al., [version 1](https://arxiv.org/html/2610.13668v1), checked
2026-12-15. Topics: [code review](../../TOPICS.md#code-review) and
[cost and models](../../TOPICS.md#cost-and-models). Revisit after changes
to models, harnesses, pricing, judges or benchmark construction.

## Evidence

### The agent recovered fewer bugs first found after merge

Yang et al. ran review agents on the **introducing change** in both groups.
The [GitHub benchmark](https://arxiv.org/html/2610.13668v1#S3) samples
500 tasks per group across 98 repositories. One group comes from review
comments addressed before merge. The other traces later fixes back to
earlier changes, which can misidentify the origin of a bug.

With Claude Opus 5, the judge panel matched the target bug in the first
five findings on 79.6% of the first group and 64.2% of the second. The
respective reported costs were $2.55 and $3.38 per task
([Table 1](https://arxiv.org/html/2610.13668v1#S4.T1)). These figures
exclude the separate enterprise comparison.

The balanced sample lets readers compare recovery across two kinds of
known bugs. It cannot estimate their relative frequency in practice.
Neither the discovery date nor the difference in recall measures the effect
of moving the agent earlier. The benchmark does not establish precision,
human acceptance or total cost per accepted change. Independent reproduction
is unknown.

This **extends** [Charoenwet et al.'s comment matching](charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision):
the target includes bugs absent from the original review discussion.
The unit is a task, not a generated comment.
