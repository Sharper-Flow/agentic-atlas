+++
id = "huang-2024-llms-cannot-self-correct"
title = "Large Language Models Cannot Self-Correct Reasoning Yet"
source = "https://arxiv.org/abs/2310.01798"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "code-review"]
related = []
+++

# Large Language Models Cannot Self-Correct Reasoning Yet

## Scope and currency

Huang et al., ICLR 2024; arXiv v2, 14 March 2024. Last checked: 2026-12-14.
The experiments use 2023 GPT and Llama models on reasoning benchmarks, not
code review. New models, prompts, feedback or benchmark revisions can change
the results. Topics: [verification](../../TOPICS.md#verification), [code review](../../TOPICS.md#code-review).

## Evidence

### Intrinsic correction lowered final accuracy in the tested reasoning tasks

Huang et al. report that “accuracies of all models drop across all benchmarks”
after intrinsic correction, without external feedback
([§3.2 and Tables 3–4](https://arxiv.org/html/2310.01798v2#S3.SS2)).
In Table 3, GPT-3.5 CommonSenseQA accuracy was 75.8%, 38.1%, then 41.8%;
GPT-4 GSM8K was 95.5%, 91.5%, then 89.0%, for the initial answer and two
correction rounds. GPT-4 HotpotQA was unchanged after round one (49.0%); the
blanket claim concerns the final result, not every intermediate round.

The target is the combined prompted system. The baseline used one call, versus
three and five calls; benchmark labels determined correctness. GPT-3.5 used
1,319 GSM8K, 1,221 CommonSenseQA and 100 HotpotQA questions; other models
used 200 per dataset, or 100 HotpotQA. Attempts, accepted results, human effort,
total cost and cost per accepted result are otherwise unknown. Prompt and
model detail support scrutiny, but benchmark accuracy does not measure
repository outcomes. Artifacts' functional status and independent reproduction
are unknown; prompts appear in the paper. Applicability to agent code review is
indirect. Model access and decoding differ across conditions.

### GPT-3.5 often retained answers but introduced errors on GSM8K

After two rounds on GSM8K, GPT-3.5 “retains its initial answer” 74.7% of the
time and changes correct to incorrect more often than the reverse, report
[§3.3 and Figure 1](https://arxiv.org/html/2310.01798v2#S3.SS3).
This is not a retention rate across all benchmarks. The same combined-system
evaluation uses 1,319 math questions and up to five calls, with benchmark
answers determining correctness; total expense, human effort and accepted
result counts are unknown. The authors' explanation that prompting biases
answers is a hypothesis, not an isolated cause. The reported transition
analysis provides useful detail but not independent reproduction; artifact
functionality is unknown. Code review applicability is indirect.

### Debate lost to majority voting at equal response counts on GSM8K

In [§4 and Table 7](https://arxiv.org/html/2310.01798v2#S4), the authors
report that debate “significantly underperforms” self-consistency at equal
response counts. On 1,319 GSM8K questions, three GPT-3.5-turbo-0301 instances
with six responses achieved 83.2% versus 85.3% for six independent responses
with majority voting; at nine responses the figures were 83.0% and 88.2%.
This measures combined systems and benchmark-answer correctness, not
engineering outcomes. Extra retries, accepted counts, human effort and cost
are unknown. The comparison controls response count, not necessarily tokens
or total cost. Methods are described, but independent reproduction and
artifact functionality are unknown. Different-model review and code are not
tested.
