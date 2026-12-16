+++
id = "osmani-2026-brownfield-agentic-engineering"
title = "Brownfield Agentic Engineering"
source = "Osmani, A. Brownfield Agentic Engineering. Addy Osmani, 2026-09-14. https://addyosmani.com/blog/brownfield-agentic-engineering/"
kind = "practitioner commentary"
date = "2026-09-14"
topics = ["context", "verification"]
related = []
+++

# Brownfield Agentic Engineering

## Scope and currency

- Source date: 2026-09-14. Last checked: 2026-12-15; quotations are from the published article.
- [Osmani's biography](https://addyosmani.com/bio) says he left Google for Anthropic in 2026 to work on Claude Code, but does not date the transition. His exact employer on the article date is unconfirmed. He has vendor and book interests.
- Advice concerns existing systems with hidden operational constraints; versions and projects are not systematically specified. Model, harness and source revisions may change applicability.
- Topics: [Context](../../TOPICS.md#context), [Verification](../../TOPICS.md#verification).

## Evidence

### Risk zones set different autonomy and test requirements

In [Zones](https://addyosmani.com/blog/brownfield-agentic-engineering/#zones), Osmani proposes green areas with isolated, well-tested code, yellow areas requiring characterization tests, and red sensitive areas needing human pairing or no change: “green is a tight loop, yellow is tests first, red is a human pairing on every step or the work not happening.” A person assigns zones and promotes them only after evidence and owner review. This is an unevaluated procedure, not a measured risk classifier; independent reproduction is unknown.

### Research should survive the session and review should restart from criteria

In [Make the research survive the session](https://addyosmani.com/blog/brownfield-agentic-engineering/#make-the-research-survive-the-session), Osmani proposes a cited, durable comprehension memo before planning, then fresh-context review against acceptance criteria. This is advice for yellow and red work, not a measured demonstration that a fresh reviewer finds more errors. Independent reproduction is unknown; an inaccurate memo can mislead later work.

### Characterization checks preserve existing behavior before changes

In [Start with zero-risk work](https://addyosmani.com/blog/brownfield-agentic-engineering/#start-with-zero-risk-work), Osmani recommends capturing current behavior, including undesirable behavior users may depend on, before modification: “Pin the behavior first, in a separate pass or by a person; then let the agent work.” His proposed method is not evidence that current behavior is correct or that generated tests cover all cases. Independent reproduction for this workflow is unknown.
