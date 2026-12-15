# Delegate or work directly

Status: proposal

## Problem and context

Choose between doing a bounded task directly and delegating it when both routes
can meet the same acceptance criteria. The choice concerns the whole task,
including briefing, integration and review, not just execution time. Topics:
[Orchestration](../TOPICS.md#orchestration) and
[human supervision](../TOPICS.md#human-supervision).

## Mechanism

### Worked decision: two independent documentation repairs

**Synthetic scenario, not evidence:** Two independent broken references need
different assigned files. A reviewer must confirm the intended targets and a
link check must pass. Direct work avoids a handoff; delegation lets another
worker investigate one repair while the first worker handles the other.

Choose delegation provisionally if the second repair has a clear outcome,
write boundary and check, and enough independent work remains to offset the
brief and integration. Give the delegate the target evidence and require a
report of uncertainty. The owner integrates and checks both changes; a
delegate's report is not acceptance. Switch to direct work if handoffs
routinely omit context, the review queue grows, or the measured cost per
accepted repair of the delegated route, including briefing and integration,
exceeds the direct route's at equal acceptance quality.

Counterexample: both references require the same unresolved product decision.
Parallel workers could make incompatible assumptions and increase review.
Work directly or resolve the decision first. Revisit delegation once that
decision is settled and the repairs become independent investigations.

**Check:** Compare matched repairs under the same target-identity review and
link check. Record all attempts, human briefing, switching, integration,
review and rework, including failures. Measure elapsed time separately from
human effort; parallel time saved is not automatically effort saved. Use the
[cost guide](cost-per-accepted-result.md#worked-decision-compare-two-repair-workflows)
for accounting.

## Evidence and counterevidence

The [human-supervision comparison](../syntheses/human-supervision.md#sources-and-comparison)
reports increased ticket throughput in one short study with bundled support,
but independent acceptance and quality were unknown. It also reports increased
self-reported lost-track across tested session counts under different tasks
and unbalanced order. Neither result determines this scenario's outcome or a
general delegation threshold.

## Alternatives

Do both repairs directly, delegate one, or sequence both after resolving shared
uncertainty. Compare the same outcomes and checks, not just worker activity.

## Trade-offs and cost per accepted result

Delegation may save elapsed time while adding handoff and review effort. The
scenario has no measured costs or accepted outcomes. Count the entire workflow
as described in [evaluations](../docs/evidence.md#evaluations).

## Failure modes and boundaries

An ambiguous assignment, overlapping edits or unattended review queue can erase
the benefit. Do not delegate an authority decision the delegate cannot make;
escalate that decision instead. A passing link check does not prove target
identity.

## Revisit triggers

Reassess when task independence, review capacity, acceptance quality, worker
capabilities or measured handoff costs change.
