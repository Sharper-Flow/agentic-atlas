+++
id = "panickssery-2024-self-preference"
title = "LLM Evaluators Recognize and Favor Their Own Generations"
source = "https://arxiv.org/abs/2404.13076"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "code-review"]
related = []
+++

# LLM Evaluators Recognize and Favor Their Own Generations

## Scope and currency

Panickssery, Bowman and Feng, NeurIPS 2024
([proceedings](https://proceedings.neurips.cc/paper_files/paper/2024/hash/7f1f0218e45f5414c79c0679633e47bc-Abstract-Conference.html));
this record uses arXiv v1, 15 April 2024. Last checked:
2026-12-14. The experiments study news summarization, not code. New models,
fine-tuning, prompts or evaluation tasks may change results. Topics:
[verification](../../TOPICS.md#verification), [code review](../../TOPICS.md#code-review).

## Evidence

### Summarization evaluators favored their own generations

The authors define [self-preference](../../concepts/glossary.md#self-preference) as favoring one's own outputs and report
that “all models show the greatest self-preference against the human summary”
in their pairwise analysis ([§2.4](https://arxiv.org/html/2404.13076v1#S2.SS4)).
They compared GPT-3.5, GPT-4 and Llama-2-7b-chat summaries with each other and
human summaries on 1,000 articles from each of XSUM and CNN/DailyMail. They
also reversed pair order to address ordering bias. This measures model
evaluators and their harness, not code correctness or human acceptance.

The definition of disproportionate bias involves human-equal quality, but
the authors explicitly say they did **not** control for ground-truth human
quality; their evidence for disproportionate preference is indirect
([§5.2](https://arxiv.org/html/2404.13076v1#S5.SS2)). Pair ordering still
affected responses. The paper describes methods and links code, but artifact
functionality and independent reproduction are unknown. Budget, retries,
human effort, total cost and accepted result counts are unknown. Code-review
applicability is indirect.

### Fine-tuned self-recognition correlated with self-preference in summarization

The authors report a “strong linear correlation” between recognition and
preference in pairwise tests after fine-tuning GPT-3.5 and Llama 2
([§3.2 and Figure 7](https://arxiv.org/html/2404.13076v1#S3.SS2)). The
experiment trained on 500 articles and evaluated on the remaining 500 per
dataset, including cross-dataset tests. The combined model and measurement
system is the target; recognition uses known authorship, while preference is
the evaluator's judgment rather than human acceptance. Per-attempt cost,
retries, human effort and accepted result counts are unknown.

The controlled variants support investigation of a causal explanation, but
the authors say correlation does not prove causation and ground-truth
generation quality was not controlled. The study is limited to summaries;
it does not establish the same effect in code review. Code is linked in §2.1;
artifact functionality and independent reproduction are unknown.
