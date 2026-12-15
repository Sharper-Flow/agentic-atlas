+++
id = "gao-2026-gvs5h-self-orchestration"
title = "GVS5H: Zero-Shot Self-Orchestration with Ledger-Based Control for Improved LLM Coding Performance"
source = "Gao, V., Khosrowshahi, V., Khosrowshahi, A., Sun, X., Lee, J., Lee, S. W. GVS5H: Zero-Shot Self-Orchestration with Ledger-Based Control for Improved LLM Coding Performance. arXiv:2608.26480, 2026. https://arxiv.org/abs/2608.26480"
kind = "preprint"
date = "2026-09-21"
topics = ["orchestration", "cost-and-models", "state-concurrency-and-recovery"]
related = ["anchan-2026-attention-tax-handoff-tax"]
+++

# GVS5H: Zero-Shot Self-Orchestration with Ledger-Based Control

## Scope and currency

- Source date: arXiv v2, 2026-09-21 (v1 2026-08-27). No venue is given, so
  refereeing is unknown. The title of the HTML full text differs slightly
  from the arXiv listing ("... Improves Coding in Language Models"), and
  its author list adds Ethan Tran, whom the listing omits.
- Last checked: 2026-12-15, HTML full text of v2, main text and appendices A
  and B; appendix C tables were not all re-read.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Stale triggers: repository-scale tasks; a single-call baseline that also
  receives public-test feedback; newer models.
