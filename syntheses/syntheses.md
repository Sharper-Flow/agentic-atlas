# Syntheses

A [synthesis](../concepts/glossary.md#synthesis) compares source claims; it is not another source or an approved
decision. Link each claim to its evidence and locator. Preserve disagreements,
scope differences and dependencies between sources. Count a study or run
reported in several sources once, and note differences between its reports.
Distinguish missing evidence from negative evidence and retain failures, mixed
results and their scope. Consult the [evidence guide](../docs/evidence.md) and
link relevant [topics](../TOPICS.md) and [open questions](../questions/questions.md).

## Index

- [When should agent capabilities ship together or separately?](choosing-integration-boundaries.md) —
  [cost and models](../TOPICS.md#cost-and-models) and [orchestration](../TOPICS.md#orchestration);
  service analogies and unequal whole-harness comparisons do not settle seam cost.
- [What do execution sandboxes isolate?](what-execution-sandboxes-isolate.md) —
  [security and trust](../TOPICS.md#security-and-trust); coverage depends on
  execution paths and host-side capabilities.
- [What changes for users between omp and OpenCode V2?](omp-vs-opencode-v2.md) —
  [the landscape](../TOPICS.md#the-landscape) and [cost and models](../TOPICS.md#cost-and-models);
  design differences, enforcement limits and a matched synthetic first-request proxy.
- [Which parts of specification workflows are worth keeping?](what-to-keep-from-spec-workflows.md) —
  compare staged exercises, production handoffs, and the cost of review.
- [When should a coding agent clarify requirements?](when-to-clarify.md) —
  timing, missed questions and unnecessary interaction.
- [Which agent rules help?](which-agent-rules-help.md) — individual rule
  ablations, whole files and compliance limits.
- [When do delegation and independent checking improve an accepted change?](advance-delegation-and-verification.md) —
  [verification](../TOPICS.md#verification) and [cost per accepted result](../TOPICS.md#cost-and-models);
  checker limits and a hypothetical escalation example.
- [When does feedback help, and when does a pass mislead?](feedback-and-acceptance.md) —
  [verification](../TOPICS.md#verification) and [cost per accepted result](../TOPICS.md#cost-and-models).
- [When does enforcing a rule prevent more violations than stating it?](rule-text-and-enforcement.md) —
  [context](../TOPICS.md#context), [verification](../TOPICS.md#verification) and
  [security and trust](../TOPICS.md#security-and-trust); guidance, voluntary escalation and direct tool-call prevention.
- [Human supervision and concurrent coding agents](human-supervision.md) —
  throughput, self-reported burden and the missing accepted-change cost.
- [Human judgment with agents](human-judgment-with-agents.md) — collaboration,
  over-reliance and attention.
- [Do repository context files help coding agents?](do-repository-context-files-help-coding-agents.md) — [Context](../TOPICS.md#context)
- [When do length, position and surrounding material matter in a single input?](long-input-position-and-length.md) —
  [context](../TOPICS.md#context) and [cost and models](../TOPICS.md#cost-and-models);
  distinct effects and a proposed matched comparison.
- [When does a tool denial mean the action did not run?](did-the-tool-run.md) —
  [verification](../TOPICS.md#verification) and [security and trust](../TOPICS.md#security-and-trust);
  turn exit, action and check timing.
- [Why we replaced our harnesses](why-we-replaced-our-harnesses.md) — selected
  cases from Goost through Concord, including repairs and their limits.
- [Once a correction becomes a standing rule, how is it kept followed, current and retired?](rule-lifecycle.md) —
  [decision governance](../TOPICS.md#decision-governance) and [context](../TOPICS.md#context);
  rules delivered or checked where they apply were followed more, and retirement is untested.
- [Should the structure of agent work be held in code, written by the model for each task, or evolved over time?](orchestration-structure.md) —
  [orchestration](../TOPICS.md#orchestration) and [cost and models](../TOPICS.md#cost-and-models);
  held structure helps, model-chosen and evolved structure are not yet shown to transfer.
- [What OpenCode learned while redesigning its harness](opencode-team-lessons.md) —
  the team's reasons for V2, with limits on what transfers.
- [Where should review sit in an agentic workflow, and what makes it independent?](review-placement.md) —
  [code review](../TOPICS.md#code-review), [verification](../TOPICS.md#verification)
  and [orchestration](../TOPICS.md#orchestration); reviewer context and bug
  discovery time do not settle when authors should receive feedback.
- [Do constraints survive compaction and handoff?](do-constraints-survive-compaction-and-handoff.md) —
  [intent](../TOPICS.md#intent), [context](../TOPICS.md#context) and
  [security and trust](../TOPICS.md#security-and-trust); rule loss is
  consistent, harm in realistic tasks is not established.
- [Does a check made apart from the builder catch what the builder's own checks miss?](independent-verification.md) —
  [verification](../TOPICS.md#verification); one small study favours context
  separation over model separation, with provider confounded by capability.
- [Do context resets help long-running agents?](do-context-resets-help-long-running-agents.md) — [Context](../TOPICS.md#context) and [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)
- [What do existing harnesses converge on, and what does that not show?](what-does-harness-convergence-show.md) —
  [The landscape](../TOPICS.md#the-landscape); shared designs are documented, their outcomes are not.
- [What can be recovered when agents join an existing project?](what-can-be-recovered-when-agents-join-an-existing-project.md) —
  [Adoption](../TOPICS.md#adoption); recovery is incomplete and no source compares adoption orders.
- [Does organizing code and records change agent cost or correctness?](does-organizing-code-and-records-change-agent-cost-or-correctness.md) —
  [information organization](../TOPICS.md#information-organization); cost
  changed more reliably than correctness, in both directions.
- [Where do boundaries against untrusted content hold?](where-do-boundaries-against-untrusted-content-hold.md) —
  [security and trust](../TOPICS.md#security-and-trust) and [verification](../TOPICS.md#verification);
  plan-first designs are untested against adaptive attacks.
- [What keeps parallel agent work correct when it is merged?](what-keeps-parallel-agent-work-correct-when-merged.md) —
  [state, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery);
  how often interference happens before review is unknown.
- [What drives the cost of an agent run, and which levers lower it?](what-drives-agent-run-cost-and-which-levers-lower-it.md) —
  [cost and models](../TOPICS.md#cost-and-models); token counts did not
  track billed cost, and no study reports cost per accepted change.
- [What the harness evolution selected for](what-the-harness-evolution-selected-for.md) —
  [orchestration](../TOPICS.md#orchestration) and
  [decision governance](../TOPICS.md#decision-governance); recurring
  pressures across Goost, Advance, Concord and the host layer, compared with
  human-factors, safety and handoff research.

## Compact template

Copy into a new synthesis note when a comparison is warranted:

```markdown
# Question and scope

## Best-supported answer

Answer the question within its scope; state uncertainty and link the specific
claims and locators that support the answer. Say when evidence cannot answer it.

## Scope and currency
- Last checked: date or unknown.
- Outcome measure: the result the question is judged by, and which linked
  evidence measures it rather than a proxy.
- Version and scope: models, harnesses, tasks and environments covered, or unknown.
- Revisit triggers: new evidence or changes that would require review.

## Sources and dependencies
Links to claims and locators; note shared data or other dependence.

## Agreement and conflict
Compare specific linked claims under their conditions. Give comparable metrics,
baselines and units when available; explain mismatches and retain negative and
mixed results. Attribute source claims and preserve authors' terms.

## Interpretation and limits
Distinguish inference from source claims; note applicability and unknowns. For
hypotheses, seek counterevidence and say what would change the conclusion. Where
relevant, explain trade-offs, known causes versus conjecture and conditions
for reconsideration.

## Open questions
Link the question register and evidence needed.

## Revisions
Date, reason, affected scope and links to earlier evidence or superseding work.
```

Keep approved decisions separate and identify their evidence and approving owner.
