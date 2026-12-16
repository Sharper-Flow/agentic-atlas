+++
id = "kumar-2026-swe-prbench"
title = "SWE-PRBench: Benchmarking AI Code Review Quality Against Pull Request Feedback"
source = "Deepak Kumar, arXiv:2603.26130v1, https://arxiv.org/abs/2603.26130v1"
kind = "preprint"
date = "2026-03-27"
topics = ["code-review", "context"]
related = ["charoenwet-2026-terminal-agent-review"]
+++

# SWE-PRBench: review against historical feedback

## Scope and currency

Kumar's [preprint](https://arxiv.org/html/2603.26130v1), checked 2026-12-15.
Topics: [code review](../../TOPICS.md#code-review) and
[context](../../TOPICS.md#context). Revisit for the full corpus, other
judges, models or prompt formats.

## Evidence

### The richer prompts scored lower on the 100-request sample

Kumar evaluated eight models on a [stratified sample](https://arxiv.org/html/2603.26130v1#S6)
of 100 of 350 pull requests, deliberately oversampling harder categories.
The author reports lower composite scores as the prompt grew from a diff
with summary to additional file context and then test signatures.
For Claude Sonnet 4.6 the scores were 0.190, 0.135 and 0.122
([Table 8](https://arxiv.org/html/2603.26130v1#S6.T8)). In that table, all
eight models scored highest with the smallest prompt, but Mistral Large 3
and Mistral Small scored higher with test signatures than with file context,
so the decline was not monotonic for every model.

The composite is not a fraction of defects detected. The same sample
helps compare prompt versions, but both content and length change.
GPT-5.2 judges against historical human feedback, which may miss real
issues. This comparison does not isolate attention or measure the effect
of giving feedback earlier. Independent reproduction and total cost per
accepted change are unknown.

This **extends** [Charoenwet et al.'s comparison of review systems](charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision)
by varying the prompt for the same model, not comparing different
terminal and static reviewers.
