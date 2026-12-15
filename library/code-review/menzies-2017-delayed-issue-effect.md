+++
id = "menzies-2017-delayed-issue-effect"
title = "Are delayed issues harder to resolve?"
source = "Tim Menzies, William Nichols, Forrest Shull and Lucas Layman, Are delayed issues harder to resolve? Revisiting cost-to-fix of defects throughout the lifecycle, Empirical Software Engineering 22, 1903–1935 (2017), https://doi.org/10.1007/s10664-016-9469-x"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "code-review"]
related = ["boehm-basili-2001-defect-reduction-top-10"]
+++

# Are delayed issues harder to resolve?

## Scope and currency

The [journal paper](https://doi.org/10.1007/s10664-016-9469-x) is represented here by its [accepted preprint abstract](https://arxiv.org/abs/1609.04886), submitted 2016-09-16; the exact journal publication date is unknown. Last checked: 2026-12-14. The abstract reports 171 software projects from 2006–2014. Reassess against full-text methods, independent reproduction and newer project populations. Topics: [verification](../../TOPICS.md#verification), [code review](../../TOPICS.md#code-review).

## Evidence

### Later issue resolution did not consistently require more effort

Menzies and colleagues report “no evidence for the delayed issue effect” in the 171 projects: later-phase issue resolution was not consistently or substantially more effort than resolution soon after introduction (preprint abstract). They say the effect might occur intermittently in particular project types. This is an abstract-level account, not a universal finding that delay has no costs. The measured outcome is issue-resolution effort, not customer harm or total business cost of a production defect.

The journal paper is peer reviewed, but this record has not checked the full methods or data. Baselines are early versus later resolution; issue selection, acceptance criteria, number of resolved results, retries, total effort and artifact functionality are unknown at abstract level. Independent reproduction is unknown. The projects concern human software development, not a controlled comparison of review placement or agentic workflows.

**Contradicts** [the column's post-delivery cost-escalation claim](boehm-basili-2001-defect-reduction-top-10.md#the-column-claims-post-delivery-fixes-often-cost-100-times-as-much) — the abstract finds no consistent or substantial rise in issue-resolution effort across its 171 projects. The column compares finding and fixing costs after delivery with requirements and design, whereas Menzies measures resolution effort across lifecycle phases; the measures and populations do not completely overlap.
