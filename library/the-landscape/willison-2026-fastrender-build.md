+++
id = "willison-2026-fastrender-build"
title = "Scaling long-running autonomous coding (commentary and build attempt)"
source = "Willison, S. Scaling long-running autonomous coding. Simon Willison's Weblog, 2026-01-19. https://simonwillison.net/2026/jan/19/scaling-long-running-autonomous-coding"
kind = "practitioner experiment"
date = "2026-01-19"
topics = ["the-landscape"]
related = ["lin-2026-cursor-scaling-agents"]
+++

# Building Cursor's agent-written browser (Simon Willison)

## Scope and currency

- Source date: 2026-01-19.
- Last checked: 2026-12-15, through a fetch tool that returns a
  model-written summary; the quotations below were returned verbatim by
  that tool.
- Publication status: personal link-blog post; not peer reviewed. The
  author is an independent developer; the post states no interest in
  Cursor. A 23 January update links his recorded interview with Cursor's
  Wilson Lin.
- Version and environment: the FastRender repository as of about
  2026-01-19, built on macOS with
  `cargo run --release --features browser_ui --bin browser`.
- Stale triggers: later builds or assessments of the repository.
- Topics: [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### The browser built and rendered pages with visible glitches after build instructions were added

- Author's claim, source and locator: the announcement drew skepticism
  because "their GitHub Actions CI was failing and there were no build
  instructions in the repo"; after instructions were added, the build gave
  "a working browser window", with "very obvious rendering glitches" but
  pages that were "legible and look mostly correct".
- Evidence and conditions: one build on macOS and screenshots of two pages
  (google.com and the author's own site) by one person; no conformance
  tests.
- Source quality and rationale: limited; a single informal check, but by an
  outside party.
- Independent reproduction: unknown.
- Applicability: whether the output runs at all, not its quality.
- Limitations and unknowns: how much human help preceded the build fix is
  not stated.
- Relations: qualifies
  [Cursor reports week-long runs producing large codebases](lin-2026-cursor-scaling-agents.md#cursor-reports-week-long-runs-producing-large-codebases-only-one-result-is-reported-as-merged)
  — an outside build found the browser ran but with glitches, and that CI
  was failing at announcement.

## Findings

- An outside developer got the agent-built browser to build and run after
  instructions were added; rendering was usable but visibly flawed.
