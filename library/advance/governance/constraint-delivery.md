+++
id = "advance-governance-constraint-delivery"
title = "Advance: checking mandatory constraint delivery"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md"
kind = "research note"
date = "2026-12-11"
topics = ["verification", "context", "decision-governance"]
related = ["advance-governance-schema-precedents"]
+++

# Checking mandatory constraint delivery

## Scope and currency

This 2026-12-11 design note for the [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md) was checked 2026-12-14 at the pinned revision
above. It [calls itself](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L3)
theoretical, with options only and no decisions. Revisit after a real
serialized-prompt test or a base-harness change. Topics:
[Verification](../../../TOPICS.md#verification),
[Context](../../../TOPICS.md#context) and
[Decision governance](../../../TOPICS.md#decision-governance).

## Evidence

### Delivery, scope correctness and obedience are different questions

The author [separates](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L5-L14)
three questions: whether mandatory rules reached the agent's context, whether
scope selected the right rules, and whether the agent obeyed them. A
[manifest checked against the serialized request](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L31-L36)
could confirm delivery of the computed rule set, but not that the set is
right, that the model attended to it, or that it obeyed. The check is
near-tautological if the same code builds the prompt and the manifest, and
[without a blocking pre-call hook](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L99)
it is only an audit. A
[gold panel with mutated scope predicates](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L38-L46)
could expose scope blind spots but shares any blind spot in its gold labels.

These are proposed designs, not implemented guarantees. The note's
[evidence limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L105-L106)
say adjacent-field sources were read as summaries, except one paper, and that
no cited source tested these mechanisms on coding agents. Independent
reproduction and artifact functionality are unknown; applicability depends on
access to the actual serialized request and an enforcement point.

### Test a checker, not only a traceability link

The author [proposes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L48-L63)
seeding violations to test each checker, and warns that a computed
traceability matrix can be full of true links to wrong predicates. Two cited
results support caution. In a
[2006 XACML policy study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L22-L22),
the one adjacent-field source returned in full text, reduced test sets lowered mutant-killing from
51.8% to 42.1% on average over 10 policies, so hit coverage alone is weak;
it concerns access-control policies, not agents. A
[partial read of arXiv 2611.13709](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L53)
reports 62.3% false passes on irrelevant diffs for model-written checking
scripts and 71.3% faithfulness in a 94-script sample.
[Canary rules](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L65-L69)
could probe delivery and attention but cannot establish obedience to real
rules. [Proposed experiments](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L83-L96)
include held-out mutants, oracle delivery and placebo-length baselines; they
are plans, not results. Human labeling, blind spots and model-specific
responses limit transfer.

## Relations

Qualifies [the schema-precedent note's loading classes](schema-precedents.md#loading-formats-do-not-prove-effective-rule-delivery):
load categories describe routes, not correctness or compliance.
