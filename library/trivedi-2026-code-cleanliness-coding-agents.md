+++
id = "trivedi-2026-code-cleanliness-coding-agents"
title = "Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study"
source = "Trivedi, P., Schmitt, O. Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study. arXiv:2605.20049, 2026-05-19. https://arxiv.org/abs/2605.20049"
kind = "preprint"
date = "2026-05-19"
topics = ["information-organization", "cost-and-models"]
related = []
+++

# Does Code Cleanliness Affect Coding Agents? A Controlled Minimal-Pair Study

## Scope and currency

- Source date: 2026-05-19.
- Last checked: 2026-12-15, abstract page and HTML full text, including the
  comment-volume ablation and limitations; the HTML has no appendix.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint; no venue listed.
- Stale triggers: other models or harnesses, a dollar-cost analysis, or the
  long-horizon follow-up the authors propose.
- Topics: [Information organization](../TOPICS.md#information-organization),
  [Cost and models](../TOPICS.md#cost-and-models).

## Evaluation setup

Shared by the claims below (sections 2 and 3).

- Evaluation target: the combined system, Claude Code with Claude Sonnet 4.6
  and its default tools, on fixed tasks. A Claude Haiku 4.5 sweep was run but
  excluded because its pass rate was too low.
- Minimal pairs: six repository pairs (three Java, three Python; three
  public, three private SonarSource code bases) that share architecture,
  dependencies and tests but differ in SonarQube issue count and cognitive
  complexity. Agent pipelines built them, either by degrading a clean
  repository or by cleaning a messy one, with tests rerun after each change.
  "Cleaner" and "messier" are labels within a pair.
- Tasks: 33 authored tasks (13 in dense hotspots, 14 spanning modules, 6
  calibration), described only by external behaviour and graded by hidden
  tests at the public surface. The authors chose the repositories, built both
  sides and wrote every task.
- Runs: ten per task per side, 660 trials, in identical sandboxes with
  bounded CPU, memory and time. Trials more than 50% from their group's median
  were dropped (9.7% of trials) before averaging; differences are pooled
  across tasks.
- Measures: pass rate (share of hidden tests passing), input and output
  tokens including subagents, with cached and uncached tokens not
  separated, reasoning characters, turns, files read, revisits to
  already-edited files, and lines edited.
- Not reported: significance tests, dollar cost, whether agents broke other
  existing tests, retries beyond the ten trials, human review.
- Source quality: limited. The paired design and repeated trials suit the
  claims, but both authors work for SonarSource, the vendor of SonarQube,
  the static-analysis tool used to define cleanliness, authored the whole
  benchmark, and report no uncertainty. Section 6 states the authoring
  limit; it does not discuss the vendor affiliation or the missing
  uncertainty.
- Artifacts and reproduction: the benchmark is built on the Harbor framework
  and described as reusable; release of the private pairs is not stated.
  Independent reproduction: unknown; no direct replication checked.

## Evidence

### Cleaner code did not change the pass rate

- Author's claim, source and locator: pass rate was 0.913 on cleaner code
  and 0.921 on messier code, a 0.9-point difference (section 4.1, table 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup). Per
  repository the difference ranged from −6.5 to +5.0 points.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: one agent and model on Java and Python repositories with
  authored tasks.
- Limitations and unknowns: hidden tests only; a passing change is not a
  reviewed or merged change.
- Relations: none.

### Cleaner code lowered pooled input tokens by 7.1% and revisits by 34%

- Author's claim, source and locator: on the cleaner side, input tokens fell
  7.1%, output tokens 8.5% and revisits to already-edited files 33.8%, while
  files read rose 3.2% (section 4.1, table 2). The direction of revisits held
  in every repository (−7% to −69%).
- Evidence and conditions: pooled over 33 tasks after the outlier filter.
- Source quality and rationale: limited; no significance test.
- Independent reproduction: unknown.
- Applicability: token counts, not dollars; the authors say the dollar effect
  depends on model, provider and cache state (section 6).
- Limitations and unknowns: see the next claim on spread.
- Relations: none.

### Per-task effects varied widely, and 11 of 27 tasks reversed the pooled saving

- Author's claim, source and locator: per-task input-token differences on the
  27 non-calibration tasks ranged from −47% to +44%, with a median of −4.5%;
  cleaner code used fewer input tokens on 16 tasks and more on 11. Within one
  task and side, the costliest of ten trials typically used about 2.5 times
  the input tokens of the cheapest (section 4.3).
- Evidence and conditions: per-task and per-trial distributions (figure 2).
- Source quality and rationale: limited.
- Independent reproduction: unknown.
- Applicability: a single-task saving of about 10% may be noise, as the
  authors say.
- Limitations and unknowns: none further.
- Relations: none.

### The saving came from multi-module tasks; hotspot refactoring was roughly neutral

- Author's claim, source and locator: on 14 multi-module tasks, input tokens
  fell 10.7% and revisits 50.8% on the cleaner side. On 13 hotspot tasks,
  input tokens rose 1.8% and files read rose 11.2%; the authors attribute this
  to extraction spreading logic over more, smaller units (section 4.2,
  table 3). One case study saved 35% of input tokens where named helpers made
  the edit site greppable; another cost 8% more where helpers were added
  around unchanged logic (section 4.4).
- Evidence and conditions: track-level pooling.
- Source quality and rationale: limited; the mechanism is the authors'
  interpretation.
- Independent reproduction: unknown.
- Applicability: the authors attribute the difference to whether cleanup
  makes the edit site easy to find, for example by grep, rather than to added
  structure; that reading rests on two case studies.
- Limitations and unknowns: small tracks.
- Relations: none.

### Equalizing comments did not remove the difference

- Author's claim, source and locator: after normalizing comment volume and
  removing suppression markers on four pairs (five trials per cell), the
  input-token difference moved toward the cleaner side on the two pairs
  with large comment gaps, sonar-caas-poc (+1.2% to −18.0%) and sonar-sca
  (+1.3% to −8.5%). It changed by about two points on the two pairs whose
  comment volume already matched, where only markers changed:
  sonarcloud-codedatalake −29.0% to −30.6%, and genie +5.2% to +3.0%, where
  the cleaner side stayed costlier. Adjusting for lines read shrank the
  sonar-caas-poc change to +2.9% to −13.0% (section 4.5, table 4). The
  authors conclude comments and markers do not drive the contrast, and
  decline to claim the main results understated it.
- Evidence and conditions: manual normalization with many interventions.
- Source quality and rationale: limited; small samples, manual process.
- Independent reproduction: unknown.
- Applicability: a check on one confound.
- Limitations and unknowns: other confounds of agent-built pairs remain.
- Relations: none.

## Findings

For one agent and model on authored tasks, cleaner code left the pass rate
unchanged and reduced pooled token use and revisits, mainly on tasks that
crossed modules. Per task, the effect was mixed in direction. Tokens are not
dollars, and the study does not measure accepted changes.
