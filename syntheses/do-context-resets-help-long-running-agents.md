# Do context resets help long-running agents?

Scope: clearing or replacing an agent's conversation history during a task
while keeping its workspace or best result, judged by task outcome and
the resources spent.

## Best-supported answer

On graded optimization tasks, direct comparisons favour clearing context,
within limited conditions. In [Tan et al.'s table 3](../library/tan-2026-scaling-discovery-requires-forgetting.md#from-the-same-plateaued-ahc014-state-forgetting-gained-more-than-continuing-at-lower-spend),
30 more proposals per agent from the same AHC014 plateau yielded team gains
of 9.2% after forgetting versus 1.4% continuing (three replicates); spending
was unequal, $15.32 versus $24.67 per replicate. Forgetting retained the best
candidate and score, reissued instructions and discarded search state too.
In [Cai et al.'s section 5.3](../library/cai-2026-fork-and-flush.md#fork-and-flush-ablations-both-improve-the-normalized-average),
flush only scored 0.55 versus 0.45 for a single run on the normalized mean
across 11 tasks. Neither establishes benefit for human-accepted engineering
work or a general reset schedule.

## Scope and currency

- Last checked: 2026-12-15.
- Version and scope: Tan et al. use the Pi harness with DeepSeek V4.1 Flash on
  four tasks with three replicates; Cai et al. use GitHub Copilot CLI v1.0.73
  with GPT-5.6-terra and GPT-5.5 on 13 tasks. Both use automatic graders.
- Revisit triggers: an equal-budget test on software engineering tasks with
  human acceptance; an adaptive reset trigger; a replication with another
  model.

## Sources and dependencies

- Two independent runs with different harnesses, models, task sets and reset
  designs: [Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#evaluation-setup)
  and [Cai et al.](../library/cai-2026-fork-and-flush.md#evaluation-setup).
- Mechanism evidence from other settings:
  [Camassa and Shiller](../library/camassa-2026-instruction-induction-conflict.md#contrary-chat-examples-reduced-instruction-following-in-some-conditions-for-each-model)
  (chat, hardcoded history) and
  [Arike et al.](../library/arike-2025-goal-drift.md#drift-rose-when-earlier-turns-were-replaced-with-noise-suggesting-pattern-matching)
  (simulated trading agent; suggestive only).
- Citation dependencies, not further measurements:
  [Breunig's talk](../library/breunig-2026-state-of-context-engineering.md#breunig-hypothesizes-context-inertia-in-long-running-agents)
  cites both studies;
  [Anthropic's post](../library/rajasekaran-2025-effective-context-engineering.md#anthropic-recommends-compaction-external-notes-and-sub-agents-for-long-horizon-work)
  predates these papers and recommends compaction and notes without measurements;
  a connection to resets is an inference, not a citation.

## Agreement and conflict

- Combined systems: [Tan et al.'s communicating team with forgetting](../library/tan-2026-scaling-discovery-requires-forgetting.md#a-communicating-team-with-forgetting-had-the-best-mean-and-best-run-scores-on-all-four-tasks)
  had the best mean on all four tasks against single and parallel agents;
  communication and forgetting are confounded. [Cai et al.'s fork-and-flush](../library/cai-2026-fork-and-flush.md#fork-and-flush-beat-single-runs-and-best-of-4-at-a-matched-budget)
  had the highest mean on 12 of 13 tasks, except LWE-rec. Neither combined
  comparison isolates resetting.
- Units differ: Tan et al. compare task scores, with AHC014 itself averaging
  30 test cases; Cai et al.'s ablation aggregates min–max normalized scores.
  Tan et al. report dollars per replicate; Cai et al. use compute credits.
  The studies overlap in tasks but differ in models, harnesses and designs;
  neither reproduces the other.
- Exceptions: in Tan et al. parallel agents kept improving on Frontier-CS;
  gains generally, but not always, shrank across resets, and nanochat gains
  were small.
- Mechanism: [Tan et al.](../library/tan-2026-scaling-discovery-requires-forgetting.md#edits-and-reasoning-shrink-as-an-agents-history-grows-and-recover-after-a-reset)
  measure shrinking edits and reasoning tokens; convergence on a good solution
  is an alternative to anchoring. [Cai et al.](../library/cai-2026-fork-and-flush.md#runs-settle-into-idea-basins-that-a-flush-can-escape)
  measure idea distance, not edit size. These are different measures.
- Timing: [Cai et al.'s appendix D](../library/cai-2026-fork-and-flush.md#fixed-schedules-and-plateau-triggers-have-mixed-evidence)
  reports 15 of 25 development runs exhausted the budget before a plateau
  trigger fired. Two fixed schedules beat single runs on six development tasks,
  but neither dominated; this is not a general scheduling rule.
- Neither study reports human review, so cost per accepted result in the
  collection's sense does not apply.

## Interpretation and limits

Inference, not an established mechanism: accumulated history may narrow what
an agent tries, though convergence also fits shrinking edits. The chat and
trading results concern other settings, not resets. Anthropic warns that
aggressive compaction can lose critical context; applying that warning to
resets is an inference. Equal-budget comparisons on engineering tasks with
human acceptance, varying timing and retained state, would test applicability.

## Open questions

[When should an agent clear its context, and what must carry over?](../questions/questions.md#when-should-an-agent-clear-its-context-and-what-must-carry-over)

## Revisions

- 2026-12-15: created from Context batch 2.
