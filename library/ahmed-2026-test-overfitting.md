+++
id = "ahmed-2026-test-overfitting"
title = "Investigating Test Overfitting on SWE-bench"
source = "https://arxiv.org/abs/2511.16858v3"
kind = "research paper"
date = "2026-04-03"
topics = ["verification"]
related = ["charcoal-test-strategy"]
+++

# Investigating Test Overfitting on SWE-bench

## Scope and currency

Ahmed, Ganhotra, Shinnar and Hirzel's [paper, arXiv v3](https://arxiv.org/html/2511.16858v3), dated 2026-04-03, studies 449 Python issues in TDD-bench Verified. Atlas read the primary paper on 2026-12-14, not the experiment artifacts. Recheck for changes in models, benchmark, harness or paper version. Topic: [Verification](../TOPICS.md#verification).

## Evidence

### Generated-test passes included hidden-test failures

[Table 1](https://arxiv.org/html/2511.16858v3#S4.T1) reports, among patches passing generated tests, failures of hidden gold or relevant regression tests: Claude 3.7 Sonnet 50/229 without refinement and 64/251 with refinement; GPT-4o 58/176 and 71/198 respectively. The denominators are the passing subsets, not all 449 tasks. [Section 3](https://arxiv.org/html/2511.16858v3#S3) describes Agentless patches, e-Otter++ tests and up to 15 refinement iterations. This measures the combined system against benchmark tests, not human acceptance.

The paper gives methods and disaggregated counts, supporting this scoped comparison; the two models, Python-only tasks and generated tests limit generalization. The changing passing subsets do not establish that refinement harmed every task. The authors did not separate patch from test weaknesses or investigate contamination. Human effort and total cost are unknown. The paper links [patch artifacts](https://doi.org/10.5281/zenodo.17227318); Atlas did not run them, and independent reproduction is unknown.

qualifies [Charcoal's acceptance-failure claim](charcoal/15-test-strategy.md#passing-visible-tests-can-hide-acceptance-failures) — Table 1 supplies the conditional denominators and the original methods; this is the same study, not independent confirmation.

### Revealed gold tests still left regression failures

In the separate oracle experiment, [Table 3 and §4.3](https://arxiv.org/html/2511.16858v3#S4.T3) report that 13/223 Claude and 22/194 GPT-4o patches passing revealed gold tests failed the relevant regression subset. The setup and denominators differ from Table 1; these are not additional failures to add to it. The gold tests are an idealized available-at-development condition, not independent acceptance in that condition. The same Python, harness, artifact and reproduction limits apply.
