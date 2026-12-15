+++
id = "mcintosh-2016-review-practices-software-quality"
title = "An empirical study of the impact of modern code review practices on software quality"
source = "McIntosh, Kamei, Adams and Hassan, Empirical Software Engineering 21 (2016), https://doi.org/10.1007/s10664-015-9381-9"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "orchestration"]
related = ["bacchelli-bird-2013-modern-code-review"]
+++

# An empirical study of the impact of modern code review practices on software quality

## Scope and currency

[Preprint](https://rebels.cs.uwaterloo.ca/papers/emse2016_mcintosh.pdf). Last checked: 2026-12-14. This observational study models post-release defects in components across four releases of the Qt, VTK and ITK open-source systems. It extends the authors' [MSR 2014 paper](https://doi.org/10.1145/2597073.2597076), a separate publication of the same study line, not an independent replication; the extension adds expertise analysis and participation metrics. Human review, not AI agents or models, was studied. Recheck after a source revision or major process changes. Topics: [verification](../../TOPICS.md#verification), [orchestration](../../TOPICS.md#orchestration).

The evaluation targets engineering outcomes, using regression models with other software-quality indicators as controls. Task acceptance criteria, attempts, accepted results, review budgets, retries, human effort and total cost are unknown; defect records are not a complete measure of quality.

## Evidence

### Review coverage alone did not consistently explain post-release defects

McIntosh and colleagues report that review coverage was “negatively associated” with post-release defects in three of four releases, but added significant explanatory power in only two (section 1, RQ1). Coverage is the proportion of changes reviewed; post-release defect incidence is a quality proxy.

The peer-reviewed observational regression compares component metrics while controlling for other quality indicators, but association does not establish that review caused fewer defects. The selected systems and defect records limit generalization. Artifact availability and functionality and independent reproduction are unknown. Agent review coverage is not tested.

### Discussion metrics contributed explanatory power in all studied systems

McIntosh and colleagues report that “Review discussion metrics play a statistically significant role” in model explanatory power for all studied systems (section 1, RQ2). The outcome is post-release defects per component, not a direct measure of review conversation quality.

The peer-reviewed regression study offers observational evidence, not an intervention showing that adding discussion reduces defects. Differences in components and unmeasured confounders remain possible. Artifacts, functionality and independent reproduction are unknown; applicability to agent discussion is unknown.

### Changes without subject-matter expertise were associated with defect-prone components

McIntosh and colleagues report that components with many changes lacking a subject-matter expert “in the authoring or reviewing process” tended to be prone to post-release defects (section 1, RQ3). The expertise measure is inferred from project history, not a direct assessment of knowledge.

The peer-reviewed observational model does not prove that selecting an expert reviewer causes fewer defects, and the result concerns absence from both authoring and review, not reviewers alone. Artifacts, functionality and independent reproduction are unknown; AI-agent expertise and reviewer independence were not assessed.

**Supports** [familiar reviewers were perceived to provide deeper feedback](bacchelli-bird-2013-modern-code-review.md#familiar-reviewers-were-perceived-to-provide-deeper-feedback): section 1, RQ3 associates historical expertise with component defects, while the Microsoft study reports perceived feedback depth; neither proves a causal reviewer effect.
