# omp development history and motivation

- Origin: supplied request on 2026-12-15 to examine [omp.sh](https://omp.sh)
  and its repository's development history, including why omp forked Pi.
- Search: not a systematic search. Sources were the repository linked from
  omp.sh, the Pi repository it forked, and essays by the omp maintainer found
  through the maintainer's blog feed and the omp README on 2026-12-15.

## Dispositions

- [can1357/oh-my-pi](https://github.com/can1357/oh-my-pi) Git history, tags,
  READMEs and GitHub releases through v19.6.1: curated as new sections of
  the existing [Oh My Pi record](../library/oh-my-pi.md#omp-began-as-a-fork-that-added-the-features-pi-declined),
  which already held the same repository's memory and subagent
  documentation. Introduces the fork's timeline, later design
  rationale set against Pi's minimal design (no statement of the founding
  motive was found), divergence from upstream, release and
  contributor progression, and a triage bot built on omp.
- [Pi coding-agent README at v0.31.1](https://github.com/earendil-works/pi/blob/e32667781bcbcd726152e65d508049866141a543/packages/coding-agent/README.md#L951-L966)
  and the [current Pi README](https://github.com/earendil-works/pi/blob/5b64100ad9036e633a1f74c9e843482ce9007723/README.md):
  deferred as source records, because they are used only as Pi's stated
  position in the Oh My Pi record.
- [We improved 15 LLMs at coding in one afternoon](https://blog.can.ac/2026/02/12/the-harness-problem/):
  curated, [record](../library/boluk-2026-harness-problem.md). Supports the
  existing claim that the same model performs differently across harnesses,
  from an interested author, with one tool varied.
- [Snapcompact](https://blog.can.ac/2026/06/10/snapcompact/): curated,
  [record](../library/boluk-2026-snapcompact.md). Supports the existing
  finding that summarization drops most incidental facts, and introduces a
  carrier comparison in one QA test: text images used fewer input tokens and
  scored higher answer F1 than the compaction condition for three of four
  models.
- [The Minutiae of Tool-calling](https://blog.can.ac/2026/08/03/the-minutiae-of-tool-calling/):
  deferred as a source record; most of its results appear only in an
  interactive scoreboard, and the prose states only a few values. Its
  statements on Pi's edit tool and minimal harnesses are cited in the Oh My Pi
  record.

## Knowledge changes

- [Convergence question](../questions/questions.md#does-convergence-among-production-harnesses-indicate-which-designs-work):
  adds Pi and omp as a design pair with no outcome comparison. The
  [landscape synthesis](../syntheses/what-does-harness-convergence-show.md)
  is unchanged: the pair records builders' choices, not outcomes.
- [Context-carry-over question](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over):
  adds the snapcompact carrier result with its limits. The
  [constraints synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md)
  is unchanged, because snapcompact tests facts, not rules.
- No glossary change.
- Remaining public gaps: no statement of why omp forked rather than
  extending Pi; no matched context-cost measurement of Pi and omp; no
  independent run of either benchmark.

## Follow-up 2026-12-17: updater and plugin routing at v19.7.0

- Origin: supplied request on 2026-12-17 about customization across upgrades.
- Method: targeted inspection of the same repository's updater and configuration at
  [v19.7.0](https://github.com/can1357/oh-my-pi/releases/tag/v19.7.0), not a
  systematic search.
- Curated in the [Oh My Pi record](../library/oh-my-pi.md#omps-updater-verifies-installed-version-not-behavior-and-routes-plugin-upgrades-separately).
  Separate plugin routing and a [retired setting](../library/oh-my-pi.md#omp-retired-a-setting-when-its-behavior-became-the-default)
  qualify what a successful binary update establishes. No upgrade was run.
- The [customization example](../patterns/capability-design.md#worked-decision-which-customization-surface-earns-its-cost)
  uses this distinction to propose upgrade checks. No synthesis, question or
  glossary change: the evidence compares no outcomes and needs no new term.
