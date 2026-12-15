+++
id = "tao-2026-execcritic"
title = "ExecCritic: Learn to Test, Test to Improve for Coding agents"
source = "https://arxiv.org/abs/2609.09133v1"
kind = "research preprint"
date = "2026-09-08"
topics = ["verification"]
related = ["charcoal-greenfield-context"]
+++

# ExecCritic: Learn to Test, Test to Improve for Coding agents

## Scope and currency

Tao et al.'s arXiv v1 was checked on 2026-12-14. The reported evaluation uses SWE-bench Verified, the Orchard harness and Qwen-3.5-35B-A3B repair. Recheck after changes to the paper, models, test generation or harness. Topic: [Verification](../TOPICS.md#verification).

## Evidence

### Generated test source changed the fixed repair agent's result

In [Figure 5 and §5.2.1](https://arxiv.org/html/2609.09133v1#S5.SS2.SSS1), Tao et al. report official resolved rates of 61.2% without tests, 57.3% with base Qwen-generated tests, 65.3% with GPT-5.6-sol-generated tests and 69.4% with privileged oracle fail-to-pass feedback. The repair agent was held fixed. One test bundle per issue and source was reused across three repair runs; rates average those runs over all tasks. When a generated test failed qualification, the initial repair remained in the denominator. The oracle is a privileged reference, not ordinary deployment feedback.

The author-reported preprint describes the procedure and official test-based acceptance, but this is a combined test-generation, harness and repair-system comparison, not a compute-matched delivery outcome. At most five feedback-guided repair revisions were allowed. Human acceptance, total cost and cost per accepted result are unknown. [Code](https://github.com/MSR-Orchard/execcritic) is reported available; artifact functionality and independent reproduction are unknown. Different repositories, models and generated tests may yield different results.

extends: [Revealing reliable tests helped one library benchmark](charcoal/03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark) — Charcoal cites this same repair experiment secondhand. Its fixed-agent comparison adds test-source detail; it is not independent corroboration of the separate library benchmark.
