+++
id = "rajasekaran-2025-effective-context-engineering"
title = "Effective context engineering for AI agents"
source = "Rajasekaran, P., Dixon, E., Ryan, C., Hadfield, J. (Anthropic Applied AI). Effective context engineering for AI agents. Engineering at Anthropic, 2025-09-29. https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
kind = "engineering blog post"
date = "2025-09-29"
topics = ["context", "state-concurrency-and-recovery", "orchestration"]
related = []
+++

# Effective context engineering for AI agents

## Scope and currency

- Source date: 2025-09-29.
- Last checked: 2026-12-15, blog post.
- Version, model, harness, task and environment: Anthropic's own models and
  Claude Code; no evaluation reported.
- Stale triggers: changes to Claude Code's compaction or memory features.
- Topics: [Context](../TOPICS.md#context),
  [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Orchestration](../TOPICS.md#orchestration).

## Evidence

### Anthropic recommends compaction, external notes and sub-agents for long-horizon work

- Author's claim, source and locator: context is "a finite resource with
  diminishing marginal returns"; the aim is "the smallest possible set of
  high-signal tokens." For long tasks the post describes three techniques:
  compaction, which in Claude Code keeps "architectural decisions, unresolved
  bugs, and implementation details," drops redundant tool output and resumes
  with the five most recently accessed files; structured notes persisted
  outside the context and read back after resets; and sub-agents with clean
  contexts that return summaries of about 1,000 to 2,000 tokens.
- Evidence and conditions: a vendor's description of its own practice,
  illustrated with a Pokémon-playing agent. It reports no measurements; it
  says multi-agent research "showed a substantial improvement" without
  numbers.
- Source quality and rationale: limited. No method or data, and the vendor
  has an interest in the practices its products implement.
- Independent reproduction: not applicable.
- Applicability: harness design for long-running agents.
- Limitations and unknowns: the post warns that aggressive compaction can
  lose "subtle but critical context," that runtime exploration is slower than
  precomputed retrieval, and that the right technique depends on the task.
- Relations: none. The post predates both reset studies. Its advice is
  consistent with the resets studied by
  [Tan et al.](tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend)
  and [Cai et al.](cai-2026-fork-and-flush.md#clearing-context-alone-beat-single-runs-on-average-but-not-on-every-task),
  but it neither measures nor depends on them, and its compaction warning is
  about compaction, not about a fresh start.
