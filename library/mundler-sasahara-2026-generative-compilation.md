+++
id = "mundler-sasahara-2026-generative-compilation"
title = "Generative Compilation: On-the-Fly Compiler Feedback as AI Generates Code"
source = "https://arxiv.org/abs/2607.13921v2"
kind = "research preprint"
date = "2026-07-16"
topics = ["verification"]
related = ["charcoal-static-checks"]
+++

# Generative Compilation: On-the-Fly Compiler Feedback as AI Generates Code

## Scope and currency

Mündler-Sasahara et al.'s [arXiv v2](https://arxiv.org/abs/2607.13921v2) was checked on 2026-12-14; the official HTML was unavailable, so the [full-text mirror](https://ar5iv.labs.arxiv.org/html/2607.13921) supplies section locators. Recheck the source version, models, Rust compiler, benchmarks and harness. Topic: [Verification](../TOPICS.md#verification).

## Evidence

### Earlier compiler feedback did not improve every model-task result

In [§7 and Table 1](https://ar5iv.labs.arxiv.org/html/2607.13921#S7.T1), the authors compare post-generation compiler feedback with on-the-fly feedback during Rust generation, followed by post-generation feedback if necessary. Across 14 model-task configurations, average compiler-error rate fell from 20.7% to 13.1%; on-the-fly feedback had the best functional correctness in 11 configurations. For Qwen 3.5 9B on UpdatedAPI, however, unit-test correctness fell from 48.3% to 41.7%, a difference the paper does not find significant, while compiler-error rate remained 43.3% in both conditions.

The author-reported study tests a combined generation and compiler-feedback harness on Rust skeleton-filling tasks, not human acceptance or general software delivery. Each model was evaluated twice on each task; UpdatedAPI permitted 15 total feedback iterations, including up to 10 early restarts. Unit-test passes are not proof of full correctness. Human effort, total cost and cost per accepted result are unknown. The authors report [code and evaluation artifacts](https://github.com/eth-sri/generative-compilation); functionality and independent reproduction are unknown. Transfer to other languages, tasks and agent workflows is uncertain.

extends: [More compiler feedback did not always help](charcoal/13-static-checks.md#more-compiler-feedback-did-not-always-help) — Charcoal reports this same study secondhand. The primary table identifies the specific nonsignificant 9B result and the different error and functionality measures, not a separate replication.
