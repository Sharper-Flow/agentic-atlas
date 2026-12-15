+++
id = "ding-2026-nl2repo-bench"
title = "NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents"
source = "https://arxiv.org/abs/2512.12730v2"
kind = "research paper"
date = "2026-01-08"
topics = ["verification", "intent"]
related = ["charcoal-greenfield-context"]
+++

# NL2Repo-Bench: Towards Long-Horizon Repository Generation Evaluation of Coding Agents

## Scope and currency

Ding et al.'s [arXiv v2](https://arxiv.org/html/2512.12730v2), dated 2026-01-08, evaluates Python library generation from specifications. Atlas read the primary paper on 2026-12-14, not its artifacts. Recheck after changes to benchmark, model, harness or paper version. Topics: [Verification](../TOPICS.md#verification), [Intent](../TOPICS.md#intent).

## Evidence

### Exposing upstream tests improved the exposed-suite score

[Table 8 and §4.4.2](https://arxiv.org/html/2512.12730v2#S4.T8) compare document-only input with document plus all upstream tests for Claude Sonnet 4.5 in Claude Code. Mean per-task test pass rate rose from 40.2% to 59.4%; fully passing suites rose from 3 to 18. The [benchmark has 104 tasks](https://arxiv.org/html/2512.12730v2#S3.SS2); §4.4.2 does not separately restate the ablation denominator. These are scores of the combined agent and model, not a measure of developer productivity.

The original upstream test suite is the evaluation suite and was exposed during generation in the second condition: the higher score is not independent acceptance or proof of untested behavior. The paper documents its benchmark and comparison but one model-harness combination, reverse-engineered Python tasks and test-based scoring limit applicability. The authors report no interaction-round limit in the main setup; ablation-specific retries, effort and cost are unclear. The [project repository](https://github.com/multimodal-art-projection/NL2RepoBench) is linked by the authors; Atlas did not run it and independent reproduction is unknown.

extends [Charcoal's reported library benchmark](charcoal/03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark) — Table 8 identifies the exact condition and leaked evaluation suite; both records refer to the same experiment.
