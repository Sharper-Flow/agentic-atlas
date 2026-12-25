# What drives the cost of an agent run, and which levers lower it?

Scope: coding and search agent costs measured in billed or priced dollars,
tokens, GPU-hours and time, including harness choice, learned cost control,
context, model routing, product-context workflows and budget signals.

## Best-supported answer

Token counts did not predict billed cost well. In paired, billed Claude
Code runs, prompt-cache writes and reads were about 80% of the bill, and the
most aggressive tool-output compression removed an estimated 38% of delivered
tool-output tokens while raising billed cost by 6.8%
([Weinberger and Hozez](../library/weinberger-2026-token-reduction-not-cost-reduction.md#the-most-aggressive-compression-cut-tool-output-38-and-raised-billed-cost-68)).
Across that study and two smaller sets of tests, no add-on that shortened
replies or tool output showed a clear saving on Claude Code; RTK's 2.7% saving
in the first study was not confirmed on held-out tasks. One that made the agent
write less code cost less in both tests of it: about 10% at the median in one,
with an interval that touches zero, and a modelled 20% on average in the other,
with three runs per task
([JetBrains](../library/shiryaev-2026-ponytail-claude-code.md#ponytail-lowered-the-typical-task-cost-by-about-10);
[Zandl](../library/zandl-2026-claude-code-add-ons.md#ponytail-cost-less-on-three-of-four-tasks)).
Unresolved attempts often used more resources than resolved ones, so costs per
run hide costs per benchmark resolution
([Fan et al.](../library/fan-2025-swe-effi.md#unresolved-attempts-usually-cost-more-than-resolved-ones-with-exceptions)).
Trying a cheaper model first and escalating on failure cut GPU-hours by
16.4% at the large model's resolve rate in a simulation, at about double
the time per task
([Zhou et al.](../library/zhou-2026-timeout-cascades.md#a-small-model-first-cascade-cut-gpu-hours-by-164-at-the-large-models-resolve-rate));
deciding after a few cheap turns scored higher on Route-AUC, a cost versus
resolution curve, than deciding from the issue text, but not on unseen
repositories for one pair
([Son et al.](../library/son-2026-swe-router.md#on-repository-disjoint-swe-smith-tests-the-gain-did-not-hold-for-one-pair)).
Showing the agent its remaining tool budget changed how it spent calls and
raised judged accuracy on search benchmarks at equal budgets
([Liu et al.](../library/liu-2025-budget-aware-tool-use.md#showing-the-remaining-budget-matched-a-tenfold-larger-budget-at-31-lower-cost)).
For the same model, stock harness costs per test differed up to 2.39 times
while score ranges stayed within about the reported error bars, and learned
cost control lowered priced cost with a small first-attempt success decline
in one setting; the studies use different tasks and cost measures.
No study measures cost per accepted change in the collection's sense.
In an eight-task vendor-authored benchmark, a single reviewer's merge-ready
rating yielded $2.07 versus $0.66 in reported API cost per merge-ready task despite
higher total spend; this is not a real merge or an accepted change
([Dillon and Varanasi](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task)).

## Scope and currency

- Last checked: 2026-12-24 for the add-on tests and 2026-12-17 for the rest,
  against the linked Atlas notes.
- Outcome measure: billed cost per accepted change, including failed attempts.
  No linked study measures that outcome; tokens, GPU-hours and benchmark
  resolution are proxies, while billed dollars measure run cost only.
- Version and scope: Claude Code 2.1.201 with Claude Haiku 4.5, Sonnet 5
  and Opus 4.8 on 103 authored tasks; five 2025 scaffolds with
  GPT-4o-mini, Llama-3.3-70B and Qwen3-32B on 50 SWE-bench Verified issues;
  GLM-4.7-Flash and GLM-4.7 on MI300X GPUs; gpt-5-mini, deepseek-v3.2 and
  gemini-3-pro-preview in mini-SWE-agent; Gemini-2.5 and Claude Sonnet 4
  search agents, with one Gemini-3-Flash coding check; Vals's pinned stock
  harnesses on 155 selected tasks; TokenEconomizer with Claude Code, Codex
  and Copilot CLI on 277 SWE-bench tasks; and one mini-SWE-agent 2.4.2
  Gemini 3.5 Flash submission on SWE-bench Verified; CodeRouterBench's
  eight-model routing comparison and Brief's eight-task clean-room benchmark;
  JetBrains's add-on tests with Claude Sonnet 5 on up to 86 SkillsBench tasks,
  and Zandl's with Sonnet 5.5 on four tasks from one repository.
- Revisit triggers: billed cost per accepted change for any lever;
  repeated runs of a cascade or router; a measurement of interactive
  sessions; provider price or cache-rule changes.

## Sources and dependencies

- The original five studies are from separate groups. Two of them
  (Zhou et al.'s timeout-cascade study and Son et al.) both run cheap-then-strong policies over
  recorded single runs.
- Vals's proprietary harness report, Li et al.'s controller study and the
  mini-SWE-agent submission use different tasks and measures; they are not
  replications of one another.
- Zhou et al.'s Agent-as-a-Router study and Dillon and Varanasi's Brief evaluation are
  separate studies; the latter's authors work for the evaluated vendor.
- The three JetBrains add-on tests share an author and benchmark but use
  separate runs. Zandl's test is separate and cites two of them.
- Interests: JetBrains sells coding-agent products and Zandl trains teams in
  Claude Code; neither states an interest in a tested add-on. PointFive
  authors built and configured the compression arms;
  AMD authors measure GPU-hours on AMD hardware; Google authors use Gemini
  as the main backbone; Huawei authors are among the SWE-Effi team. None
  states a product interest in the result. Li et al. evaluate their own
  controller, Zhou et al. evaluate their own router on their own
  benchmark, and Vals publishes a proprietary benchmark.
- Related existing evidence: the
  [lesson on judging prompt-cache savings by the binding meter](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md)
  and [Anthropic's rate-limit meters](../library/anthropic-api-rate-limits.md#default-api-input-limits-count-cache-writes-but-not-cache-reads),
  which concern limits rather than dollars.

## Agreement and conflict

- **Routing and acceptance proxies.** [Zhou et al.](../library/zhou-2026-agent-as-a-router.md#adaptive-routing-scored-higher-than-always-choosing-opus-on-the-in-distribution-split)
  report 49.98% versus 43.83% average benchmark score and 3.79 versus 1.29
  score percentage points per priced dollar for ACRouter versus Always-Opus.
  Modeled total costs were $13.21 versus $34.02; Always-Kimi cost $2.90
  with a 36.66% score. Costs include applicable router overhead, not bills.
  The score mixes tests and proxies. [Dillon and Varanasi](../library/dillon-2026-context-augmented-code-generation.md#a-higher-merge-ready-count-lowered-reported-api-cost-per-merge-ready-task)
  use a human merge-readiness judgment, not a benchmark pass or actual merge,
  and change both workflow and timeout. Neither measure establishes billed
  cost per accepted change, and the studies' denominators are not comparable.
- **Harness choice and learned control.** [Vals](../library/vals-2026-harness-benchmark.md#stock-harness-scores-and-costs-vary-by-model)
  reports same-model stock harness scores within 4.97 percentage points,
  with costs per test up to 2.39 times apart. Error bars are roughly the
  size of the score ranges, not proof of equivalence. On a different task
  sequence, [Li et al.](../library/li-2026-tokeneconomizer.md#mean-cost-fell-in-five-settings-but-first-attempt-success-fell-in-one)
  report 18.4–30.9% lower priced cache-aware mean cost per task than the
  default across five pairs; first-attempt test success fell from 74% to 73%
  in the largest-saving pair. [Initial cumulative costs](../library/li-2026-tokeneconomizer.md#early-tasks-could-cost-more-than-the-default)
  were higher in five of six repositories, averaged over two Claude Code
  settings, and
  [isolated savings did not add up](../library/li-2026-tokeneconomizer.md#the-combined-saving-was-smaller-than-the-sum-of-isolated-savings)
  to the combined saving. These prices and tasks are not interchangeable.
- **A denominator changes the call average.** In one
  [mini-SWE-agent submission](../library/swe-bench-2026-mini-gemini-run.md#call-averages-depend-on-the-denominator-and-missing-attempts),
  19,515 recorded calls yield 44.25 per listed attempt or 39.03 per suite
  item. Calls for the 59 unlisted items are unknown; neither average is a price.
- **What the meter counts.** Weinberger and Hozez bill real runs and find
  cache traffic dominant; Fan et al. price tokens without cache rates;
  Zhou et al.'s timeout-cascade study counts GPU-hours; Liu et al. add a flat $0.001 per tool call.
  Units differ: billed dollars per run, priced dollars per issue,
  GPU-hours per task, cents per question. The same lever can look cheap
  in one unit and expensive in another: the Headroom proxy raised billed
  cost 48% on Claude Code and lowered reconstructed cost about 12% on Codex
  ([Weinberger and Hozez](../library/weinberger-2026-token-reduction-not-cost-reduction.md#the-same-proxy-raised-cost-on-claude-code-and-lowered-it-on-codex)).
- **Shortening output versus writing less.** Results for the same add-on differ
  between teams, whose versions, models, tasks and cost measures also differ:

  | Add-on | Weinberger and Hozez, billed, paired | JetBrains, recorded run cost | Zandl, modelled, average of four per-task medians |
  |---|---|---|---|
  | RTK (shell output) | −2.7%, not confirmed on held-out tasks | median task +7.6% at low effort, +0.1% at high | −4% |
  | Headroom (proxy) | +48.4% | not tested | −2% |
  | Caveman (replies) | not tested | sum of all tasks +11.6%; about −10% without one outlier | +5% |
  | Ponytail (less code) | not tested | median task −10.3% | −20% |

  Zandl's test has three runs per cell and
  [cannot separate changes of a few percent from noise](../library/zandl-2026-claude-code-add-ons.md#four-of-five-add-ons-left-average-cost-about-where-it-was).
  Headroom's two results are not a direct contradiction: the versions differ,
  and Zandl's runs allowed only lossless compression. Two teams found that
  [RTK's own savings counter](../library/shiryaev-2026-rtk-claude-code.md#rtks-counter-reported-large-savings-while-measured-cost-rose)
  reported savings that measured cost did not show. None showed that quality
  was equal, and Zandl did not test output that an agent cannot filter for
  itself, such as browser snapshots.
- **Trajectories, not single calls, set cost.** Compression added turns,
  the authors report (Weinberger and Hozez); SWE-Effi's costliest configuration made 181 calls
  and resent its history each time (Fan et al.); plain search agents quit
  early with budget left (Liu et al.). All three point at the number and
  length of steps rather than the size of any one step.
- **Cheap-then-strong.** Zhou et al.'s timeout-cascade study and Son et al. both find that a weak
  model can absorb part of the work and that the combination sometimes
  passes benchmark tests on tasks the strong model missed; both rest on
  single runs, and Zhou et al. say the excess may be variance
  ([support](../library/zhou-2026-timeout-cascades.md#the-combined-resolve-rate-slightly-exceeded-the-large-models-possibly-by-chance)).
  They differ in signal: a timeout or failure after a full attempt (Zhou)
  against a learned judgement after two or three turns (Son). Zhou's
  escalation appears to use the grading tests, which a deployment would not
  have; Son's router lost its edge on unseen repositories for one pair.
- **Budget signals.** Liu et al.'s tracker raised accuracy at equal budgets
  on search and, in one coding check without reported repeats, raised resolved tasks from
  36.8% to 55.4% at a 50-call cap with similar cost. It is advice in
  context, not a cap; the
  [Advance budgets brief](../library/advance/briefs/budgets-and-stopping.md#a-budget-threshold-is-not-necessarily-a-strict-spend-bound)
  reports that some caps themselves can be overshot.

## Interpretation and limits

Inference, not a source claim: a harness should report cost in the unit
that is actually paid or limited, per accepted result with failed attempts
included, before choosing a lever, because token reductions, model swaps and
budget prompts each moved cost through changed trajectories that a
token count would not show. The evidence is thin: high baseline success
rates, single runs for the cascade and router, cost that was priced,
modelled or counted in GPU-hours rather than billed in four of the original
five studies, and priced, unspecified or absent in the five sources added on
2026-12-17. JetBrains's add-on tests report recorded cost per run and Zandl's
a modelled one; neither is a cost per accepted change.
Only the Brief study has a human reviewer, one, and it measures no review
cost. A billed study in which a token reduction lowered cost per accepted change in
proportion to the tokens removed would count against this reading.

## Open questions

[When does trying a cheaper model first, or showing the agent its budget, lower cost per accepted change?](../questions/questions.md#when-does-trying-a-cheaper-model-first-or-showing-the-agent-its-budget-lower-cost-per-accepted-change)
Related: [When does delegation or reduced peak context reduce cost per accepted change?](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)

## Revisions

- 2026-12-15: created from the first Cost and models batch.
- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-17: added stock-harness, controller and submission comparisons.
- 2026-12-17: added priced routing and human-rated merge-readiness comparisons.
- 2026-12-24: added four tests of Claude Code add-ons from two teams.
