+++
id = "advance-execution-parallel-merging"
title = "Advance research on parallel agents and merging"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md"
kind = "research report"
date = "2026-12-11"
topics = ["orchestration", "state-concurrency-and-recovery", "verification"]
related = []
+++

# Advance research on parallel agents and merging

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L15) dates this report series to 2026-12-11. The individual publication date is unknown.

Checked 2026-12-14 at the pinned revision. The report used targeted summaries and includes human-team studies and agent benchmarks. Revisit with pre-review agent execution data. Topics: [Orchestration](../../../TOPICS.md#orchestration), [State, concurrency and recovery](../../../TOPICS.md#state-concurrency-and-recovery), [Verification](../../../TOPICS.md#verification).

## Evidence

### Clean text merges do not establish a working integration

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L5-L16) describes queues that test changes against their prospective base and reports that, in a 2013 human-developer study, some textually clean merges broke builds or tests. The secondary summary supports testing the combined state, not an estimate of agent failure rates. Methods and source data were not independently checked; reproduction is unknown.

### Semantic interference rates cannot be transferred between samples

The [report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/parallel-agents-merging/01-findings.md#L18-L27) contrasts frequent interference in constructed tasks with a rare event in reviewed historical pull requests. Both samples are selected differently and neither estimates the rate in unreviewed parallel agent work. The report also notes that declared disjoint file sets missed some textual conflicts. Abstract-level or summarized sources limit confidence; independent reproduction is unknown.
