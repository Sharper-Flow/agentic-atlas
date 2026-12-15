# When does feedback help, and when does a pass mislead?

## Best-supported answer

Feedback can help an agent repair a defect without establishing that the
result meets the requirement. A useful check must reach the agent, distinguish
the right behavior from the wrong one and cover the risk that matters.
Those are three different claims.

## What changed with feedback

- **Delivery:** A [turn-end type check](../library/charcoal/10-agent-tooling.md#a-required-check-differed-from-unsolicited-diagnostics)
  raised accepted outcomes from 1 to 11 of 12 seeded defects in one practitioner
  experiment. Sending diagnostics automatically did not help there. Other
  [diagnostic studies](../library/charcoal/13-static-checks.md#diagnostics-depend-on-repository-quality-and-actual-use)
  report gains on seeded errors but distraction in poorly typed repositories.
  A [9B model regressed on one Rust task](../library/charcoal/13-static-checks.md#more-compiler-feedback-did-not-always-help).
- **Correctness:** [Revealing upstream tests](../library/charcoal/03-greenfield-context.md#revealing-reliable-tests-helped-one-library-benchmark)
  helped one model building Python libraries. In contrast, on SWE-bench,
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
reports 3/10 to 10/10 accepted runs for one model and no change for another.
Contracts, examples and feedback changed together. In a
[separate exercise benchmark](../library/charcoal/03-greenfield-context.md#partial-credit-can-hide-fewer-completions),
weighted pass scores improved at 28 times the tokens and 15 times the elapsed
time. Neither comparison establishes savings per accepted engineering result.
Count all attempts, review and repair effort against independently accepted work.

## Scope and open question

Checked 2026-12-14 against the [Charcoal collection](../library/charcoal/README.md).
Several chapters interpret the same studies. In particular, the discussion
of Java harnesses in the greenfield and brief chapters describes one experiment.
The [register](../library/charcoal/sources.md) distinguishes reviewer accounts
from primary-text checks. Neither is independent reproduction.

[Who should check and escalate?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open. Revisit with matched tasks, versions and budgets that vary test
ownership separately from feedback timing, measure hidden defects and include
human review costs.
