+++
id = "charcoal-task-briefs"
title = "Task briefs: name the outcome and its proof"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md"
kind = "research synthesis"
date = ""
topics = ["intent", "verification", "cost-and-models"]
related = ["charcoal-architecture-documentation", "gloaguen-2026-evaluating-agents-md", "jain-2026-harness-cost"]
+++

# Task briefs: name the outcome and its proof

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs, except Gloaguen et al., which has its own [Atlas record](../gloaguen-2026-evaluating-agents-md.md) from the primary text. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Verification](../../TOPICS.md#verification), [Cost and models](../../TOPICS.md#cost-and-models).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Binding interfaces helped on SWE-bench Pro

Charcoal reports that in SWE-bench Pro v2 table 3, resolution rose from 8.4% to 25.9% for GPT-5 (high) and from 8.2% to 22.7% for Opus 4.1 when task statements added requirements and interface details. Charcoal’s register records the primary text as read. Both are frontier models, the additions were bundled, and some gain reflects tests expecting particular signatures. Charcoal concludes that a brief should state observable behavior, a consequential edge case and the shapes callers rely on; the result does not show that every internal signature belongs in a brief.

[Charcoal, line 9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L9); [SWE-bench Pro v2, table 3](https://arxiv.org/html/2509.16941v2).

### Give a runnable check

Charcoal recommends that a brief name the working directory, fixture, command and expected result; for a defect, the agent should show the failure before the fix and the pass after it. Charcoal notes that a lint-only check does not exercise behavior. In reviewer-reported vendor material, SWE-bench Verified describes benchmark tests that demand behavior absent from the issue text, and Anthropic’s Haiku 5.5 guide reports that explicit verification instructions increased checking and performance at a token cost. Neither source isolates the value of each brief field.

[Charcoal, line 10](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L10); [SWE-bench Verified](https://openai.com/index/introducing-swe-bench-verified/); [Anthropic's Haiku 5.5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5).

### A starting file is not a write limit

Charcoal recommends one bounded outcome with real non-goals and write limits, split into independently checkable slices; a suggested starting file is not a write limit. It cites SWE-bench Pro for a widening gap between smaller and frontier models beyond three changed files. Charcoal judges that weaker models benefit from less cross-file coordination, but the result does not establish a hard file cap.

[Charcoal, line 11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L11); [SWE-bench Pro](https://arxiv.org/html/2509.16941v2); [GitHub's Copilot guidance](https://docs.github.com/en/copilot/tutorials/cloud-agent/get-the-best-results).

### Label examples and resolve conflicts before dispatch

Charcoal recommends labeling a linked implementation or test as a required pattern or an example, stating why a required pattern matters, and naming non-obvious setup and stop conditions; setup ranks first when no check can run without it. Anthropic’s Haiku guide, reviewer-reported, notes early handbacks under long system prompts at low effort. Claude Code’s documentation warns that Claude may choose arbitrarily between conflicting instructions, so Charcoal would resolve conflicts before dispatch. Anthropic’s context-engineering guidance recommends a few representative examples rather than an exhaustive list. This is vendor guidance and Charcoal’s ranking judgment, not a measured comparison.

[Charcoal, lines 12–15](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L12-L15); [Anthropic's Haiku 5.5 guide](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-haiku-5-5); [Claude Code memory documentation](https://code.claude.com/docs/en/memory); [Anthropic's context-engineering guidance](https://www.anthropic.com/research/effective-context-engineering-for-ai-agents).

### Repository inventories can add little

Charcoal reports, as a secondary account of the same study, that [Gloaguen et al. found repository overviews did not speed up finding files](../gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files): overviews in developer-written context files did not speed discovery of the files a fix touched, in Python repositories with their usual documentation. The result comes from navigation traces, not task success, and does not measure context quality in general. On that basis and vendor guidance, Charcoal would omit exhaustive file inventories, obsolete history, prestige personas and restated enforced rules, while keeping any fact that still constrains the assignment. The ranking is Charcoal’s judgment; an unusual entry point or live constraint can still matter in a particular task.

[Charcoal, lines 19–24](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L19-L24); [Anthropic's prompting guidance](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices); [Cognition's account of multi-agent context](https://cognition.ai/blog/dont-build-multi-agents); [Codex's AGENTS.md guide](https://developers.openai.com/codex/guides/agents-md); [Gloaguen et al., v3](https://arxiv.org/html/2602.11988v3).

supports: [Map recommendations and the overview null result conflict in application](06-architecture-documentation.md#map-recommendations-and-the-overview-null-result-conflict-in-application) — Charcoal, lines 19–24; both records rest on the same Gloaguen et al. result, so this is consistent but not independent evidence that loading an overview does not speed file discovery.

### Charcoal’s brief template is unevaluated

Charcoal proposes a brief with outcome and preserved behavior, acceptance for a normal and a failure case, scope and required patterns, a runnable verification command, and stop and report conditions. It asks the author to distinguish an empty result from an error when callers depend on the difference, and to report which evidence is missing when a required service is unavailable rather than claim success. Charcoal did not evaluate the template.

[Charcoal, lines 27–38](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L27-L38).

### A bundled harness helped one model but not both

Charcoal reports Jain’s practitioner experiment on one greenfield Java service: accepted runs rose from 3/10 to 10/10 for a cost-optimized model, while a frontier model scored 10/10 with or without the harness. The harness added contracts, examples and executable feedback together. Charcoal’s register marks the source as reviewer-reported. The chapter does not state acceptance criteria or cost; Atlas's [primary-source record](../jain-2026-harness-cost.md#a-bundled-harness-improved-observed-luna-acceptance-but-not-sol-acceptance) adds both and records the limits. Ten runs per condition do not isolate a component or establish savings per accepted result.

[Charcoal, lines 40–46](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/01-task-briefs.md#L40-L46); [Jain's October 2026 harness experiment](https://martinfowler.com/articles/are-harnesses-worth-the-cost.html).
