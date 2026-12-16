+++
id = "osmani-2026-agentic-code-quality"
title = "Agentic Code Quality"
source = "Osmani, A. Agentic Code Quality. Addy Osmani, 2026-08-08. https://addyosmani.com/blog/agentic-code-quality/"
kind = "practitioner commentary"
date = "2026-08-08"
topics = ["verification"]
related = []
+++

# Agentic Code Quality

## Scope and currency

- Source date: 2026-08-08; originally published on [Elevate](https://addyo.substack.com/p/agentic-code-quality).
- Last checked: 2026-12-15. The reported O'Reilly republication was not independently checked and is not counted as another study.
- [Osmani's biography](https://addyosmani.com/bio) says he left Google for Anthropic in 2026 to work on Claude Code, but gives no transition date. His employer on this article's date is unconfirmed. He has vendor and book interests.
- Versions and tasks are unspecified; model, harness and article revisions may make the advice stale.
- Topics: [Verification](../../TOPICS.md#verification).

## Evidence

### Quality gates distribute checking throughout the loop

In [Agentic Code Quality](https://addyosmani.com/blog/agentic-code-quality/), Osmani argues that human line-by-line review cannot scale to all agent output and proposes tests, types, security policies and other constraints throughout the loop. He says sensitive work needs stronger checking. This is advice, not a measured comparison of review strategies. The author sells related expertise and works for an agent vendor; independent reproduction is unknown. Whether the gates detect relevant defects depends on their design.

### Verification throughput constrains generation

In the same article, Osmani describes increasing verification capacity or slowing generation when checks cannot keep up; he also discusses changing the quality bar. This is a proposed throughput trade-off, not evidence that relaxing standards preserves quality. The article reports no queue measurements or accepted-result costs, and independent reproduction is unknown.
