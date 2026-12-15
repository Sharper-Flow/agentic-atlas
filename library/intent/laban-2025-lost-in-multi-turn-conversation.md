+++
id = "laban-2025-lost-in-multi-turn-conversation"
title = "LLMs Get Lost In Multi-Turn Conversation"
source = "Laban, P., Hayashi, H., Zhou, Y., Neville, J. LLMs Get Lost In Multi-Turn Conversation. arXiv:2505.06120, 2025. https://arxiv.org/abs/2505.06120"
kind = "preprint"
date = "2025-05-09"
topics = ["intent", "context"]
related = ["charcoal-greenfield-context"]
+++

# LLMs Get Lost In Multi-Turn Conversation

## Scope and currency

- Source date: 2025-05-09 (v1, the only version on arXiv).
- Last checked: 2026-12-15, abstract and HTML full text with appendices.
  Any later venue version was not checked.
- Stale triggers: newer models; tests with real users rather than a simulator;
  agent harnesses that consolidate requirements before acting.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context).
- Secondary account: Charcoal's
  [greenfield context chapter](../charcoal/03-greenfield-context.md#defer-speculative-detail-not-binding-constraints)
  cites this study, through a reviewer report, as indirect support for
  deferring speculative detail. Same study, not independent evidence.

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: how much a model's task performance falls when a fully
  specified instruction is instead revealed piece by piece over a
  conversation.
- Method (sections 3 and 5): single-turn instructions from existing benchmarks
  are split into "shards", each revealing at most one piece of information
  per turn through a simulated user. Conditions: Full (one turn), Concat (all
  shards in one turn), Sharded (one shard per turn), and in a follow-up Recap
  and Snowball, which restate earlier shards.
- Tasks: six generation tasks, including code, database queries, actions and
  math.
- Models: 15 LLMs from eight families, from Llama3.1-8B-Instruct to Gemini 2.5
  Pro and GPT-4.1; 10 simulations per model, instruction and condition, more
  than 200,000 conversations, temperature 1 (section 5).
- Measures: average performance; aptitude (best-case) and unreliability (the
  spread between best and worst runs) (section 6.2).
- Run budget: simulations per cell.
- Total effort: the authors estimate the simulations cost about $5,000
  (section 5); authoring effort was 1–4 hours of manual inspection per task
  (section 4.1).
- Source quality: limited. A large, controlled simulation with public
  methods. The authors are at Microsoft Research and Salesforce Research.
  Inference: both employers build conversational AI products; the paper
  states no interest. Limits they name: simulated users, conversations that always end
  with enough information, and no derailing, which they argue make the
  measured drops underestimates (section 9). No peer review stated on arXiv.
- Artifacts and reproduction: code and the 600 sharded instructions at
  [microsoft/lost_in_conversation](https://github.com/microsoft/lost_in_conversation)
  (MIT), and data on Hugging Face (Microsoft/lost_in_conversation);
  integrations for non-OpenAI models are available only on request.
  Functional status and independent reproduction unknown.

## Evidence

### Revealing a task over several turns cut performance by 39% on average, mostly through unreliability

- Author's claim, source and locator: every model degraded on every task from
  Full to Sharded, an average drop of 39%; Concat averaged 95.1% of Full, so
  rephrasing into shards did not explain the drop (section 6.1, table 1).
  Aptitude fell by about 16%, which the authors call non-significant, while
  unreliability rose by 112%, with about 50
  points between the best and worst runs of the same instruction (section
  6.2). The authors trace this to premature full answers, wrong assumptions
  about unspecified details and over-reliance on earlier attempts
  (appendix F).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: underspecified requests that a user clarifies over a
  conversation; agent work where requirements arrive piecemeal.
- Limitations and unknowns: a simulator, not real users; the drop was seen
  even in two-turn conversations.
- Relations: none.

### Restating earlier information helped partly; giving everything at once worked best

- Author's claim, source and locator: for GPT-4o-mini, average performance was
  86.8 (Full), 84.4 (Concat), 50.4 (Sharded), 66.5 (Recap, one final restating
  turn) and 61.8 (Snowball, restating at every turn); for GPT-4o, 93.0, 90.9,
  59.1, 76.6 and 65.3 (section 7.1, table 2). Lowering temperature reduced
  unreliability in single-turn settings but not in multi-turn ones; even at
  zero, unreliability stayed high (section 7.2, table 3; appendix N).
- Evidence and conditions: four tasks, 10 simulations each, within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; two models for the follow-up.
- Independent reproduction: unknown.
- Applicability: harnesses that could consolidate a user's requirements
  before acting.
- Limitations and unknowns: the restated text was the simulator's own
  utterances, not the original shards.
- Relations: none.

## Findings

When a request arrives in pieces, models commit early to assumptions and do
not recover, so performance falls sharply and becomes erratic. Restating the
accumulated requirements recovered part of the loss; stating everything up
front recovered nearly all of it.
