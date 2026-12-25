# Reviewers read the same lines again after compaction

Topics: [Context](../TOPICS.md#context)

## Context

We measured how often coding agents doing reviews received the same file lines
twice within one session. The data covers 500 review sessions over five days.
The harness, models and repositories are not stated here, and acceptance
results were not compared.

This was an observation of past sessions. No change was being tested.

## Choices and rationale

The count used the output that file reads returned, because it was already
recorded:

- Only calls to the direct file-read tool that returned no error, had a structured recorded
  input and returned at least one line longer than 25 characters counted. The
  500 sessions are those with such reads. Files read through the
  shell, searches and all other results contributed nothing to either side of the ratio.
- Each read's token size was estimated as its length in characters divided by
  four, shared equally among its lines longer than 25 characters. The cutoff
  excludes short lines, such as a lone closing bracket.
- A line counted as repeated when exactly the same text from the same path had
  already been returned in that session. Line numbers were not compared.
- Repeats were split by whether a compaction event was recorded between the two
  occurrences.

## Example: About 30% of read output repeated, concentrated in ten sessions

### Situation

A review session may read a file, compact its history into a summary, and
continue with the same review.

### Action

The method above was applied to all 500 sessions together. No session was
changed, and there was no comparison group.

### Observed consequence

- About 30% of the estimated size of the counted reads was lines already
  returned in the same session.
- Almost all of that repeated size had a compaction event between the two
  occurrences. The small remainder includes any duplicate lines within one read.
- The ten sessions with the most repetition, 2% of the total, accounted for 89%
  of the repeated size. This is a share of estimated size, not of lines.

The third result qualifies the first. The 30% is a total dominated by a few
sessions; it does not describe a typical one.

## Outcome and cost

Unknown. Review quality, accepted results, elapsed time and billed cost were
not compared.

## Uncertainty and follow-up

- **Not proof of lost context.** What the agent could still see was not
  recorded. A compaction between two reads does not show that the first text
  had been dropped. Long sessions can have both more compactions and more
  chances to read a file again.
- **Not waste.** An agent may have good reason to read a file again, for
  example to check it before reporting a finding.
- **Not cost.** The sizes are estimates from character counts, not billed
  tokens, and they ignore prompt caching.
- **Possible overcount.** Identical lines at different places in one file may
  have counted as repeats. Duplicates within a single read can only be in the
  small remainder without a compaction.
- **Not a savings estimate.** The figures do not show how much repeated reading
  could be avoided.
- **No public data.** The figures come from one run's output and have not
  been replicated. The sessions are private, so readers cannot check them.

A useful follow-up would first look at the few heavy sessions, then compare
matched reviews with and without help recovering earlier reads, measuring
accepted findings and total cost.

## Derived lessons

None yet: one observation without outcomes does not support a lesson. It
does not test the concern in
[restore working state](../lessons/restore-working-state.md#observations-and-explanation),
because it does not show whether any state was lost.
[Handoff Debt](../library/kc-budathoki-2026-handoff-debt.md#context-bearing-handoffs-reduced-measured-rediscovery-in-the-reported-benchmark)
measured repeated discovery between agents in a benchmark; this case is within
one session and has no comparison. A smaller context is also
[not the same as a smaller bill](../lessons/judge-prompt-cache-savings-by-the-binding-meter.md#insight-and-context).
