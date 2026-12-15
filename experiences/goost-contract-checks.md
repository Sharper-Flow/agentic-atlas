# Goost contracts and inferred check results

Topics: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification)

## Context

[Goost](../concepts/glossary.md#goost-advance-and-concord) was an [OpenCode](../concepts/glossary.md#opencode) plugin and instruction set. Its
[README at revision ee02a5d](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/README.md#L28-L46)
lists goal drift and completion without verification among agent failure
modes, argues that todo lists cannot prevent them because the agent controls the
list, and presents contracts as immutable success criteria that the user
confirms and that require evidence before completion. This is design rationale,
not a measured drift or failure rate. The changes below date from January 2026;
commit dates are UTC. Acceptance criteria for the work and who applied them are
unknown. Evidence was checked on 2026-12-15 UTC.

## Choices and rationale

On January 12, the
[TDD mandate](https://github.com/JRedeker/goost/commit/3fbf700acf66ec10012d3f21b82e0665db5da813)
made agents follow a Requirement-Spec-Test-Code sequence with red and green
phase evidence, and taught the plugin to record red or green from test-runner
commands. The cited commit does not say why phases were recorded by the
plugin; consistency with the README's concern about unverified completion is an
inference.

On January 14, a
[workflow change](https://github.com/JRedeker/goost/commit/c33a53efd11242a806b58e7da5a118c84c1ce4c3)
titled "soften openspec-apply enforcement" added a user confirmation question
before implementation under a contract. It kept red and green evidence for
logic-heavy work, allowed build, lint and manual inspection for trivial
documentation, configuration and copy changes, and defaulted to the full
sequence when the agent was uncertain. These are instructions, not evidence
that agents or users followed them.

## Example: Missing exit status can yield a green inferred result

### Situation

The plugin needed a check result when the Bash tool output carried no exit
code. In the
[January 12 implementation](https://github.com/JRedeker/goost/blob/3fbf700acf66ec10012d3f21b82e0665db5da813/plugin/index.ts#L428-L445),
the fallback returned failure only when the output contained the lowercase
substring `error`, and success otherwise. A
[revision eight minutes later](https://github.com/JRedeker/goost/blob/74cb26793c65b85d409ebe5937c8750d444a1011/plugin/index.ts#L429-L441)
parsed the output with a schema and replaced the substring with a failure
pattern.

### Action

At [revision ee02a5d](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/plugin/index.ts#L448-L473),
for a command the plugin recognizes as a test runner, the plugin uses the exit
code when present. Otherwise it tests the output against a
[case-insensitive failure pattern](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/plugin/types.ts#L278-L279)
that matches words such as `FAIL` and `ERROR`. Empty output, or output that
fails schema parsing and is replaced with an empty string, yields success. A
success sets the status to green and, while a contract is active, marks the
contract's green phase as seen.

### Observed consequence

Static reading of revision ee02a5d shows two possible misclassifications when
no exit code is present. Empty or unparsable output from a recognized runner is
recorded as green and can satisfy the active contract's green-phase record. A
passing run whose output contains a matched word, such as `0 errors`, is
recorded as red. This is a code path, not an observed incident or an executed
test; whether the host ever omitted the exit code for a test command is
unknown.

## Outcome and cost

The cited evidence does not show how often the fallback ran, whether it
produced a wrong phase record, or whether any contract result was accepted on
that basis. Attempts, human effort and cost are unknown.

## Uncertainty and follow-up

The code and instruction text are primary evidence for their revisions; they do
not establish adoption or runtime frequency. Independent reproduction is
unknown. Revisit with execution traces, a test that runs the fallback with
empty output, or a change to the inference code.

## Derived lessons

The static fallback path supports [checking the grader's treatment of missing status](../lessons/check-the-grader.md#observations-and-explanation): empty output can yield green without an exit code. Runtime frequency and any accepted misclassification are unknown.
