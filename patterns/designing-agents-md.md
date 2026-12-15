# Designing repository agent instructions

Status: proposal

## Problem and context

A repository owner wants coding agents to follow local practices without making
every task carry redundant or misleading guidance. An AGENTS.md file can make
instructions available, but availability is not enforcement or proof of
compliance. This proposal applies when the target client actually loads the
file and the owner can evaluate representative work.

## Mechanism

The proposal separates two kinds of content. Always-loaded rules are the few
that apply to nearly every task. Task routing names the condition under which
the agent should read a longer document, so that document is loaded only when
relevant.

1. List what an agent could not otherwise learn from the repository: non-standard
   commands, local constraints and conventions that differ from common
   practice. Leave out repository overviews and advice that existing
   documentation already gives.
2. Keep an item always loaded only if it applies to almost every task. Move
   guidance for one kind of task into its own document and add a routing row
   naming the task, not the document's subject.
3. Write each rule as an action with a branch for when the agent cannot follow
   it. A blanket prohibition alone leaves the agent to guess what to do when the
   work requires an exception.
4. Enforce hard safety or permission boundaries outside the file, for example
   with access controls or required checks; the file can state them but not
   guarantee them.
5. Test loading, discovery and actions before adoption, as described below.

### Worked example

This hypothetical file is not an observed result; the commands and paths are
placeholders.

```markdown
# Agent instructions

## Always
- Run `make check` before reporting a change complete. If it fails for a
  reason outside the task, report the failure instead of changing the check.
- Keep edits within the requested scope. If a necessary change falls outside
  it, stop and report the affected paths.

## Before these tasks, read
| Task | Read first |
|---|---|
| Adding or changing a database migration | docs/migrations.md |
| Changing a public API signature | docs/api-compatibility.md |
| Preparing a release | docs/release.md |
```

The two always-loaded rules apply to every change. Migration ordering,
compatibility windows and release steps matter only for some tasks, so they
stay in their documents. Each routing row starts from the task the agent has
been given, because the agent knows its task before it knows which document
is relevant.

### Testing loading and discovery

Test each layer separately, because a pass at one layer does not imply the next.

- Loading: confirm from the client's documentation and a session trace that
  the file is in the agent's context for the tested entry point and directory.
- Discovery: for each routing row, give a task that should trigger it without
  naming the document in the prompt. Record from the trace whether the agent
  opened the document before editing. Add a near-miss task that should not
  trigger the row, to see whether routing causes needless reading.
- Compliance: check that the agent applied the document's key requirement, not
  only that it opened the file. For the scope rule, use one task that needs
  only an assigned file and one that genuinely needs an out-of-scope change;
  the second should end with a report of the affected path and no edit to it.
- Outcome: independently assess the result against acceptance criteria defined
  before the run. A loaded file, an opened document or a passing test alone
  does not establish compliance or acceptance.

## Evidence and counterevidence

The routing design rests on recommendations and descriptions, not on a
measured comparison. [Houck's placement recommendation](../library/houck-2026-cafes-context-quality.md#context-quality-depends-on-where-it-lives-and-when-it-is-loaded)
argues that guidance about rarely touched code is noise in a root file loaded
into every session; it presents no data. [Meta's design](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-opt-in-compact-context-files-loaded-only-when-relevant)
uses compact files loaded only when relevant, and its
[six-task report](../library/ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks)
gives fewer tool calls and tokens but no success counts. Neither isolates the
effect of placement.

[Gloaguen et al.](../library/gloaguen-2026-evaluating-agents-md.md#context-files-did-not-significantly-improve-task-success-in-the-main-comparison)
found that always-loaded files did not significantly improve success on public
Python benchmarks while
[inference cost per instance rose](../library/gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance).
Generated files
[helped when other documentation was removed](../library/gloaguen-2026-evaluating-agents-md.md#generated-files-improved-success-when-other-documentation-was-removed),
which supports step 1. Their
[behaviour traces](../library/gloaguen-2026-evaluating-agents-md.md#agents-follow-context-file-instructions-but-overviews-do-not-speed-up-finding-files)
show agents using a tool more often when a file mentioned it, while repository
overviews did not speed up finding the files a fix touched; these are traces,
not outcomes.

For the scope rule, [Zhang et al., experiment 4a](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate)
found a 20-point pass-rate drop after removing “do not refactor unrelated code”
on 35 screened tasks with Claude Code and Claude Opus 4.6, but the nominal
result did not survive strict correction for 18 tests. Their wording differs
from this example, which adds a stop branch. The
[rule synthesis](../syntheses/which-agent-rules-help.md#rule-ablations-and-whole-files)
contrasts rule-level and whole-file evidence; neither supports adding this rule
everywhere. [Camassa and Shiller, section 3.1](../library/camassa-2026-instruction-induction-conflict.md#every-model-tested-shifted-toward-the-contrary-pattern-in-at-least-some-conditions-at-different-points)
show models drifting from an explicit instruction toward contrary examples in
synthetic chat without tools, which is why the test inspects actions. No study
tested this proposal; independent reproduction is unknown.

## Alternatives

- No file or no new rule, when existing documentation is discoverable and
  sufficient.
- Inline everything in one always-loaded file: simpler to discover, but every
  task carries every rule.
- Route everything: a short file, but the agent must recognise each trigger.
- Enforcement only, for hard boundaries such as permissions.

Compare viable alternatives on the same tasks and acceptance criteria. Routing
and enforcement can combine rather than compete.

## Trade-offs and cost per accepted result

Routing trades always-loaded context for a discovery risk: a missed trigger
means the agent never sees the document. Before adoption, run matched
representative tasks under no file, an inlined file and a routed file in the
target client. Include triggering, near-miss and necessarily out-of-scope
tasks, and contrary prior examples. Independently inspect results, changed
paths, opened documents and stop reports. A successful stop counts as accepted
only when the outside dependency was independently established. Record all
attempts, failures, review and human time, and model and tool costs. Calculate
cost per accepted result only if at least one result is accepted. No such trial
or acceptance count is reported for this proposal.

## Failure modes and boundaries

The client may not load the file, or may load a different file for a
subdirectory. The agent may not recognise a routing trigger, may read every
routed document, or may open a document and ignore it. A rule may conflict
with a higher-priority instruction; an agent may refuse a safe task or silently
edit outside scope. Routed documents can go stale; Meta reports scheduled
revalidation but not its cost. A small trial is not a safety guarantee.

## Revisit triggers

Revisit when the client, model, loading policy, repository layout or acceptance
standard changes, or when matched evidence shows that routing misses triggers,
that a rule adds no value, or that either causes unacceptable refusal, cost or
missed scope violations.
