# Synthetic verification replay

Run from the repository root:

```sh
python3 -B examples/verification/replay.py
python3 -B -m unittest discover -s tests -p test_verification.py
```

Four synthetic interval-union candidates share the same
[task](public/task.md) and [builder checks](public/test_builder.py).
The replay applies the builder's shared example check to each candidate, then
compares the decisions with a finite, independently specified set of
input/output, exception and mutation cases in [replay.py](replay.py). Passing those cases is
not proof of correctness. An escape accepts a candidate that fails a reference
case; a false block rejects one that passes all reference cases. The combined
decision accepts only when both builder and review accept.

The builder checks accepted all four candidates, including three that failed
the reference cases. The fresh reviewer and the combined check both blocked
candidates 2, 3 and 4 and accepted candidate 1, the only one that passed
the reference cases.

The replay uses one agent's review in a fresh session on 2026-12-15.
The reviewer was asked to read only the public task and four candidate files,
not the reference cases or builder tests. The recorded verdicts and reasons
are replay inputs, not a model rerun; the replay does not record the
reviewer's model, version or number of attempts. The reviewer also incorrectly described
`[(2, 3), (1, 2)]` as invalid; the task accepts unsorted intervals, and the
reference case expects `[(1, 3)]`. That error is not used as a block reason.

This is a small synthetic illustration, not a general effectiveness estimate.
It measures neither cost nor independence and cannot guarantee either. The
reference cases and the recorded review can both contain errors.

## What if the code changes after review?

**Synthetic illustration, not a test of review timing.** Pair each of the four
candidates with each possible final candidate, including itself. These 16
equally weighted pairs are invented histories, not observed edits.

To reproduce the comparison, run the replay above. For each pair, take the
builder check and `reference_pass` from the final candidate. The builder
accepts all four. Compare two ways to choose one recorded review verdict:

- **Use the final candidate's verdict.** The decision agrees with the finite
  reference in all 16 pairs: four passes and 12 blocks.
- **Carry the earlier verdict forward.** Candidate 1's approval lets through
  three of 12 failing finals. The three other candidates' blocks reject three
  of four passing finals. The four unchanged pairs still agree with the reference.

The remaining six pairs block a failing final **for the wrong reason**.
For example, candidate 2 mishandles touching intervals. Candidate 3 fixes
that case but mutates the input. Keeping the old block doesn't mean the
reviewer detected the mutation.

Invalidating a verdict after an edit leaves the new version unreviewed.
It doesn't reject the change. This replay neither reruns the reviewer nor
lets an author act on early feedback.

## How could we test review placement?

**Proposed experiment, not run.**

1. Start two isolated runs of each task from the same revision. Randomize
   run order and assignment to review during implementation or at the pull
   request. Keep the builder, reviewer, instructions, tool permissions and
   total budgets fixed. Give each arm one review and one repair opportunity.
2. Define the early checkpoint before starting. Deliver findings only at the
   assigned checkpoint. Record the reviewed and final revisions separately.
3. Have independent evaluators, blind to the arm, check findings against the
   reviewed revision and both final changes against the same requirements
   and tests. Separate false alarms, missed defects already present at review
   and defects introduced later. Track final acceptance over the same window.
4. Report paired differences and uncertainty, including failures and retries.
   Count machine expense and human review and repair time across all attempts
   using [cost per accepted result](../../patterns/cost-per-accepted-result.md).
   If none pass, report total cost and zero acceptances, not a ratio.
