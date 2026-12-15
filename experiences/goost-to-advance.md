# From Goost to Advance

Topics: [Intent](../TOPICS.md#intent), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Decision governance](../TOPICS.md#decision-governance)

## Context

[Goost](../concepts/glossary.md#goost-advance-and-concord) and Advance were successive attempts to support agent-assisted development. The project owner recalls dissatisfaction with stock [OpenCode](../concepts/glossary.md#opencode), the Claude Code CLI and specification tooling such as GitHub Spec Kit, and reluctance to trust a large externally built [harness](../concepts/glossary.md#harness). This is firsthand recollection of motivation, not a public incident report, evidence of adoption or a finding about those tools. Acceptance criteria for the transition and who applied them are unknown.

## Choices and rationale

Goost addressed the reported tendency of agents to change their own todos, complete work prematurely and drift from scope with confirmed immutable criteria, according to its [README](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/README.md#L29-L46). A January 16, 2026 [proposal](https://github.com/JRedeker/goost/blob/743cf85e2cb1915ff2297b445122c9aa2aabc47b/jsonl-storage-proposal.md#L3-L26) described a new project inspired by OpenSpec, a separate tool from GitHub Spec Kit. It identified formatting-sensitive parsing, concurrent edits to `tasks.md` and implicit dependencies, while recognizing that pure JSON was awkward for human prose.

## Example: stale proposals prompted a refactor command

### Situation

Goost had to manage proposals that could become stale as the surrounding project changed.

### Action

A January 16, 2026 [Goost commit](https://github.com/JRedeker/goost/commit/d378c865309d770a7a231d0dfb6f3efe5aec4d9f) added `/openspec-refactor` for stale proposals. On January 22, an [Advance proposal](https://github.com/JRedeker/goost/blob/61a334493baf8b06a589fe780b3284bd72f200e5/advance/proposal.md#L3-L24) proposed JSON for facts, a SQLite cache and Markdown for rationale, alongside validation against existing requirements and a plugin-first approach.

### Observed consequence

The artifacts document a change in proposed approach, not a demonstrated improvement in completed work. An [earlier revision of that proposal](https://github.com/JRedeker/goost/blob/e174e0800159ca8ddbd3a8d6f66f9ab30bd68ad7/advance/proposal.md#L551-L561), committed the same day, carried forward terse instructions, stale-proposal checks, sibling scans and question or permission detection as Goost lessons. The January 22 [Advance plugin scaffold](https://github.com/Sharper-Flow/Advance/commit/bdf259aa162ae192af5b18899ccdc653b085528d) shows a scaffold, not adoption or speed.

## Example: priority and tags did not distinguish gate behavior

### Situation

The Advance proposal made [“specs as laws”](https://github.com/JRedeker/goost/blob/61a334493baf8b06a589fe780b3284bd72f200e5/advance/proposal.md#L20) a core idea: requirements were to be enforced during change validation. Requirements also carried classifications such as priority and tags, which a reader could expect to affect that enforcement.

### Action

On August 10, 2026, an [Advance issue](https://github.com/Sharper-Flow/Advance/issues/423) reported that priority and tags did not differentiate gate behavior. A later [predecessor-lessons document](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-predecessor-lessons.md#L17) linked the issue as Concord design input.

### Observed consequence

The report qualifies the idea of “specs as laws”: the reported classifications did not distinguish gate behavior. The report postdates Concord's July 25 design start and its August 6–7 bootstrap, so it tests an idea Advance carried forward rather than explaining the move from Goost to Advance or the initial Concord design. It does not establish that Advance enforced no requirements, or that a later design resolved the reported behavior.

## Outcome and cost

The public artifacts show successive design proposals and a plugin scaffold; they do not establish acceptance, total attempts, human effort, cost or cost per accepted result. The available evidence does not identify a definitive breaking point or establish which alternatives were considered in full.

## Uncertainty and follow-up

The project owner's recollection is direct but not independently documented here. The project-authored reports and proposals are useful evidence of intent and reported experience, not independent measurements; independent reproduction is unknown. The linked sources were checked on December 15, 2026 UTC. Revisit if implementation, adoption or acceptance evidence becomes available, or the cited revisions change.

## Derived lessons

The stale-proposal command and later structured-storage proposal illustrate [comparing local repair with boundary replacement](../lessons/replace-the-boundary.md#observations-and-explanation). The artifacts do not establish that the command prompted the proposal or that replacement improved accepted work.
