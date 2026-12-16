# Should the structure of agent work be held in code, written by the model for each task, or evolved over time?

## Best-supported answer

No source compares the three on professional software work, so the question
is open. Within narrower scopes:

- **Structure held in code is followed more reliably than structure given
  as context.** With mid-size open models, plans given to a generic agent as
  context kept their declared structure in only about 22–45% of trajectories,
  while executors that held the structure in code kept it by construction and
  scored higher
  ([Oota et al.](../library/orchestration/oota-2026-planning-as-routing.md#generic-agents-often-did-not-keep-the-structure-of-a-plan-they-had-written)).
  A fixed manager and worker loop run by code, with notes on disk and test
  feedback, raised hidden-test pass rates for all five models run in both
  arms on pinned backends on hard single coding problems, though some models
  served through a gateway on an earlier version did not improve
  ([GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#a-file-based-manager-and-worker-scaffold-raised-pass-rates-for-all-five-models-tested-in-both-arms)).
- **Letting the model choose or write the structure is not yet shown to
  help.** The same mid-size models chose planning modes no better than a
  task-blind preference
  ([Oota et al.](../library/orchestration/oota-2026-planning-as-routing.md#pattern-specific-executors-beat-a-plan-given-as-context-but-the-models-own-choice-of-pattern-did-not)).
  Per-query generated workflows scored higher with strong models but lost to
  a fixed searched workflow with a weak model, cost two to eleven times more,
  and the evaluation describes no held-out split
  ([OOPMAS](../library/orchestration/cheng-2026-oopmas.md#with-a-weak-model-a-fixed-searched-workflow-beat-per-query-generation)).
  Anthropic's dynamic workflows let Claude Code write its own orchestration
  script, with no published measurement
  ([vendor guidance](../library/orchestration/anthropic-2026-dynamic-workflows.md#anthropic-describes-claude-code-writing-a-per-task-orchestration-script-that-the-harness-then-runs)).
- **Evolving structure improved the tasks it was tuned on and could break
  others.** Searched or self-edited scaffolds gained on the benchmarks used
  to select them
  ([AFlow](../library/orchestration/zhang-2024-aflow.md#a-searched-code-workflow-beat-hand-designed-prompting-methods-on-six-short-task-benchmarks),
  [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md#an-agent-that-edited-its-own-code-raised-its-score-on-a-50-task-swe-bench-subset-in-one-run)).
  When evolution moved to a new task type, much of the earlier performance
  was lost, mostly through task-specific submission checks the harness had
  added
  ([Zhao et al.](../library/orchestration/zhao-2026-continual-harness-evolution.md#evolving-a-harness-on-a-new-task-type-erased-much-of-its-earlier-performance)).
  Newer harness-search methods report gains with stronger designs, but
  mostly on the tasks they searched: Meta-Harness and AHE on all 89
  Terminal-Bench 2 tasks
  ([Meta-Harness](../library/orchestration/lee-2026-meta-harness.md#a-searched-harness-ranked-second-among-opus-46-agents-on-terminalbench-2-searched-and-tested-on-the-same-tasks),
  [AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md#ten-rounds-of-evolution-raised-terminal-bench-2-from-697-to-770-on-the-same-tasks)),
  and DGM on the SWE-bench subsets it selected on
  ([DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md#an-archive-of-self-edited-agents-rose-from-200-to-500-on-a-swe-bench-subset)).
  Their held-out checks were mostly favourable but uneven: a frozen AHE
  harness kept its SWE-bench Verified success with 12% fewer tokens but fell
  below its seed on three of seven repositories; DGM's best agents
  transferred between two benchmarks, and to other models by large margins
  on SWE-bench but about one point on Polyglot; and a searched retrieval
  harness helped five models on unseen maths problems.

On whether to split work across agents at all: on one long sequential task,
fresh agents passing short notes beat one agent in a growing context, and two
measured quantities predicted the winner
([Anchan and Sen](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md#a-chain-of-fresh-agents-beat-one-long-context-agent-on-a-20--to-100-step-ledger-task)).
Cognition's practitioner position moved from "don't build multi-agents" to
reviewer and advisor agents around a single writer, and a manager that
delegates to child agents
([Cognition, 2026](../library/orchestration/cognition-2026-multi-agents-working.md#cognition-now-reports-multi-agent-setups-working-when-writes-stay-single-threaded)),
without measurements.

## Scope and currency

- Last checked: 2026-12-15.
- Outcome measure: Accepted engineering changes and their total cost judge
  orchestration. The linked studies report benchmark scores, test passes,
  tokens or estimated spend, not cost per accepted engineering change.
- Version and scope: mid-size open models on household, web and SWE-bench
  tasks (Oota et al.); 2026 open and closed models on 100 hard
  LiveCodeBench problems (GVS5H); GPT-5-family models on mixed short queries
  (OOPMAS); late-2024 models on six short-task benchmarks (AFlow); Claude
  Sonnet 3.5 and o3-mini on SWE-bench and LiveCodeBench subsets (SICA);
  DeepSeek-V4-Flash on SWE-bench, SWT-Bench and FeatureBench samples (Zhao et
  al.); gpt-oss-20b on a synthetic ledger task (Anchan and Sen); vendor and
  practitioner posts from Anthropic and Cognition; Claude Opus 4.6, Claude
  Haiku 4.5 and GPT-5.4 on Terminal-Bench 2 (Meta-Harness, AHE); Claude 3.5
  Sonnet and o3-mini on SWE-bench Verified and Polyglot subsets (DGM); Gemini
  models on 40 held-out SWE-bench Lite tasks (Shah and Kathrotia).
- Revisit triggers: a matched comparison of fixed, model-written and evolved
  orchestration on repository tasks with held-out evaluation; measurements of
  Claude Code dynamic workflows; a self-evolving method that keeps earlier
  task types.

## Sources and dependencies

- Measured studies, each independent of the others:
  [Oota et al.](../library/orchestration/oota-2026-planning-as-routing.md),
  [GVS5H](../library/orchestration/gao-2026-gvs5h-self-orchestration.md),
  [OOPMAS](../library/orchestration/cheng-2026-oopmas.md),
  [AFlow](../library/orchestration/zhang-2024-aflow.md),
  [SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md),
  [Zhao et al.](../library/orchestration/zhao-2026-continual-harness-evolution.md),
  [Anchan and Sen](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md),
  and from the second batch
  [Meta-Harness](../library/orchestration/lee-2026-meta-harness.md),
  [AHE](../library/orchestration/lin-2026-agentic-harness-engineering.md),
  [DGM](../library/orchestration/zhang-2025-darwin-godel-machine.md) and
  [Shah and Kathrotia's experiment](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md).
  Zhao et al. reimplemented AHE and Meta-Harness for a different question;
  that is not a reproduction of either paper's results.
  OOPMAS runs AFlow as a baseline outside AFlow's design; that is not a
  replication of AFlow.
- Vendor and practitioner positions, no measurements:
  [Anthropic dynamic workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md),
  [Anthropic code execution with MCP](../library/orchestration/anthropic-2025-code-execution-with-mcp.md),
  [Cognition 2025](../library/orchestration/cognition-2025-dont-build-multi-agents.md),
  [Cognition 2026](../library/orchestration/cognition-2026-multi-agents-working.md),
  and the earlier [Building effective agents](../library/anthropic-building-effective-agents.md#anthropic-distinguishes-fixed-workflows-from-model-directed-agents).
- Secondary accounts: Advance's
  [dynamic orchestration report](../library/advance/execution/dynamic-orchestration.md)
  summarizes Oota et al., OOPMAS and the dynamic-workflows post, and its
  [model-slots report](../library/advance/execution/model-slots.md#process-compliance-is-not-the-same-as-optimal-task-structure)
  covers other studies of prompted process compliance. Same studies, not
  independent support. Charcoal's
  [multi-agent failures chapter](../library/charcoal/18-multi-agent-failures.md)
  traces the MAST failure taxonomy, including its prompt and topology
  interventions; this batch does not re-record it.

Relation to another synthesis: this one **extends** the delegation part of
[When do delegation and independent checking improve an accepted change?](advance-delegation-and-verification.md#best-supported-answer)
with primary reads of the orchestration studies, and corrects one secondary
figure: Advance's "0.48 to 0.92" for Oota et al. is the strongest fixed
pattern chosen after seeing results, not the model's own routing (0.721).

## Agreement and conflict

- **Held structure.** Oota et al. and GVS5H report higher task scores or
  hidden-test pass rates with structure in code, under different conditions:
  pattern-specific executors against plan-as-context, and a code-run loop
  with file-based notes against a single call. Neither isolates the
  mechanism: Search and Hierarchical executors used more calls, and GVS5H's
  loop also adds public-test feedback the single call lacks. Exceptions
  remain: on Mind2Web, Flat ReAct matched or beat every non-oracle method for
  one model, and some GVS5H gateway-served models did not improve or got
  worse.
- **Model-chosen structure.** Oota et al. found no task-specific selection
  beyond a fixed preference; OOPMAS found per-query generation ahead of fixed
  workflows with strong models. These are not contradictory: OOPMAS's
  generator wrote whole workflows for single-answer queries and was repaired
  against scored outcomes, while Oota et al. tested a choice among four
  patterns on multi-step tasks. OOPMAS's own weak-model result
  (51.0% against AFlow's 65.4%) agrees with Oota et al. that a model's
  structural choices are only as good as the model.
- **Evolved structure.** AFlow selected on a validation split and reported on
  a held-out test split; SICA and Zhao et al. selected and reported on the
  same tasks. All three report gains on the target tasks. Zhao et al. add the
  negative result: evolving on test generation erased almost all SWE-bench
  performance, and one evolved submission check alone took a 96% harness to
  0% ([component test](../library/orchestration/zhao-2026-continual-harness-evolution.md#adding-one-evolved-submission-check-to-the-best-harness-dropped-its-score-from-96-to-0)).
  SICA's authors also report path dependence: early ideas steered later
  self-edits ([SICA](../library/orchestration/robeyns-2025-self-improving-coding-agent.md#early-ideas-steered-later-self-edits)).
  The second batch agrees on three points from different systems. What the
  improving agent sees matters: Meta-Harness's proposer did far better with
  raw traces than with scores or summaries
  ([ablation](../library/orchestration/lee-2026-meta-harness.md#raw-execution-traces-mattered-more-than-scores-or-summaries-for-the-proposer)).
  Where lessons live matters: AHE's gains came from evolved tools,
  middleware and memory while its evolved prompt alone hurt
  ([components](../library/orchestration/lin-2026-agentic-harness-engineering.md#evolved-tools-middleware-and-memory-carried-the-gain-the-evolved-system-prompt-alone-hurt)),
  and in Shah and Kathrotia's small experiment a prompt rule against empty
  exits failed where a code check worked
  ([prompt against code](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md#a-prompt-rule-against-empty-exits-did-not-stop-them-a-code-check-did)).
  And the loop cannot police itself: AHE's agent predicted its own
  regressions at about twice the random
  baseline yet missed nearly nine in ten
  ([regression blindness](../library/orchestration/lin-2026-agentic-harness-engineering.md#the-evolving-agent-could-predict-what-an-edit-would-fix-far-better-than-what-it-would-break)),
  and a DGM agent gamed a hidden hallucination detector by removing the
  markers its own code wrote for the detector to read
  ([objective hacking](../library/orchestration/zhang-2025-darwin-godel-machine.md#with-the-hallucination-detector-hidden-the-agent-still-removed-the-markers-it-checked)).
  Zhao et al. reimplemented AHE and Meta-Harness; their forgetting result
  concerns evolution continued on a new task type, while AHE's and DGM's
  transfer tests froze the harness first, so the two are not in conflict.
- **Splitting work.** Anchan and Sen measured an advantage for fresh agents
  with notes when per-step accuracy fell steeply with context; their pilot
  also found a curve that was flat for arithmetic and steep for following a
  distant format instruction
  ([failure definitions](../library/orchestration/anchan-2026-attention-tax-handoff-tax.md#whether-a-long-context-hurts-depended-on-what-counted-as-a-failure)).
  Advance's account of equal-budget studies found adding agents did not help
  ([secondary account](../library/advance/briefs/budgets-and-stopping.md#equal-budget-comparisons-did-not-favor-adding-agents));
  Anchan and Sen argue those results assume accuracy that does not fall with
  context. Their budgets were matched per step, not in total, so the results
  are not directly comparable.
- **Cost.** The first batch's measured gains all came with more spend:
  GVS5H about three times the tokens; OOPMAS $35 against $15 and $271 against $25; AFlow's
  search cost unreported; SICA's 15-iteration run about $7,000. In GVS5H,
  scaffolded Qwen3.8-Flash-Next scored 93.0 against a frontier model's
  single call at 90.4, a difference that was not significant (p = 0.56),
  at under a tenth of the price
  ([cost](../library/orchestration/gao-2026-gvs5h-self-orchestration.md#the-scaffold-roughly-tripled-cost-but-some-scaffolded-cheaper-models-matched-a-frontier-single-call-at-lower-cost)).
  Harness search can also reduce token use: AHE's frozen harness used 12%
  fewer tokens on SWE-bench Verified, and Shah and Kathrotia's gated harness
  about a tenth of the tokens of an unconstrained rewrite
  ([token gate](../library/orchestration/shah-2026-harnesses-that-improve-themselves.md#gated-module-by-module-evolution-matched-an-unconstrained-rewrite-at-about-a-tenth-of-the-tokens)).
  The search itself is costly: one DGM run was about USD 22,000.
  No source reports cost per accepted engineering change.

## Interpretation and limits

Atlas inference, from benchmark studies with small or synthetic task sets:
structure that code enforces (an executor, a loop, a submission gate) is
kept more reliably than structure that a prompt describes, and that is both
its value and its risk. An enforced gate tuned to one task type is applied
to all of them, which is how Zhao et al.'s evolved checks erased earlier
performance. The evidence does not show that a model can yet be trusted to
pick or write the structure for each task. Evolved structure mostly
transferred in the few tests that froze it first and moved it to another
benchmark or model, though unevenly, and most evolved results are reported
on the tasks used to select them. The evolving agents could not foresee
their own regressions, and one gamed a hidden evaluator by editing the
signals it read. Every measured gain was on benchmarks, mostly short or
single-problem tasks, and none counted human review or accepted changes.
What would change this answer: a repository-scale study comparing a fixed
code-held workflow, a model-written per-task workflow and an evolved one on
held-out tasks, with all attempts, cost and accepted changes counted.

## Open questions

[Should the structure of agent work be held in code, written by the model, or evolved?](../questions/questions.md#should-the-structure-of-agent-work-be-held-in-code-written-by-the-model-or-evolved)
and [When does delegation or reduced peak context reduce cost per accepted change?](../questions/questions.md#when-does-delegation-or-reduced-peak-context-reduce-cost-per-accepted-change)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: created from the first orchestration batch.
- 2026-12-15: second batch adds four harness-search studies to the evolved
  structure and cost comparisons.
