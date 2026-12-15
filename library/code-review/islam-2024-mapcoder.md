+++
id = "islam-2024-mapcoder"
title = "MapCoder: Multi-Agent Code Generation for Competitive Problem Solving"
source = "https://aclanthology.org/2024.acl-long.269/"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "orchestration"]
related = ["kamoi-2024-when-llms-self-correct"]
+++

# MapCoder: Multi-Agent Code Generation for Competitive Problem Solving

## Scope and currency

Islam, Ali and Parvez, ACL 2024, DOI
[10.18653/v1/2024.acl-long.269](https://doi.org/10.18653/v1/2024.acl-long.269).
Last checked: 2026-12-14. This record uses the paper's arXiv v1 text and ACL
publication metadata. Models, benchmarks, feedback and orchestration changes
can make the results stale. Topics: [verification](../../TOPICS.md#verification),
[orchestration](../../TOPICS.md#orchestration).

## Evidence

### Removing debugging reduced HumanEval performance in a MapCoder ablation

Islam et al. report that the debugging agent “has the most significant
impact on the pipeline”: a “performance drop of 17.5%” when removing only the
debugging agent and an average drop of 24.83% across cases. The planning
agent ranked second, with an average drop of 16.7%
([§6.1](https://arxiv.org/html/2405.11403v1#S6.SS1)). The ablation uses
ChatGPT on 164 HumanEval programming problems; the paper labels Table 6
pass@1. The HTML rendering does not expose its table values, so the exact
denominator and whether the reported percentages are relative or percentage
points cannot be verified here.

The target is the combined MapCoder pipeline, compared with versions omitting
agents. The default HumanEval setup allows five plans and five debugging
attempts per plan; benchmark tests determine correctness, not human merge.
Attempts actually used, accepted counts, total cost, human effort and cost per
accepted result are unknown. The authors link code, but artifact functionality
and independent reproduction are unknown. The peer-reviewed ablation is
useful evidence about this pipeline, not an isolated estimate of review by a
separate model or of repository-scale outcomes.

### MapCoder debugging uses sample execution feedback rather than judgment alone

MapCoder's debugging agent “utilizes sample I/O” to fix code
([§3.4–3.5](https://arxiv.org/html/2405.11403v1#S3.SS4)). Code is executed
against sample input-output pairs; when a candidate fails, the agent receives
the problem, plan and execution feedback and can revise it. Plans are tried
in confidence order; the system returns early on sample success, or returns
the last candidate after exhausting plans (Appendix A). The paper says no
additional generated tests are required. Sample passing is not
proof of full correctness: limited examples can miss cases (§8). This
mechanism is relevant to tool-using coding agents, but competitive problems
and available samples differ from repository review. Artifact functionality
and independent replication remain unknown.

**Extends** [the survey's external-feedback conclusion](kamoi-2024-when-llms-self-correct.md#reliable-external-feedback-and-fine-tuning-can-enable-correction):
MapCoder provides a concrete sample-execution feedback pipeline, though the
ablation does not isolate feedback reliability from the full debugging step.
