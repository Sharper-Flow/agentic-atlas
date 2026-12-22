+++
id = "hacker-news-2026-llm-ui-smells"
title = "Discussion of LLM UI smells"
source = "Hacker News. LLM UI smells and how to avoid them. https://news.ycombinator.com/item?id=50783703"
kind = "forum discussion"
date = "2026-12-06"
topics = ["interface-design"]
related = ["finley-2026-llm-ui-smells"]
+++

# Discussion of LLM UI smells

## Scope and currency

- Last checked: 2026-12-22. Source date: 2026-12-06, when the discussion was posted.
- Access: the discussion page and six cited comments were opened; comments may change and not every collapsed reply was examined.
- Task, model, harness and environment: not specified for a controlled evaluation.
- Stale triggers: source revision, changes to models, design practices or standards, as applicable.
- Topics: [Interface design](../../TOPICS.md#interface-design).

## Evidence

### Commenters disagree about checklists and decoration

[MitPitt](https://news.ycombinator.com/item?id=50784069) argues a popular checklist could become another default; [Lockal](https://news.ycombinator.com/item?id=50791398) says examples age as model outputs change. [myildirimdev](https://news.ycombinator.com/item?id=50784393) argues decoration can contribute to the feel of a product. These views qualify [Finley's functional test](finley-2026-llm-ui-smells.md#repeated-decoration-can-obscure-a-tools-purpose), not a measured outcome.

### Audience and experience affect the design task

[crazygringo](https://news.ycombinator.com/item?id=50785311) proposes specifying audience and tone first, then iterating on options. [preg_match](https://news.ycombinator.com/item?id=50788641) argues that first-time and experienced users need different things, and that testing often targets new users without checking for regressions for everyone else. [TeMPOraL](https://news.ycombinator.com/item?id=50786109) advocates quiet normal states in safety-critical interfaces. These are individual opinions, not evidence that one approach performs better.

Source quality is limited to volunteered comments from an unrepresentative forum. Independent reproduction is unknown. Applicability depends on audience, task and risk; the safety-critical analogy does not establish guidance for every interface.
