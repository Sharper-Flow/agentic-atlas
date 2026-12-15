# When does feedback help, and when does a pass mislead?

## Best-supported answer

Feedback can help an agent repair a defect without establishing that the
result meets the requirement. A useful check must reach the agent, distinguish
the right behavior from the wrong one and cover the risk that matters.
Those are three different claims. The evidence comes through one collection,
mostly from small single-setup comparisons, and much of it is reviewer-reported.
It shows that each failure can occur, not how often it occurs.

## What changed with feedback

- **Delivery:** A [turn-end type check](../library/charcoal/10-agent-tooling.md#a-required-check-differed-from-unsolicited-diagnostics)
  raised accepted outcomes from 1 to 11 of 12 seeded defects in one
  reviewer-reported practitioner experiment. Sending diagnostics automatically
  did not help there. [Other reports](../library/charcoal/13-static-checks.md#diagnostics-depend-on-repository-quality-and-actual-use)
  differ in kind: a study reports better repair of seeded errors with richer
  diagnostics, while a vendor account reports distraction in poorly typed
  repositories. In one compiler-guided study,
  a [9B model regressed on one Rust task](../library/charcoal/13-static-checks.md#more-compiler-feedback-did-not-always-help).
- **Correctness:** [Revealing upstream tests](../library/charcoal/03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark)
  helped one model building Python libraries; in a reviewer-reported repair
  experiment, reliable tests helped a smaller model while its own generated
  tests hurt it. On SWE-bench,
  [patches passing issue-generated tests](../library/charcoal/15-test-strategy.md#passing-visible-tests-can-hide-acceptance-failures)
  still failed hidden tests. The fraction rose after refinement against the
  generated tests for both models. Different test authors, tasks and measures
  prevent a direct comparison. A stronger optimization loop can still target
  the wrong behavior.
- **Enforcement:** In [OpenCode 2.4.1](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn),
  denied calls and successful calls both left the CLI with exit code zero.
  Checking the intended effect distinguished them. That experiment did not
  compare the hook with prompt-only rules or test whether the requested
  action was appropriate.

## Count accepted outcomes, not just passing checks

[Jain’s Java experiment](../library/charcoal/01-task-briefs.md#a-bundled-harness-helped-one-model-but-not-both)
reports 3/10 to 10/10 accepted runs for a cost-optimized model; a frontier
model scored 10/10 with or without the harness. Contracts, examples and
feedback changed together, and Charcoal reports the experiment secondhand. In a
[separate exercise benchmark](../library/charcoal/03-greenfield-context.md#partial-credit-can-hide-fewer-completions),
weighted pass scores improved at 28 times the tokens and 15 times the elapsed
time, while one model completed fewer tasks. Neither comparison establishes
savings per accepted engineering result. Count all attempts, review and repair effort against independently accepted work.

## Scope and open question

Topics: [Verification](../TOPICS.md#verification), [Cost and models](../TOPICS.md#cost-and-models).

Checked 2026-12-14 against the [Charcoal collection](../library/charcoal/README.md).
Several chapters interpret the same studies. In particular, the discussion
of Java harnesses in the greenfield and brief chapters describes one experiment.
The [register](../library/charcoal/sources.md) distinguishes reviewer accounts
from primary-text checks. Neither is independent reproduction.

[Who should check and escalate?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open. Revisit with matched tasks, versions and budgets that vary test
ownership separately from feedback timing, measure hidden defects and include
human review costs.
