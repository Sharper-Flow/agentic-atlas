# Interval union

Implement `merge_intervals(intervals)`.

`intervals` is a list of two-item tuples `(start, end)`. Each endpoint must be
an integer, excluding booleans, and `start` must be strictly less than `end`.
The input represents half-open intervals `[start, end)`. Return a new list of
tuples representing their union, sorted by start. Merge overlapping intervals
and intervals that touch at an endpoint. The output must contain no overlapping
or touching intervals. An empty input returns an empty list.

Raise `ValueError` for any input that does not meet these requirements,
including an input that is not a list. Do not modify the input list or its
contents, whether the call succeeds or raises an exception.

For example, `[(4, 6), (1, 3), (2, 5), (9, 10)]` produces
`[(1, 6), (9, 10)]`.
