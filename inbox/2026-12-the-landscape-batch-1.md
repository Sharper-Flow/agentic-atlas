# The landscape batch 1

- Origin: supplied. Public sources cited in earlier research notes on
  harness comparison, parallel agents and harness-model interaction; Cursor's
  scaling post and Gas Town were handed to this batch by the State,
  concurrency and recovery batch. Not a search for new sources.
- Lookups on 2026-12-15:
  - arXiv 2609.00006 abstract page and HTML full text, fetched directly.
  - Gas Town: shallow `git clone` of the public repository at commit
    `94cc82289d2ead275a62e1db4ef1d4ada4a1f98e`, read statically; nothing
    built or run.
  - Three web searches with public query text, to locate pages:
    `Cursor blog scaling long-running autonomous coding agents planners workers`,
    `Cursor FastRender browser agents million lines does not compile criticism`
    and `Steve Yegge Gas Town multi-agent orchestrator Mayor polecats beads`.
  - The Cursor, SIG and Simon Willison pages were read through a fetch tool
    that returns a model-written summary; quotations were requested
    verbatim and are marked as such in each record.
- Selection: sources that say what shipped harnesses and multi-agent
  systems actually build or report, with outside checks where a vendor's
  claim could be tested. Our own harness comparisons and measurements are
  first-hand work and are not ingested here; main's Advance harness records
  already hold them.
- What this batch changes: adds a source-code study of eleven harnesses, a
  vendor's report of large multi-agent runs with two outside checks, and a
  source reading that finds a documented merge queue unwired.

## Dispositions

- [Barbaste et al., "Harness Engineering ... A Source-Code Study of Eleven Systems", arXiv 2609.00006](https://arxiv.org/abs/2609.00006):
  curated as [barbaste-2026-harness-engineering-eleven-systems](../library/the-landscape/barbaste-2026-harness-engineering-eleven-systems.md).
  Introduces cross-harness absences and adoption counts. Earlier notes
  flagged that the July date did not match the 2609 identifier; the abstract
  page gives 15 July 2026, recorded as is. Earlier notes read only the first
  part of the page; this record read the methodology, observations and
  threats to validity.
- [Lin (Cursor), "Scaling long-running autonomous coding"](https://cursor.com/blog/scaling-agents):
  curated as [lin-2026-cursor-scaling-agents](../library/the-landscape/lin-2026-cursor-scaling-agents.md).
  A vendor self-report; graded limited.
- [Heijstek (SIG), "We analyzed the code of Cursor's AI-built browser FastRender"](https://www.softwareimprovementgroup.com/blog/quality-of-fastrender/):
  curated as [heijstek-2026-fastrender-maintainability](../library/the-landscape/heijstek-2026-fastrender-maintainability.md).
  Counterevidence on the Cursor browser's quality; a vendor promoting its
  own analysis product.
- [Willison, "Scaling long-running autonomous coding"](https://simonwillison.net/2026/jan/19/scaling-long-running-autonomous-coding):
  curated as [willison-2026-fastrender-build](../library/the-landscape/willison-2026-fastrender-build.md).
  An outside build of the Cursor browser.
- [Gas Town](https://github.com/gastownhall/gastown):
  curated as [gastown-2026-source-reading](../library/the-landscape/gastown-2026-source-reading.md).
  Earlier notes relied on a targeted summary of its architecture; this
  reading found the documented batch-then-bisect queue has no caller
  outside tests at the commit read.
- Meta-Harness (arXiv 2603.28052), Agentic Harness Engineering (arXiv
  2604.25850), Google's self-improving harnesses (arXiv 2611.22299) and
  OpenForge RL (arXiv 2607.21557): not curated here; left to a later
  Orchestration batch by agreement with that batch.
  Update: the first three are curated in
  [Orchestration batch 2](2026-12-orchestration-batch-2.md) as
  [lee-2026-meta-harness](../library/orchestration/lee-2026-meta-harness.md),
  [lin-2026-agentic-harness-engineering](../library/orchestration/lin-2026-agentic-harness-engineering.md)
  and [shah-2026-harnesses-that-improve-themselves](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md).
  That batch defers OpenForge RL to cost and models.
- Cursor's [dynamic planning](https://cursor.com/blog/dynamic-planning-agents),
  [long-running agents](https://cursor.com/blog/long-running-agents) and
  [self-driving codebases](https://cursor.com/blog/self-driving-codebases)
  posts: deferred; further vendor self-reports, to curate if a later batch
  covers replanning.
- The Register's articles on the Cursor browser
  ([2026-01-22](https://www.theregister.com/2026/01/22/cursor_ai_wrote_a_browser/),
  [2026-01-26](https://www.theregister.com/2026/01/26/cursor_opinion/)):
  deferred; journalism whose token-cost estimate SIG repeats, not a
  measurement.
- Rombaut, "Inside the scaffold: a source-code taxonomy of coding agent
  architectures": deferred; cited by Barbaste et al. as the closest related
  study; no identifier found in the text read.
- Steve Yegge's Gas Town essays and third-party write-ups (Maggie Appleton,
  heise, Every): deferred; descriptions of the design, which the source
  reading covers.
- [beads](https://github.com/gastownhall/beads): deferred; Gas Town's work
  ledger, to curate with state and recovery sources if needed.
- Agentpedia, "Best Open-Source Terminal Coding Agents in 2026": deferred;
  a secondary roundup used only to pick candidates in earlier notes.
