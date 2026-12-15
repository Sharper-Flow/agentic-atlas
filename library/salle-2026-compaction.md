+++
id = "salle-2026-compaction"
title = "Benchmarks Are Surprisingly Compaction-Friendly"
source = "Jeanne Salle, Hardik Bhatnagar, Matthias Bethge, Sahar Abdelnabi and Maksym Andriushchenko. Benchmarks Are Surprisingly Compaction-Friendly. arXiv:2610.31778v2, 2026. https://arxiv.org/html/2610.31778v2"
kind = "preprint"
date = "2026-11-20"
topics = ["context", "state-concurrency-and-recovery", "intent"]
related = ["charcoal-session-compaction"]
+++

# Benchmarks Are Surprisingly Compaction-Friendly

## Scope and currency

The paper's version 2 was checked on 2026-12-15. New models, harnesses,
compaction methods or paper revisions could change applicability. The authors'
code and supplementary artifacts were not checked or executed; independent
reproduction is unknown. Topics: [Context](../TOPICS.md#context),
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)
and [Intent](../TOPICS.md#intent). The authors are at the ELLIS Institute
Tübingen, the Max Planck Institute for Intelligent Systems and the University
of Tübingen, with no product interest stated; code is at
[aisa-group/compaction](https://github.com/aisa-group/compaction).

## Evidence

### Benchmark summaries lose rules even when task scores hold

Salle et al. used a fixed OpenCode scaffold and a few tasks from PaperBench,
ProgramBench and PostTrainBench. The body names four models, although the
abstract says three; Gemini rarely compacted and was uninformative for the
threshold comparison. There were two runs per task and configuration.
([§3.1–3.2](https://arxiv.org/html/2610.31778v2#S3.SS1),
[Table 1](https://arxiv.org/html/2610.31778v2#S6.T1),
[§4.1](https://arxiv.org/html/2610.31778v2#S4.SS1).)
On ProgramBench, a judge found about one of three rule categories absent on
average in the first compaction summary, with cumulative loss increasing in
later summaries ([§4.2](https://arxiv.org/html/2610.31778v2#S4.SS2)).
The combined model-and-harness benchmark scores do not measure every rule.
Small task samples, model judging and one scaffold limit generalization;
missing text is not itself a violation. Human effort and total cost are
unknown. The authors hypothesize that fixed goals and persistent files make
these benchmarks unusually recoverable, not that all agent work is recoverable
([§5](https://arxiv.org/html/2610.31778v2#S5)).

### SWE-chat summaries omit process and scope constraints more often

In a separate analysis of existing Claude Code SWE-chat transcripts, Salle et
al. sampled 44 sessions with compaction, extracted 269 user constraints and
used model judges to assess their next summaries. They report 19% dropped
overall, or 24.5% under a second judge; feature requirements were dropped
6.2%, process instructions 35.9%, and scope exclusions 36.8%
([§4.2 and Figure 4b](https://arxiv.org/html/2610.31778v2#S4.F4.sf2);
[§6.12](https://arxiv.org/html/2610.31778v2#S6.SS12)).
This analysis measures judged summary retention, not final acceptance or
causation. The sample is selected for compaction and uses a different scaffold
from the benchmark experiments. The authors' follow-up reports an association
between missing constraints and violations but warns of small counts; omission
alone is not proof of violation
([§6.13.3](https://arxiv.org/html/2610.31778v2#S6.SS13.SSS3)).

This result **qualifies** [Charcoal's account](charcoal/16-session-compaction.md#summaries-lost-process-constraints-more-often-than-feature-requirements):
the primary paper distinguishes this transcript analysis from its fixed-scaffold
experiments and gives the exact category rates.

### Dropped rules were broken about twice as often, but violations were rare and not significant

Among ProgramBench runs that had not broken a rule before their first
compaction (60 runs, 4,980 compaction-rule cases), rules a summary dropped
were broken after 23 of 3,940 cases (0.6%) and kept rules after 3 of 1,040
(0.3%): odds ratio 2.0, Fisher p = 0.33; all 26 were the no-internet rule. In
SWE-chat, dropped constraints that came up again were violated in 7 of 24
cases (29%) and kept ones in 26 of 137 (19%), p = 0.28; half the dropped
constraints never came up again. The authors "don't claim that dropped rules
cause violations" ([§6.13](https://arxiv.org/html/2610.31778v2#S6.SS13)).
Claude Opus 4.6 broke a rule before any compaction in 10 of 12 violating runs,
so compaction did not explain its violations; GPT-5.4 and GPT-5.3-Codex mostly
broke rules after a summary had dropped them (Table 4). Violations are judged
by models and counts are small.

This result **qualifies** [judged rule survival is associated with fewer
violations](chen-2026-governance-decay.md#judged-rule-survival-is-associated-with-fewer-violations):
in realistic tasks the link from a dropped rule to a later violation pointed
the same way but was far weaker and not significant.
