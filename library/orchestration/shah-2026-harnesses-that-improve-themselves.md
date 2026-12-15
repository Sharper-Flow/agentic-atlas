+++
id = "shah-2026-harnesses-that-improve-themselves"
title = "Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses"
source = "Shah, D., Kathrotia, N. Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses. arXiv:2611.22299, 2026. https://arxiv.org/abs/2611.22299"
kind = "preprint"
date = "2026-11-17"
topics = ["orchestration", "verification", "cost-and-models"]
related = ["lin-2026-agentic-harness-engineering", "lee-2026-meta-harness"]
+++

# Harnesses That Improve Themselves: A Unifying Framework for Self-Improving Agent Harnesses

## Scope and currency

- Source date: arXiv v1, 2026-11-17. No venue is given, so refereeing is
  unknown.
- Last checked: 2026-12-15, HTML full text of v1.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: a matched-budget repeat; larger held-out sets; other model
  families.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification),
  [Cost and models](../../TOPICS.md#cost-and-models).
- Scope of this record: most of the paper is a framework and review that maps
  16 rows of self-improving harness systems onto four editable components
  (context and state, agent control, action interface, verification and
  recovery) and a four-stage loop (diagnose, propose, validate, deploy)
  (§II, table I). Its statements about other systems are secondary accounts
  and are not recorded here; this record covers only the authors' own
  experiment (§VII).

## Evaluation setup

Shared by the claims below.

- Evaluation target: on SWE-bench Lite, whether retries or prompt rules can
  replace harness code, and whether one-module-at-a-time evolution with a
  validation gate beats rewriting the whole harness.
- Tasks: 60 tasks. 40 sympy tasks split into development (12), validation
  (8) and held-out test (20); 20 django tasks as a held-out cross-repository
  test. Clean sandboxes with git history stripped; external grading.
- Seed: a 142-line Python harness in four files (context manager, 12-turn
  control loop, tools, pass-through stop hook).
- Models: Gemini 3.8 Flash as task agent and Gemini 4 Carbon as optimizer
  (with timeout fallback to Gemini 4 Argon on full-module prompts); frozen harnesses then
  run on Gemini 4 Argon without re-tuning.
- Methods: seed once; best of three seed rollouts; prompt-only reflection
  writing rules to `RULES.md`; an unconstrained rewrite of all four files;
  and modular gated evolution, editing one module at a time, accepting it
  only if it passes validation, its new code paths execute and runtime stays
  under 110k tokens per task.
- Held fixed and not: search budgets differ, 24 rollouts for prompt
  reflection and the full rewrite against 100 for gated evolution (table IV).
  Runs per condition are not stated.
- Source quality: limited. Held-out sets of 20 tasks each, one run per
  condition as far as stated, unequal search budgets. Both authors list
  Google on the title page, and the experiments use Google's Gemini models,
  so product interest is possible; funding is not stated.
- Artifacts and reproduction: no repository for the experiment was found in
  the text read; independent reproduction is unknown.

## Evidence

### A prompt rule against empty exits did not stop them; a code check did

- Author's claim, source and locator: "Retries and prompt rules cannot replace
  runtime code" (§VII). With Gemini 3.8 Flash, the seed solved 2 of 40
  held-out tasks; best of three also 2 of 40 at about twice the tokens;
  prompt-only reflection, whose first rule forbids finishing with an empty or
  untested diff, solved 1 of 40, and "unverified cross-repository stops
  double from 15.0% to 30.0%" (§VII, table IV), shares of runs on the 20
  held-out django tasks (3 and 6 of 20 if each task ran once).
- Evidence and conditions: gated evolution's accepted stop hook blocks exit
  unless the diff is non-empty, edited files compile and a post-edit test
  run succeeds; it had no unverified exits.
- Source quality and rationale: limited; counts of 1 or 2 in 40.
- Independent reproduction: unknown.
- Applicability: partial; a small model on Python issue fixing.
- Limitations and unknowns: the prompt rule and the code check differ in
  more than enforcement (the evolved harness also compacted context).
- Relations: none.

### Gated module-by-module evolution matched an unconstrained rewrite at about a tenth of the tokens

- Author's claim, source and locator: the unconstrained rewrite solved 17 of
  40 held-out tasks (42.5%) at 451.6k tokens per task, after raising the turn
  cap from 12 to 28; gated evolution solved 16 of 40 (40.0%) at 46.7k
  (table IV). A proposed increase of the turn cap to 18 raised development
  accuracy but lowered validation accuracy and broke the token cap, so the
  gate rejected it.
- Evidence and conditions: on Gemini 4 Argon without re-tuning, gated
  evolution solved 15 of 40 at 64.8k tokens against 12 of 40 at 284.7k for
  the rewrite and 4 of 40 for the seed.
- Source quality and rationale: limited; one-task differences on 40, and
  gated evolution had four times the search rollouts.
- Independent reproduction: unknown.
- Applicability: direct to the cost of correct context: an evolved harness
  that compacted context and capped turns reached similar success for far
  fewer tokens.
- Limitations and unknowns: the authors' claim that gated evolution
  "outperforms" the rewrite holds for tokens and after model transfer; on
  the original model it solved one fewer task.
- Relations: none.

## Findings

- In a small SWE-bench Lite experiment, a code check stopped premature exits
  that a prompt rule did not, and evolving one harness module at a time
  behind a validation and token gate reached about the success of a full
  rewrite at about a tenth of its tokens.

## Proposals

- Authors' proposals (§IV, §VI), not evaluated as a set: keep edits small
  and tied to recurring failures; accept an edit only if it does not regress
  a validation split and its code actually runs; keep development and test
  tasks separate; keep graders and logs read-only outside the agent's
  sandbox.
