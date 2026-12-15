# From Goost to Advance

Topics: [Intent](../TOPICS.md#intent), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery), [Decision governance](../TOPICS.md#decision-governance)

## Context

Goost and Advance were successive attempts to support agent-assisted development. The project owner recalls dissatisfaction with stock OpenCode, the Claude Code CLI and specification tooling such as GitHub Spec Kit, and reluctance to trust a large externally built harness such as oh-my-openagent. This is firsthand recollection of motivation, not a public incident report, evidence of adoption or a finding about those tools. Acceptance criteria for the transition and who applied them are unknown.

## Choices and rationale

Goost addressed the reported tendency of agents to change their own todos, complete work prematurely and drift from scope with confirmed immutable criteria, according to its [README](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/README.md#L29-L46). A later [proposal](https://github.com/JRedeker/goost/blob/743cf85e2cb1915ff2297b445122c9aa2aabc47b/jsonl-storage-proposal.md#L3-L26) described a new project inspired by OpenSpec, a separate tool from GitHub Spec Kit. It identified formatting-sensitive parsing, concurrent edits to `tasks.md` and implicit dependencies, while recognizing that pure JSON was awkward for human prose.

## Example: stale proposals prompted a refactor command

### Situation

Goost had to manage proposals that could become stale as the surrounding project changed.

### Action

A [Goost commit](https://github.com/JRedeker/goost/commit/d378c865309d770a7a231d0dfb6f3efe5aec4d9f) added `/openspec-refactor` for stale proposals. A subsequent [Advance proposal](https://github.com/JRedeker/goost/blob/61a334493baf8b06a589fe780b3284bd72f200e5/advance/proposal.md#L3-L24) proposed JSON for facts, a SQLite cache and Markdown for rationale, alongside validation against existing requirements and a plugin-first approach.

### Observed consequence

The artifacts document a change in proposed approach, not a demonstrated improvement in completed work. A later [proposal](https://github.com/JRedeker/goost/blob/e174e0800159ca8ddbd3a8d6f66f9ab30bd68ad7/advance/proposal.md#L551-L561) carried forward terse instructions, stale-proposal checks, sibling scans and question or permission detection as proposals. The January 2026 [Advance plugin scaffold](https://github.com/Sharper-Flow/Advance/commit/bdf259aa162ae192af5b18899ccdc653b085528d) shows a scaffold, not adoption or speed.

## Example: priority and tags did not distinguish gate behavior

### Situation

Advance treated specifications as governing requirements, but individual classifications also needed meaningful behavior.

### Action

On August 10, 2026, an [Advance issue](https://github.com/Sharper-Flow/Advance/issues/423) reported that priority and tags did not differentiate gate behavior. A later [predecessor-lessons document](https://github.com/Sharper-Flow/concord/blob/bbc1520d6fdb32b125d5a1bfe36c6c5722df2c8c/.concord/docs/advance-predecessor-lessons.md#L17) linked the issue as design input.

### Observed consequence

The report qualifies the idea of “specs as laws”: the reported classifications did not distinguish gate behavior. It does not establish that Advance enforced no requirements, or that a later design resolved the reported behavior.

## Outcome and cost

The public artifacts show successive design proposals and a plugin scaffold; they do not establish acceptance, total attempts, human effort, cost or cost per accepted result. The available evidence does not identify a definitive breaking point or establish which alternatives were considered in full.

## Uncertainty and follow-up

The project owner's recollection is direct but not independently documented here. The project-authored reports and proposals are useful evidence of intent and reported experience, not independent measurements; independent reproduction is unknown. Source summaries were supplied as checked on December 15, 2026 UTC; the original links were not independently fetched for this note. Revisit if implementation, adoption or acceptance evidence becomes available, or the cited revisions change.

## Derived lessons

None linked yet: comparison with other recorded experiences is needed before selecting a transferable lesson.
