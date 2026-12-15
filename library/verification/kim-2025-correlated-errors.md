+++
id = "kim-2025-correlated-errors"
title = "Correlated Errors in Large Language Models"
source = "Kim, E., Garg, A., Peng, K., Garg, N. Correlated Errors in Large Language Models. ICML 2025. arXiv:2506.07962. https://arxiv.org/abs/2506.07962"
kind = "peer-reviewed paper"
date = "2025-06-09"
topics = ["verification", "cost-and-models"]
related = ["panickssery-2024-self-preference", "xiang-2026-cross-model-code-review"]
+++

# Correlated Errors in Large Language Models

## Scope and currency

- Source date: arXiv v1, 2025-06-09. The arXiv comment reads "Accepted to
  ICML 2025"; the proceedings version was not compared.
- Last checked: 2026-12-15, HTML full text of v1, main text and the list of
  appendices; the full regressions in appendix C were not re-read.
- Version, model, harness, task and environment: answers from 349 models on
  the HuggingFace Open LLM Leaderboard 2 and 71 on Stanford's HELM, both on
  MMLU-derived multiple-choice questions, and ratings from 20 models on 1,800
  resume and job-description pairs (§3.1).
- Stale triggers: newer models; open-ended or agentic tasks; a measure that
  treats near-miss answers differently.
- Topics: [Verification](../../TOPICS.md#verification),
  [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### Different models often chose the same wrong answer, more so when accurate or related

- Author's claim, source and locator: when two models both erred, they chose
  the same wrong answer at a mean pairwise rate of 0.6 on HELM and 0.423 on
  HuggingFace, against random baselines of 1/3 and 0.127; 97.5% of model
  pairs on HELM and 100% on HuggingFace exceeded the baseline (§3.2,
  figure 1). In regressions, same developer, same base architecture, similar
  size and higher accuracy of either model, and especially of both, predicted
  higher agreement; the features explained 34%
  to 62% of variation (§3.2, table 1). In table 1, architecture is a
  covariate only for HuggingFace, and same company is not significant for
  resumes. "Larger and more accurate models have
  highly correlated errors, even with distinct architectures and providers"
  (abstract).
- Evidence and conditions: agreement when both are wrong, designed to
  discount agreement on correct answers; for resumes, correlation of
  residuals against hand labels on 450 pairs (§3.1).
- Source quality and rationale: strong for multiple-choice answers. Large
  public leaderboard data with a stated measure and regression, accepted at
  ICML; funding includes Meta and Amazon research awards, which the authors
  disclose (acknowledgements).
- Independent reproduction: unknown. The authors release code and data
  (github.com/nikhgarg/llm_correlated_errors_public, §1), and the underlying
  leaderboard data are public; functionality and any reanalysis were not
  checked.
- Applicability: partial. Multiple-choice and numeric ratings, not code
  generation, code review or open-ended verification. The authors flag this
  (§6).
- Limitations and unknowns: the measure treats all wrong answers alike,
  though some are nearer to correct (§6).
- Relations: none.

### A simulated judge inflated less accurate models and same-family models

- Author's claim, source and locator: using the most accurate model in a
  provider or architecture as the judge, and counting an answer correct when
  it matched the judge's answer, each judge inflated the accuracy of models
  less accurate than itself and deflated more accurate ones, with notable
  inflation for models from the same provider (§4, figure 2; appendix B.1).
- Evidence and conditions: a simulation over stored multiple-choice answers,
  not a prompted judge reading another model's output.
- Source quality and rationale: strong as arithmetic on the leaderboard
  data; limited as evidence about prompted LLM judges, which were not run.
- Independent reproduction: unknown.
- Applicability: partial; shows a mechanism by which agreement passes for
  correctness when an evaluator shares a model's errors.
- Limitations and unknowns: no free-form judging task.
- Relations: extends [Panickssery et al.'s self-preference finding](../code-review/panickssery-2024-self-preference.md#summarization-evaluators-favored-their-own-generations)
  — §4; the simulation does not test whether a judge favours its own
  generations, but shows a separate route, shared wrong answers, by which a
  judge inflates related models. The authors make this connection
  themselves.

## Findings

- Using a second model as a check adds less independence than its different
  name suggests: errors overlap well above chance, more for accurate and
  related models.

## Hypotheses

- Atlas inference: a cross-model reviewer of code would share some wrong
  readings with the author model. Counterevidence would be low error
  agreement on code tasks. The curated code comparisons are mixed and do not
  measure error overlap directly: see
  [Xiang et al.](../code-review/xiang-2026-cross-model-code-review.md#static-review-effects-differed-by-writer-and-reviewer-on-livecodebench)
  and [Sion and April](sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier).
