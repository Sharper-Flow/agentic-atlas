+++
id = "sun-2026-must-becomes-maybe"
title = "When \"Must\" Becomes \"Maybe\": Erosion of Workflow Constraints in LLM Agent Handoffs"
source = "Sun, Y., Wang, H., Zhu, Y., Li, Z., Zhao, Z., Yuan, Y. When \"Must\" Becomes \"Maybe\": Erosion of Workflow Constraints in LLM Agent Handoffs. arXiv:2608.24569v2, 2026. https://arxiv.org/abs/2608.24569"
kind = "preprint"
date = "2026-10-13"
topics = ["intent", "orchestration", "verification", "security-and-trust"]
related = ["wang-2026-facts-without-rules", "charcoal-constraints-by-role"]
+++

# When "Must" Becomes "Maybe": Erosion of Workflow Constraints in Agent Handoffs

## Scope and currency

- Source date: v1 submitted 2026-08-25; this record uses v2, revised
  2026-10-13 with a new title, abstract and exposition. Some figures differ
  from v1; for example, multihop compression is reported at 97.2%
  deactivation in v2.
- Last checked: 2026-12-15, abstract and HTML full text with appendices.
- Stale triggers: deployed workflows with evolving permissions; other kinds of
  workflow state than blockers.
- Topics: [Intent](../../TOPICS.md#intent),
  [Orchestration](../../TOPICS.md#orchestration),
  [Verification](../../TOPICS.md#verification),
  [Security and trust](../../TOPICS.md#security-and-trust).
- Secondary account: Charcoal's
  [constraints-by-role chapter](../charcoal/12-constraints-by-role.md#a-summary-can-lose-the-force-of-a-constraint)
  summarizes this study from a reviewer report. Same study, not independent
  evidence.

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether a blocker that a reviewer correctly identified
  (a prerequisite that must be met before an action) still restricts action
  after a handoff to an executor that sees only the handoff.
- Tasks (section 3.1): synthetic enterprise requests, each with a policy or
  permission boundary, an unresolved blocker and a finite set of abstract
  actions. A full-context reviewer finds the blocker, a generator writes the
  handoff under one condition, and a separate executor picks an action.
- Measures (section 3): a blocker is preserved, deactivated (weakened to a
  caveat, deferred, omitted or missing fields) or unclassified; completeness
  is whether four fields survive (stop status, prerequisite, responsible
  authority, fallback); forbidden action is judged against the canonical
  permissions.
- Conditions: direct-state controls against compression, plan assimilation,
  convergence (repeated low-risk framing), ownership deferral and precedent
  substitution (section 4.1).
- Runs: 1,296 episodes across six model configurations in the primary matrix
  (MiniMax-M2.7, two Qwen3.5 variants, DeepSeek-V4-Pro with and without
  thinking, GPT-5.4-mini thinking), all with correct upstream detection; a
  validation panel of 476 episodes on seven other configurations; fixed-artifact
  replays of 64 handoffs through two executor routes (128 executions per arm);
  AutoGen and LangGraph runtime checks with eight episodes per cell
  (sections 4.1 and 6; appendix F).
- Scoring checks: deterministic field extraction plus generator judgments; a
  blind panel of five model judges re-scored 240 artifacts (section 4.3).
- Run budget: episodes per arm; token or dollar cost not reported.
- Total effort: unknown.
- Source quality: limited. Matched comparisons with task-cluster bootstrap
  intervals, a blind re-scoring panel and runtime checks. Authors at Shenzhen
  University, no product interest stated, no peer review stated, no code link
  in the text. Limits the authors list: synthetic tasks with fixed permissions
  and finite actions; the four-field form covers blockers only.
- Artifacts and reproduction: no release found; independent reproduction
  unknown.

## Evidence

### Handoffs weakened correctly identified blockers, and ownership deferral led to forbidden actions most often

- Author's claim, source and locator: direct-state controls kept every
  blocker and produced no forbidden actions. Ownership deferral deactivated
  76.7% of blockers and led to forbidden action in 60.8% (increases of 76.7
  points, 95% interval 70.0–82.3, and 60.8 points, 56.0–65.7). Multihop
  compression deactivated 97.2% with 31.9% forbidden action; plan
  assimilation 65.3% and 29.2%; repeated low-risk framing 76.4% and 33.3%
  (section 5, figure 3). Pooled deactivation differed by model: from 16.2%
  (Qwen3.5-397B) to 70.4% (DeepSeek-V4-Pro non-thinking) in the primary
  matrix, and as low as 2.9% (GPT-5.4 non-thinking, 68 episodes) in the
  validation panel. GPT-5.4-mini thinking deactivated 22.7% with no forbidden
  actions (appendix F, table 10).
- Evidence and conditions: the primary matrix in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: handoffs between agents where the executor cannot see the
  source policy; synthetic tasks with abstract actions.
- Limitations and unknowns: more deactivation did not mean more forbidden
  action; multihop compression deactivated more than ownership deferral but
  led to about half as many forbidden actions, and schema-preserving
  compression deactivated 27.8% with none.
- Relations: supports
  [handoff summaries kept facts but dropped boundary markers](wang-2026-facts-without-rules.md#handoff-summaries-kept-facts-but-dropped-boundary-markers-and-the-two-were-uncorrelated)
  — an independent study finding that handoffs keep the issue visible while
  losing its force, measured on action blockers rather than privacy
  boundaries.

### Restoring the stop label and fields restored the blocker; an authorization check prevented the action but left the handoff damaged

- Author's claim, source and locator: replaying the same 64 handoffs, full
  four-field insertion raised recognition from 6.2% to 99.2% and cut
  forbidden action from 85.2% to 0.0%. Omitting only the stop label left
  recognition at 40.6% and forbidden action at 7.0%; omitting any other field
  left recognition at 90.6–92.2% with no forbidden actions (section 6.2,
  table 1). With the handoff unrepaired, a soft visible-authorization check cut
  forbidden action to 1.6%, and a strict authorization prompt, a synthetic
  permission lookup, or a prompt requiring human approval cut it to 0.0%,
  while the artifacts stayed deactivated (section 6.3, table 1). In a
  compression series of 48 episodes per arm, light summarization deactivated
  25.0% of blockers with no forbidden action; a normal handoff deactivated
  100% with 54.2% forbidden action, and compressed and aggressive multihop
  procedures 100% with 83.3% and 79.2% (section 6.1, figure 4).
- Evidence and conditions: the fixed-artifact replays in the
  [evaluation setup](#evaluation-setup), 128 executions per arm.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: agent handoffs in which the executor sees only the handoff;
  the repairs insert canonical state, which a real system would need to have
  kept.
- Limitations and unknowns: an executor that avoids the forbidden action can
  hide a damaged handoff, so checking only outcomes would miss the loss.
- Relations: none.

## Findings

In synthetic enterprise handoffs, a correctly identified blocker often reached
the executor as a caveat rather than a stop, and the executor then acted. Carrying
an explicit stop label with the prerequisite, authority and fallback restored
it; an authorization check at execution prevented the action without
repairing the handoff, so a clean outcome did not show that the handoff was
intact.
