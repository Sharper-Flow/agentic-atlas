+++
id = "vaccaro-autoanalysis"
title = "AutoAnalysis: An automated, self-updating meta-analysis of human-AI collaboration"
source = "Michelle Vaccaro, Abdullah Almaatouq and Thomas W. Malone, AutoAnalysis: An automated, self-updating meta-analysis of human-AI collaboration, arXiv:2610.42001v1, https://arxiv.org/html/2610.42001v1"
kind = "research paper"
date = "2026-10-30"
topics = ["human-supervision", "verification"]
related = ["vaccaro-human-ai-combinations"]
+++

# AutoAnalysis

## Scope and currency

Checked 2026-12-14 against [arXiv v1](https://arxiv.org/html/2610.42001v1);
all figures below refer to the paper's October 26, 2026 data release, not
the live dashboard. Revisit after revised data, an independent audit, or
changes in models or collaboration processes. Topics:
[Human supervision](../../TOPICS.md#human-supervision) and
[Verification](../../TOPICS.md#verification).

This is a separate synthesis by the same authors as the
[2024 meta-analysis](vaccaro-human-ai-combinations.md). The later corpus
concerns generative AI and is almost entirely non-overlapping; the shared
authors and analytical method mean it is not an independent reproduction.

## Evidence

### Augmentation was positive while synergy was negative in the AI-alone subset

[Vaccaro et al., Results and Methods](https://arxiv.org/html/2610.42001v1)
report 1,955 effect sizes from 420 papers. Against humans alone, combined
systems had pooled Hedges' g=0.53 (95% CI 0.45–0.61). Among the 171 effect
sizes also measuring AI alone, the combination scored g=−0.35 (95% CI
−0.52 to −0.18) against the better standalone performer. The outcomes
combine heterogeneous measures; the synergy subset may not represent the
larger augmentation corpus.

The preregistered pipeline identifies, screens and extracts studies using AI
agents. Its authors acknowledge possible missed papers and extraction errors;
their small human audits were not independent, and a second audit agent does
not establish accuracy against an independent reference. These constraints
limit source quality despite documented methods. Egger's test indicated funnel
asymmetry for augmentation (p<.001), not synergy (p=.098); trim-and-fill
imputed no studies. Eligibility required English-language peer-reviewed
experiments and quantitative outcomes; targets and acceptance criteria vary by
study. Total attempts, retries, human effort, cost and accepted engineering
outcomes are not pooled. The authors point readers to a live dashboard at
auto-analysis.dev for data and current results, which will differ from this
release; a fixed copy of the October 26 data and the pipeline code are not
identified. Functional status and independent reproduction are unknown.

This pattern **extends** [the 2024 synthesis](vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average)
to a mostly different, generative-AI corpus. The authors call this
"replicating the pattern", but the shared authors and method mean it does not
independently reproduce that analysis.

### Division of labor and explanations were associated with augmentation

[Vaccaro et al., Results and Moderator Analysis](https://arxiv.org/html/2610.42001v1)
report that division of labor was associated with higher augmentation
(p=.005) and synergy (p=.031), while explanations were associated with higher
augmentation (p=.002). These are exploratory, observational meta-regressions
across studies, not evidence that assigning subtasks or adding explanations
caused improvement. The authors did not correct for multiple comparisons and
note overlapping moderators, high heterogeneity and possible automated
extraction error. Artifact status and independent reproduction are unknown.

This association **qualifies** [the earlier non-significant explanation moderator](vaccaro-human-ai-combinations.md#explanations-and-predetermined-division-of-labor-were-inconclusive-moderators):
the corpora and methods differ, and a non-significant estimate is not proof
of no effect.
