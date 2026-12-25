+++
id = "shiryaev-2026-caveman-claude-code"
title = "Does Speaking to Agents Like Cavemen Really Save 65% of Tokens? We Test"
source = "Shiryaev, D. Does Speaking to Agents Like Cavemen Really Save 65% of Tokens? We Test. JetBrains AI Blog, 2026-07-06. https://blog.jetbrains.com/ai/2026/07/speak-to-ai-agents-like-cavemen-tosave-tokens/"
kind = "engineering blog post"
date = "2026-07-06"
topics = ["cost-and-models"]
related = ["shiryaev-2026-ponytail-claude-code", "shiryaev-2026-rtk-claude-code", "zandl-2026-claude-code-add-ons"]
+++

# JetBrains's paired test of Caveman

## Scope and currency

- Source date: 2026-07-06. Last checked: 2026-12-24, full post.
- Version, model, harness and task: Caveman, version not stated; Claude Code
  2.1.200; Claude Sonnet 5 at low effort; 86 SkillsBench tasks run once per
  arm, giving 82 usable pairs.
- Series: part 1, before [RTK](shiryaev-2026-rtk-claude-code.md) and
  [Ponytail](shiryaev-2026-ponytail-claude-code.md).
- Stale triggers: later Caveman versions, which add other features, or tasks
  whose output is mostly prose.
- Topics: [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Forced terse replies cut output tokens by 8.5%, not the advertised 65%

- Author's claim, source and locator: output tokens fell from 592,000 to
  542,000 over 82 paired tasks (finding 1).
- Evidence and conditions: an instruction forced the skill on in every reply,
  so the author treats the result as its best case. The skill leaves code,
  tool calls and error text unchanged, and those dominate agent output.
- Source quality and rationale: limited. Pairing is a strength; the post gives
  no interval for the token change. JetBrains sells Junie, a coding agent that it
  [markets on lower cost per task](https://www.jetbrains.com/junie/).
- Independent reproduction: mixed. In Zandl's smaller test of version 4.0.1,
  output tokens fell 14% on one task and rose 8% to 18% on three
  ([report](https://github.com/tangero/prompt-compresor-benchmark/blob/b88b9e8301474c7c880254d52262699fc939ec5c/REPORT.md)).
- Applicability: multi-step agent tasks, not chat answers.
- Limitations and unknowns: a ten-task pilot showed −29.5%, which larger runs
  did not repeat. Scores were higher on 8 tasks, lower on 10 and tied on 64
  (sign test p = 0.82), which does not establish equal quality.
- Relations: none.

### One task reversed the total cost comparison

- Author's claim, source and locator: total cost was 11.6% higher with the
  skill ($40.60 against $36.39), and the author attributes the whole reversal
  to one task that crossed a long-context price tier and cost $8.29 against
  $0.33. He estimates about 10% lower cost otherwise (finding 3).
- Evidence and conditions: in an earlier run the same task was the outlier in
  the arm without the skill.
- Source quality and rationale: limited; the estimate rests on excluding one
  task after seeing the result. The author calls the saving "real but
  fragile".
- Independent reproduction: a later test found no saving; see relations.
- Applicability: a warning about totals from single runs under tiered prices.
- Limitations and unknowns: neither figure alone settles the direction of the
  cost effect.
- Relations: qualifies
  [Zandl's Caveman average](zandl-2026-claude-code-add-ons.md#four-of-five-add-ons-left-average-cost-about-where-it-was)
  — Zandl's article cites the 11.6% increase as agreeing with its own +5%
  without mentioning the single task; his report does mention that run-to-run
  variation often erases the expected saving.

## Findings

Terse replies removed a small share of agent output. Their effect on cost was
too sensitive to one task to establish a saving or an increase.
