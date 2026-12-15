+++
id = "advance-governance-transfer-screen"
title = "Advance: evidence corrections and transfer screen"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md"
kind = "research note"
date = "2026-12-11"
topics = ["verification", "orchestration", "context"]
related = ["advance-execution-verification", "charcoal-test-strategy"]
+++

# Evidence corrections and transfer screen

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L19) dates this report series to 2026-12-11. The individual publication date is unknown.

Advance's round-eight research note was checked 2026-12-14 at the
pinned revision above. Its external reads were
[summaries, not raw full texts](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L5-L15);
several figures and appendices remained unavailable. Revisit with full primary
sources and replications. Topics: [Verification](../../../TOPICS.md#verification),
[Orchestration](../../../TOPICS.md#orchestration) and
[Context](../../../TOPICS.md#context).

## Evidence

### Small studies do not separate context and model independence

The author [corrects](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62)
an earlier claim that a different-provider verifier added nothing. The
summarized study seeded 46 faults into three small Python services. A
same-model two-phase verifier detected 95.4% of faults; the same verifier
on the other provider's model detected 85.1%, equal to the builder's own
tests. That model replaced the original verifier rather than adding to it,
and it was weaker, so provider and capability are confounded. The note
reports only 12 informative faults, effects concentrated in one third-party
service and the authors' own, a harness bug that invalidated 282 of 323
tests, and a release gate that blocked a correct program in 14 of 15 units
on raw evidence. A fresh-context result is not proof that provider
independence is less useful. The figures come from a summary read of one
preprint; artifact functionality and independent reproduction are unknown.

### Protected tests and parallelism have bounded evidence

The [summary of ImpossibleBench](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L40-L45)
reports that read-only tests reduced one test-editing strategy but did not
prevent special-casing; an escalation option varied by model. Adversarial
tasks and unavailable figure values limit transfer to normal development.
This **qualifies** [Charcoal's account of a passing score rewarding the wrong behavior](../../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior):
the Advance summary describes the limits of read-only tests in the same
ImpossibleBench study. The records report the same work through different
secondary sources, not independent evidence.
The [parallel-work comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L47-L51)
corrects gains previously generalized from one model and reports an opposite
result on another. Run-level variance was not reported. These are second-hand
summary reads, not independently reproduced results.

### Instruction-count effects do not establish a universal file-size effect

The note [distinguishes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L29-L38)
a synthetic instruction-count task from a coding study of one rule.
Primacy and decay varied by model; the coding study found no position effect.
The differing tasks prevent a general contradiction claim. The
[transfer screen](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L67-L85)
rates the evidence for several design claims as limited and calls for
task-specific validation.

## Relations

Qualifies [the verification report's provider claim](../execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
— [R8-E lines 58–62](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62);
the other provider was tested only as a weaker replacement, not as an added
verifier, so the study cannot show that it adds no detection. Both notes
summarize the same *Who Verifies the Builder?* study; they are not
independent evidence or a reproduction.
