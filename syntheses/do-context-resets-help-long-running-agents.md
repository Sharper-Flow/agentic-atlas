# Do context resets help long-running agents?

Scope: clearing or replacing an agent's conversation history during a task
while keeping its workspace or best result, judged by task outcome at a
matched budget.

## Best-supported answer

On graded optimization and research tasks, yes, in two independent studies,
with limits. Restarting from the best candidate with an empty context beat
continuing and parallel agents at a matched budget on three of four tasks
([Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#forgetting-teams-beat-parallel-agents-on-three-of-four-tasks-at-a-matched-budget)),
and forking with a fresh context while keeping the workspace beat single and
best-of-4 runs on 12 of 13 tasks
([Cai et al.](../library/cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)).
Whether resets help software engineering work judged by tests, review or
merge is untested in these sources, and neither study says when to reset.

## Scope and currency

- Last checked: 2026-12-15.
- Version and scope: Tan et al. use the Pi harness with DeepSeek V4.1 Flash on
  four tasks with three replicates; Cai et al. use GitHub Copilot CLI v1.0.73
  with GPT-5.6-terra and GPT-5.5 on 13 tasks. Both use automatic graders.
- Revisit triggers: an equal-budget test on software engineering tasks with
  human acceptance; an adaptive reset trigger; a replication with another
  model.

## Sources and dependencies

- Two independent runs with different harnesses, models, tasks and reset
  designs: [Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#evaluation-setup)
  and [Cai et al.](../library/cai-2026-fork-and-flush.md#evaluation-setup).
- Mechanism evidence from other settings:
  [Camassa and Shiller](../library/camassa-2026-instruction-induction-conflict.md#repeated-contrary-examples-in-history-erode-instruction-following-in-every-model-tested)
  (chat, hardcoded history) and
  [Arike et al.](../library/arike-2025-goal-drift.md#drift-rose-when-earlier-turns-were-replaced-with-noise-suggesting-pattern-matching)
  (simulated trading agent; suggestive only).
- Citation dependencies, not further measurements:
  [Breunig's talk](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  cites both studies;
  [Anthropic's post](../library/rajasekaran-2025-effective-context-engineering.md#anthropic-recommends-compaction-external-notes-and-sub-agents-for-long-horizon-work)
  recommends compaction and notes without measurements.

## Agreement and conflict

- Outcome: both studies favour resets at a matched budget. Units differ: Tan
  et al. compare means of task scores (for example AHC014, the mean of 30 test
  cases); Cai et al. compare a min–max normalized mean across tasks. Tan et
  al.'s budget is dollars per replicate; Cai et al.'s is compute credits.
- Exceptions: in Tan et al. parallel agents kept improving on Frontier-CS and
  gains shrank with each reset; nanochat gains were small.
- Mechanism: Tan et al. measure edits and reasoning tokens shrinking and
  recovering after a reset; Cai et al. measure runs staying in an idea basin.
  These are different measures of a similar narrowing, not the same finding.
- Neither study reports human review, so cost per accepted result in the
  collection's sense does not apply.

## Interpretation and limits

Inference, not a source claim: accumulated history appears to narrow what an
agent tries, and a fresh context that keeps the useful state can widen it
again. The chat and trading results show history steering behaviour in other
settings, but they do not test resets. Aggressive resets can lose context
that matters, as Anthropic warns. Equal-budget comparisons on engineering
tasks with human acceptance, with reset timing varied, would test this.

## Open questions

[When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over)

## Revisions

- 2026-12-15: created from Context batch 2.
