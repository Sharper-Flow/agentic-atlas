+++
id = "cherny-2026-building-claude-code"
title = "Boris Cherny: Building Claude Code"
source = "Cherny, B., interviewed by Diana Hu. Boris Cherny: Building Claude Code. Y Combinator Root Access, 2026-07-27. https://www.ycrootaccess.com/p/boris-cherny-building-claude-code"
kind = "vendor interview"
date = "2026-07-27"
topics = ["the-landscape", "orchestration"]
related = ["anthropic-2026-dynamic-workflows"]
+++

# Boris Cherny: Building Claude Code

## Scope and currency

- Last checked: 2026-12-15, against the publisher's transcript.
- Diana Hu interviews Boris Cherny, Claude Code's creator at Anthropic, at
  Y Combinator Startup School. Anthropic sells the product and model discussed.
- Scope: Claude Code and Opus 5 as described in July 2026; tasks and versions
  are otherwise unspecified. New model or harness revisions can stale the report.
- Topics: [The landscape](../../TOPICS.md#the-landscape),
  [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Claude Code's team reports deleting 80% of the system prompt for Opus 5

In the [publisher transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code),
chapter 03:21, Cherny reports that the team deleted 80% of the system prompt
for Opus 5 and tests prompts by removing them and restoring lines individually:
“bring it back line by line to figure out the impact of each individual line.”
He says a simple mode removes system and tool prompts and can make the model
seem more intelligent, while some prompts remain useful for product behavior.
This is a vendor's qualitative report and a self-reported figure, not a
published controlled comparison. Task set, measurement and independent
reproduction are unknown. Applicability outside this model and product is
unknown; deletion can also remove useful product behavior.

### Claude Code can orchestrate stages of work and verification

In the [publisher transcript](https://www.ycrootaccess.com/p/boris-cherny-building-claude-code),
chapter 24:42, Cherny describes dynamic workflows that fan out work, then
use other agents to “verify the work” or summarize it, and may fan out again.
His guess
of thousands of agents in one running task is not a count. The vendor
description does not establish productivity, cost, or accepted quality;
independent reproduction is unknown. Applicability is limited to the
described Claude Code workflow.

This **supports** [Anthropic's description of per-task orchestration](../orchestration/anthropic-2026-dynamic-workflows.md#anthropic-describes-claude-code-writing-a-per-task-orchestration-script-that-the-harness-then-runs):
both describe staged agent coordination, not a measured comparison.
