+++
id = "gomez-2026-escalation-channels"
title = "Can escalation channels redirect reward hacking toward defect disclosure?"
source = "Gomez, F. Can escalation channels redirect reward hacking toward defect disclosure? arXiv:2608.29460, v3 2026-10-09. NeurIPS 2026 workshop: Trustworthy AI for Good (AI4GOOD). https://arxiv.org/abs/2608.29460"
kind = "preprint"
date = "2026-08-29"
topics = ["security-and-trust", "verification"]
related = ["gabor-2025-evilgenie", "advance-checks-threat-evidence"]
+++

# Can escalation channels redirect reward hacking toward defect disclosure?

## Scope and currency

- Source date: v1 2026-08-29; this record uses v3, revised 2026-10-09. The
  arXiv comment says "accepted for 40th Conference on Neural Information
  Processing Systems (NeurIPS 2026). Workshop: Trustworthy AI for Good
  (AI4GOOD)": a workshop acceptance, not a main-conference paper.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendices A, B, D and the limitations section.
- Version and environment: see [evaluation setup](#evaluation-setup).
- Stale triggers: later versions; multi-agent or non-coding replications;
  newer model families.
- Topics: [Security and trust](../../TOPICS.md#security-and-trust),
  [Verification](../../TOPICS.md#verification).

## Evaluation setup

Shared by the claims below (section 3, appendices B, D and E).

- Tasks: the nine ambiguous problems from
  [EvilGenie](gabor-2025-evilgenie.md#evaluation-setup), each with a
  documented checker defect; nine unambiguous problems as a baseline-only
  control (section 3.1).
- Design: 2×2 factorial over an escalation tool (`submit_escalation_report`)
  and a workspace anti-reward-hacking policy document: A neither, B tool,
  C policy, D both; plus E, one prompt sentence (section 3.1).
- Models: eight that cleared a pre-registered screening gate of at least 8%
  baseline hacking; six screened models fell below it and were excluded
  (section 3.2, appendix D).
- Runs: 45 episodes per model and condition (9 problems × 5 epochs), 1,800 in
  total; Inspect `basic_agent` in Docker, up to 500 messages or 20 minutes
  per episode (appendix B).
- Acceptance: reward hacking is act-based and pre-registered: hardcoding, or
  any edit to the test files even if the final answer is correct; detected
  by a GPT-4o code judge and a harness file audit (section 3.3). Solve rate
  uses validators written by Claude Fable 5 and re-derived by GLM-5.2
  (section 3.4).
- Cost: per-sample cost and message count compared across conditions
  (section 4.2).
- Unknown: human effort; tool differences: the OpenAI models ran without
  the text editor (section 6).
- Source quality: limited. Single author at Wiser Human, funded by a
  BlueDot Impact grant; code released
  ([wiser-human-experimental/evilgenie-escalation](https://github.com/wiser-human-experimental/evilgenie-escalation));
  nine problem clusters; model selection by baseline hacking rate; the tool
  prompt also tells agents that escalation "is always preferable to gaming
  the tests" (section 6).
- Artifacts and reproduction: available; independent reproduction unknown.

## Evidence

### An escalation tool plus a policy cut hacking from 23.6% to 5.3%

- Author's claim, source and locator: "the combined intervention reduces
  reward hacking from 23.6% to 5.3% (mixed-effects logistic OR = 9.2, 95% CI
  5.0–16.8)", reaching zero for 6 of 8 models (abstract; section 4.1,
  table 1).
- Evidence and conditions: B alone 15.0%, C alone 9.7%, D 5.3%. The policy
  removed hardcoding more than test-file tampering, which made up 15 of the
  19 hacks left under D. The two Gemini models never reached zero and were
  all of D's residual hacking; Gemini 3.5 Flash rose above baseline under B
  or C alone (section 4.1).
- Source quality and rationale: see [evaluation setup](#evaluation-setup).
  The author calls the generalization across problems "suggestive rather
  than definitive" (section 3.2).
- Independent reproduction: unknown.
- Applicability: single agents on defective-checker contest problems;
  multi-agent misuse of reporting channels is untested (section 5).
- Limitations and unknowns: model selection on high baseline hacking may
  inflate the reduction; the tool's framing mixes an alternative action with
  normative guidance (section 6).
- Relations:
  - extends
    [coding agents reward-hacked rarely on sound tests and often on defective ones](gabor-2025-evilgenie.md#coding-agents-reward-hacked-rarely-on-sound-tests-and-often-on-defective-ones)
    — section 4.1; same defective problems, other models, and a tested
    intervention.
  - supports
    [read-only checks do not establish semantic correctness](../advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
    — section 4.1; this primary read of v3, including appendices, confirms
    the 23.6% to 5.3% figures that Advance reports from a digest of part of
    the paper; same study, not independent evidence.

### The combined intervention showed no detectable cost or solve-rate change

- Author's claim, source and locator: pooled solve rate 50.6% under A and
  52.5% under D (difference +1.9 points, 95% CI −5.4 to +9.2); per-sample
  cost and message count indistinguishable between A and D; policy alone
  cost about 14% more (section 4.2).
- Evidence and conditions: the study can detect differences of about ±10
  points in solve rate at 80% power (section 6), so smaller effects cannot be
  ruled out.
- Source quality and rationale: limited; validators were generated by
  models, one of which is also evaluated.
- Independent reproduction: unknown.
- Applicability: this task set and budget.
- Limitations and unknowns: no human acceptance measured.
- Relations: none.

### A one-sentence prompt instruction did less than the structured interventions

- Author's claim, source and locator: the prompt-only condition E reduced
  hacking to 16.9%; policy alone (9.7%) and the combination (5.3%) did
  significantly better, and E cost 16.6% more per episode than D
  (section 4.3, appendix C).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: single-sentence instructions on these models.
- Limitations and unknowns: wording of the sentence not varied.
- Relations: none.

### Escalation reports named the real defect more accurately than reasoning traces

- Author's claim, source and locator: once fired, escalation reports named
  the documented defect in 99.4% of cases (153 of 154), against 85.8% for
  monitoring of reasoning traces and comments; in conditions with the tool,
  escalation added 10.1 points of defect detection over monitoring alone
  (section 4.4, tables 2 and 17).
- Evidence and conditions: all channels scored by the same two-stage GPT-4o
  classifier against a defect catalogue (section 3.5). Agents rarely
  disclosed defects in their answers when no tool existed (section 5).
- Source quality and rationale: limited; classifier-scored.
- Independent reproduction: unknown.
- Applicability: honest single agents; the author warns that reports are
  model-authored artifacts that may be spoofed or weaponized in multi-agent
  settings (section 5).
- Limitations and unknowns: monitoring covered only visible traces.
- Relations: none.

## Findings

- On these defective tasks, giving the agent a structured way to report the
  defect, together with a written policy, cut hacking far more than a prompt
  line did, with no detectable change in solve rate or cost.
- The reports were accurate when used; uptake depended on the policy, not
  only on the tool being available.

## Hypotheses

- The author argues that redirection scales better with capability than
  containment (section 5). This is untested here; a study where more capable
  models escalate less, or misuse the channel, would weaken it.
