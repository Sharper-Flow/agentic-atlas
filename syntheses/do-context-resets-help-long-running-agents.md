# Do context resets help long-running agents?

Scope: clearing or replacing an agent's conversation history during a task
while keeping its workspace or best result, judged by task outcome and
resources spent.

## Best-supported answer

Strategies that combined fresh contexts with team communication or branching
improved average scores on most of the graded tasks studied
([Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#a-team-with-forgetting-had-the-best-mean-on-all-four-tasks-the-comparison-bundles-communication-with-resets);
[Cai et al.](../library/cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)).
More narrowly, clearing context alone raised the min–max normalized mean score
in Cai's 11-task comparison
([flush only](../library/cai-2026-fork-and-flush.md#clearing-context-alone-beat-single-runs-on-average-but-not-on-every-task)),
and restarting from the same plateaued state improved average gains in Tan's
AHC014 experiment
([same-state test](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-state-forgetting-gained-more-per-proposal-than-continuing-at-lower-spend)).
Neither establishes an optimal reset schedule or a gain in human-accepted
engineering work per dollar.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: human-accepted engineering work per dollar. Cai and Tan
  report automatically graded task scores at stated budgets, not accepted
  engineering work; no linked evidence measures that outcome.
- Version and scope: Tan et al. use the Pi harness with DeepSeek V4.1 Flash on
  four tasks with three replicates; Cai et al. use GitHub Copilot CLI v1.0.73
  with GPT-5.6-terra and GPT-5.5 on 13 tasks. Both use automatic graders.
- Revisit triggers: a matched-budget test on software engineering tasks with
  human acceptance; an adaptive reset trigger that fires reliably; a
  replication with another model; a matched-budget team with and without
  forgetting.

## Sources and dependencies

- Combined strategies, the headline comparisons: Tan et al.'s communicating
  team with forgetting, matched on dollars
  ([setup](../library/tan-2026-scaling-discovery-requires-forgetting.md#evaluation-setup)),
  and Cai et al.'s fork, flush and select, matched on credits
  ([setup](../library/cai-2026-fork-and-flush.md#evaluation-setup)). Neither
  isolates the reset.
- Reset-focused tests within the same two studies: Tan et al.'s same-state
  AHC014 experiment discards session and search state, holds the starting state
  and number of proposals fixed, not spend; Cai et al.'s flush-only ablation
  clears chat while retaining the workspace and holds the credit budget fixed
  across 11 tasks. Baseline runs also use periodic compaction.
- Timing evidence: Cai et al.'s development runs compare a plateau trigger
  with two fixed schedules
  ([schedules](../library/cai-2026-fork-and-flush.md#fixed-schedules-beat-single-runs-in-development-runs-a-plateau-trigger-often-never-fired)).
- Mechanism evidence from other settings:
  [Camassa and Shiller](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)
  (chat, hardcoded history) and
  [Arike et al.](../library/arike-2025-goal-drift.md#drift-rose-with-more-noise-examples-suggesting-pattern-matching)
  (simulated trading agent; suggestive only).
- Citation dependency, not a further measurement:
  [Breunig's talk](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  cites both studies and Anthropic's Memento harness. The
  [Anthropic report](https://www.anthropic.com/research/self-replicating-ai)
  that names Memento describes a fresh agent instance that inherits the
  previous workspace and a short set of notes; it is a description of a
  harness, not a controlled comparison of reset policies.
- Earlier guidance, independent of both studies:
  [Anthropic's 2025 post](../library/rajasekaran-2025-effective-context-engineering.md#anthropic-recommends-compaction-external-notes-and-sub-agents-for-long-horizon-work)
  predates them and recommends compaction and external notes without
  measurements.
- [Horthy's practitioner account](../library/intent/horthy-2026-context-engineering.md#horthy-uses-intentional-compaction-between-development-phases)
  describes phase documents carried into fresh sessions, without measuring
  retained constraints or accepted outcomes.

## Agreement and conflict

- Combined strategies: both favour them at a matched budget. Units differ:
  Tan et al. compare means of task scores (for example AHC014, the mean of 30
  test cases) with a dollar budget; Cai et al. compare a min–max normalized
  mean across tasks with a credit budget.
- Reset-focused tests: Cai et al.'s flush only scored a min–max normalized mean
  of 0.55 against 0.45 for single runs, against 0.71 for the full method;
  forking alone scored 0.57.
  Tan et al.'s same-state test favoured forgetting in every arm (team +9.2%
  against +1.4%), with forgetting spending less over the same 30 proposals.
  The controls differ: Cai clears chat and matches credits; Tan also discards
  search state and matches proposals.
- Exceptions: fork-and-flush lost to single runs on LWE-rec (144.6 against
  155.3) and trailed both ablations there. Flush only lost to single runs on
  five of 11 tasks. In Tan et al. gains generally shrank with each reset,
  though on Q171 the second exceeded the first, and parallel agents kept
  improving on Frontier-CS.
- Timing: in Cai et al.'s development runs, 15 of 25 plateau-triggered runs
  never reached the trigger before the budget ran out; one forced round at 50%
  and two at 33% and 66% both beat single runs on six tasks, with neither
  consistently better. Tan et al. use one fixed schedule.
- Mechanism: Tan et al. measure edits and reasoning tokens shrinking in a
  single agent's history and larger edits after forgetting; Cai et al. measure
  one run leaving an idea basin after a flush. Tan's intervention also clears
  search state, so neither observation attributes its effect to chat alone.
- Neither study reports human review, so cost per accepted result in the
  collection's sense does not apply.

## Interpretation and limits

Inference, not a source claim: accumulated history may narrow what an agent
tries, and restarting with retained state may widen it again. Tan's restart
also discards search state. Smaller edits can also reflect convergence on a good
solution, which neither study separates. The chat and trading results show
history steering behaviour in other settings, but they do not test resets.

Anthropic's 2025 post warns that overly aggressive compaction can discard
subtle but critical information. Applying that warning to a full reset is this
synthesis's inference, not a result Anthropic reports about resets. A related
primary analysis reports that summaries omitted process and scope constraints
more often than feature requirements
([Salle et al.](../library/salle-2026-compaction.md#swe-chat-summaries-omit-process-and-scope-constraints-more-often)).
Omission is not itself a violation; this is evidence about retention, not a
reset experiment. It suggests
that what a reset carries over should include user constraints and exclusions
alongside the workspace, notes and best result.

## Open questions

[When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: created from Context batch 2.
- 2026-12-15: revised after review. Separated combined strategies from
  reset-only tests; corrected Tan et al.'s comparison (the team with
  forgetting led on all four tasks; "three of four" was parallel against
  single); added Cai et al.'s flush-only per-task losses, the LWE-rec
  exception and the schedule evidence; separated Anthropic's earlier guidance
  from citation dependencies; linked the Memento report.
