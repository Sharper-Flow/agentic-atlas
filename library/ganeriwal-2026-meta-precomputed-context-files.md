+++
id = "ganeriwal-2026-meta-precomputed-context-files"
title = "How Meta used AI to map tribal knowledge in large-scale data pipelines"
source = "Ganeriwal, K., Rath, P., Verma, A. How Meta used AI to map tribal knowledge in large-scale data pipelines. Engineering at Meta, 2026-04-06. https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/"
kind = "engineering blog post"
date = "2026-04-06"
topics = ["context", "information-organization", "adoption"]
related = ["gloaguen-2026-evaluating-agents-md"]
+++

# How Meta used AI to map tribal knowledge in large-scale data pipelines

## Scope and currency

- Source date: 2026-04-06.
- Last checked: 2026-12-15, blog post.
- Version, model, harness, task and environment: Meta's proprietary data
  pipeline codebase; the evaluation model is not named.
- Stale triggers: a fuller evaluation from the same team.
- Topics: [Context](../TOPICS.md#context),
  [Information organization](../TOPICS.md#information-organization),
  [Adoption](../TOPICS.md#adoption).

## Evidence

### Meta reports opt-in compact context files loaded only when relevant

- Author's claim, source and locator: the team produced 59 context files of
  25 to 35 lines (about 1,000 tokens) each, with four sections (quick commands,
  3 to 5 key files, non-obvious patterns, see-also links), described as a
  compass rather than an encyclopedia. Files are "opt-in (loaded only when
  relevant, not always-on)," and automated jobs revalidate paths, find gaps
  and fix stale references every few weeks (design and maintenance sections).
- Evidence and conditions: a description of the team's own system, built
  with more than 50 specialized agent tasks.
- Source quality and rationale: limited; a practitioner account of a design,
  not an evaluation of it.
- Independent reproduction: not applicable.
- Applicability: large proprietary codebases with knowledge that models lack
  from pretraining.
- Limitations and unknowns: maintenance cost is not reported.
- Relations: none.

### Meta reports about 40% fewer tool calls and tokens on six tasks

- Author's claim, source and locator: about 40% fewer tool calls and tokens
  per task with the precomputed context, in "preliminary tests"; a "what
  depends on X" lookup fell from about 6,000 tokens of exploration to about
  200 through a dependency index (results section).
- Evidence and conditions: six tasks on the team's own pipeline. A comparison
  with agents lacking the context is implied, but the post does not specify a
  matched same-agent control, the model, retries or how many tasks succeeded.
- Source quality and rationale: limited; six tasks, no named model, no
  variance, and the authors measure their own system.
- Independent reproduction: unknown; no artifacts are linked in the post.
- Applicability: partial; units are tool calls and tokens consumed per task,
  not spending or task success.
- Limitations and unknowns: success on these six tasks is not reported, so
  cost per accepted result is unknown. Missing success data is not evidence
  of failure.
- If an evaluation: target is the combined system; baseline implied rather
  than verified; acceptance criteria, attempts and accepted results unknown.
- Relations: none.

### Meta's authors argue a contrary evaluation reflects models already knowing public code

- Author's claim, source and locator: the authors cite an academic study
  (arXiv 2602.11988) that found AI-generated context files reduced agent
  success, and argue it "has a limitation": it used repositories such as
  Django and matplotlib that models already know from pretraining, unlike
  Meta's proprietary code (discussion of related work).
- Evidence and conditions: a hypothesis offered by Meta's authors, not tested
  in the post. Gloaguen et al. report a
  [contamination check](gloaguen-2026-evaluating-agents-md.md#success-did-not-differ-consistently-before-and-after-model-knowledge-cutoffs)
  that split CTXbench by whether each pull request predates the model's
  knowledge cutoff and found no significant or consistent difference (appendix
  B, figure 14). That check uses issue timing as a proxy; it does not measure
  how familiar the models were with the repositories, so the hypothesis
  remains untested.
- Source quality and rationale: limited; a plausible scope distinction without
  a test.
- Independent reproduction: not applicable.
- Applicability: proprietary or unusual codebases.
- Limitations and unknowns: the post interprets the study rather than
  measuring the same outcome, so it is a citation dependency, not independent
  corroboration or refutation.
- Relations: qualifies
  [context files did not significantly improve task success in the main comparison](gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)
  — proposes limiting that result to repositories models already know;
  untested, and the study's own
  [documentation-removal result](gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed)
  suggests another explanation, whether files add otherwise unavailable information.

## Findings

A practitioner report of fewer tool calls and tokens with small, opt-in,
maintained context files, measured on six tasks without success counts.
