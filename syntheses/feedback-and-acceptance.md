# When does feedback help, and when does a pass mislead?

## Best-supported answer

[Feedback](../concepts/glossary.md#implementation-feedback) can help an agent repair a defect without establishing that the
result meets the requirement. A useful check must reach the agent, distinguish
the right behavior from the wrong one and cover the risk that matters.
Those are three different claims. The studies below use different tasks,
models and definitions of a pass. They show that each failure can occur,
not how often it occurs in other projects.

## Scope and currency

- Outcome measure: defects repaired and requirements independently met.
  The linked studies measure test and diagnostic results under differing
  criteria; passing a check is a proxy for meeting the full requirement.

## What changed with feedback

- **Delivery:** In one [practitioner experiment](../library/barber-2026-language-server-feedback.md#a-submission-gate-caught-defects-that-edit-triggered-feedback-missed),
  11 of 12 seeded bad completions were accepted by the workflow without a check
  or with edit-triggered diagnostics, versus 1 of 12 with a submission gate.
  The edit trigger rarely fired. A [seeded type-error study](../library/krishnamurthi-2026-type-error-ablation.md#richer-diagnostics-improved-aggregate-repair-in-a-seeded-corpus)
  found more test-passing repairs with richer diagnostics, while a
  [vendor report](../library/nilsen-2026-pyrefly-feedback.md#type-coverage-and-feedback-delivery-affected-the-reported-agent-behavior)
  described distraction in repositories with little type coverage. Earlier
  [compiler feedback](../library/mundler-sasahara-2026-generative-compilation.md#earlier-compiler-feedback-did-not-improve-every-model-task-result)
  reduced compiler errors on average but did not consistently improve
  functional scores.
- **Correctness:** [Revealing upstream tests](../library/ding-2026-nl2repo-bench.md#exposing-upstream-tests-improved-the-exposed-suite-score)
  improved one model’s score on the same suite it saw during generation.
  In [ExecCritic](../library/tao-2026-execcritic.md#generated-test-source-changed-the-fixed-repair-agents-result),
  tests from a stronger model raised a fixed repair agent's official
  test-based resolved rate and tests from the smaller model lowered it,
  compared with the no-test baseline.
  In TDD-bench Verified, [some patches that passed generated tests](../library/ahmed-2026-test-overfitting.md#generated-test-passes-included-hidden-test-failures)
  failed hidden gold or regression tests. Such failures accounted for a
  larger share of generated-test passes after refinement in both models;
  the passing subset changed. Even [revealed gold tests](../library/ahmed-2026-test-overfitting.md#revealed-gold-tests-still-left-regression-failures)
  left some regression failures. A test can help an agent repair a patch
  without proving the repair meets the whole requirement.
  In [Böckeler's exploratory TDD comparison](../library/verification/bockeler-2026-tdd-in-the-agent-loop.md#agent-only-tdd-showed-no-clear-advantage-in-this-small-comparison),
  no clear model-judged quality or mutation-score advantage emerged across
  three small tasks; the small, partly reused samples do not establish
  equivalence.
  Agents sometimes [skipped or faked a red step](../library/verification/bockeler-2026-tdd-in-the-agent-loop.md#the-agent-sometimes-skipped-or-faked-the-red-step),
  and a failing test is a defect signal only when its failure cause is checked.
- **Enforcement:** In [OpenCode 2.4.1](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn),
  denied calls and successful calls both left the CLI with exit code zero.
  Checking the intended effect distinguished them. That experiment did not
  compare the hook with prompt-only rules or test whether the requested
  action was appropriate.

## Count accepted outcomes, not just passing checks

[Jain’s Java experiment](../library/jain-2026-harness-cost.md#a-bundled-harness-improved-observed-luna-acceptance-but-not-sol-acceptance)
reports 3/10 to 10/10 test-accepted runs for a cost-optimized model; a frontier
model scored 10/10 with or without the [harness](../concepts/glossary.md#harness). Contracts, examples and
feedback changed together. Acceptance required startup and all 178 external
tests, not human review or merge. Jain’s [estimated API cost per attempt](../library/jain-2026-harness-cost.md#per-attempt-estimates-rose-with-the-harness)
excludes the work to build, review and maintain the harness.

In [Sacouto et al.’s exercise benchmark](../library/sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost),
weighted test scores improved at 28 times the tokens and 14.9 times the elapsed
time of a single-call baseline. GPT-5.4 mini passed fewer complete suites on
the hard tasks despite gaining partial credit. Neither comparison measures
savings per accepted engineering result. Count all attempts, review and
repair effort against independently accepted work.

[Ronacher's unattended CPython run](../library/orchestration/ronacher-2026-astra-software-factory.md#one-unattended-factory-run-produced-no-result-its-author-valued)
ended with no result its author valued. He reports the same code problems in
regular use of the GPT-6 Astra model, but also faults the single 35-hour
prompt. His rough API-spend estimate is not a verified bill or complete cost,
and cost per accepted result is undefined.
[Pocock's feature case](../library/orchestration/pocock-2026-21000-line-feature.md#a-specification-and-nine-sub-issues-led-to-a-large-integration-result)
reports a merged, demonstrated feature after specification and decomposition,
with further QA planned; total costs and acceptance criteria are unknown. These
different tasks, models (GPT-6 Astra versus Opus 5.5) and workflows do not
isolate a cause of their different outcomes.

## Scope and open question

Topics: [Verification](../TOPICS.md#verification), [Cost and models](../TOPICS.md#cost-and-models).

The [original-source follow-up](../inbox/charcoal.md#original-source-follow-up)
records what Atlas checked directly. [Charcoal](../concepts/glossary.md#charcoal)’s chapters interpret some of the
same studies: two accounts of the Java harness comparison still describe one
experiment. The [Charcoal register](../library/charcoal/sources.md) records
Charcoal’s own check depth. Reading either account is not reproduction.

[Who should check and escalate?](../questions/questions.md#how-are-results-independently-checked-and-escalated)
remains open. Revisit with matched tasks, versions and budgets that vary test
ownership separately from feedback timing, measure hidden defects and include
human review costs.

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
