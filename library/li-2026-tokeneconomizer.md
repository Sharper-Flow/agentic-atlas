+++
id = "li-2026-tokeneconomizer"
title = "TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents"
source = "Aaron J. Li et al., TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents, arXiv:2610.22732v1, https://arxiv.org/html/2610.22732v1"
kind = "preprint"
date = "2026-10-15"
topics = ["cost-and-models"]
related = ["vals-2026-harness-benchmark"]
+++

# TokenEconomizer: Experience-Driven Black-Box Cost Control for Coding Agents

## Scope and currency

Aaron J. Li and coauthors evaluated their own controller, which learns from
earlier tasks in the same repository. This note covers the SWE-Bench results
in [version 1](https://arxiv.org/html/2610.22732v1), checked 2026-12-15.
The authors used Claude Code 2.1.170, Codex 0.153.1, and GitHub Copilot CLI
1.0.84-7 ([Appendix J](https://arxiv.org/html/2610.22732v1#A10)).
Recheck after changes to agent versions, cache pricing, or the task sequence.
Topic: [Cost and models](../TOPICS.md#cost-and-models).

The [experiment instructions](https://github.com/microsoft/TokenEconomizer/blob/7993da53b42288263e2837c96707a2fc30f90066/experiments/README.md)
are available. Atlas did not run the harness. Independent reproduction is unknown.

## Evidence

### Mean cost fell in five settings but first-attempt success fell in one

Li et al. compared the controller with each agent's unmodified high-effort
default on the same 277 tasks from six repositories. Each method ran the
tasks chronologically within each repository, with three seeds. The authors
charged auxiliary controller calls to the triggering task and weighted token
categories separately, including cache reads
([§4.1](https://arxiv.org/html/2610.22732v1#S4.SS1),
[Appendices D](https://arxiv.org/html/2610.22732v1#A4) and
[E](https://arxiv.org/html/2610.22732v1#A5)).

The authors report 18.4–30.9% lower mean cache-aware cost per task across
five agent–model pairs. First-attempt test passage rose for Sonnet 5 in
Claude Code and Copilot CLI and for GPT-5.6 Terra and Sol in Codex. It fell
from 74% to 73% for Opus 4.8 in Claude Code, the pair with the largest cost saving
([Table 1](https://arxiv.org/html/2610.22732v1#S4.T1)). The table reports
variation across seeds, not a test of equivalent quality. The matched tasks
support comparison within these streams, not an estimate of human review
effort, actual bills, or total cost per accepted change.

This **extends** [Vals's stock harness comparison](vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model)
by varying an external controller within each agent–model pair. The studies
use different tasks and cost measures. Applying these savings to Vals's
prices would be unjustified.

### Early tasks could cost more than the default

Starting with no prior traces, cumulative cost initially exceeded the
default in five repositories, with xarray the exception. By task six it
was lower in all six. The authors averaged the two Claude Code settings
for each repository ([§4.2, Figure 5b](https://arxiv.org/html/2610.22732v1#S4.SS2.SSS0.Px3)).
That crossover need not hold for either model separately, another harness,
or an engineer switching among unrelated projects.

### The combined saving was smaller than the sum of isolated savings

With Claude Code and Sonnet 5, Li et al. report cost reductions of 11.8%
for injecting reusable guidance alone, 13.2% for pruning tools alone,
and 7.1% for intervening in failure loops alone
([Table 2a](https://arxiv.org/html/2610.22732v1#S4.T2)).
Those reductions sum to 32.1%, but the combined configuration saved 23.6%.
Each comparison started from the same default, not from the preceding
configuration. The measurements show why adding these percentages would
overestimate savings; they do not identify which interactions explain the gap.
