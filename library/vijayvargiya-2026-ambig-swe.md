+++
id = "vijayvargiya-2026-ambig-swe"
title = "Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering"
source = "https://arxiv.org/abs/2502.13069v3"
kind = "preprint"
date = "2026-02-21"
topics = ["intent", "orchestration"]
related = ["charcoal-communicating-with-agents", "charcoal-agent-tooling"]
+++

# Ambig-SWE: Interactive Agents to Overcome Underspecificity in Software Engineering

## Scope and currency

Atlas checked Vijayvargiya et al., arXiv v3, on 2026-12-14 in full-text HTML,
including table 2, the interaction results in prose and the limitations.
Figure 3’s per-cell values were not retrieved. [Charcoal’s account](charcoal/02-communicating-with-agents.md)
uses the same benchmark. Revisit for newer models or tasks with human clients.
Topics: [Intent](../TOPICS.md#intent), [Orchestration](../TOPICS.md#orchestration).

## Evidence

### Strong prompting reduced missed clarification for some models and worsened it for others

[Table 2](https://arxiv.org/html/2502.13069v3#S4.T2) counts missed necessary
interaction in the first three turns. With neutral prompting, Sonnet 4
missed 44%, Sonnet 3.5 81% and Haiku 3.5 97%. Strong prompting reduced the
rates for Sonnet 4 and Haiku to 18% and 66%; Deepseek-v2’s miss rate rose
from 31% to 94%. Qwen 3 Coder missed all cases across the tested prompts.
Llama 3.1 70B reduced misses from 57% to 6% while unnecessary interactions
rose from 46% to 93%.

This is detection, not coding correctness. The controlled comparison can
show a trade-off between missed and unnecessary questions in the benchmark.
It cannot estimate either rate for live operators. GPT-4o constructed the
underspecified requests and acted as a user proxy, and testing naturally
underspecified SWE-bench issues would have lacked paired ground truth.

### Interaction recovered some task performance without saving steps

[Section 3](https://arxiv.org/html/2502.13069v3#S3) compares OpenHands on
issues from 500 SWE-bench Verified tasks. The benchmark compares an original
issue, an abbreviated issue with interaction disabled, and an abbreviated
issue with compulsory interaction and a GPT-4o proxy holding the original
and relevant file locations. Sonnet 4 ran the hidden condition on 100 issues.
[Section 3.2](https://arxiv.org/html/2502.13069v3#S3.SS2) reports that with
interaction Sonnet 4 reached 89% of its full-information performance, versus
59% for Deepseek-v2 and 54% for Llama 3.1 70B. These are ratios to the
full-information scores, not percentage-point gains or fractions of the gap
closed. Sonnet 4 took about 65 steps without interaction in the hidden
condition and 75 with it.

The controlled benchmark measures test resolution, not human review or
accepted delivery. Its step counts are not dollar costs. The authors
link [code](https://github.com/sani903/InteractiveSWEAgents); Atlas did not run
it or establish an independent reproduction.
