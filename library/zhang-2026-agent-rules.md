+++
id = "zhang-2026-agent-rules"
title = "Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills, and Persistent Configuration for Coding Agents"
source = "Zhang et al., Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills, and Persistent Configuration for Coding Agents, arXiv:2604.11088v2, 2026-05-28. https://arxiv.org/html/2604.11088v2"
kind = "preprint"
date = "2026-05-28"
topics = ["context", "verification"]
related = ["charcoal-agent-rules"]
+++

# Guardrails Beat Guidance: A Large-Scale Study of Rules, Skills, and Persistent Configuration for Coding Agents

## Scope and currency

The [preprint v2](https://arxiv.org/html/2604.11088v2) was checked 2026-12-15. The authors describe paired comparisons with accessible methods, but use one model, harness and Python benchmark; screened tasks and small samples constrain generalization. Artifact availability and independent reproduction are unknown. Recheck after revisions and tests on other agents, models or tasks.

Topics: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification).

## Evidence

### Removing one negative rule lowered the observed pass rate

In [experiment 4a](https://arxiv.org/html/2604.11088v2#S6.SS4), Zhang et al. removed each of 18 rules in turn from a curated set on 35 screened SWE-bench Verified tasks using Claude Code and Opus 4.6. Removing “do not refactor unrelated code” reduced the pass rate by 20 percentage points, nominal McNemar p = 0.016; the comparison does not survive strict correction for 18 tests. Above the authors' 5-point threshold, two other negative rules had beneficial point estimates and four positive directives had harmful ones, but none of those individual comparisons was significant; the other 11 rules fell within the threshold. The authors' polarity analysis depends on a chosen threshold and weakens at higher thresholds. Test passes are not human acceptance; human effort, total cost and independent reproduction are unknown.

qualifies: [Charcoal's account of the rule ablation](charcoal/09-agent-rules.md#one-negative-constraint-stood-out-in-one-configuration) — experiment 4a used 35 tasks, not the 58 used in experiment 1; these are accounts of the same study.

### Curated and random rules tied in a screened comparison

In [experiment 1](https://arxiv.org/html/2604.11088v2#S6.SS1), Zhang et al. report 63.8% passing for both curated and random rules versus 50.0% without rules on 58 screened Python tasks with Claude Code and Opus 4.6. No condition differed significantly from another; the authors propose context priming as a hypothesis, not an established mechanism. The screened subset and single setup limit transfer. Human acceptance, independent reproduction and total cost are unknown.

### No decline appeared across tested rule counts

In [experiment 2](https://arxiv.org/html/2604.11088v2#S6.SS2), Zhang et al. observed no significant degradation over tested counts up to 50 rules, with 58 screened Python tasks and Claude Code with Opus 4.6. This does not establish a safe instruction budget across other content, models or tasks; independent reproduction is unknown.
