+++
id = "zhang-2026-aacr-bench"
title = "AACR-Bench: Evaluating Automatic Code Review with Holistic Repository-Level Context"
source = "Lei Zhang et al., arXiv:2601.19494v3, https://arxiv.org/abs/2601.19494v3"
kind = "preprint"
date = "2026-01-30"
topics = ["code-review", "context"]
related = ["charoenwet-2026-terminal-agent-review"]
+++

# AACR-Bench: repository context in automated review

## Scope and currency

Zhang et al., [version 3](https://arxiv.org/html/2601.19494v3), checked
2026-12-15. Topics: [code review](../../TOPICS.md#code-review) and
[context](../../TOPICS.md#context). Revisit if the reference comments,
models, harness or retrieval methods change.

## Evidence

### Agent review traded recall for precision with Claude Sonnet 4.5

Zhang et al. compared five models across four review methods on 200 pull
requests from 50 repositories. For Claude Sonnet 4.5, precision rose from
8.70% without extra context to 39.90% in agent mode, while recall fell
from 42.86% to 10.10%. Even static retrieval differed by model: BM25
lowered recall for Sonnet but raised it from 27.44% to 45.85% for
Qwen-480B-Coder ([Table 3](https://arxiv.org/html/2601.19494v3#S4.T3)).

The [reference set](https://arxiv.org/html/2601.19494v3#S3) contains 391
comments derived from original reviews and 1,114 added with models and
human experts. Expert checks need not eliminate shared model biases.
Matching these comments is not the same as finding all real defects.
Agent mode changes the review procedure, not just access to files.
Independent reproduction and total cost per accepted change are unknown.

This **extends** [Charoenwet et al.'s comment alignment comparison](charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision):
the same model can produce a higher fraction of relevant comments yet
cover less of the reference set. The benchmarks use different references.
