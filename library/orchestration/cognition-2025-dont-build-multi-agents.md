+++
id = "cognition-2025-dont-build-multi-agents"
title = "Don't Build Multi-Agents"
source = "Yan, W. Don't Build Multi-Agents. Cognition blog, 2025. https://cognition.com/blog/dont-build-multi-agents"
kind = "vendor guidance"
date = "2025-06-12"
topics = ["orchestration", "context"]
related = ["cognition-2026-multi-agents-working"]
+++

# Don't Build Multi-Agents

## Scope and currency

- Source date: 2025-06-12; by Walden Yan of Cognition, which sells the
  coding agent Devin.
- Last checked: 2026-12-15. First read through a page-fetch tool that
  returned a summary of a stored copy from 2026-12-14; later the same day
  the page was read in full by direct fetch and the quoted phrases checked
  against it.
- Version, model, harness, task and environment: Cognition's experience
  building agents; no models or tasks are specified.
- Stale triggers: superseded in part by the same author's
  [2026 follow-up](cognition-2026-multi-agents-working.md).
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Context](../../TOPICS.md#context).

## Evidence

### Cognition argued that parallel subagents make conflicting implicit decisions and recommended a single-threaded agent

- Author's claim, source and locator: two principles: "Share context, and
  share full agent traces, not just individual messages" and "Actions carry
  implicit decisions, and conflicting decisions carry bad results".
  Architectures that split a task among subagents are "very fragile"; the
  default should be a single-threaded linear agent, with a separate model
  compressing history for very long tasks, which the author calls "hard to
  get right".
- Evidence and conditions: an illustrative Flappy Bird example and the
  author's experience building agents at Cognition; no measurements.
- Source quality and rationale: limited; a practitioner position from a
  vendor, without data.
- Independent reproduction: unknown.
- Applicability: partial; concerns subagents that act in parallel on shared
  work.
- Limitations and unknowns: no comparison of designs is reported.
- Relations: none.
