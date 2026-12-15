+++
id = "cognition-2026-multi-agents-working"
title = "Multi-Agents: What's Actually Working"
source = "Yan, W. Multi-Agents: What's Actually Working. Cognition blog, 2026. https://cognition.com/blog/multi-agents-working"
kind = "vendor guidance"
date = "2026-04-22"
topics = ["orchestration", "verification"]
related = ["cognition-2025-dont-build-multi-agents"]
+++

# Multi-Agents: What's Actually Working

## Scope and currency

- Source date: 2026-04-22; by Walden Yan of Cognition, which sells Devin
  and Devin Review.
- Last checked: 2026-12-15. First read through a page-fetch tool that
  returned a summary of a stored copy; later the same day the page was read
  in full by direct fetch and the claims below checked against it.
- Version, model, harness, task and environment: Cognition's products;
  models named include SWE-1.5, Sonnet 4.5, Claude and GPT.
- Stale triggers: later Cognition posts; measured comparisons.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification).

## Evidence

### Cognition now reports multi-agent setups working when writes stay single-threaded

- Author's claim, source and locator: multi-agent systems work when "writes
  stay single-threaded" and extra agents contribute intelligence rather than
  actions. Three patterns work for Cognition: a code-review loop with a
  clean-context reviewer, a "smart friend" model the main agent can consult,
  and a manager delegating to child agents. Parallel-writer swarms still see
  little adoption, and the earlier post's observations "still hold" for them.
  Communication between agents remains the main open problem.
- Evidence and conditions: Devin Review "catches an average of 2 bugs per
  PR", about 58% severe, with no sample size or baseline; a pairing of
  SWE-1.5 with Sonnet 4.5 for planning fell short ("SWE 1.5 was not good
  enough at being the primary model for this setup to really work"), and
  SWE-1.6 is described as closing enough of the gap that "the pattern
  starts to pay off"; Claude
  and GPT run together gave "real gains" in hard cases, without numbers.
- Source quality and rationale: limited; internal, anecdotal product
  evidence from the vendor, without method or controls.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: the bug-catch figure has no denominator or
  false-positive rate.
- Relations: none. Both posts are positions without measurements, so no
  evidentiary edge links them. This post narrows
  [the same author's 2025 position](cognition-2025-dont-build-multi-agents.md#cognition-argued-that-parallel-subagents-make-conflicting-implicit-decisions-and-recommended-a-single-threaded-agent)
  to parallel writers and endorses reviewer and advisor agents around one
  writer, and manager-led delegation.
