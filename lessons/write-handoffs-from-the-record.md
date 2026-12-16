# Write each handoff from the record, not from the last handoff

Topics: [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Insight and context

When work passes through a chain of summaries, such as repeated compaction,
session handoffs or briefs written from earlier briefs, write each new summary
from the durable record of what happened, not from the previous summary.
Liu recommends keeping the record outside the working context and giving it to
the writer, which "costs storage, not context"
([recommendation](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none));
the writer's cost of reading that record is unmeasured. [Restore working state](restore-working-state.md)
covers what the receiving agent needs access to; this lesson covers what the
writer should read.

## Observations and explanation

In Liu's synthetic text worlds, for all six models, a chain of agents passing
short notes learned less than one agent with its whole history; the loss was
19% to 48% of what the whole history gained
([chain](../library/liu-2026-agents-cannot-hand-over.md#every-model-learned-less-through-a-chain-of-notes-than-with-its-whole-history)).
On each of three models' ten highest-loss worlds, a fresh agent given the full
record did about as well as the agent that lived it. Writing each note from
the previous note caused 70% and 82% of the loss for the two strongest models
and 40% for the third. On all 56 worlds for one model, a note written from the
record regained 0.39 of 0.64 marks
([cause](../library/liu-2026-agents-cannot-hand-over.md#writing-each-note-from-the-previous-note-caused-most-of-the-loss-changing-the-agent-caused-none)).
Asking the writer to revise the inherited note, keep a ledger or mark what was
verified did not recover the loss for the one model tested
([instructions](../library/liu-2026-agents-cannot-hand-over.md#a-longer-note-helped-different-instructions-to-the-writer-did-not)).

In KC and Budathoki's software benchmark, raw traces solved more held-out
tasks than summary or structured notes for each of three successor models,
while the notes had much smaller initial prompts
([raw traces](../library/kc-budathoki-2026-handoff-debt.md#raw-traces-solved-more-than-notes-in-the-main-aggregate-comparison)).
These are descriptive comparisons, not significance tests, and they vary what
the successor received, not what the note writer read.

Concord derives its bounded start-up packet from its durable store and states
that a model summary never carries workflow authority
([core-derived boot](../experiences/concord-resume-context.md#example-core-derived-boot-replaces-summary-carried-authority)).
That is a design requirement consistent with this lesson, not a measurement of
it.

## Applying the lesson

- Keep the raw record: commits, work records, transcripts and tool results.
  Do not let a summary replace it.
- Give whoever writes the next summary, or briefs the next agent, access to
  that record, not only to the last summary.
- Treat any summary the receiver gets as evidence to verify against the
  record. KC and Budathoki's prompts present handoff text as "historical
  evidence rather than ground truth"
  ([evidence to verify](../library/kc-budathoki-2026-handoff-debt.md#handoff-text-was-presented-as-evidence-to-verify)).
- Unknown cost: neither source reports what it costs the writer to read the
  record. Liu does not measure it, and KC and Budathoki exclude
  note-generation cost. For a large record that cost may outweigh the gain.

## Evidence and confidence

- Liu: a single-author preprint in synthetic worlds; each comparison changes
  one condition, but the decomposition uses each model's ten highest-loss
  worlds, which selects where the loss is largest. Independent reproduction
  unknown. The author does not claim the size of the loss carries over to
  software work.
- KC and Budathoki: source quality limited; one runtime and one main-study run per view; outcomes are
  held-out test results, not accepted production changes.
- Concord: a project decision, not an evaluation.
- Confidence that writing from the previous note loses information: moderate.
  Liu's source quality is limited, but the chain loss appeared for every model
  with intervals excluding zero, and Salle et al. separately saw rule loss
  accumulate over successive compaction summaries in real benchmark runs
  ([cumulative loss](../library/salle-2026-compaction.md#benchmark-summaries-lose-rules-even-when-task-scores-hold)).
  Confidence about the size of the effect in software work, or its cost:
  low.

## Related research and revision

This extends the [constraints synthesis](../syntheses/do-constraints-survive-compaction-and-handoff.md#best-supported-answer),
which finds that compaction and handoff summaries can lose rules about how to
behave; in Liu's setting, on each model's ten highest-loss worlds, writing
each summary from the previous one caused most of the lost learning for two of
three models. The
[evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#where-research-qualifies-it)
reads Liu as fitting a start-up packet derived from durable records. A
software-task replication that measures accepted changes and the writer's
cost of reading the record would change this lesson.
