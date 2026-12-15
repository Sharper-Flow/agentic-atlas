+++
id = "charcoal-constraints-by-role"
title = "Constraints by role: design choices and local obligations"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md"
kind = "research synthesis"
date = ""
topics = ["orchestration", "intent", "decision-governance"]
related = ["charcoal-planning-decisions"]
+++

# Constraints by role: design choices and local obligations

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Orchestration](../../TOPICS.md#orchestration), [Intent](../../TOPICS.md#intent), [Decision governance](../../TOPICS.md#decision-governance).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Planners need measurable scenarios and ownership boundaries

Charcoal asks planners to state the stimulus, environment, affected component, response and measure. Include data ownership, acceptable staleness, tenant boundaries, runtime dependencies, compatibility, migration and budgets. Su et al. studied violations of 980 architecture decision records in 109 repositories, not whether these prompts work. Charcoal reports that evidence secondhand.

[Charcoal, lines 3–19](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L3-L19).

### Implementers need the contract at the edit

Onagh and Nayebi report fewer hidden-test failures and invariant violations with explicit obligations. Charcoal checked this source and recommends pairing local preconditions, postconditions and prohibited behavior with executable tests. Dependency checkers can enforce forbidden edges, but tool availability does not show the proposed division of responsibilities improves delivery.

[Charcoal, lines 23–27](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L23-L27); [Onagh and Nayebi](https://arxiv.org/abs/2611.20195); [ArchUnit](https://www.archunit.org/userguide/html/000_Index.html); [import-linter](https://import-linter.readthedocs.io/en/stable/contract_types/); [dependency-cruiser](https://github.com/sverweij/dependency-cruiser/blob/main/doc/cli.md); [Li et al.](https://arxiv.org/abs/2603.26664).

### A summary can lose the force of a constraint

Sun et al. report that a summary can retain the topic of a blocker but omit its status, authority, fallback or owner. DevIntent reports hidden violations among solutions passing stated tests. These reviewer reports motivate carrying failure semantics, retry limits, compatibility and permitted changes into local checks. They do not quantify protection from a given handoff format.

[Charcoal, lines 29–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L29-L35).

### Translate the chosen design into a bounded assignment

Charcoal’s proposed handoff preserves the outcome, decision and rationale, binding obligations, measurable scenarios, owner, contracts, transaction and retry behavior, migration and rollback, permitted edits and acceptance checks. Name who handles unchecked items. Planners need alternatives; implementers need the selected obligations. Little comparative evidence tests separate role prompts against identical context.

[Charcoal, lines 38–61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L38-L61).

extends: [Keep assumptions separate from decisions](07-planning-decisions.md#keep-assumptions-separate-from-decisions) — The handoff translates ownership and escalation into local write limits and checks.

### Shorter instructions do not replace enforcement

Reviewer reports by Tsuchida et al. and Zhao et al. describe differences across harnesses and models. Charcoal recommends ranked, local instructions for smaller models, preserving exact obligations and measurable thresholds. Evidence is thin on tenancy, residency and reversibility. Charcoal could not verify the cited Soliman and Keim, Yu or Zhu claims under the given author and year combinations.

[Charcoal, lines 63–71](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/12-constraints-by-role.md#L63-L71); [Tsuchida et al.](https://arxiv.org/abs/2611.04367); [Zhao et al.](https://arxiv.org/abs/2610.32131).
