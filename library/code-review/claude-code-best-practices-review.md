+++
id = "claude-code-best-practices-review"
title = "Claude Code: local reviewer and pull-request review"
source = "Anthropic, Claude Code best practices, https://code.claude.com/docs/en/best-practices"
kind = "documentation"
date = ""
topics = ["verification", "orchestration", "code-review"]
related = []
+++

# Claude Code: local reviewer and pull-request review

## Scope and currency

Anthropic's [best practices](https://code.claude.com/docs/en/best-practices) and related [Code Review](https://code.claude.com/docs/en/code-review) page have no stated publication date. Last checked: 2026-12-14. These are vendor descriptions of Claude Code and its GitHub review service, not outcome evidence. Version and exact model are not pinned; changes to the pages, model, tools, permissions or service could make this record stale. Topics: [verification](../../TOPICS.md#verification), [orchestration](../../TOPICS.md#orchestration), [code review](../../TOPICS.md#code-review).

## Evidence

### Anthropic places its example reviewer after implementation and before the PR

In [Know what subagents cost](https://code.claude.com/docs/en/best-practices#know-what-subagents-cost), Anthropic's example reviewer says “Use after implementing a feature, before opening the PR” and begins “You're reviewing code you didn't write.” Its configuration limits tools to `Read, Grep, Glob`; the page says Claude Code enforces that restriction so the reviewer cannot edit.

This is a vendor-provided example of a local agent reviewing changes against a spec, not evidence that the configuration was independently exercised or detects defects. Artifact functionality and independent reproduction are unknown. Tool restrictions concern editing capability, not statistical independence of reviewer judgments. Applicability depends on Claude Code's version and actual configuration.

### A fresh subagent is not necessarily a different or stronger model

In [Know what subagents cost](https://code.claude.com/docs/en/best-practices#know-what-subagents-cost), Anthropic says “by default it's the same model (or a smaller one) on the same task” and offers a fresh perspective, “but not a smarter answer.” The described separation of conversation history need not give model diversity or eliminate correlated mistakes.

The vendor documents its own subagent behavior and caveat, not a comparative experiment. Exact model and version, artifact functionality and independent reproduction are unknown. The guidance applies to the stated default, not every configured reviewer or harness.

### Anthropic recommends runnable checks and evidence of their results

In [Give Claude a check to run](https://code.claude.com/docs/en/best-practices#give-claude-a-check-to-run), Anthropic advises giving Claude a check that “comes back pass or fail” and requesting the command and output or a screenshot as evidence. Examples include tests, build exit codes, linters and fixture comparisons; the page also describes a fresh reviewer and an optional stop hook.

The advice describes a feedback loop, not a measured improvement or proof that a chosen check covers the specification. Applicability depends on the check, task, harness and enforcement configuration. The vendor has an interest in promoting its product; artifact functionality and independent reproduction are unknown.

### Anthropic's GitHub review does not by itself approve or block a PR

The separate [Code Review page](https://code.claude.com/docs/en/code-review) says “a review doesn't approve or block the pull request” by itself. It describes multiple agents examining the change, a verification step, inline findings and a check run. A repository's Claude Approvals policy can count the review toward approvals.

This is vendor documentation of the GitHub service, not a measured defect-detection or approval outcome. The service reviews code without building or running it, and the page warns that it can miss issues. Applicability depends on service settings and repository policy; artifact functionality and independent reproduction are unknown.
