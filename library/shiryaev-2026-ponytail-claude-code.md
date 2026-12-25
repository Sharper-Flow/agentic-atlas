+++
id = "shiryaev-2026-ponytail-claude-code"
title = "Ponytail Skill for Claude Code: Does It Really Cut Agent Code by 54%?"
source = "Shiryaev, D. Ponytail Skill for Claude Code: Does It Really Cut Agent Code by 54%? JetBrains AI Blog, 2026-07-28. https://blog.jetbrains.com/ai/2026/07/ponytail-skill-claude-tested/"
kind = "engineering blog post"
date = "2026-07-28"
topics = ["cost-and-models"]
related = ["shiryaev-2026-caveman-claude-code", "shiryaev-2026-rtk-claude-code", "zandl-2026-claude-code-add-ons"]
+++

# JetBrains's paired test of Ponytail

## Scope and currency

- Source date: 2026-07-28. Last checked: 2026-12-24, full post.
- Version, model, harness and task: Ponytail 4.8.4, Claude Code 2.1.201,
  Claude Sonnet 5 at medium effort, 80 paired SkillsBench tasks, one run per
  task and arm in the full stage.
- Series: part 3, after [Caveman](shiryaev-2026-caveman-claude-code.md) and
  [RTK](shiryaev-2026-rtk-claude-code.md). The parts share an author and a
  benchmark but are separate runs.
- Stale triggers: later Ponytail versions, another model, or tasks with more
  front-end code.
- Topics: [Cost and models](../TOPICS.md#cost-and-models).

## Evidence

### Ponytail lowered the typical task cost by about 10%

- Author's claim, source and locator: the median task cost 10.3% less with
  Ponytail (Wilcoxon p = 0.004), cheaper on 46 tasks and dearer on 34
  (finding 4). The vendor advertised 20% less cost and 54% less code.
- Evidence and conditions: code written fell by 15.4% at the median
  (p = 0.088), and by 31% on tasks where the plain agent wrote most. That split
  was chosen after seeing the data (findings 2 and 3).
- Source quality and rationale: limited. Pairing, fixed endpoints and checks
  that the rules reached the model are strengths; the post links no run data.
  JetBrains sells Junie, a coding agent that it
  [markets on lower cost per task](https://www.jetbrains.com/junie/);
  the post states no interest in the tested tool.
- Independent reproduction: a smaller test of a later version also found a
  saving; see relations.
- Applicability: data, analysis and repair tasks. The author says the
  benchmark contains few of the over-building cases where the tool should help
  most, so it "does not refute" the vendor's figure on the vendor's tasks.
- Limitations and unknowns: a bootstrap interval on the median "just touches
  zero". The rules were injected to emulate the plugin, with three stated
  differences. Installed only as a skill, it activated in none of ten
  sessions.
- Relations: supports
  [Zandl's Ponytail result](zandl-2026-claude-code-add-ons.md#ponytail-cost-less-on-three-of-four-tasks)
  — same direction with different versions, tasks and cost measures.

### No quality difference was detected, and equivalence was not tested

- Author's claim, source and locator: nine tasks scored lower, six higher and
  65 the same (finding 5).
- Evidence and conditions: task verifiers scored completion, not security,
  validation or accessibility.
- Source quality and rationale: limited; as above.
- Independent reproduction: unknown.
- Applicability: large quality losses only. The author estimates that
  excluding a five-point shift would need several hundred pairs per arm.
- Limitations and unknowns: a ten-task pilot had shown 9.6% higher cost and
  much lower scores, which the full run did not repeat (finding 6).
- Relations: none.

## Findings

An add-on that reduced the amount of code written lowered the typical cost of
80 benchmark tasks by about half the advertised 20%, with uncertainty that
reaches zero.
