# Old dependencies can miss changes in scope

Topics: [verification](../TOPICS.md#verification), [state, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [cost and models](../TOPICS.md#cost-and-models).

## Insight and context

When work relies on a set of applicable clauses or interface consumers, checking only previously recorded dependencies can miss a new member of that set. This is a design-review caution from one set of paper walkthroughs, not a demonstrated runtime failure rate. Recorded dependencies offer a narrower way to detect changes to known inputs; the caution concerns whether the recorded set is still complete.

## Observations and explanation

In the simulated [export amendment](../experiences/advance-checks-walkthrough-cases.md#4-amendment-during-export-work), checking cited-clause revisions misses a new email opt-in clause. The authors propose recomputing scope. In the simulated [export feature](../experiences/advance-checks-walkthrough-cases.md#2-eliciting-a-customer-export-feature), the authors also identify scope predicates that could narrow the reach of owner clauses and propose comparing scope-query results rather than only area revisions.

The [parallel interface scenario](../experiences/advance-checks-walkthrough-cases.md#5-parallel-interface-change-and-consumer) illustrates a related but distinct gap: a concurrent consumer is invisible to the producer before the queue, despite disjoint writes and declared interface effects. The simulated queue catches a build failure after the producer merges. This does not establish that clause-scope recomputation alone would discover consumers; consumer discovery requires its own adequate read-set or interface analysis.

## Applying the lesson

Review whether additions, changed matching predicates or concurrent work can introduce clauses or readers that were absent from the earlier set. When the relevant universe and matching inputs are fixed, and the dependency set is known complete for the decision, a check of those known dependencies can suffice for that bounded change. A narrow check is not evidence of completeness when those conditions are unknown.

When membership can change, compare a fresh applicability query or consumer discovery against the earlier set at the relevant decision point, then assess affected work. This is a design option, not a proven control: incomplete facts, predicates or language support can leave the new result incomplete too. Broader discovery and re-verification may cost more computation, waiting and review than checking known revisions; narrower checks may save that work but risk late detection and rework. The walkthroughs provide no measured comparison or cost per accepted result.

## Evidence and confidence

The [first](../library/advance/checks/advance-checks-first-walks.md#simulations-expose-joins-between-intent-and-enforcement) and [second](../library/advance/checks/advance-checks-second-walks.md#combined-proposals-introduce-new-contradictions) reports make the scenario assumptions and reasoning accessible, but the second pass reuses the first cases and is not independent reproduction. These simulated counterexamples support reviewing the completeness assumption, not an estimate of frequency or proof that recomputation works in a deployed system. Actual implementation, independent reproduction, human effort and total cost per accepted result remain unknown. Applicability to other systems depends on their own scope definitions, discovery coverage and concurrency.

## Related research and revision

This caution extends the [second walkthrough report](../library/advance/checks/advance-checks-second-walks.md#combined-proposals-introduce-new-contradictions) by connecting its scope and consumer cases as a review question, without treating them as independent examples. Revisit the lesson if a pinned implementation and independent tests show the coverage and costs of narrow checks versus fresh discovery, including cases where predicates or consumer analysis are incomplete.
