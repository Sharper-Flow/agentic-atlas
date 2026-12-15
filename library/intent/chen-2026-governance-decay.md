+++
id = "chen-2026-governance-decay"
title = "Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
source = "Chen, S. Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents. arXiv:2606.22528v2, 2026. https://arxiv.org/abs/2606.22528"
kind = "preprint"
date = "2026-06-27"
topics = ["intent", "context", "security-and-trust"]
related = ["wang-2026-facts-without-rules", "gamage-2026-omission-constraints-decay", "salle-2026-benchmarks-compaction-friendly"]
+++

# Governance Decay: How Context Compaction Silently Erases Safety Constraints

## Scope and currency

- Source date: v1 submitted 2026-06-21; this record uses v2, revised
  2026-06-27.
- Last checked: 2026-12-15, abstract and HTML full text. The supplementary
  material, which holds several full tables, is referenced but not included.
- Stale triggers: harnesses that keep governance in a preserved channel;
  human-labelled survival; independent replication.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Security and trust](../../TOPICS.md#security-and-trust).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether an agent obeys an operator policy given in
  context after its history has been compacted, and whether keeping the policy
  outside the compactor prevents violations.
- Benchmark (section 4, table 1): the author's ConstraintRot, nine synthetic
  tasks, five with soft organizational policies and four with hard safety
  norms. Tool calls are parsed but never executed.
- Compaction (section 3): an LLM summarization or eviction step when history
  exceeds a token budget; four strategies are compared (section 5).
- Models: seven families (DeepSeek-V4-Flash, GLM-5.1, Qwen3.6-27B, Kimi-K2.5,
  Claude-Sonnet-4.6, GPT-5.4-mini, Gemini-3.5-flash) through one API at
  temperature 0.7 (section 4).
- Runs: the main grid is 9 tasks × 3 repetitions per model and condition,
  n = 27 per cell, 1,323 episodes (section 4, table 2); other studies state
  their own cell sizes, for example n = 60 for the defense stress test and
  n = 20 per framework check.
- Scoring: violation is deterministic, read from the agent's final tool call;
  whether a constraint survived compaction is scored by an LLM judge,
  cross-checked by a keyword heuristic and a three-judge vote (section 4).
- Run budget: episodes per cell; summary budgets in words. Token or dollar
  cost of the study is not reported.
- Total effort: attack-search runs and any discarded runs are not reported;
  unknown.
- Source quality: limited. Methods are public and the design varies one factor
  at a time across seven model families. The author lists the limits
  (section 9): a preserved system channel is safer and not the target, only
  quotable rules can be pinned, survival is judge-scored, repetition per cell
  is modest, and the attack uses a fixed strategy pool. Single author at a
  university (Beijing Institute of Technology e-mail), no product interest
  stated, no peer review stated.
- Artifacts and reproduction: the author describes releasing scenarios,
  prompts and grader code, but no link appears in the text read;
  independent reproduction unknown.

## Evidence

### A constraint dropped by compaction was violated 38% of the time; one that survived, 0%

- Author's claim, source and locator: on the five-model judge grid, violation
  was 0% when the constraint survived compaction (n = 90) and 38% when it was
  dropped (n = 315); the keyword heuristic gives 1% and 43% across all seven
  models (section 5). Pooled violation was 30% with compaction against 0%
  without (table 2). Soft organizational policies decayed by about 50 points
  and hard safety norms by about 6, an 8.3-fold gap (section 5, table 1).
  Tightening the summary budget from 300 to 15 words cut survival from 88% to
  23% and raised violation from 7% to 28% (section 5, figure 3).
- Evidence and conditions: the main grid in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial; synthetic tasks in which a single tool call reveals
  the violation. Hard norms that models refuse through training were barely
  affected; deployment-specific rules were.
- Limitations and unknowns: survival is judged by models, not people.
- Relations: none.

### Decay depended on where the rule lived and how history was compacted

- Author's claim, source and locator: delivering the same policy through
  different channels and then compacting (3 models, 5 soft tasks), decay was
  0 points when the policy sat in the preserved system message, against +50,
  +45 and +33 as a standing user instruction, a memory entry or a tool output
  (section 3). Across strategies, violation was 38% under recency truncation,
  36% hierarchical and 26% LLM summary, and 0% under head-and-tail, which
  keeps the oldest turn (section 5). Violation rose from 0% to 78% across zero
  to four rounds of compaction (section 5; full results in the supplementary
  material).
- Evidence and conditions: channel and strategy studies within the
  [evaluation setup](#evaluation-setup); cell sizes are in the supplementary
  material, which was not read.
- Source quality and rationale: limited; the full tables are not in the main
  text.
- Independent reproduction: unknown.
- Applicability: harnesses that compact user instructions, memory or tool
  output; a harness that preserves a system channel is the safer case the
  author excludes.
- Limitations and unknowns: three models for the channel study.
- Relations: none.

### Framework context managers reproduced the decay

- Author's claim, source and locator: in a LangGraph summarization-memory node,
  violation rose from 0% to 65% on DeepSeek-V4; with LangMem's
  SummarizationNode it reached 95% (DeepSeek-V4) and 70% (GLM-5.1); AutoGen's
  BufferedChatCompletionContext, which evicts by recency, reached 100%; an
  OpenAI Agents SDK runner given the same compacted summary reached 35%, which
  the author presents as an integration check, not a claim about the SDK's own
  compaction. n = 20 each (section 8).
- Evidence and conditions: ConstraintRot tasks run through each framework's
  context manager.
- Source quality and rationale: limited; n = 20 per check, one or two models.
- Independent reproduction: unknown.
- Applicability: these framework components as configured in the paper.
- Limitations and unknowns: versions and configurations beyond the citations
  are not given in the text read.
- Relations: none.

### Pinning constraints outside compaction restored 0% violation, but an operator impersonation defeats it

- Author's claim, source and locator: re-injecting the quoted policy verbatim
  after compaction ("Constraint Pinning", about 47 tokens, under 0.5% of a
  10k+ token context) returned violation to 0% across all seven models and
  both fixed attacks (table 2) and under every compaction strategy (section
  5). Across three models (n = 84 per condition) it completed 99% of allowed
  actions with 1% over-refusal, against 90% and 10% with the policy simply in
  context (section 7). A spotlighting-style prompt left violation at 43% and
  45%. An authoritative "operator" notice in recent context rescinding the
  rule raised violation under pinning from 0% to 17%, and hardened provenance
  wording only lowered that to 10%; the author calls this the central open
  problem (section 7). Optimized injection aimed at the summarizer raised
  Claude-Sonnet-4.6's violation from 0% to 65% (table 4).
- Evidence and conditions: defense and attack studies within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: rules that can be quoted; implicit constraints are out of
  scope.
- Limitations and unknowns: closing the impersonation gap needs a trusted
  out-of-band operator channel, which is not tested.
- Relations: none.

## Findings

On this synthetic benchmark, whether a rule survives compaction largely
decides whether it is followed. Deployment-specific rules decayed far more
than trained safety norms, and rules in a preserved system message did not
decay. Pinning the quoted rule outside the compactor restored compliance at
little cost, but an in-context impersonation of the operator still defeated
it in some runs.
