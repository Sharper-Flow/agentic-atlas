+++
id = "savelieva-unagi"
title = "UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding"
source = "Alexandra Savelieva et al., UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding, arXiv:2612.16094v1, https://arxiv.org/html/2612.16094v1"
kind = "research paper"
date = "2026-12-10"
topics = ["human-supervision"]
related = ["long-parallelpilot", "wu-action-approval"]
+++

# UNAGI: An Operational Framework for Measuring Developer Performance in Agentic Coding

## Scope and currency

Checked 2026-12-14; arXiv v1. In a Microsoft study, 24 technology participants used GitHub Copilot CLI through an internal wrapper, configured with the model identifier claude-opus-4.8, on bounded Python tasks. The configured identifier does not guarantee fixed service behavior. Revisit for a revised paper, model or harness, or independent replication. Topic: [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Self-reported tracking worsened across tested session counts

[Savelieva et al. §§V-A, VI-A](https://arxiv.org/html/2612.16094v1#S6.SS1) report five nominally 12-minute blocks per participant, with 1, 3, 4, 5 or 10 available concurrent sessions. Mean study-specific demand rose from 3.67 at one to 5.04 at three sessions, a paired increase of 1.37 on the 1–10 scale (95% CI [0.64, 2.10]); it varied between 5.23 and 5.85 at higher counts. Mean reported lost-track rose from 1.29 at one to 5.38 at ten, while control fell from 6.50 to 4.46. The median reported sustainable limit was three among 19 exact numeric respondents.

The repeated measures and described instrument support a descriptive comparison of these blocks. Lost-track is self-report, not objectively measured attention. Demand averages items adapted from NASA-TLX but is not a standard NASA-TLX score; control, lost-track and the sustainable-limit question have no documented validated-scale provenance (§§II-C, V-A). Each load used a different task bundle, three sessions always came first as warm-up, and subsequent order was not balanced. The design does not identify a causal effect of concurrency, a universal capacity, or sustained workplace performance. Only aggregate figure data accompany the draft; artifact functionality and independent reproduction are unknown.

This finding **extends** [Wu et al.'s workload survey](wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand) with repeated ratings across different session counts (§VI-A). The survey and experiment use different participants and measures, so neither replicates the other.

### Score-maximizing session counts depended on the scoring objective

[Savelieva et al. §§VI-B–VI-C](https://arxiv.org/html/2612.16094v1#S6.SS3) report that the median displayed count maximizing total block points was five, but the median count maximizing points per available task was one. Among 19 participants reporting an exact numeric sustainable limit, 16 scored their highest total above that limit. Ties were displayed at the higher count. This compares short-block points against perceived sustained work without quality loss, not two measures of the same optimum.

The evaluation targets human-assisted productivity: each participant had one task per session, with sequential milestones credited by the tool's executable tests. Baseline is the one-session block; each of the 24 participants experienced all five counts, once each. Maximum available points increased from 175 at one session to 1,750 at ten, favoring larger blocks on total score. Different task bundles and warm-up order confound comparisons. Tests reward accrued progress, not independently assessed final quality; later regressions do not automatically erase credited milestones. Agent retries, independently accepted results, total effort and monetary cost across attempts are unknown, so cost per independently accepted result cannot be calculated. The small, short study supports an objective-dependent descriptive result, not a sustainable agent limit. The paper names no public tooling or data release beyond aggregate figure data (§IV-C); artifact functionality and independent reproduction are unknown.

This finding **qualifies** [ParallelPilot's measured ticket throughput](long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks): §VI-C shows why a total-output optimum need not match per-task progress or perceived sustainability. The studies use different tasks, scoring and interventions.
