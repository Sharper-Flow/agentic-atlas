+++
id = "liu-2026-agents-cannot-hand-over"
title = "Agents Cannot Hand Over What They Have Not Yet Understood"
source = "Liu, Y. Agents Cannot Hand Over What They Have Not Yet Understood. arXiv:2611.18642v1, 2026-10-14. https://arxiv.org/abs/2611.18642"
kind = "preprint"
date = "2026-10-14"
topics = ["state-concurrency-and-recovery", "context"]
related = ["salle-2026-compaction", "young-2025-anthropic-long-running-agent-harnesses"]
+++

# Agents Cannot Hand Over What They Have Not Yet Understood

## Scope and currency

- Source date: 2026-10-14 (version 1, the only version at the time of
  checking).
- Last checked: 2026-12-15, abstract page and HTML full text through the
  conclusion and code-availability statement. The HTML has no appendix.
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup).
- Publication status: preprint. The arXiv comment gives only "16 pages, 6
  figures"; no venue or review is stated.
- Stale triggers: a replication on real software tasks, other model
  families, or release of the worlds and code.
- Topics: [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [Context](../TOPICS.md#context).

## Evaluation setup

Shared by the claims below ([sections 3 and 4](https://arxiv.org/html/2611.18642v1#S3)).

- Evaluation target: each model's play in small text worlds with hidden
  rules, through the author's own harness; the handed-over text is a note of
  at most 300 characters written in reply to a fixed request.
- Tasks: 56 synthetic worlds in six themes with 323 checkable facts; 16
  instances per world, and consecutive lives use different instances, so
  only rules, not routes, carry over. A world is admitted only if a reference
  model reaches the goal in at least 8 of 10 lives with the designer's
  300-character note and at most 2 of 10 without it.
- Score: the highest of five marks reached in a life, averaged over lives 5
  to 8 of an eight-life sequence; 95% intervals from resampling worlds.
- Conditions that each change one thing: Memory (one agent keeps its whole
  history), Record relay (a fresh agent each life given the full record of
  earlier lives), Compaction relay (a note written by an agent shown the full
  record), Relay (a note written from the previous note and one life), plus
  Solo (nothing) and Oracle (the designer's note).
- Coverage: Solo, Oracle, Relay and Memory on all 56 worlds for six models
  from two providers (31 worlds for one); Compaction relay on all 56 worlds
  for one model, 29 for a second and 10 for a third; Record relay and note
  variants only on each of three models' ten highest-loss worlds. More than
  25,000 lives in all.
- Notes graded by a reader model against the facts; two readers agreed on
  91.1% of 1,591 judgements (Cohen's κ 0.81).
- Not reported: tokens, cost or run time of any condition.
- Source quality: limited. The design isolates each cause cleanly and reports
  intervals and negative results, but the worlds are synthetic, the costlier
  conditions were run only where loss was largest, and the code is "not
  publicly available". Single author at Beijing University of Posts and
  Telecommunications; no product or funding interest is stated in the
  version read.
- Artifacts and reproduction: none released. Independent reproduction:
  unknown.

## Evidence

### Every model learned less through a chain of notes than with its whole history

- Author's claim, source and locator: for all six models, mean marks ordered
  Solo < Relay < Memory < Oracle, and the hand-over loss (Memory minus Relay)
  was positive with every 95% interval excluding zero, from 0.26 to 0.67
  marks of 5. A chain of eight stood where one agent stood after about 4.0
  lives for four models and 2.5 and 3.0 for two; the loss was 19% to 48% of
  what Memory gained over Solo
  ([section 5.1, table 3](https://arxiv.org/html/2611.18642v1#S5.SS1)).
- Evidence and conditions: [evaluation setup](#evaluation-setup); 56 worlds
  (31 for one model).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: any hand-over through a short written summary, including
  compaction and briefing a sub-agent, in the author's framing.
- Limitations and unknowns: for the four weaker models the goal was reached
  in 4% to 17% of late Relay lives, so the loss shows in marks rather than in
  success rate; the author says a completion-only measure "would have missed
  it". The author does not claim the size carries over to software work.
- Relations: none.

### Writing each note from the previous note caused most of the loss; changing the agent caused none

- Author's claim, source and locator: on each of three models' ten
  highest-loss worlds, a fresh agent given the full record did about as well
  as the agent that lived it (−0.49 to 0.30 marks, two intervals including
  zero and one favouring the fresh agent); compressing once to 300
  characters cost 0.72 to 0.92 marks; writing from the previous note cost a
  further 1.82 and 1.08 marks for the two strongest models, 70% and 82% of
  their loss there, and 0.81 marks (40%) for the third. On all 56 worlds for
  one model, a note written from the record regained 0.39 of 0.64 marks; on
  29 worlds for another, 0.45 of 0.54
  ([section 5.2, table 4](https://arxiv.org/html/2611.18642v1#S5.SS2)).
- Evidence and conditions: Record relay and the per-model decomposition use
  only the ten highest-loss worlds per model, which selects where the loss is
  largest; the all-world figures cover one model fully and one partly.
- Source quality and rationale: limited; each comparison changes one
  condition, but the costlier conditions were not run on every world.
- Independent reproduction: unknown.
- Applicability: rolling summaries, repeated compaction and briefs written
  from earlier briefs. The author recommends keeping the raw record outside
  the working context and giving it to whoever writes the next summary,
  which "costs storage, not context"
  ([section 6](https://arxiv.org/html/2611.18642v1#S6)); that is the author's
  recommendation, not a tested system.
- Limitations and unknowns: the token cost of having the writer read the
  full record is not reported.
- Relations: **extends**
  [Salle et al.](salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold)
  (section 5.2 against Salle et al. section 4.2): Salle et al. observed
  cumulative loss of rules over successive compaction summaries in real
  benchmark runs; this study isolates writing from a previous summary as the
  main cause, in synthetic worlds.
  **Qualifies**
  [Young's resumption proposal](young-2025-anthropic-long-running-agent-harnesses.md#anthropic-proposes-resuming-from-git-history-a-progress-file-and-a-feature-list-rather-than-from-the-transcript)
  (section 5.2 against "Getting up to speed"): a progress note that each
  session rewrites from the last note is the repeated compression measured
  here as most costly, while the git history kept alongside it is the kind of
  record whose availability to the writer regained most of the loss. The
  settings differ greatly; this is a conditional reading, not a test of
  Young's design.

### A longer note helped; different instructions to the writer did not

- Author's claim, source and locator: an ordinary note improved from 1.65
  marks at 300 characters to 3.83 at 1,500 and 3.65 at 3,000 for one model;
  a 300-character note written from the record (3.47) came close to or beat
  a 1,500-character ordinary note for three models, and giving that writer
  1,500 characters added nothing (3.47). Asking the writer to revise the
  inherited note (1.98), to keep a ledger of confirmed, ruled-out and open
  items (1.57 at 300 and 1.95 at 600 characters, against 1.65 and 2.48 with
  the plain request), or to mark what was verified (3.49 at 1,500, against
  3.83) did not recover the loss
  ([section 5.2](https://arxiv.org/html/2611.18642v1#S5.SS2)).
- Evidence and conditions: the ten highest-loss worlds; one model for the
  instruction variants.
- Source quality and rationale: limited; a negative result on one model.
- Independent reproduction: unknown.
- Applicability: structured hand-over templates; this tests three wordings
  of the request, not every structure.
- Limitations and unknowns: one model; the ledger variant scored below the
  plain request at both lengths.
- Relations: none.

### Notes stopped short of the rules, and the loss fell on worlds a model could only just learn

- Author's claim, source and locator: Relay notes stated about 50% of facts
  correctly by the fifth life for the two strongest models, against all
  facts in the designer's note of the same length; a correct fact was kept
  in the next note in 87% to 89% of cases, while an absent fact appeared in
  14% to 15%. Worlds one model solved within two lives lost 0.03 marks;
  those solved later or never lost 0.56 to 1.01. Weaker models lost most in
  the themes the strongest found easy
  ([sections 5.3 and 5.4](https://arxiv.org/html/2611.18642v1#S5.SS3)).
- Evidence and conditions: note grading by a reader model on 12 and 9
  worlds for the record-written comparison.
- Source quality and rationale: limited; the grades depend on a reader
  model, though each conclusion also shows in the agents' scores.
- Independent reproduction: unknown.
- Applicability: the author's account is that a note carries conclusions,
  and observations not yet understood are lost at hand-over; this is an
  interpretation consistent with the measurements, not a separately tested
  mechanism.
- Limitations and unknowns: synthetic worlds with pseudo-word names designed
  so that nothing can be recalled from pretraining.
- Relations: none.

## Findings

In synthetic worlds with known rules, every one of six models learned less
when work passed through 300-character notes than when one agent kept its
history. A fresh agent given the full record lost nothing; most of the loss
came from writing each note from the previous note, and a note written from
the full record regained most of it, while rewording the writer's
instructions did not. Cost was not measured, and transfer to software work
is not claimed.
