+++
id = "zhou-2026-tellonce"
title = "TellOnce: Correcting Coding Agents Once, Improving Their Future Actions"
source = "Zhou, Y., Guo, K., Zhuang, H., Wang, X., Huang, Y., Liang, Z., Chen, P.-Y., Gao, T., Moniz, N., Chawla, N. V., Zhang, X. TellOnce: Correcting Coding Agents Once, Improving Their Future Actions. arXiv:2606.13174v2, 2026. https://arxiv.org/abs/2606.13174"
kind = "preprint"
date = "2026-10-25"
topics = ["decision-governance", "verification", "intent"]
related = ["vahdat-2026-decision-context", "charcoal-agent-rules"]
+++

# TellOnce: Correcting Coding Agents Once, Improving Their Future Actions

## Scope and currency

- Source date: arXiv v2, 2026-10-25 (v1 2026-06-11). No venue is given, so
  refereeing is unknown.
- Last checked: 2026-12-15, HTML full text of v2, including limitations and
  appendices A to C at section level.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: an evaluation with real users rather than simulated ones;
  matched computation across methods; a long run in which preferences change
  repeatedly.
- Topics: [Decision governance](../../TOPICS.md#decision-governance),
  [Verification](../../TOPICS.md#verification),
  [Intent](../../TOPICS.md#intent).

## Evaluation setup

Shared by the claims below; the diagnostic has its own conditions, given
in its claim.

- Evaluation target: whether corrections a user gives an agent change its
  behaviour on later tasks, after the learned state is frozen and no further
  corrections are given.
- Method: TellOnce runs a background learner that turns a correction into a
  scoped, revisable rule, reconciles it with existing rules, and compiles a
  check where one can be validated; in later tasks it selects relevant rules,
  checks execution evidence against them and blocks actions or requests
  revision (§4). It does not change model weights.
- Benchmarks: ClawArena (8 learning, 16 test scenarios; 474 test rounds per
  user) and the travel-planning tasks of MemoryArena (30 learning, 60 test
  tasks; 415 questions per user). Neither is a coding benchmark; SWE-Together
  is used separately (§5.4).
- Users: three simulated user profiles with preferences, conditions and
  exceptions; the simulator decides whether to correct and writes the
  feedback, at most one extra correction per original question (§5.1,
  appendix C.3). The authors report validating the simulator against real
  correction histories.
- Models: GPT-5.6 Luna and GPT-5.6 Sol through Codex, and Claude Haiku 4.5
  through Claude Code; the auxiliary model for learning, compiling and
  checking is GPT-6 Luna at low reasoning effort (table 9).
- Baselines: no memory, Mem0, PGMem and Zoro, each with its own memory and
  execution mechanism.
- Measures: native task score, and preference violation rate, the share of
  questions with at least one confirmed violation of an applicable
  preference, judged by an evaluator that does not see the method, the stored
  memory or internal check results. Means over the three users.
- Shared auxiliary model: GPT-6 Luna performs TellOnce's rule learning, check
  compilation and run-time checking, and also generates the simulated users'
  feedback and scores preference violations (appendix, experimental model
  configuration). Atlas note: the same model therefore writes the checks and
  judges the outcome they target, which may favour the checking conditions.
- Held fixed and not: learning tasks, order and feedback policy are shared;
  computation is not matched across methods, as the authors say
  (Limitations).
- Source quality: limited. Simulated users, three task-solving models and two
  non-coding benchmarks for the main result. Authors are at the University of
  Notre Dame, IBM Research and Tencent AI Lab; funding is not stated in the
  text read, and product interest is unknown. The authors used generative AI
  to draft and revise the manuscript.
- Artifacts and reproduction: experiment code at
  github.com/YujunZhou/TellOnce_exp and a deployable skill at
  github.com/YujunZhou/tellonce; functionality and independent reproduction
  are unknown.

## Evidence

### Rules given as context left many past corrections unfollowed; scoped rules with checks did better

- Author's claim, source and locator: "access alone is insufficient" (§3.2,
  fig. 2). Mean compliance over six models on 29 preference checks: no
  rules 31.6%, all rules in context 55.0%, Mem0 retrieval 42.5%, only the
  relevant rules 54.0%, and the same relevant rules as scoped rules with
  applicability and checking criteria 70.1%.
- Evidence and conditions: 19 held-out tasks hand-curated from 142
  correction-conflict records in 32 real coding-agent transcripts of about
  one million tokens each; the target preference is removed from each
  prompt. Checks were labelled by one author and audited by a second; rule
  stores were built only from the remaining records (§3.1, appendix A).
- Source quality and rationale: limited. Real corrections, but 19 tasks and
  29 checks; the six models are shown only as points in a figure.
- Independent reproduction: unknown.
- Applicability: direct to the question of whether a rule given as context
  is followed. The compiled condition adds both scoping and execution-time
  checking, so the diagnostic does not separate them.
- Limitations and unknowns: per-model results were not transcribed here.
- Relations: none.

### Checking selected rules at run time cut violations more than selecting them

- Author's claim, source and locator: with the same frozen rule library,
  selecting relevant rules reduced violations against all rules as text by
  1.0 to 4.8 points; full TellOnce reduced them further against selected
  rules as text on ClawArena, from 49.8% to 34.7% (Luna), 55.5% to 39.2%
  (Sol) and 84.7% to 68.8% (Haiku), and by 0.7 to 2.7 points on
  MemoryArena. Task scores of full TellOnce and selected rules as text
  differed by less than one point in every setting (§5.3, table 2).
- Evidence and conditions: the ablation in the
  [evaluation setup](#evaluation-setup). Final repair alone, compared with the
  saved candidate before it in the same run, cut violations by 2.1 to 5.2
  points on ClawArena and 0.2 to 1.5 on MemoryArena; earlier checks had
  already shaped that candidate.
- Source quality and rationale: limited; simulated users, three users per
  cell, and standard deviations up to 18.8 points on ClawArena.
- Independent reproduction: unknown.
- Applicability: partial. The comparison holds the rules fixed and varies
  how they are used, which is the comparison a harness designer needs, but
  the tasks are not software repositories.
- Limitations and unknowns: the checking condition spends more computation
  than the text conditions; the authors say computation is not matched. The
  model that runs the checks also scores violations (see the
  [evaluation setup](#evaluation-setup)).
- Relations: qualifies
  [Charcoal's note that enforcement and wording have not been compared directly](../charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly)
  — table 2 compares the same learned rules as text and with run-time
  checks, in simulated-user preference benchmarks, not coding repositories.

### TellOnce had the lowest violation rate in all six settings against memory baselines

- Author's claim, source and locator: against PGMem, the strongest baseline
  in every setting, violations fell by 19.3 to 42.3 points on ClawArena (for
  example 73.6% to 34.7% for Luna, 81.5% to 39.2% for Sol) and 3.0 to 22.9
  points on MemoryArena, where TellOnce reached 12.6% to 14.5%. Task scores
  stayed within about 1.6 points of the strongest baseline (§5.2).
- Evidence and conditions: as in the setup. "The improvements in preference
  following do not consistently translate into higher native task scores."
- Source quality and rationale: limited; computation not matched; baselines
  differ in memory, retrieval and execution at once.
- Independent reproduction: unknown.
- Applicability: partial; preference following, not code correctness.
- Limitations and unknowns: the evaluation of rule updates rests mainly on
  component diagnostics, not on long runs where preferences change, as the
  authors say.
- Relations: none.

### Reusing earlier feedback raised first-delivery quality slightly on new coding tasks

- Author's claim, source and locator: on SWE-Together, after learning from 60
  tasks and freezing, first-delivery scores rose from 36.4 to 38.2 (Luna) and
  37.0 to 38.6 (Sol) against the same solver without cross-task memory; after
  full within-task interaction, 58.2 against 57.6 and 68.2 against 62.8
  (§5.4, fig. 4).
- Evidence and conditions: 49 paired test tasks, three runs, a general
  simulated user that supplies information and points out problems.
- Source quality and rationale: limited; small gains with error bars of one
  standard deviation over three runs, and no significance test reported in
  the text read.
- Independent reproduction: unknown.
- Applicability: the closest result here to coding work; the gain is small.
- Limitations and unknowns: as above.
- Relations: none.

## Findings

- In a small diagnostic from real transcripts and in simulated-user
  benchmarks, corrections stored as text or retrieved memory were often not
  followed later; the same rules checked at run time were followed more
  often, at extra computation and with little change in task score.

## Hypotheses

- Atlas inference: whether a correction changes later behaviour depends more
  on whether something checks it at the point of action than on whether it
  is retrieved. Counterevidence would be a matched-computation comparison on
  coding tasks with real users where text rules do as well as checked ones.
