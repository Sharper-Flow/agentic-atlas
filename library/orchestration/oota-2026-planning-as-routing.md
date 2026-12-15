+++
id = "oota-2026-planning-as-routing"
title = "Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution"
source = "Oota, S. R., Herrera, F., Cabot Sagrera, J., López de Prado, M., Khan, S. Do LLM Agents Execute the Plans They Declare? From Planning-Mode Declaration to Pattern-Specific Execution. arXiv:2609.38108, 2026. https://arxiv.org/abs/2609.38108"
kind = "preprint"
date = "2026-09-29"
topics = ["orchestration", "verification"]
related = ["advance-execution-dynamic-orchestration", "advance-execution-model-slots"]
+++

# Do LLM Agents Execute the Plans They Declare?

## Scope and currency

- Source date: arXiv v1, 2026-09-29; 51 pages. No venue is given, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v1, main text and appendices
  C, D, E.3, I, K and L.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: frontier models; mode switching during a task; selection
  tested on held-out tasks.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification).
- Secondary account: Advance's
  [dynamic orchestration report](../advance/execution/dynamic-orchestration.md#executing-and-choosing-a-plan-are-different-problems)
  summarizes this study. Its "0.48 to 0.92" is the strongest single pattern
  forced on every task, chosen after seeing results, not the model's own
  routing; see [the execution claim](#pattern-specific-executors-beat-a-plan-given-as-context-but-the-models-own-choice-of-pattern-did-not).
  Same study, not independent evidence.

## Evaluation setup

- Evaluation target: two capabilities kept apart: following a declared
  plan, and choosing which kind of plan to make. The model declares one of
  four planning modes (Predefined, Sequential, Hierarchical, Search); a
  deterministic router sends the task to an executor written for that mode
  (abstract; §3).
- Comparisons: Flat ReAct; Plan+ReAct, where the plan is only given as
  context to a generic loop; each pattern forced on every task; routing by
  the model's top declaration (Routing@1); and a per-task oracle (§5,
  table 5).
- Tasks: ALFWorld (134 tasks), WebArena (204), Mind2Web (1,341) and
  SWE-bench Verified (500) (appendix C, table 7).
- Models: Qwen3.6-35B-A3B, DeepSeek-V4-Flash and Gemma-4-26B; the same model
  declares and executes; three seeds; decoding, tool policy and budgets fixed
  per model across conditions (§4; appendix D). End-to-end SWE-bench results
  cover all three models; the selection analyses cover two (tables 5 and 6).
- Development: executors and prompts were fixed before the final runs; the
  null baselines and permutation tests were specified after the main results
  and are reported as post-hoc (§4).
- Source quality: limited. Mid-size open models, mostly non-software
  environments, and a structure verifier whose agreement with human
  annotators was low (κ = 0.31 and 0.34, against 0.35 between the two
  humans; §5, appendix E.3). Strengths are several environments and seeds,
  a retry-matched control and a task-blind null. The authors are at ADIA Lab,
  with university and institute co-affiliations; no product interest is
  stated.
- Artifacts and reproduction: a project page is linked; code availability
  was not checked; independent reproduction is unknown.

## Evidence

### Generic agents often did not keep the structure of a plan they had written

- Author's claim, source and locator: under Plan+ReAct, "only about 22–45%"
  of trajectories preserved the declared structure across ALFWorld, Mind2Web
  and SWE-bench; on ALFWorld preservation fell from 36.5–49.6% for 4–5-step
  plans to 4.8–21.4% for 6–7 steps and approached zero for longer plans.
  WebArena, with plans of 3.3 to 3.8 steps, kept 65.6–69.1% (§5, RQ1,
  table 1). Hierarchical plans were kept in typically under 25% (appendix G).
- Evidence and conditions: the [evaluation setup](#evaluation-setup);
  structure preservation judged by a rule-based verifier.
- Source quality and rationale: limited; the verifier's agreement with
  humans was low, though no lower than the humans' with each other.
- Independent reproduction: unknown.
- Applicability: partial; the same failure, a plan in the prompt not being
  followed, is plausible for coding agents but was measured here mostly on
  household and web tasks.
- Limitations and unknowns: structure preservation is not plan quality or
  task success.
- Relations: supports
  [Advance's account of prompted process compliance](../advance/execution/model-slots.md#process-compliance-is-not-the-same-as-optimal-task-structure)
  — §5 RQ1; a different study in which structure given only as context was
  often not kept, while executors that held it in code kept it by
  construction.

### Pattern-specific executors beat a plan given as context, but the model's own choice of pattern did not

- Author's claim, source and locator: the strongest single pattern, forced
  on every task, raised success over Plan+ReAct from 0.480 to 0.918 on
  ALFWorld (DeepSeek-V4) and from 0.360 to 0.442 on SWE-bench Verified
  (§5, RQ3, table 5). Routing by the model's own top declaration stayed
  below the strongest fixed pattern, for example 0.460 against 0.580 on
  WebArena for DeepSeek-V4. It still beat Plan+ReAct: 0.721 on ALFWorld and
  0.415 on SWE-bench for the same model (table 5). There are exceptions in
  both directions: on Mind2Web, Flat ReAct matched or beat every non-oracle
  method on task success for DeepSeek-V4, and for Gemma-4-26B on WebArena
  routing (0.432) beat the strongest fixed pattern (0.378) (table 5).
  Declarations carried no
  reliable task-specific information beyond each model's overall
  preferences: the gain over a task-blind null lay within −0.025 to +0.009
  (minimum p = 0.094) (§5, RQ4).
- Evidence and conditions: the "strongest fixed pattern" is chosen after
  seeing results on the evaluated tasks, so it is a ceiling for a fixed
  choice, not a deployable baseline. Search runs several candidates; against
  three independent Flat ReAct runs with the same judge, Search stayed
  higher by 0.117 to 0.381 on ALFWorld (§5). The authors also report that
  the per-task oracle's advantage "largely reflects additional execution
  attempts" (§6; appendix I).
- Source quality and rationale: limited; see the setup.
- Independent reproduction: unknown.
- Applicability: partial. Executors that hold the plan structure in code
  helped; letting the model choose among them per task did not beat a
  task-blind choice with these models. Few-shot examples improved selection
  by up to +0.156 on ALFWorld and +0.027 on SWE-bench (table 6).
- Limitations and unknowns: Hierarchical and Search used more tokens and
  calls; the authors report that token use did not track success
  monotonically (appendix L), but the budgets are not equal across
  patterns.
- Relations: none.

## Findings

- With these mid-size models, keeping a plan's structure in the executor
  helped more than giving the plan as context, and the models could not yet
  pick the right structure per task better than a fixed preference.
