+++
id = "khatri-2026-context-ablation"
title = "Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories"
source = "Khatri, Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories, arXiv:2607.27250v1, 2026-07-28. https://arxiv.org/html/2607.27250v1"
kind = "research paper"
date = "2026-07-28"
topics = ["context", "cost-and-models"]
related = ["advance-briefs-context-files", "charcoal-architecture-documentation", "gloaguen-2026-evaluating-agents-md"]
+++

# Do Context Files Help Coding Agents? A Two-Agent Ablation Study on Real Repositories

## Scope and currency

The [v1 paper](https://arxiv.org/html/2607.27250v1) was checked 2026-12-17.
Revisit for later versions, more diverse repositories and powered replications.
Topics: [Context](../TOPICS.md#context) and
[Cost and models](../TOPICS.md#cost-and-models).
[Advance](advance/briefs/context-files.md#underpowered-correctness-tests-do-not-establish-equivalence)
and [Charcoal](charcoal/06-architecture-documentation.md#context-file-costs-and-speed-are-different-outcomes)
describe this same study, not independent evidence; Charcoal's register calls
it REALM, a name the paper does not use.

## Evidence

### Context strategy did not significantly change gold-test pass rates in a small sample

Khatri compared no context, the full repository file injected every turn, and
on-demand wiki files across three Python repositories. The agents were Claude
Code with claude-sonnet-4-6 on 15 tasks and Codex CLI with gpt-5.5 on 17,
with three repeats per strategy. The author applied tests from each original
pull request after the agent finished; all gold tests had to pass. See
[methods](https://arxiv.org/html/2607.27250v1#S3) and
[Table 1](https://arxiv.org/html/2607.27250v1#S4.T1).

For none, always-on and selective respectively, Claude passed 24/45, 25/45
and 25/45 runs (53.3%, 55.6%, 55.6%); Codex passed 30/51, 29/51 and 27/51
(58.8%, 56.9%, 52.9%). The paper reports no significant omnibus strategy
effect. Its [power analysis](https://arxiv.org/html/2607.27250v1#S4.SS5)
and [equivalence discussion](https://arxiv.org/html/2607.27250v1#S4.SS1)
warn that this small sample does not establish powered equivalence. Many tasks
were at floor or ceiling, and task selection was screened using Codex.

The paper reports 291 completed runs and three excluded from correctness,
leaving 288 evaluated. The stated 15/17-task grid with three strategies and
three repeats also totals 288, matching Table 1; the placement of the extra
three completed runs in that design is unexplained.

Selective delivery also changed the corpus in two repositories: its wiki was
larger than the always-on file, so channel and content are confounded
([section 3.3](https://arxiv.org/html/2607.27250v1#S3.SS3)). Claude and Codex
also used different prompt channels. The paper's public methods and paired
design support a bounded observation, not a universal claim about files or
coding ability. Human acceptance, effort and total cost per accepted result
are unknown; test passes are a proxy. The paper reports released data and code,
but artifact functionality and independent reproduction are unknown.

This **qualifies** [Gloaguen et al.'s main comparison](gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison):
both report no significant correctness gain in their settings, but use
different agents, tasks and context interventions.

### A test-cost warning coincided with fewer full-suite runs in one exploratory comparison

In [section 4.2, Table 2](https://arxiv.org/html/2607.27250v1#S4.T2),
Khatri reports Claude's mean full-suite invocations per cell on opshin as
3.67, 2.44 and 1.67 for none, always-on and selective; the file warned that
the suite was slow. This post-hoc, underpowered comparison concerns process,
not verified correctness or accepted work. It does not establish that a warning
caused the difference or generalizes to other repositories and agents.
