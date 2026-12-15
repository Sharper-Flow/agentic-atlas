+++
id = "salle-2026-compaction"
title = "Benchmarks Are Surprisingly Compaction-Friendly"
source = "Jeanne Salle, Hardik Bhatnagar, Matthias Bethge, Sahar Abdelnabi and Maksym Andriushchenko. Benchmarks Are Surprisingly Compaction-Friendly. arXiv:2610.31778v2, 2026. https://arxiv.org/html/2610.31778v2"
kind = "preprint"
date = "2026-11-20"
topics = ["context", "state-concurrency-and-recovery"]
related = ["charcoal-session-compaction"]
+++

# Benchmarks Are Surprisingly Compaction-Friendly

## Scope and currency

The paper's version 2 was checked on 2026-12-15. New models, harnesses,
compaction methods or paper revisions could change applicability. The authors'
code and supplementary artifacts were not checked or executed; independent
reproduction is unknown. Topics: [Context](../TOPICS.md#context) and
[State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery).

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
