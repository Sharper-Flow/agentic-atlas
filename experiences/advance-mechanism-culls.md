# Advance removed mechanisms and their maintenance surface

Topics: [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification), [Cost and models](../TOPICS.md#cost-and-models)

## Context

From April to August 2026 Advance retired several controls and workflow surfaces.
The inferred pressure was to avoid maintaining machinery that duplicated other
paths or imposed friction without enough return. Individual changes give narrower
reasons; the evidence does not quantify their combined cost or benefit.

## Choices and rationale

The removals did not eliminate every verification mechanism. The August
test-infrastructure change retained behavioral and other structural tests.
The separate [workflow-store case](advance-workflow-store.md#example-recovery-queried-the-workflow-it-needed-to-recover)
describes the later Temporal removal.

## Example: A duplicate runtime hint was reverted

### Situation

Agent files already carried lgrep-first guidance, according to the change author.

### Action

On April 24, [Advance reverted the runtime hint](https://github.com/Sharper-Flow/Advance/commit/deec9a31c40d9c6a34b3992df55835d1d1bdb723).
The commit says the duplicate cost about 80 tokens per turn without additional
coverage. This is the author's estimate, not a measured task outcome.

### Observed consequence

The runtime hint was removed. The cited commit does not measure whether agents
continued to follow the remaining guidance.

## Example: Dead workflow and verification surfaces were culled

### Situation

Advance carried a project-state workflow and several other workflow surfaces.
Its documentation-content tests also required changes across multiple surfaces,
according to the August change.

### Action

On May 6, the [first cull stage](https://github.com/Sharper-Flow/Advance/commit/efd44577a4f0c54655d626602953b7b420fd2021)
deleted project-state files and tests, with verification deferred to a later
stage. An [archive bundle](https://github.com/Sharper-Flow/Advance/commit/f7488fcb6c57957b1c34fcc3b2445fb17f359b11)
retired the agenda workflow on July 13. On July 28, the
[roadmap CLI removal](https://github.com/Sharper-Flow/Advance/commit/5d0a7e8d08fd1bad3e2f3e4ff824bf879056f51d)
removed a surface that a requirement already said must be absent.

On August 5, [another change](https://github.com/Sharper-Flow/Advance/commit/83dae423bee9a72f174ab25b4d2ad3c7f0927f86)
deleted 67 test and documentation-infrastructure files, including a gate
requiring code citations for every specification requirement. The author
described documentation-content assertions as enforcing prose consistency, not
runtime correctness.

### Observed consequence

The August commit reports 7,703 behavioral tests passing and no runtime code
changes. That report does not establish equivalent protection against lost
instructions or requirements. The roadmap report says the retired command
returned an unknown-command error and reports 311 passing tests across the
broader CLI scope.

## Outcome and cost

The cited changes establish removal and project-reported checks, not savings per
accepted result. Acceptance counts, human effort and total cost are unknown.

## Uncertainty and follow-up

The authors' rationales are not independent reproduction. Revisit if incidents
or comparative outcomes show what protection was lost or maintenance avoided.
The parallel Concord coverage-ledger removal is recorded in
[Concord's subtraction wave](concord-subtraction-wave.md); no causal link is established.

## Derived lessons

The duplicate hint supports [retiring duplicate controls only after identifying their purpose](../lessons/retire-duplicate-controls.md#observations-and-explanation).
The removed content checks qualify that lesson: retained behavioral tests alone
do not establish equivalent instruction coverage. The citation gate is a case of
[proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md#cases-and-evidence).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
reads the specification-citation gate as a reversed attempt to prove "done", and
the dead workflow surfaces as machinery that needed tending.
