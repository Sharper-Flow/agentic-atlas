+++
id = "ganeriwal-2026-meta-precomputed-context-files"
title = "How Meta used AI to map tribal knowledge in large-scale data pipelines"
source = "Ganeriwal, K., Rath, P., Verma, A. How Meta used AI to map tribal knowledge in large-scale data pipelines. Engineering at Meta, 2026-04-06. https://engineering.fb.com/2026/04/06/developer-tools/how-meta-used-ai-to-map-tribal-knowledge-in-large-scale-data-pipelines/"
kind = "engineering blog post"
date = "2026-04-06"
topics = ["context", "information-organization", "adoption"]
related = ["gloaguen-2026-evaluating-agents-md", "houck-2026-cafes-context-quality"]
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

### Meta reports about 40% fewer tool calls and tokens in preliminary tests

- Author's claim, source and locator: about 40% fewer tool calls and tokens
  per task with the precomputed context, in "preliminary tests"; a "what
  depends on X" lookup fell from about 6,000 tokens of exploration to about
  200 through a dependency index (results section).
- Evidence and conditions: six tasks on the team's own pipeline, agents with
  versus without precomputed context.
- Source quality and rationale: limited; six tasks, no named model, no
  variance, and the authors measure their own system.
- Independent reproduction: none; artifacts are not available.
- Applicability: partial; token and tool-call cost, not task success or
  accepted results.
- Limitations and unknowns: the post does not report success rates, so cost
  per accepted result is unknown.
- If an evaluation: target is the combined system; baseline is the same agent
  without context files; acceptance criteria, attempts and accepted results
  are unknown.
- Relations: none.

### Meta's authors limit a contrary evaluation to codebases models already know

- Author's claim, source and locator: the authors acknowledge an academic
  study (arXiv 2602.11988) that found AI-generated context files reduced agent
  success, and argue it "has a limitation": it used repositories such as
  Django and matplotlib that models already know from pretraining, unlike
  Meta's proprietary code (discussion of related work).
- Evidence and conditions: argument, not a test.
- Source quality and rationale: limited; a plausible scope distinction that
  the post does not test.
- Independent reproduction: not applicable.
- Applicability: proprietary or unusual codebases.
- Limitations and unknowns: the cited study also used a benchmark of
  repositories with developer-written files, which the post does not discuss.
- Relations: qualifies
  [context files did not significantly improve task success](gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success)
  — limits that result to well-known public repositories; untested.

## Findings

A practitioner report of cost savings from small, opt-in, maintained context
files, measured on six tasks without success rates.
