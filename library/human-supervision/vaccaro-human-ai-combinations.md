+++
id = "vaccaro-human-ai-combinations"
title = "When combinations of humans and AI are useful: A systematic review and meta-analysis"
source = "Michelle Vaccaro, Abdullah Almaatouq and Thomas Malone, When combinations of humans and AI are useful: A systematic review and meta-analysis, Nature Human Behaviour 8, 2293–2303, 2024, https://doi.org/10.1038/s41562-024-02024-1"
kind = "research paper"
date = "2024-10-28"
topics = ["human-supervision"]
related = ["vaccaro-autoanalysis"]
+++

# When combinations of humans and AI are useful

## Scope and currency

Checked 2026-12-14 against the [published paper and supplementary information](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/).
The review covers experiments published January 2020–June 2023; the authors'
later AutoAnalysis paper describes its systems as mostly traditional, not
generative, AI. A revised search, new models or independent audit could change
its estimates. Topic:
[Human supervision](../../TOPICS.md#human-supervision).

The same authors' later [AutoAnalysis](vaccaro-autoanalysis.md) uses an almost
entirely non-overlapping, more recent generative-AI corpus and an automated
pipeline. It is a separate synthesis, not an independent reproduction.

## Evidence

### Combinations beat humans alone but not the better standalone performer on average

[Vaccaro et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#Sec2)
analyzed 370 effect sizes from 106 experiments in 74 papers with human-only,
AI-only and combined baselines. The pooled standardized difference, Hedges'
g, was 0.64 (95% CI 0.53–0.74) against humans alone, called augmentation,
but −0.23 (95% CI −0.39 to −0.07) against the better standalone performer,
called synergy. This does not imply every combination loses or that automation
is appropriate when safety, accountability or cost matter.

The preregistered review, defined inclusion criteria and three-level model
support a synthesis of the selected experiments. Heterogeneity is high
(synergy I²=97.7%); English-language published experiments with all three
baselines exclude many settings. Egger's test suggested possible bias for
augmentation (p=.002), not synergy (p=.438): asymmetry is not proof of
publication bias. Outcomes combine disparate accuracy, quality and other
measures; the evaluation target and acceptance criteria vary by underlying
experiment. Attempts, accepted results, retries, human effort and total cost
are not pooled; cost per accepted result is unknown. The paper's
[data and code availability statements](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#notes3)
give an OSF view-only link to the data and analysis code; the bare OSF project
refused an anonymous API read on 2026-12-14. Functional status and independent
reproduction are unknown.

### Task and standalone performance were associated with different synergy

[Results and supplementary Table S7](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#MOESM1)
report decision-task synergy g=−0.27 (336 effect sizes; 95% CI −0.44 to
−0.10) and creation-task g=0.19 (34; 95% CI −0.09 to 0.48). The
between-task difference was significant; the creation estimate alone was not
significantly different from zero. When humans performed better alone, pooled
synergy was g=0.46; when AI did, g=−0.54. These moderator comparisons are
observational across experiments, not causal allocation rules.

Supplementary Table S7's 336 of 370 decision effect sizes is approximately
91%, whereas the [main discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#Sec12)
says approximately 85%; the source does not explain the discrepancy.
The subgroup counts above come from Table S7. The source's explicit
methods and estimates support the reported associations, but sparse creation
data, high heterogeneity and selection of studies limit generalization.
Artifact functional status and independent reproduction are unknown.

### Explanations and predetermined division of labor were inconclusive moderators

In [Vaccaro et al., Results](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#Sec4)
and [supplementary Table S7](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#MOESM1),
explanation, confidence and division of labor were not significant moderators
of synergy or augmentation. The [Discussion](https://pmc.ncbi.nlm.nih.gov/articles/PMC11659167/#Sec7)
and supplementary §S2.6 report that only four effect sizes, from three
experiments, involved predetermined division of labor; their synergy estimate
was g=0.22 (95% CI −0.42 to 0.87). Neither finding proves that an intervention
cannot work. Moderator comparisons are
observational, and the small division-of-labor subgroup is especially
imprecise. Artifact functional status and independent reproduction are unknown.

This result **qualifies** [the later AutoAnalysis association with explanations](vaccaro-autoanalysis.md#division-of-labor-and-explanations-were-associated-with-augmentation):
the two syntheses have different populations, study periods and methods, so a
non-significant moderator here is not direct contradiction or replication.
