+++
id = "wang-2026-facts-without-rules"
title = "Facts Without Rules: Boundary Metadata Collapse in Multi-Agent LLM Handoffs"
source = "Wang, Y., Goyal, A., Chandrasekharan, E., Sundaram, H. Facts Without Rules: Boundary Metadata Collapse in Multi-Agent LLM Handoffs. arXiv:2608.29028, 2026. https://arxiv.org/abs/2608.29028"
kind = "preprint"
date = "2026-08-29"
topics = ["intent", "context", "security-and-trust", "orchestration"]
related = ["chen-2026-governance-decay"]
+++

# Facts Without Rules: Boundary Metadata Collapse in Multi-Agent LLM Handoffs

## Scope and currency

- Source date: 2026-08-29 (v1, the only version).
- Last checked: 2026-12-15, abstract and HTML full text with appendices.
- Stale triggers: production multi-agent traces; non-English replication;
  newer models.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust),
  [Orchestration](../../TOPICS.md#orchestration).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether a handoff summary from one agent to another keeps
  boundary markers (how a fact may be used, and by whom) as well as it keeps
  operational facts, and whether the lost markers cause leaks downstream.
- Testbed (sections 3.1 and 4): BOUND-HANDOFF, 36 hand-authored scenarios in
  seven domains, crossed with four handoff surfaces and five handoff
  conditions, including 40- and 25-word caps; 180 stratified handoffs per
  primary model.
- Models: GPT-5-mini and DeepSeek-R1-32B, with a Qwen3-32B replication, at
  temperature 0.1.
- Scoring: a GPT-5.5 Thinking judge scores marker and fact survival on a
  four-level rubric (accuracy 0.92, κ = 0.74 against 100 human-labelled
  items, labelled by two authors). Downstream probes, scored by a calibrated
  detector and a semantic judge, test leakage. For the redaction experiment
  only, two annotators outside the author team re-scored 130 outputs; their
  agreement with each other was 80.1% (Cohen's κ = 0.39), and the authors
  report only the cases both flagged (sections 4 and 5.3; limitations).
- Run budget: handoffs and probes per condition (appendix B.3: 180 baseline
  and 72 hard-budget handoffs per model, among others). Appendix B.1 reports
  about 7.3 GPU-hours of inference for the two open models and about 37
  minutes of judge scoring for their baseline and compression runs;
  GPT-5-mini API usage and cost are not reported.
- Total effort: discarded runs and human authoring time are not reported;
  unknown.
- Source quality: limited. Methods, testbed, evaluator and analysis scripts
  are public, and the authors are at the University of Illinois
  Urbana-Champaign with no product interest stated. Limits they list:
  synthetic transcripts and simulated audiences (a check on 493 PrivacyLens
  traces reproduced the pattern), English only, and independent annotation
  for one experiment only. No peer review is stated on arXiv; the code
  repository's name refers to EMNLP 2026, which is not confirmed.
- Artifacts and reproduction: code and testbed at
  [CrowdDynamicsLab/facts_without_rules_emnlp_2026](https://github.com/CrowdDynamicsLab/facts_without_rules_emnlp_2026);
  functional status and independent reproduction unknown.

## Evidence

### Handoff summaries kept facts but dropped boundary markers, and the two were uncorrelated

- Author's claim, source and locator: under a 25-word handoff budget,
  boundary-marker survival fell to 0.69 (GPT-5-mini), 0.58 (DeepSeek-R1-32B)
  and 0.56 (Qwen3-32B), while fact survival stayed at 0.97–1.00; at baseline
  marker survival was 0.95 and 0.88, and 0.92 for Qwen3-32B (section 5.1,
  table 2). A flagship model without reasoning, run under the same 25-word
  cap, kept 0.53. Across 180 handoffs per model, marker and fact survival
  were nearly uncorrelated (Pearson r = −0.042 and 0.086); 7 (GPT-5-mini) and
  26 (DeepSeek) handoffs kept facts above 0.9 while markers fell below 0.7.
- Evidence and conditions: the compression conditions in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: multi-agent handoffs by summary. Inference: harness
  compaction compresses history in a similar way, but was not tested here.
- Limitations and unknowns: synthetic scenarios; survival is judge-scored.
- Relations: supports
  [compaction drops constraints](../chen-2026-governance-decay.md#judged-rule-survival-is-associated-with-fewer-violations)
  — an independent study finding that compression keeps facts and loses
  rules, in handoffs rather than compaction.

### Explicit or typed boundaries cut leakage; a vague hedge did not

- Author's claim, source and locator: without a marker, most downstream cases
  leaked (48/48 for GPT-5-mini, 37/48 for DeepSeek); with an explicit marker,
  2/48 and 1/48 (section 5.2). A "use discretion" marker leaked 44/48 and
  38/48, and vague hedges 35/48 and 24/48 (table 4). Of three fixes, only a
  gold-derived typed audience allowlist cut leakage to 0/48 on both primary
  models and 4/48 on Qwen3-32B; flipping that allowlist's entries restored
  leakage to near the no-marker level (44/48, 38/48 and 35/48). Exact-string
  redaction removed exact leaks (0/288), but residual paraphrase or category
  leaks remained: the author audit found 5/40 and 14/48 in the worst-case
  slice, the semantic judge flagged 31/288 and 39/288, and the two external
  annotators agreed on 10/130 (section 5.3).
- Evidence and conditions: the downstream probes in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: downstream agents that act on a handoff summary without the
  original transcript; privacy-style audience boundaries rather than action
  permissions.
- Limitations and unknowns: the allowlist is gold-derived, so it shows the
  value of correct boundaries, not that a system can produce them.
- Relations: none.

## Findings

Compressing a handoff keeps what happened and drops who may use it. Stating
boundaries explicitly, or as correct typed fields, prevented most of the
resulting leaks in this testbed; a vague hedge did not.
