# Cost per accepted result

Status: proposal

## Problem and context

Compare approaches by the cost of producing outcomes accepted against the same
quality standard, not the cost of an attempt or a passing check. Define the
outcome, acceptance criteria, evaluator, time window and cost boundary first.
Topic: [Cost and models](../TOPICS.md#cost-and-models).

## Mechanism

### Worked decision: compare two repair workflows

**Synthetic arithmetic, not evidence:** A reviewer independently accepts a
repair only after the same requirements review and regression check for both
workflows. Assume accepted repairs from both workflows meet the same quality
standard over the same later defect-observation window; this is an assumption
to verify, not a consequence of acceptance. Each workflow attempts four
comparable repairs.

| Workflow | Attempts and outcomes | Machine cost | Human work at $1/minute | Total | Per accepted repair |
| --- | --- | ---: | ---: | ---: | ---: |
| Direct | 4: 3 accepted, 1 failed | $0 | 60 min = $60 | $60 | $20 |
| Assisted | 4: 2 accepted, 2 failed | $12 | 38 min = $38 | $50 | $25 |

The synthetic direct route has the lower cost per accepted repair despite the
assisted route's lower total cost. Human time includes all attempts: direct
execution 40 minutes, review 12 and failed-attempt rework 8; assisted briefing
6, supervision 8, review 12 and failed-attempt rework 12. Machine cost covers
all assisted attempts, including failures. These categories are disjoint:
do not add a second labor charge for review already included in human minutes.
If a subscription or shared setup cost is allocated, define its allocation and
do not also count the same spend in per-attempt machine cost. Report elapsed
time and unpriced effects separately rather than silently mixing units.

If all four assisted attempts were rejected, report $50 total and zero accepted;
cost per accepted repair is undefined. If acceptance was not assessed or is
unknown, report $50 and unknown acceptance, not zero or a ratio. If later
evidence shows unequal quality, the ratios alone cannot rank the routes.

**Check:** Reconcile each attempt and expense to the totals, confirm independent
acceptance and equal quality, and include follow-up defects. Reverse the choice
if a comparable repeated measurement shows the assisted route has lower cost per
accepted repair without reducing quality; retain uncertainty when sample size,
acceptance or costs are unknown.

### Reuse the calculation

The [synthetic ledger](../examples/cost/repairs.json) reproduces the table.
From the repository root, run:

```sh
python3 -B scripts/accepted_cost.py examples/cost/repairs.json
```

Copy the ledger and replace its values. `human_cost_per_minute` is one
non-negative rate in the same currency as every `machine_cost`. Each workflow
has a unique `name` and a non-empty `outcomes` array. Give each distinct
intended outcome a unique `id` within its workflow. Set `accepted` to `true`,
`false`, or `null` when acceptance is unknown. Each outcome has a non-empty
`attempts` array; each attempt records non-negative `human_minutes` and
`machine_cost`. Include failed attempts and retries under the same outcome:
their costs add up, but the outcome can be accepted only once.

The JSON output reports attempts, outcomes, known accepted outcomes, minutes,
labor cost, machine cost and total cost for each workflow. Minutes and money
are exact plain decimal strings; the calculator rejects a ledger whose totals
need more than 28 significant digits and rounds only `cost_per_accepted` to
that precision. `acceptance` is `unknown` if any outcome is unassessed;
`cost_per_accepted` is null in that case or when none was accepted. Unknown
costs cannot be entered as zero: obtain them first or report them separately
without claiming a complete total. The calculator rejects missing, extra,
duplicate or invalid fields. Allocate shared costs once before entering them;
the calculator cannot detect duplicated expenses across attempts.

This arithmetic does not check acceptance, equal quality, later defects, cost
completeness or comparability. Record the criteria, evaluator, time window,
unpriced effects and allocation alongside the ledger; inspect those conditions
before comparing ratios.

## Evidence and counterevidence

The [feedback and acceptance comparison](../syntheses/feedback-and-acceptance.md#count-accepted-outcomes-not-just-passing-checks)
describes a Java experiment where acceptance required startup and 178 external
tests; estimated per-attempt API cost excluded harness construction and
maintenance. A separate exercise benchmark improved weighted scores while using
more tokens and time. Neither establishes the synthetic ranking above or cost
per accepted engineering result.

## Alternatives

Per-attempt cost, throughput and elapsed time answer different questions.
Report them alongside the accepted-result ratio where useful; none substitutes
for quality or complete cost accounting.

## Trade-offs and cost per accepted result

Divide total cost for all attempts by accepted outcomes only when acceptance is
known and positive. Preserve unpriced costs and uncertainty alongside the
ratio. The [evaluation guide](../docs/evidence.md#evaluations) distinguishes
passing checks, human acceptance and merge.

## Failure modes and boundaries

Selection bias, unequal tasks or hidden defects can make a low ratio misleading.
Do not count a retry as an accepted result unless it produces a separately
accepted outcome; count every retry's cost. A ratio is not comparable across
different cost boundaries or quality standards.

## Revisit triggers

Recalculate after changes to pricing, task mix, acceptance criteria, review
effort, model or harness, and as longer-term quality evidence arrives.
