# Tests that ran a changed line without checking its result

Topics: [Verification](../TOPICS.md#verification)

## Context

We built a small synthetic example to separate two questions
about a test: did it execute a changed line, and would it fail if that line's
result changed? The code and tests were invented for the example. They come
from no product, and nobody applied acceptance criteria to them.

## Choices and rationale

The example is a 10% member discount calculated in whole cents. The change is
intentional: the discount is rounded half up instead of down. Rounding was
chosen because it alters some results by one cent and leaves the others alone,
so a loose check can miss it. Two comparisons were run separately: old against
new results on five inputs, and five tests traced line by line in Python.

## Example: Range checks accepted both versions of a rounding change

### Situation

Four inputs were member subtotals and one was a non-member subtotal.

### Action

Each input was run through both versions. Two kinds of check were applied: a
range check, that the discount is at least zero and no more than the subtotal,
and an exact check against the old version's result.

### Observed consequence

| Subtotal, cents | Member | Old discount | New discount |
|---|---|---|---|
| 4 | yes | 0 | 0 |
| 12 | yes | 1 | 1 |
| 5 | yes | 0 | 1 |
| 15 | yes | 1 | 2 |
| 15 | no | 0 | 0 |

Two of five results changed. The range check passed for every input in both
versions. The old exact expectations failed on the two changed results and
passed on the other three. Because the change was intended, those two failures
show a difference for someone to judge, not a defect.

## Example: Three tests executed the changed line and one failed

### Situation

The changed line was the member calculation. Non-members return earlier.

### Action

Five tests written for the old behaviour ran against the new version, with a
trace recording whether each executed the changed line.

### Observed consequence

| Test | Executed the changed line | Result |
|---|---|---|
| Compares the discount on 5 cents with the old exact value | yes | failed |
| Calls the discount and checks nothing | yes | passed |
| Checks that a total using the discount is not negative | yes | passed |
| Checks the non-member discount | no | passed |
| Checks only that a field named "discount" exists | no | passed |

The exact test failed because its input was one whose result changed; on 4 or 12
cents it would have passed.

Line coverage would report the changed line as executed by three tests. Only
one of them compared its result closely enough to notice the change. The test
that checks only a name shows the opposite trap: it mentions the changed
behaviour without running it.

## Outcome and cost

On 2026-12-24 the arithmetic, checks and trace were rebuilt from the
description above and gave the same results. That confirms the example, which is
deterministic, and nothing about how common the pattern is. No acceptance was
applied, and effort was not recorded.

## Uncertainty and follow-up

The inputs and tests were chosen to show the distinction, so the proportions
"two of five" and "one of three" estimate nothing. The example does not show
that agents write such tests, that a tool can find them usefully, or that
finding them improves delivered changes. An informative follow-up would take
real changes, record which tests execute the changed lines and which fail when
those lines are altered, and have reviewers judge whether each gap mattered.

## Derived lessons

This case adds a boundary to
[check the grader as well as the subject](../lessons/check-the-grader.md#reaching-a-changed-line-is-not-checking-its-result).
