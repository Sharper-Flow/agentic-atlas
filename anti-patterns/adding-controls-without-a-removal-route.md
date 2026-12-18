# Adding controls without a removal route

Topics: [Decision governance](../TOPICS.md#decision-governance), [Context](../TOPICS.md#context)

## Temptation and mechanism

Adding a safety activity can answer a visible concern, while removing it may
require evidence that no one collected. In the organizations Rae et al.
studied, that unequal burden and more frequent triggers for addition supported
their proposed ratchet: activity and complexity grow even when some work does
not contribute to operational safety. Applying that mechanism to coding-agent
controls is an analogy, not a demonstrated cause of their growth.

## Cases and evidence

Rae et al. report the addition and removal asymmetries in
[four qualitative studies](../library/rae-2018-safety-clutter.md#addition-and-removal-pressures-produce-a-ratchet)
and an [unequal evidence demand](../library/rae-2018-safety-clutter.md#removal-faced-a-higher-evidence-demand-than-addition)
in the study organizations. The authors identify opportunity costs, surface
compliance and obstruction of work as harms of
[safety clutter](../library/rae-2018-safety-clutter.md#safety-work-can-accumulate-without-contributing-to-operational-safety).
Their participant-involved studies do not measure a universal growth rate;
independent replication is unknown.

Harness records show removals, not that the same asymmetry caused accumulation.
Advance's author estimated a [duplicate runtime hint](../experiences/advance-mechanism-culls.md#example-a-duplicate-runtime-hint-was-reverted)
cost about 80 tokens per turn without additional coverage; continuing adherence
after removal was not measured. Advance also removed an
[instruction line guard](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)
after compression, without establishing behavioral equivalence. Concord
retired [planning copies and coverage ledgers](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire);
the decisions do not establish each removal's operational effect. None of
these cases measures prior growth or proves an unequal removal burden.

## Warning signs and costs

Look for a control with no named owner, failure scenario, review evidence or
retirement condition, especially when addition needs less evidence than
removal. Rae et al.'s reported harms concern their safety studies; the harness
cases do not quantify accepted results, total cost or the rate of growth.

## Alternatives and exceptions

Name an owner, the failure the control addresses, evidence for periodic review,
and conditions for retirement. Review additions and removals against their
risks and check that required protection remains; do not infer safety from a
lower control count. Redundancy can
[contribute to safety](../library/rae-2018-safety-clutter.md#redundancy-can-contribute-to-safety).
Concord's author reports that review of an instruction-budget change
[restored five weakened obligations](../lessons/controls-accumulate.md#observations-and-explanation):
the budget alone was not proof of preservation. See
[controls accumulate](../lessons/controls-accumulate.md#applying-the-lesson).
Comparable addition and removal histories and outcomes could test the harness
analogy.
