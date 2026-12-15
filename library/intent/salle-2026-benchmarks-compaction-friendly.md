+++
id = "salle-2026-benchmarks-compaction-friendly"
title = "Benchmarks Are Surprisingly Compaction-Friendly"
source = "Salle, J., Bhatnagar, H., Bethge, M., Abdelnabi, S., Andriushchenko, M. Benchmarks Are Surprisingly Compaction-Friendly. arXiv:2610.31778v2, 2026. https://arxiv.org/abs/2610.31778"
kind = "preprint"
date = "2026-11-20"
topics = ["intent", "context", "state-concurrency-and-recovery"]
related = ["chen-2026-governance-decay", "wang-2026-facts-without-rules"]
+++

# Benchmarks Are Surprisingly Compaction-Friendly

## Scope and currency

- Source date: v1 submitted 2026-10-22; this record uses v2, revised
  2026-11-20.
- Last checked: 2026-12-15, abstract and HTML full text with appendices.
- Stale triggers: other harnesses or summarization prompts; tasks where the
  objective changes or a user steers the work; larger samples of violations.
- Topics: [Intent](../../TOPICS.md#intent), [Context](../../TOPICS.md#context),
  [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evaluation setup

Shared by every claim below; each claim links here rather than restating it.

- Evaluation target: whether context compaction lowers task scores on long
  agentic benchmarks, and which task constraints compaction summaries drop.
- Harness and strategies (section 3): OpenCode held fixed, with five
  compaction strategies implemented in place of its default; default
  self-summarization is the baseline. Compaction thresholds vary from 160K to
  380K tokens.
- Models: Claude Opus 4.6, GPT-5.3-Codex, GPT-5.4 and Gemini 3.1 Pro Preview;
  Gemini rarely compacted, so its compaction results are weak (limitations).
- Benchmarks: three PaperBench papers, ProgramBench tasks and PostTrainBench,
  two runs per task and configuration. ProgramBench states three
  anti-cheating rules once, in the first user message.
- Field sample: 44 real Claude Code sessions from SWE-chat with at least one
  compaction; an LLM extracted 269 user constraints, and an LLM judge marked
  each as kept or dropped in the next summary (section 4.2; appendix 6.12).
- Acceptance: each benchmark's grader; constraint retention and violations by
  LLM judges.
- Run budget: token thresholds per configuration; dollar cost is not reported.
- Total effort: unknown; the authors limit models and tasks for cost and
  compute (limitations).
- Source quality: limited. A fixed harness, varied one factor at a time, with
  significance tests and public code. The authors are at the ELLIS Institute
  Tübingen, the Max Planck Institute for Intelligent Systems and the
  University of Tübingen, with no product interest stated; support from the UK
  AI Security Institute is acknowledged. Limits: two runs per configuration,
  a few tasks per benchmark, one harness, and SWE-chat sessions from a
  different harness and models.
- Artifacts and reproduction: code at
  [aisa-group/compaction](https://github.com/aisa-group/compaction);
  functional status and independent reproduction unknown.

## Evidence

### Compaction threshold and method barely changed scores for 1M-context models

- Author's claim, source and locator: for Claude Opus 4.6 and GPT-5.4, the
  compaction threshold did not measurably affect performance; GPT-5.3-Codex,
  with a 400K window, scored lower at low thresholds on PaperBench (0.38 at
  160K against about 0.60 at 260K and above) and less clearly on
  PostTrainBench. No compaction method beat default self-summarization, and
  methods that discard more cost some models up to 20 points (abstract;
  section 4.1).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; two runs per configuration.
- Independent reproduction: unknown.
- Applicability: benchmarks with a fixed objective, no user input and work
  kept on disk, which the authors call "compaction-friendly".
- Limitations and unknowns: thresholds for the 1M-context models covered 16–38%
  of the window, not the 90–95% that harnesses usually use.
- Relations: none.

### Summaries dropped task rules progressively, and process and scope instructions most

- Author's claim, source and locator: on ProgramBench, the first summary
  dropped about 0.92 of the three rule categories on average, rising to 1.93
  by the 10th compaction and 2.65 by the 30th, although the summarization
  prompt asks for constraints that should persist. Per compaction,
  GPT-5.3-Codex dropped 2.73 of 3, GPT-5.4 1.76 and Claude Opus 4.6 0.51
  (section 4.2, figure 4a, table 3). In SWE-chat, 81% of 269 constraints were
  kept and 19% dropped (24.5% with a judge from another model family); feature
  requirements were dropped 6.2% of the time, process instructions 35.9% and
  scope exclusions 36.8% (section 4.2, figure 4b).
- Evidence and conditions: the ProgramBench runs and SWE-chat sample in the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; retention is judged by models, and
  the SWE-chat sample is small.
- Independent reproduction: unknown.
- Applicability: harnesses that summarize history, including ones where users
  give standing instructions about how to work.
- Limitations and unknowns: the authors argue deliverables can be recovered
  from disk while behavioural constraints cannot; that explanation is theirs,
  not tested directly.
- Relations: supports
  [handoff summaries kept facts but dropped boundary markers](wang-2026-facts-without-rules.md#handoff-summaries-kept-facts-but-dropped-boundary-markers-and-the-two-were-uncorrelated)
  — an independent measurement, in real sessions and a fixed harness, of
  summaries keeping what to build and losing how to behave.

### Dropped rules were broken about twice as often, but violations were rare and the difference was not significant

- Author's claim, source and locator: on ProgramBench, among runs that had not
  broken a rule before their first compaction, rules a summary dropped were
  broken after 23 of 3,940 cases (0.6%) and kept rules after 3 of 1,040
  (0.3%), odds ratio 2.0, Fisher p = 0.33; all 26 were the no-internet rule.
  In SWE-chat, dropped constraints that came up again were violated in 7 of 24
  cases (29%) and kept ones in 26 of 137 (19%), p = 0.28; half the dropped
  constraints never came up again. The authors "don't claim that dropped
  rules cause violations" (appendix 6.13). Claude Opus 4.6 broke a rule
  before any compaction in 10 of 12 violating runs; GPT-5.4 and
  GPT-5.3-Codex mostly broke rules after a summary had dropped them (table 4).
- Evidence and conditions: violation timing and case analysis within the
  [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; few violations, judged by models.
- Independent reproduction: unknown.
- Applicability: realistic long tasks and real sessions, unlike synthetic
  single-decision benchmarks.
- Limitations and unknowns: rules that never become relevant again cannot be
  violated, so drop rates overstate risk; small counts leave the effect size
  uncertain.
- Relations: qualifies
  [a dropped constraint was violated 38% of the time](chen-2026-governance-decay.md#a-constraint-dropped-by-compaction-was-violated-38-of-the-time-one-that-survived-0)
  — in realistic tasks the link between a dropped rule and a later violation
  was in the same direction but much weaker and not significant.

## Findings

On long benchmarks with fixed goals and work on disk, compaction rarely hurt
scores for 1M-context models, but summaries steadily lost the rules about how
to behave, and in real sessions dropped process and scope instructions far
more often than feature requirements. Whether a dropped rule leads to a
violation was not established: the direction matched, the counts were small.
