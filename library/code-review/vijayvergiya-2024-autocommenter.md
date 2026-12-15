+++
id = "vijayvergiya-2024-autocommenter"
title = "AutoCommenter: best-practice feedback in code review"
source = "Vijayvergiya, Salawa, Budiselić, Zheng, Lamblin, Ivanković et al., AI-Assisted Assessment of Coding Practices in Modern Code Review, AIware 2024, https://doi.org/10.1145/3664646.3665664"
kind = "peer-reviewed paper"
date = "2024-05-22"
topics = ["verification", "adoption"]
related = []
+++

# AutoCommenter: best-practice feedback in code review

## Scope and currency

The [paper](https://arxiv.org/html/2405.13565) appeared in the Proceedings of the 1st ACM International Conference on AI-Powered Software (AIware '24). The date above is the arXiv submission date; the conference was in July 2024. Last checked: 2026-12-14.

AutoCommenter uses a T5-based model trained on Google code-review comments and best-practice links, with separate IDE and code-review integrations for C++, Java, Python and Go. The setting is Google's internal codebase and review process, not a study of autonomous coding agents. Model, workflow, practice documents or deployment changes could make the results stale. Topics: [verification](../../TOPICS.md#verification), [adoption](../../TOPICS.md#adoption).

## Evidence

### AutoCommenter targets documented best practices rather than functional review

In [sections 2.2, 3 and 3.1](https://arxiv.org/html/2405.13565#S3), the authors describe AutoCommenter as detecting “best practice violations” to allow human reviewers to focus on functionality. Given a file, the model predicts locations and URLs for violated practice documents. It runs on each review snapshot and also offers IDE diagnostics.

The peer-reviewed paper describes the implemented system, but its authors developed it. The claimed purpose is best-practice assessment, not general bug finding; absence of a comment is not evidence of functional correctness. Applicability to agent-authored changes or independent agent review is unknown. Artifact availability, functionality and independent reproduction are unknown.

### The randomized rollout detected no significant change in review time or iterations

In [section 4.4](https://arxiv.org/html/2405.13565#S4.SS4), the authors report that they “did not detect any statistically significant change” in total review duration, active review time or author–reviewer comment-response iterations. They report a slight improvement in coding speed, but their proposed explanation—fewer documentation context switches—is conjecture.

The July 2023 experiment deployed AutoCommenter to about half of Google's developers; developers were randomized by hashed email to enabled and disabled groups. The target is human-assisted productivity with the combined system, compared with the disabled system, on internal code reviews. These are observed workflow measures, not evidence that review was equally effective. Confidentiality prevents disclosure of absolute participant and review counts and review-duration distributions. The paper does not give effect sizes, uncertainty intervals or enough detail to infer equivalence. Budget, retries, acceptance criteria and assessor, attempts, accepted results, human effort and total cost are unknown. Authors performed the study in their own organization; independent reproduction and artifact availability and functionality are unknown. Results may not transfer to agent-authored changes or a different review culture.

### Filtering unchanged lines suppressed most greedy-decoding comments

In [section 4.1.2](https://arxiv.org/html/2405.13565#S4.SS1.SSS2), the authors report that in a historical review evaluation with per-URL thresholds and greedy decoding, “80% of comments would have been posted on lines of code not modified by the author.” AutoCommenter filtered comments on unchanged lines: the share of changed files with a comment fell from 6% to 1.3%. Beam search with four candidates subsequently raised posting frequency to 3.9% in review.

This is an offline evaluation of the combined system on historical reviews, not a measurement of bugs or of the value of suppressed comments. The source describes the filtering and decoding, but the authors built the system and absolute sample size, budget, retries, acceptance criteria and assessor, attempts, accepted results, human effort and total cost are unknown. Artifact availability, functionality and independent reproduction are unknown. The result applies to this model and Google's change-based workflow, not necessarily other review tools or agent workflows.
