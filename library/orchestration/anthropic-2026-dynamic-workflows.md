+++
id = "anthropic-2026-dynamic-workflows"
title = "A harness for every task: dynamic workflows in Claude Code"
source = "Shihipar, T., Bidasaria, S. A harness for every task: dynamic workflows in Claude Code. Claude blog, Anthropic, 2026. https://claude.com/blog/a-harness-for-every-task-dynamic-workflows-in-claude-code"
kind = "vendor guidance"
date = "2026-06-02"
topics = ["orchestration", "verification", "cost-and-models", "code-review"]
related = ["anthropic-building-effective-agents", "advance-execution-dynamic-orchestration"]
+++

# A harness for every task: dynamic workflows in Claude Code

## Scope and currency

- Source date: 2026-06-02; by Thariq Shihipar and Sid Bidasaria of
  Anthropic's Claude Code team.
- Last checked: 2026-12-15. First read through a page-fetch tool that
  returned a summary of a stored copy from 2026-09-20; later the same day the
  page was read in full by direct fetch and the claims below checked against
  it.
- Version, model, harness, task and environment: Claude Code; the post
  credits Claude Opus 4.8 with being able to write custom harnesses. No task
  set is given.
- Stale triggers: product changes; any published measurement of workflows
  against the default harness.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification),
  [Cost and models](../../TOPICS.md#cost-and-models),
  [Code review](../../TOPICS.md#code-review).
- Secondary account: Advance's
  [dynamic orchestration report](../advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
  notes this post gives no measurements; same source.

## Evidence

### Anthropic describes Claude Code writing a per-task orchestration script that the harness then runs

- Author's claim, source and locator: "Claude can now write its own harness
  on the fly, custom-built for the task at hand." The model writes a
  JavaScript file that spawns and coordinates subagents, each with its own
  context window and goal, optionally its own model and worktree; a session
  can resume after interruption. This contrasts with static workflows that a
  developer writes in advance with the Agent SDK. The post names failure
  modes of a single context window it aims to avoid ("agentic laziness",
  "self-preferential bias" and "goal drift") and patterns such as
  fan-out-and-synthesize, adversarial verification, tournaments and
  loop-until-done.
- Evidence and conditions: no benchmark or measured improvement is
  reported; numbers in the post are illustrative, and a rewrite of Bun from
  Zig to Rust using workflows is mentioned without metrics.
- Source quality and rationale: limited; vendor product guidance without
  measurements, from the company that sells the product and models.
- Independent reproduction: unknown.
- Applicability: partial. The post itself says workflows often use more
  tokens, suit complex high-value tasks, and that "most traditional coding
  tasks do not need a panel of 5 reviewers"; it recommends explicit token
  budgets, and a quarantine pattern that keeps high-privilege actions with
  separate agents when handling untrusted content.
- Limitations and unknowns: how often model-written workflows are wrong,
  and their cost per accepted result, are unknown.
- Relations: none.
