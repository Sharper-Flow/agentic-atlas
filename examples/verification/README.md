# Synthetic verification replay

Run from the repository root:

```sh
python3 -B examples/verification/replay.py
python3 -B -m unittest discover -s tests -p test_verification.py
```

Four synthetic interval-union candidates share the same
[task](public/task.md) and [builder checks](public/test_builder.py).
The replay runs those checks separately against each candidate, then compares
their decisions with a finite independently specified set of input/output,
exception and mutation cases in [replay.py](replay.py). Passing those cases is
not proof of correctness. An escape accepts a candidate that fails a reference
case; a false block rejects one that passes all reference cases. The combined
decision accepts only when both builder and review accept.

The review input records one native concord-explore reviewer in a fresh session.
The reviewer was asked to read only the public task and four candidate files,
not the reference cases or builder tests. The recorded verdicts and reasons
are replay inputs, not a model rerun. The reviewer also incorrectly described
`[(2, 3), (1, 2)]` as invalid; the task accepts unsorted intervals, and the
reference case expects `[(1, 3)]`. That error is not used as a block reason.

This is a small synthetic illustration, not a general effectiveness estimate.
It measures neither cost nor independence and cannot guarantee either. The
reference cases and the recorded review can both contain errors.
