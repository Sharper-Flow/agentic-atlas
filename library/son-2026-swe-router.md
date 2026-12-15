+++
id = "son-2026-swe-router"
title = "SWE-Router: Routing in Multi-turn Agentic Software Engineering Tasks"
source = "Son, S., Yoon, S., Tang, J., Wang, S., Wolf, L., Bogunovic, I. SWE-Router: Routing in Multi-turn Agentic Software Engineering Tasks. arXiv:2607.00053, 2026-06-30. https://arxiv.org/abs/2607.00053"
kind = "preprint"
date = "2026-06-30"
topics = ["cost-and-models", "orchestration"]
related = ["zhou-2026-timeout-cascades", "advance-execution-model-slots"]
+++

# SWE-Router: Routing in Multi-turn Agentic Software Engineering Tasks

## Scope and currency

- Source date: 2026-06-30 (version 1).
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices A (data and splits), B (full results), C (proof) and D.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: the arXiv comment names the 5th Deep Learning for
  Code Workshop at ICML 2026; acceptance terms are not stated.
- Stale triggers: realized dollar savings at a chosen threshold, more model
  pairs, or a repository-disjoint SWE-bench test.
- Topics: [Cost and models](../TOPICS.md#cost-and-models),
  [Orchestration](../TOPICS.md#orchestration).

## Evaluation setup

Shared by the claims below (section 5 and appendix A).

- Evaluation target: a routing policy over recorded trajectories. A cheap
  model runs K turns in mini-SWE-agent (75-step budget); a 7B value head
  (Qwen2.5-Coder-7B with a LoRA classification head) reads the partial
  trajectory and either lets the cheap model continue or restarts the task
  on the strong model. The K cheap turns are counted in an escalated run's
  cost.
- Pairs: gpt-5-mini or deepseek-v3.2 as the cheap model, with
  gemini-3-pro-preview as the strong one. On all 500 SWE-bench Verified
  issues these cost $16.6, $22.6 and $391.3 in total and resolved 55.6%,
  62.4% and 70.4% (appendix A, table 1). The text says four models were
  run; table 1 shows three.
- Splits: SWE-Smith train, validation and test from disjoint repository
  sets; for SWE-bench Verified, four fifths of the issues enter training,
  leaving 100 held-out issues, from repositories also seen in training.
- Baselines: three prompt-only routers on text embeddings and the authors'
  own router at K = 0 (issue text only).
- Measures: AUROC of the value head, and Route-AUC, the normalized area
  under the cost-versus-resolved curve as the threshold is swept (0 is
  cost-proportional interpolation; 1 is the strong model's resolved rate at
  the weak model's cost). Dollar savings at a deployed threshold are not
  reported.
- Not reported: repeated runs, confidence intervals or significance tests
  for Route-AUC, although the text calls the gains significant.
- Source quality: limited. A clean temporal versus prompt-only comparison
  and released trajectories are strengths; a 100-issue held-out set, two
  pairs and no uncertainty are limits. Authors are at University College
  London, UNIST, PSL Research University and the University of Basel; no
  product interest is stated.
- Artifacts and reproduction: the trajectory dataset is said to be released
  (not checked). Independent reproduction: unknown.

## Evidence

### Routing after a few cheap turns beat prompt-only routers on held-out SWE-bench Verified

- Author's claim, source and locator: on the 100 held-out SWE-bench
  Verified issues, Route-AUC reached 0.780 at K = 2 for deepseek-v3.2, 15.3
  points above the issue-only router (0.627), and 0.694 at K = 3 for
  gpt-5-mini, against at most 0.565 for the prompt-only baselines. For some
  thresholds the routing curve passed the strong model's resolved rate,
  because the two models solve different subsets (section 5.3, figure 2;
  appendix B, table 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: escalation between a cheap and a strong model on issue
  resolution. It shows the decision can be learned from early turns; it
  does not give a saving in dollars.
- Limitations and unknowns: the held-out issues share repositories with
  training issues; AUROC of the value head did not track routing
  performance closely.
- Relations: none.

### On repository-disjoint SWE-Smith tests the gain did not hold for one pair

- Author's claim, source and locator: on the SWE-Smith test split, drawn
  from repositories unseen in training, the gpt-5-mini router scored a
  Route-AUC of 0.547 at K = 3, below the issue-only router (0.626) and the
  best embedding baseline (0.604); the authors attribute this to
  distribution shift between repository sets (appendix B, table 2).
- Evidence and conditions: SWE-Smith test, about 170 to 346 instances per
  model.
- Source quality and rationale: limited; a negative result reported in the
  appendix table caption.
- Independent reproduction: unknown.
- Applicability: a trained router may not transfer to unseen repositories.
- Limitations and unknowns: for deepseek-v3.2 the SWE-Smith test
  Route-AUC was 0.547 to 0.571 across K, also not above the issue-only
  router (0.555) by much.
- Relations: none.

## Findings

A value head reading a cheap model's first few turns chose when to escalate
to a strong model better than routers that read only the issue, on 100
held-out SWE-bench Verified issues for two model pairs. On repositories
unseen in training the advantage disappeared for one pair and was small for
the other. The paper reports routing curves, not realized savings, and no
uncertainty.
