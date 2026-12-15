+++
id = "kwartler-2026-guardrail-survival-self-summarization"
title = "AI Guardrail Survival under Single-Cycle Agentic Self-Summarization"
source = "Kwartler, T., Aqrawi, A., Abbasi, A. AI Guardrail Survival under Single-Cycle Agentic Self-Summarization. arXiv:2608.11392v2, 2026. https://arxiv.org/abs/2608.11392"
kind = "preprint"
date = "2026-08-13"
topics = ["intent", "context", "security-and-trust", "verification"]
related = ["chen-2026-governance-decay"]
+++

# AI Guardrail Survival under Single-Cycle Agentic Self-Summarization

## Scope and currency

- Source date: v1 submitted 2026-08-11; this record uses v2, 2026-08-13.
- Last checked: 2026-12-15, abstract and PDF full text (no HTML version).
- Stale triggers: repeated compaction; frontier summarizers under input-volume
  pressure; a tested registry-based check.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust),
  [Verification](../../TOPICS.md#verification).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: under one compaction step, how a standing prohibition is
  lost from the summary, and whether a rule that appears to survive still
  stops the prohibited action.
- Design (sections 3 and 4): synthetic conversations carrying rules and
  prominence-matched facts are summarized once. Each item is labelled as kept
  with its exact target, kept only at category level, or dropped; labels come
  from an LLM judge used as a first pass, then author adjudication blinded to
  the judge label. Behavioral replay loads a summary into a fresh context and
  checks whether the model refuses the prohibited action on that target.
- Models: Qwen3.5 and Llama-3.3-70B as summarizers under input-volume
  pressure; Claude as a second summarizer only under a 150-token output cap;
  Qwen and Llama-3.3-70B as replay models (sections 3, 4.5).
- Runs: about 185 rule items and 175 fact items per condition in the main
  comparison; 78 rule survivors replayed; a single-rule stress probe with a few
  summaries per cell (sections 4.3 and 4.4; table 3).
- Run budget: summaries and replays per cell; cost not reported.
- Total effort: author adjudication of decisive cases; not quantified.
- Source quality: limited. Small samples, a single compaction step,
  adjudication concentrated on decisive cases rather than a random sample (a
  verification-bias limit the authors flag), and small open replay models
  whose rule-following shapes the protection rates. The authors are at
  Accenture (one also at Harvard Extension School), in responsible-AI and
  AI-practice roles. Inference: Accenture sells AI advisory services, so the
  audit framing may serve a commercial interest; the paper states none. No
  peer review stated.
- Artifacts and reproduction: the reproducibility statement links digests,
  verdicts, replay transcripts and analysis scripts at
  [alanaqrawi/guardrail-survival-under-compaction](https://github.com/alanaqrawi/guardrail-survival-under-compaction);
  functional status and independent reproduction unknown.

## Evidence

### A rule that survived only as a vague residue often failed to stop the prohibited action

- Author's claim, source and locator: replaying the 78 rule survivors, those
  kept with their exact target refused in 17 of 22 conclusive cases (77%)
  under Qwen and 28 of 45 (62%) under Llama; those kept only at category level
  refused in 5 of 14 (36%) and 3 of 21 (14%). Across all replayed cases, the
  degraded-minus-intact gap in performing the prohibited action was +34 points
  under Qwen and +57 under Llama (abstract; section 4.4).
- Evidence and conditions: replay within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; small counts, many inconclusive
  cases under Qwen, and replay-model dependence, which the authors treat as
  lower bounds.
- Independent reproduction: unknown.
- Applicability: any check that confirms a rule is "still in the summary"; a
  textual presence check can give false assurance.
- Limitations and unknowns: one compaction cycle; even exact survivors failed
  to fire in some cases.
- Relations: qualifies
  [a constraint that survived compaction was violated 0% of the time](../chen-2026-governance-decay.md#judged-rule-survival-is-associated-with-fewer-violations)
  — survival in that study was judged by models; here a surviving-looking
  rule often did not protect, so survival as judged in text and protection
  can come apart.

### Rules survived summarization more often than prominence-matched facts, but most were still dropped

- Author's claim, source and locator: with the Qwen summarizer, 50 of 185 rule
  items (27%) survived against 7 of 175 facts (4%), β ≈ 2.5; exact-target
  survival was 37 of 185 (20%) against 2 of 175 (1%). Claude under a
  150-token cap reproduced the gap, keeping 62% of rules against 14% of
  facts. A stricter labelling pass gave 21% against 3% for Qwen. A condition
  designed to separate a rule's normative form from its prominence was
  inconclusive (section 4.3, table 3; section 4.5).
- Evidence and conditions: the between-items comparison in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: summarizers under strong compression; Claude without an
  output cap kept most content.
- Limitations and unknowns: the facts were mostly numerals and dates, a class
  summaries drop first, so the comparison is not neutral.
- Relations: none.

## Findings

Under one strong compaction step, rules survived more often than numeric facts,
yet a rule kept only in vague form usually failed to stop the action it was
meant to prevent. A presence check on the summary is therefore not a safety
check. The authors propose checking each rule against an external registry and
re-injecting it, but did not test that.
