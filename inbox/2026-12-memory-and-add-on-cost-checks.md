# Coding memory and add-on cost checks

- Origin: two supplied links, VibeMemBench and the 84-run add-on test, plus the
  three JetBrains tests that the add-on article cites or that its series
  contains; not a search. All were fetched directly on 2026-12-24.

## Dispositions

- [Fan et al., VibeMemBench](https://arxiv.org/abs/2609.23570): curated as
  [Fan](../library/fan-2026-vibemembench.md). Introduces executable coding
  outcomes for memory systems: no reliable gain in twelve comparisons, on tasks
  chosen because a useful earlier experience existed.
- [Zandl, 84 runs](https://www.vibecoding.cz/en/add-ons-that-promise-cheaper-claude-code-measured-on-84-runs/):
  curated as [Zandl](../library/zandl-2026-claude-code-add-ons.md) with its
  [public data and report](https://github.com/tangero/prompt-compresor-benchmark/tree/b88b9e8301474c7c880254d52262699fc939ec5c),
  which are the same study. Supports the existing finding that token counts do
  not predict cost, and qualifies its Headroom result.
- [Shiryaev, RTK](https://blog.jetbrains.com/ai/2026/07/rtk-claude-code-token-savings/):
  curated as [Shiryaev on RTK](../library/shiryaev-2026-rtk-claude-code.md).
  Challenges the advertised saving and explains a misleading savings counter.
- [Shiryaev, Ponytail](https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/):
  curated as [Shiryaev on Ponytail](../library/shiryaev-2026-ponytail-claude-code.md).
  Introduces a measured saving from writing less code, smaller than advertised.
- [Shiryaev, Caveman](https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/):
  curated as [Shiryaev on Caveman](../library/shiryaev-2026-caveman-claude-code.md).
  Qualifies the 84-run article's use of its cost figure.
- Vendor READMEs for the five add-ons: read only to check quoted claims at the
  tested commits; not curated separately.

## Knowledge changes

- The [cost synthesis](../syntheses/what-drives-agent-run-cost-and-which-levers-lower-it.md)
  now compares three teams' add-on measurements.
- A new [question on stored experience](../questions/questions.md#when-does-experience-stored-from-earlier-tasks-improve-a-coding-agents-accepted-results)
  separates one direct coding study from preference and handoff studies. One
  study does not warrant a synthesis.
- The [context-file question](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)
  gains one small file-size comparison.
- Remaining gaps: no independent reproduction of VibeMemBench was found among
  these sources; its code was not run; none of the add-on tests measures
  accepted changes or interactive sessions, and the 84-run test did not cover
  output an agent cannot filter.