- Topics: [Orchestration](../../TOPICS.md#orchestration),
  [Cost and models](../../TOPICS.md#cost-and-models),
  [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evaluation setup

- Evaluation target: one model call against the same model run as a manager
  and fresh-context workers that coordinate only through files on disk: a
  plan, a task list, curated notes and the current solution (§2).
- Control flow held in code: the manager plans and names one task at a time;
  a worker executes it and rewrites the solution and notes; harness code runs
  the public tests and feeds the first failure back to the manager as ground
  truth, overriding a "done" verdict; a finalizer writes the answer when the
  loop ends without sign-off. Guards: at most 10 rounds, a stop when the
  manager reissues the same task, a summarizer for workers cut off by the
  token cap, and caps of 4,000 and 8,000 characters on the plan and notes
  (§2, figure 1).
- Task: the 100 most recent hard LiveCodeBench release_v6 problems, graded
  by LiveCodeBench's hidden tests after two evaluator corrections the authors
  document (§2.2; appendix B). Only 73 problems have public tests the
  verifier step can run.
- Models: six "pinned-backend" configurations, each served by one fixed
  backend, run five times at a 128k output cap with reasoning on; Claude
  Fable 5 was run single-call only, as a reference. Five further models were
  run through a gateway on an earlier version of the scaffold, mostly one
  pass each, and are reported separately (§2.2, §3.4).
- What differs between the arms: the scaffold, and also feedback. The
  manager arm sees public-test results; the single call does not. The
  comparison therefore measures the combined scaffold, not decomposition
  alone.
- Statistics: paired sign-flip permutation tests over 100 problems,
  Holm-corrected within each family of five comparisons (§2.2).
- Source quality: limited. One benchmark of 100 problems, a combined
  intervention, and transcript analysis rather than an ablation for the
  mechanism. Strengths are five passes on pinned backends, paired tests,
  disclosed evaluator fixes and released run outputs. The title-page notes
  name Persis Capital Inc., and the corresponding author's address is at
  persisholdings.com; funding is not stated, and no product interest is
  stated.
- Artifacts and reproduction: scaffold, corrected evaluator, analysis
  scripts and run outputs at github.com/slee-persis/GVS5H; functionality and
  independent reproduction are unknown.

## Evidence

### A file-based manager and worker scaffold raised pass rates for all five models tested in both arms

- Author's claim, source and locator: pass@1 rose with the scaffold for
  every pinned-backend model run in both arms: Qwen3.8-27B 66.8 to 92.4
  (+25.6 points), GPT-5.6-Luna 70.4 to 81.2, Qwen3.8-Flash-Next 84.2 to
  93.0, GPT-5.6-Terra 80.8 to 88.0 and DeepSeek-V4.1-Flash 88.4 to 92.0
  (Holm-corrected p from below 2.5×10⁻⁵ to 0.002) (§3.1, table 1). Claude
  Fable 5's single call scored 90.4.
- Evidence and conditions: the [evaluation setup](#evaluation-setup). Part
  of the smaller models' gain is recovered truncation: 35 of Qwen3.8-27B's
  500 single-call problem-passes produced no code, and scoring only passes
  that emitted code raises its single-call score from 66.8 to 71.8 (§3.3,
  table 3).
- Source quality and rationale: limited. The scaffold adds public-test
  feedback the baseline lacks, so the gain cannot be assigned to
  decomposition, persistent notes or feedback separately.
- Independent reproduction: unknown.
- Applicability: partial. Single-problem competitive programming with test
  feedback, not multi-file repository work.
- Limitations and unknowns: in the gateway-served set, some models were
  unchanged or worse, and Qwen3.6-35B with reasoning off was worse at both
  caps (abstract; §4). Fable 5's own scaffold arm was not run.
- Relations: none.

### The scaffold roughly tripled cost but some scaffolded cheaper models matched a frontier single call at lower cost

- Author's claim, source and locator: "the scaffold roughly triples the
  bill" on average (§3.2). Qwen3.8-Flash-Next with the scaffold scored 93.0
  at $5.76 per pass over 100 problems, against Fable 5's single call at 90.4
  and $61.11, at list prices; GPT-5.6-Luna with the scaffold (81.2, $1.50)
  matched GPT-5.6-Terra's single call (80.8, $3.41) (§3.2, table 2).
- Evidence and conditions: list rates times measured tokens, including
  retried and discarded attempts; no caching or batch discounts; Qwen and
  DeepSeek rates read on 2026-09-15.
- Source quality and rationale: limited; prices are list prices at one date
  and the Qwen models were self-served, priced at a gateway's rate.
- Independent reproduction: unknown.
- Applicability: partial; a cost comparison per benchmark pass, not per
  accepted engineering change.
- Limitations and unknowns: the comparison with Fable 5 is between its
  single call and other models' scaffolded runs; Fable 5's difference from
  Qwen3.8-Flash-Next with scaffold was not significant (p = 0.56).
- Relations: none.

### Transcripts suggested the gain came from writing reasoning to disk and bounding each call

- Author's claim, source and locator: one transcript per model where the
  scaffold succeeded and the single call failed shows three recurring
  mechanisms: the reduction or bound is written to disk before code, coupled
  objectives are split, and each call is bounded so work reaches disk before
  the cap. Eight Qwen3.8-27B single calls became unstable and used the full
  250k budget without code (§4, table 7). The authors also describe a case
  where decomposition made a correct single-call approach worse.
- Evidence and conditions: selected transcripts, not an ablation.
- Source quality and rationale: limited; the mechanism is the authors'
  reading of selected cases.
- Independent reproduction: unknown.
- Applicability: partial.
- Limitations and unknowns: no run removes notes, the verifier or the
  bounds one at a time.
- Relations: supports
  [Anchan and Sen's measured advantage of fresh agents passing notes](anchan-2026-attention-tax-handoff-tax.md#a-chain-of-fresh-agents-beat-one-long-context-agent-on-a-20--to-100-step-ledger-task)
  — §4; a different task in which fresh calls reading a curated note beat
  one long generation, though here the scaffold also adds test feedback.

## Findings

- A fixed, code-run manager and worker loop with notes on disk and test
  feedback improved several models on hard single-problem coding, at about
  three times the cost; the result is not universal across models.

## Hypotheses

- Authors' proposals (§4): fresh workers that see only the problem, to give
  the manager an independent attempt, and running candidates against a
  generated test suite before acceptance. Both are untested.
