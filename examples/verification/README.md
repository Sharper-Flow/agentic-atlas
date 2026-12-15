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
