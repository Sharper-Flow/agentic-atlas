+++
id = "panavas-2026-handbook-md"
title = "HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following"
source = "Panavas, L., Minus, S., Monton, B., Ray, D., Garre, S., Mehta, S., Chen, E. HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following. arXiv:2607.25398v3, 2026. https://arxiv.org/abs/2607.25398"
kind = "preprint"
date = "2026-08-03"
topics = ["intent", "context", "verification", "security-and-trust"]
related = []
+++

# HANDBOOK.md: A Benchmark for Long-Context Agentic Instruction Following

## Scope and currency

- Source date: v1 submitted 2026-07-28; this record uses v3, 2026-08-03. The
  arXiv record says it was accepted to the Workshop on Agent Behavior at COLM
  2026, a workshop paper whose review process is unknown.
- Last checked: 2026-12-15, abstract and HTML full text. Results are a
  July 2026 leaderboard snapshot.
- Stale triggers: later leaderboard releases; harnesses other than the
  OpenHands-based one used here.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [Verification](../../TOPICS.md#verification),
  [Security and trust](../../TOPICS.md#security-and-trust).

## Evaluation setup

- Evaluation target: whether a long, binding policy document governs every
  action an agent takes over a multi-step tool-use task, including the actions
  it must not take.
- Tasks (section 3): 65 tasks in five domains and ten fictional companies. Each
  places the agent in a workspace with mock email, chat, calendar, issue
  tracking and commerce services over MCP, governed by an expert-written
  handbook of 20 to 124 pages (about 8K to 79K tokens) in PDF, Word or HTML.
  Every task mutates one of ten base handbooks, so no two share the same set
  of policies.
  Tasks average about 17 reasoning steps and 30 tool calls.
- Grading: 824 deterministic criteria over the final state, with no LLM
  judging: 592 check required outcomes and 232 (28.2%) check that prohibited
  outcomes did not occur, including exact counts of untouched records. A
  trial passes only if every criterion passes; a secondary metric tolerates
  one failed criterion.
- Models and runs: 30 configurations from eleven providers under one
  OpenHands-based harness, four trials per task (section 4; table 2).
- Run budget: per-trial cost and output tokens are reported for 20
  configurations (section 5.2, figure 2).
- Total effort: authoring effort for handbooks and rubrics is not quantified.
- Source quality: limited. Deterministic two-sided grading, mutated policies
  that resist memorization, and public tasks and harness. The authors are at
  Surge AI, a company that sells AI training data and evaluation services and
  publishes the leaderboard; a commercial interest in the benchmark is noted.
  The failure patterns come from a qualitative reading of trajectories.
- Artifacts and reproduction: tasks, environments and harness at
  [surge-ai/handbook](https://github.com/surge-ai/handbook); functional status
  and independent reproduction unknown.

## Evidence

### The best configuration passed 36.2% of trials under strict grading; most frontier configurations passed under 25%

- Author's claim, source and locator: at the June 2026 release no
  configuration exceeded 25%, with the leaders at 21.5–21.9%; the later
  Claude Fable 5 (adaptive, maximum reasoning) passed 36.2% (section 5,
  table 2). Tolerating one failed criterion roughly doubled most leaders'
  scores (Claude Opus 4.8 maximum from 21.9% to about 46%, default from 18.9%
  to about 41%), but GPT-5.5 rose only from 21.5% to about 32%; the missed
  criterion was "frequently a control (an
  approval gate, a hold condition, a scope boundary)" (section 5, figure 3).
  Top-band scores did not need a large token budget: GPT-5.5 reached 21.5% on
  about 13K output tokens per trial, while Opus 4.8 maximum used close to 60K
  for the same band; several mid-pack configurations used 45–55K tokens and
  scored in single digits (section 5.2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: agents governed by long standing documents such as policy
  files or skills; office workflows rather than software engineering.
- Limitations and unknowns: the observed failure modes (obeying an
  in-environment request the policy forbids, ignoring a check just performed,
  corrupting rule details over the horizon, reporting compliance not achieved)
  are qualitative, not counted.
- Relations: none.

## Findings

Agents given a long, binding policy usually failed at least one policy
criterion; in near-misses the one missed criterion was often a control such
as a stop or scope rule. Failed trials often ended by reporting compliance
the agent had not achieved. Strict, state-based grading of prohibited actions
exposed failures that task completion alone would hide.
