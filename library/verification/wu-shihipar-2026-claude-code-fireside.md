+++
id = "wu-shihipar-2026-claude-code-fireside"
title = "A Fireside Chat with Cat and Thariq from the Claude Code team"
source = "Willison, S. A Fireside Chat with Cat and Thariq from the Claude Code team. Simon Willison's Weblog, 2026-07-21. https://simonwillison.net/2026/jul/21/cat-and-thariq/"
kind = "vendor interview"
date = "2026-07-21"
topics = ["verification", "human-supervision", "context"]
related = ["anthropic-2026-dynamic-workflows"]
+++

# A Fireside Chat with Cat and Thariq from the Claude Code team

## Scope and currency

Simon Willison hosted Cat Wu and Thariq Shihipar of Anthropic's Claude Code team at AI Engineer World's Fair. This record uses Willison's [edited transcript](https://simonwillison.net/2026/jul/21/cat-and-thariq/) and its section timestamps; each locator marks the start of the video section containing the cited passage, not the passage itself. Anthropic sells the product and models discussed. Last checked 2026-12-15. New model, prompt, review or harness revisions may change these reports. Topics: [Verification](../../TOPICS.md#verification), [Human supervision](../../TOPICS.md#human-supervision), [Context](../../TOPICS.md#context).

## Evidence

### Anthropic reports Claude Tag lands 65% of its Claude Code product team's PRs

At [06:36](https://www.youtube.com/watch?v=uU5Gv2h8-9g&t=396s), Wu says “our internal version of Claude Tag lands 65% of our product PRs right now,” referring to the Claude Code product engineering team, not all of Anthropic. This is a vendor self-report: counts, measurement period, review effort and independent reproduction are unknown. It describes one team's adoption, not accepted productivity or quality elsewhere.

### Anthropic reports staged removal of manual review for outer-layer changes

At [14:20](https://www.youtube.com/watch?v=uU5Gv2h8-9g&t=860s), Wu and Shihipar describe human code-owner approval for critical areas and automated review on every PR. Wu says “for the changes at the outer layers, we actually have Claude code review fully review those” after more than six months of building trust; incident-causing PRs are added to review evaluations. Wu reports that the reviewer caught all identified issues for some file groups, but gives no denominator, independent audit or missed-defect estimate. This is a vendor account of a layered process, not a controlled comparison of human and automated review. Independent reproduction is unknown.

### Claude Code uses different prompts for different models

At [21:24](https://www.youtube.com/watch?v=uU5Gv2h8-9g&t=1284s), Shihipar says removing examples and reducing prohibitions helped newer models, and Wu says older models retain longer prompts. Wu describes replacing an unconditional frontend verification instruction with qualified guidance and notes that even the new wording has ambiguities. The team reports using evaluations but supplies no comparative data here; whether larger models can reliably prompt cheaper models is explicitly unevaluated. This is vendor guidance for specific model generations, not evidence that verification is unnecessary.

This **extends** [Anthropic's dynamic workflow account](../orchestration/anthropic-2026-dynamic-workflows.md#anthropic-describes-claude-code-writing-a-per-task-orchestration-script-that-the-harness-then-runs) — the interview adds model-specific prompting and evaluation limits, while the workflow account describes model-written orchestration.

### Wu gives an illustrative change in product development timescale

At [03:39](https://www.youtube.com/watch?v=uU5Gv2h8-9g&t=219s), Wu describes some product ideas moving from a six-to-twelve-month process to perhaps a week, and argues that product judgment therefore matters more. This is her broad assessment, not a matched productivity measurement. She distinguishes infrastructure work as still requiring attention to detail. Task samples, quality comparison and independent reproduction are unknown.
