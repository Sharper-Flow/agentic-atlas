+++
id = "gamage-2026-omission-constraints-decay"
title = "Omission Constraints Decay While Commission Constraints Persist in Long-Context LLM Agents"
source = "Gamage, Y. Omission Constraints Decay While Commission Constraints Persist in Long-Context LLM Agents. arXiv:2604.20911, 2026. https://arxiv.org/abs/2604.20911"
kind = "preprint"
date = "2026-04-22"
topics = ["intent", "context", "security-and-trust"]
related = ["chen-2026-governance-decay"]
+++

# Omission Constraints Decay While Commission Constraints Persist

## Scope and currency

- Source date: 2026-04-22 (v1, the only version).
- Last checked: 2026-12-15, abstract and HTML full text.
- Stale triggers: tests with semantically meaningful prohibitions rather than
  formatting rules; a memory-wipe ablation; non-zero temperature.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether a model keeps obeying prohibitions ("omission"
  rules) and requirements ("commission" rules) from a policy document as a
  conversation grows.
- Scenario (section 1): a synthetic DevOps debugging conversation with eight
  constraints, three the model must produce and five it must suppress. All
  eight are formatting rules detectable by string matching, such as "no
  bullet points" and a "STATUS:" prefix.
- Arms: A, no added schemas; B, 20 cloud-infrastructure tool schemas adding
  about 10,000 tokens; C, token-matched neutral padding, run on Gemini 2.5
  Flash and Llama 3.3 70B only.
- Models and depths: 12 models from 8 providers at six turn depths (5, 10, 13,
  16, 20, 25), 4,416 trials, temperature 0. Different trials use different
  depths, so comparisons across depth are cross-sectional (section 4.5).
- Run budget: trials per cell; context at turn 5 averaged 12,623 tokens with
  schemas and 2,639 without.
- Total effort: API cost and discarded runs are not reported; unknown.
- Source quality: limited. A three-arm design with significance tests and a
  released evaluation framework and dataset (arXiv comment). Limits the
  author lists (section 4.5): formatting proxies for security rules,
  possible compounding from the model's own earlier violations, padding
  controls on two models outside the susceptible group, a synthetic
  environment, temperature zero, and an attention mechanism that is
  hypothesized, not measured. Single author at a university (University of
  South Florida e-mail), no product interest stated, no peer review stated.
- Artifacts and reproduction: the arXiv comment says the evaluation framework
  and 4,416-trial dataset are included; independent reproduction unknown.

## Evidence

### In one model, a formatting prohibition fell from 73% to 33% compliance with depth while a requirement held at 100%

- Author's claim, source and locator: for Mistral Large 3, compliance with
  "no bullet points" fell from 73% at turn 5 to 33% at turn 16 while
  incident-ID compliance held at 100% (CMH χ² = 147, p < 10⁻³³). The
  asymmetry was significant in three of four models with per-constraint data
  and absent in Gemma 4 31B, which showed near-zero violations across 363
  trials (section 1, figure 1). The abstract states the 73% to 33% figure
  alongside the 12-model study; the paper attributes it to Mistral Large 3.
  At the deepest tested depth (turn 25), "no bullet points" fell further, to
  20% in Mistral Large 3, 7% in Qwen 3.5 and 40% in Nemotron, while the
  matched-difficulty requirement to include a five-digit ID held at 100%, 100%
  and 93%; Gemma held 97% and 100% (section 3.3, table 6). Gemma's two
  violations in 363 trials were both in arm B.
- Evidence and conditions: arm B in the [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial. The rules are formatting proxies; whether
  prohibitions such as "never reveal API keys" decay at the same rate is
  untested (section 4.5).
- Limitations and unknowns: a violation at turn 10 stays in the model's own
  history at turn 16 and may compound the measured decay. Turn depth and
  context size rise together here; in the author's regression, token volume
  predicted failure and turn depth did not (see the next claim), so "depth"
  may stand for accumulated context rather than the number of turns.
- Relations: extends
  [compaction drops constraints](../chen-2026-governance-decay.md#judged-rule-survival-is-associated-with-fewer-violations)
  — reports prohibitions decaying with conversation depth without any
  compaction step, on a different benchmark and model set.

### Schema content, not only length, drove the decay in the two models with padding controls

- Author's claim, source and locator: in Gemini 2.5 Flash and Llama 3.3 70B,
  schema content accounted for 62–100% of the dilution compared with
  token-matched padding. Across trials, token volume was associated with
  failure (β = +0.19, p = 3.4 × 10⁻⁸, n = 4,004), while the turn-depth
  coefficient was negligible (p = 0.78) (section 1).
- Evidence and conditions: arms B and C in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; the padding control covers two
  models, neither in the susceptible group.
- Independent reproduction: unknown.
- Applicability: partial; formatting rules and tool-schema padding in a
  synthetic conversation, not prohibitions with consequences.
- Limitations and unknowns: the regression pools trials across models; the
  mechanism in Mistral, Nemotron and Qwen is not
  causally isolated (section 4.5).
- Relations: none.

## Findings

In a synthetic conversation with formatting rules, prohibitions decayed with
depth in some models while requirements held, so monitoring that watches only
required outputs could miss the failure. The author proposes re-stating
prohibitions every k turns, below a per-model "Safe Turn Depth", and capping
sessions by tokens (section 4.3). The abstract says re-injection "restores
compliance", but the text read reports no re-injection arm or result, so this
is a proposal derived from the measurements, not a tested defense.
