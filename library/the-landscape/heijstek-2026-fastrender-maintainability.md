+++
id = "heijstek-2026-fastrender-maintainability"
title = "We analyzed the code of Cursor's AI-built browser FastRender"
source = "Heijstek, W. (Software Improvement Group). We analyzed the code of Cursor's AI-built browser FastRender. SIG blog, 2026-02-19. https://www.softwareimprovementgroup.com/blog/quality-of-fastrender/"
kind = "vendor report"
date = "2026-02-19"
topics = ["the-landscape"]
related = ["lin-2026-cursor-scaling-agents"]
+++

# FastRender's maintainability (Software Improvement Group)

## Scope and currency

- Source date: 2026-02-19.
- Last checked: 2026-12-15, through a fetch tool that returns a
  model-written summary; the quotations below were returned verbatim by
  that tool.
- Publication status: vendor blog post; not peer reviewed.
- Version and environment: the public FastRender repository, described as
  "over 3 million lines of code and thousands of files"; no commit or
  snapshot date is given.
- Stale triggers: later analyses of FastRender; a published snapshot.
- Topics: [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### Static analysis rated FastRender 1.3 of 5 stars for maintainability

- Author's claim, source and locator: maintainability 1.3 of 5 stars on
  SIG's ISO 25010-based model: "At 1.3 stars, FastRender falls into the 5%
  least maintainable systems we encounter in the market"; architecture
  quality 2.1 of 5; the author adds "For an experiment, this is not a
  failure."
- Evidence and conditions: static analysis and architecture reconstruction
  in SIG's Sigrid platform, against SIG's benchmark of systems. Browser
  behavior was not tested; duplication, build status and tests are not
  reported.
- Source quality and rationale: limited. A proprietary model applied once
  to an unpinned snapshot by a vendor whose post promotes its own product;
  no disclosure of a conflict is given.
- Independent reproduction: unknown.
- Applicability: the code's maintainability as SIG's model measures it, not
  whether the browser works.
- Limitations and unknowns: the snapshot and the share of vendored or
  generated code are unknown. The size differs from the blog post's figure
  of over a million lines but matches the "3M+ lines" that Cursor's CEO
  posted, as quoted by
  [The Register](https://www.theregister.com/2026/01/26/cursor_opinion/);
  SIG does not say whether it measured that count.
- Relations: qualifies
  [Cursor reports week-long runs producing large codebases](lin-2026-cursor-scaling-agents.md#cursor-reports-week-long-runs-producing-large-codebases-only-one-result-is-reported-as-merged)
  — a measured maintainability rating of the same codebase, which the
  Cursor post reports by size only.

## Findings

- A vendor's static analysis placed the agent-built browser among the least
  maintainable 5% of systems in its benchmark.
