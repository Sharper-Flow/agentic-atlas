# ADLC evidence and hypotheses

Status: proposal

This note checks the [agentic development lifecycle](README.md) against
records already in Atlas. No source measured the ADLC itself; every
relationship below is to evidence about its parts, and most of that evidence
is practitioner judgment or single studies without independent reproduction.

## What Atlas supports

### Plans and durable knowledge differ by lifecycle

Charcoal judges that a plan serves one change while reference material
describes continuing boundaries, contracts and consequential rationale, and
proposes promoting standing rules and decisions while discarding sequencing
and checkpoints. This **supports** the spec and planning split in the
[model](model.md). It is unmeasured judgment.
Source: [plans versus durable docs](../library/charcoal/14-plans-versus-durable-docs.md#promote-lasting-knowledge-not-execution-mechanics).

### Rules should name what enforces them

Charcoal proposes linking each must-hold rule to an enforcing check and owner.
This **supports** the `enforced_by` field in [record shapes](record-shapes.md).
It is unmeasured judgment from the same report, so agreement with the previous
claim is consistency, not independent support.
Source: [architecture documentation](../library/charcoal/06-architecture-documentation.md#connect-architecture-invariants-to-owners-and-checks).

### Code should enforce contract boundaries, not models

The capability-design pattern uses a synthetic scenario to argue for fixed
code at a contract boundary and against letting a model override a
rejection. This **supports** the checker that rejects but never edits. It is
a worked proposal, not evidence.
Source: [capability design](../patterns/capability-design.md#worked-decision-deterministic-code-or-model-judgment).

### Drafting requirements and finishing clarification help

ReqClarifyBench reports that a requirements draft without answers outscored a
bare intent, and SWE-Clar reports lower pass rates when questions continued
during coding rather than ending first. Both **support** Foundation mode's
drafting and the planning cut. Each is a single benchmark under its own
protocol; transfer to whole products is untested.
Sources: [drafting helped](../library/charcoal/08-research-and-elicitation-loops.md#drafting-helped-before-the-first-answer),
[SWE-Clar](../library/li-2026-swe-clar.md).

### Some constraints must be settled before the first slice

Charcoal argues that storage, retention and deletion choices can constrain
schemas before features ship. This **supports** drafting the data model in
Foundation mode, while its advice to defer speculative detail **qualifies**
how much else is specified.
Sources: [foundation order](../library/charcoal/04-foundation-order.md#some-constraints-can-shape-the-first-slice),
[greenfield context](../library/charcoal/03-greenfield-context.md#defer-speculative-detail-not-binding-constraints).

## What Atlas qualifies or challenges

### A shared spec can carry a mistaken design into code

Asana's engineers report a flawed race-condition assumption carried from spec
to code and tests. This **challenges** any reading of Foundation mode as
planning in isolation, and motivates the early walking skeleton in
[modes](modes.md). It is an interested first-hand account.
Source: [Asana spec-driven](../library/li-batra-2026-asana-spec-driven.md#a-shared-spec-can-preserve-a-mistaken-design).

### Thorough specs cost substantial resources

Sacouto and colleagues report that staged specifications improved average
exercise scores at substantial resource cost, and Asana reports spec creation
from 30 minutes to several days and costly review. This **qualifies** the
method: Foundation mode is justified only where a wrong guess is expensive.
Sources: [staged specifications](../library/sacouto-2026-spec-driven-coding.md#staged-specifications-improved-average-exercise-scores-at-substantial-resource-cost),
[review and retention costs](../library/li-batra-2026-asana-spec-driven.md#review-and-retention-impose-costs).

### Retention practice has no measured default

Charcoal proposes discarding plans by default, OpenAI describes keeping
versioned completed plans, and Spec Kit offers four retention models without
a default. This **qualifies** the discard-by-default principle as a choice,
not an established result.
Source: [retention practices disagree](../library/charcoal/14-plans-versus-durable-docs.md#retention-practices-disagree-without-an-outcome-comparison).

### Separating capabilities has costs as well as benefits

Atlas's synthesis proposes separating capabilities only when independent
release, execution or trust is valuable, citing team reports in which
consolidating services cut cost. This **qualifies** building one tool per
ADLC stage: tools should start few and split only when trust or release
needs differ. The synthesis is itself a hypothesis.
Source: [choosing integration boundaries](../syntheses/choosing-integration-boundaries.md).

### Controls accumulate

Atlas's lesson is that rules and gates are easier to add than to remove.
This **challenges** a lifecycle with a gate at every transition and motivates
the retire verb and principle 6 in the [README](README.md#principles).
Source: [controls accumulate](../lessons/controls-accumulate.md).

## Hypotheses and disconfirmers

Judge each by [cost per accepted result](../patterns/cost-per-accepted-result.md),
not by attempts or passing checks.

| Hypothesis | Measure | Would disconfirm |
| --- | --- | --- |
| H1. A fenced, non-authoritative planning zone reduces errors from stale context | Defects traced to agents acting on superseded plans, with and without the fence | No difference, or more errors from missing context |
| H2. A shape checker keeps durable records short without losing needed facts | Spec size and review findings of missing facts, with and without the checker | Size falls but reviewers find more missing facts |
| H3. Explicit promotion keeps the spec accurate over time | Spec statements found false on audit after N months | Similar drift to an unmanaged docs folder |
| H4. Maintenance mode adds little cost to small changes | Time and tokens per accepted small change | Measurable overhead with no accuracy gain |
| H5. The model stays stable as tools change | Changes to nouns, verbs or invariants per quarter | Frequent model changes to fit new tools |

## Trial

The first trial is a planned rewrite of a production product run in
Foundation mode, followed by Feature and Maintenance mode once it ships.
Record it as an [experience](../experiences/experiences.md) with these
hypotheses, following the [retrospective method](../docs/retrospectives.md),
and derive lessons only from observed outcomes.
