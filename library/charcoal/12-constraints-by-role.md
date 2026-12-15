+++
id = "charcoal-constraints-by-role"
title = "Constraints by role: design choices and local obligations"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md"
kind = "research synthesis"
date = ""
topics = ["orchestration", "intent", "decision-governance"]
related = ["charcoal-planning-decisions", "sun-2026-must-becomes-maybe"]
+++

# Constraints by role: design choices and local obligations

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Orchestration](../../TOPICS.md#orchestration), [Intent](../../TOPICS.md#intent), [Decision governance](../../TOPICS.md#decision-governance).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Planners need measurable scenarios and ownership boundaries

Charcoal’s unmeasured judgment asks planners to state each quality scenario’s source, stimulus, environment, affected artifact, response and measure. Include data ownership, acceptable staleness, tenant boundaries, runtime dependencies, compatibility, migration and budgets. Su et al. studied detection of violations across 980 architecture decision records in 109 repositories, not whether these prompts work. Charcoal reports that evidence secondhand.

[Charcoal, lines 3–19](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L3-L19); [Su et al.](https://arxiv.org/abs/2602.07609).

### Implementers need the contract at the edit

Onagh and Nayebi report fewer hidden-test failures and invariant violations with explicit obligations, in a controlled experiment where 72 participants implemented Python tasks with an LLM; people, not autonomous agents, did the implementing. Charcoal read the primary text and recommends pairing local preconditions, postconditions and prohibited behavior with executable tests. Li et al., as reported by a reviewer, found agent pull requests rejected for ignoring conventions or duplicating functionality despite functional correctness. Dependency checkers can enforce forbidden edges, but tool availability does not show the proposed division of responsibilities improves delivery.

[Charcoal, lines 23–27](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L23-L27); [Charcoal register, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L52); [Onagh and Nayebi](https://arxiv.org/abs/2611.20195); [ArchUnit](https://www.archunit.org/userguide/html/000_Index.html); [import-linter](https://import-linter.readthedocs.io/en/stable/contract_types/); [dependency-cruiser](https://github.com/sverweij/dependency-cruiser/blob/main/doc/cli.md); [Li et al.](https://arxiv.org/abs/2603.26664).

### A summary can lose the force of a constraint

Sun et al. report that a summary can retain the topic of a blocker but omit its status, authority, fallback or owner. DevIntent reports substantial hidden-constraint violations among solutions passing stated tests, and Irion et al. report that tools lack awareness of infrastructure and organizational constraints. These reviewer reports motivate carrying failure semantics, retry limits, compatibility and permitted changes into local checks. Charcoal judges that functional tests alone do not prove intent adherence and would keep a separate architecture or compliance check. The reports do not quantify protection from a given handoff format. Atlas reads Sun et al. in full in [a separate record](../intent/sun-2026-must-becomes-maybe.md#restoring-the-stop-label-and-fields-restored-the-blocker-an-authorization-check-prevented-the-action-but-left-the-handoff-damaged), which qualifies that last point: on synthetic tasks with abstract actions, the paper compares handoff formats and reports that restoring the stop label and fields restored the blocker. Same study, not independent evidence.

[Charcoal, lines 29–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L29-L35); [Sun et al.](https://arxiv.org/abs/2608.24569); [DevIntent](https://arxiv.org/abs/2608.07614); [Irion et al.](https://arxiv.org/abs/2605.04973).

### Translate the chosen design into a bounded assignment

Charcoal’s proposed handoff preserves the outcome, decision and rationale, binding obligations, measurable scenarios, owner, contracts, transaction and retry behavior, migration and rollback, permitted edits and acceptance checks. Name who handles unchecked items. Planners need alternatives; implementers need the selected obligations. Little comparative evidence tests separate role prompts against identical context.

[Charcoal, lines 38–61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L38-L61).

extends: [Keep assumptions separate from decisions](07-planning-decisions.md#keep-assumptions-separate-from-decisions) — Charcoal lines 46–61; the handoff translates ownership and escalation into local write limits and checks.

### Shorter instructions do not replace enforcement

Reviewer reports by Tsuchida et al. and Zhao et al. describe policy compliance and lightweight-model results that vary by harness and model; Tsuchida et al. report weaker models as more sensitive to wording. Charcoal recommends ranked, local instructions for smaller models, preserving exact obligations and measurable thresholds, with checks near the edit; it warns against one large context file as the only enforcement. Evidence is thin on tenancy, residency and reversibility. Charcoal could not verify the cited Soliman and Keim, Yu or Zhu claims under the given author and year combinations.

[Charcoal, lines 63–71](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L63-L71); [Tsuchida et al.](https://arxiv.org/abs/2611.04367); [Zhao et al.](https://arxiv.org/abs/2610.32131).
