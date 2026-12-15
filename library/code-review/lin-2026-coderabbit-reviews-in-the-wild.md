+++
id = "lin-2026-coderabbit-reviews-in-the-wild"
title = "CodeRabbit review comments and developer feedback in the wild"
source = "Hong Yi Lin, Mingzhao Liang, Patanamon Thongtanunam, Kla Tantithamthavorn, Is Agentic Code Review Helpful? Mining Developers' Feedback to CodeRabbit Reviews in the Wild, https://arxiv.org/abs/2607.03316"
kind = "preprint"
date = "2026-07-03"
topics = ["verification"]
related = []
+++

# CodeRabbit review comments and developer feedback in the wild

## Scope and currency

The [preprint](https://arxiv.org/html/2607.03316v2) was submitted on 2026-07-03; this record uses version 2, revised 2026-07-23. Last checked: 2026-12-14. The study examines one commercial review product on public GitHub pull requests from September 2023 through September 2025. CodeRabbit's exact model versions are unknown. Changes to the product, its models, repositories or developer practices could make results stale. Topic: [verification](../../TOPICS.md#verification).

The authors list a [replication package](https://doi.org/10.5281/zenodo.21095394) containing data and scripts; its availability and functionality were not independently checked. Independent reproduction is unknown. The preprint reports observational associations, not a controlled comparison of review placement or proof of final engineering quality.

## Evidence

### Among replied-to comments, developers rejected more than half

In [section 3.2 and section 4, RQ1, Table 2](https://arxiv.org/html/2607.03316v2#S4), Lin and coauthors report “36.4% of agentic code reviews were accepted” and 7.3% triggered human discussion; 56.3% were rejected. The dataset contains 31,073 comment–feedback pairs from 10,191 pull requests in 239 repositories. Table 2 counts 11,297 accepted, 2,276 discussed and 17,500 rejected comments.

The authors selected permissively licensed public repositories with more than 20 PRs mentioning the tool, then retained only initial inline CodeRabbit comments with developer replies: 31,073 of 332,693 candidate comments. Acceptance describes feedback indicating a code change, another PR or issue ticket; it does not prove a merged or correct fix. The target is human feedback to the combined review system, not end-to-end engineering outcomes. There is no human-review baseline. The authors manually coded 297 examples and used GPT-5.1 for the remaining 30,776, reporting agreement κ=0.74 against manual labels. Reply and repository selection and label errors limit generalization to all comments, projects and agent workflows. Attempts, model budget, retries, human effort and total cost are unknown; independent reproduction is unknown.

### Most classified rejections concerned suggestions the study calls invalid

In [section 4, RQ1, Table 3](https://arxiv.org/html/2607.03316v2#S4.T3), the authors group 58.0% of the 17,500 rejected CodeRabbit comments as “Invalid Suggestion”: 43.3% false positives, 4.7% redundant suggestions and 10.0% out of scope. The remaining 42.0% were classified as misaligned with coding practices, including intended trade-offs and developer preferences.

These categories reflect the authors' interpretation of developer feedback, not an independently established defect ground truth. The same replied-to-comment selection and GPT-5.1 labelling limit the result; classification agreement for the specific rejection reasons is unknown. The study measures feedback to the combined system without a human-review baseline. Budget, retries, total attempts, human effort and cost are unknown; independent reproduction is unknown. Results need not transfer to unresponded comments, other tools or private projects.

### Functional comments were more often classified invalid than evolvability comments

In [section 4, RQ2, Figure 10 and Table 4](https://arxiv.org/html/2607.03316v2#S4.T4), the authors report that “75.9% of the code reviews were related to the functional aspects” and 24.1% to evolvability. Of functional comments, 35.1% were rejected as invalid, versus 25.1% of evolvability comments. Overall rejection was similar: 56.2% and 56.7%, respectively.

Functional concerns address immediate execution defects; evolvability concerns include maintainability and understandability. Authors manually classified 297 comments and used GPT-5.1 for the rest, reporting κ=0.78 against manual labels. These are comment-level feedback classifications on the selected CodeRabbit dataset, not measured defect rates or a comparison with human reviewers. The combined system's exact version, total attempts, budget, retries, human effort and cost are unknown; independent reproduction is unknown. Selection and classification errors limit application to other review systems and agent-authored changes.

### A trained predictor reached 76% F1 on the study's manually labelled sample

In [section 4, RQ3, Table 5](https://arxiv.org/html/2607.03316v2#S4.T5), the authors report that the best low-rank-adapted Qwen3-4B predictor, using the review comment and code diff, achieved “68% precision, 87% recall, and a 76% F1 score” for rejection. The strongest direct-prompting comparison reached 64% F1.

The evaluation targets a separate rejection predictor, not CodeRabbit's defect detection or a deployed quality gate. Authors tested 40 model, method and context configurations on 297 manually labelled comments, training the learning-based models on 30,776 GPT-5.1-labelled comments. Their acceptance criterion was agreement with the authors' rejection labels, measured by precision, recall and F1. Multiple configurations share a small test set, and noisy training labels and replied-to-comment selection constrain generalization. The paper does not establish that filtering improves engineering outcomes or saves effort. Retries, compute budget, human annotation effort and total cost are unknown; independent reproduction and package functionality are unknown.
