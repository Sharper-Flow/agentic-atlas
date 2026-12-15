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

This 2026-12-11 theoretical design note was checked 2026-12-14 at the pinned
revision above. Revisit after a real serialized-prompt test or a base-harness
change. Topics: [Verification](../../../TOPICS.md#verification),
[Context](../../../TOPICS.md#context) and
[Decision governance](../../../TOPICS.md#decision-governance).

## Evidence

### Delivery, scope correctness and obedience are different questions

The author [separates](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L5-L14)
whether mandatory rules reached context, whether scope selected the right
rules, and whether the agent obeyed them. An independently checked
[serialized-request manifest](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L31-L45)
could check delivery relative to the computed set, not prove the predicate,
attention or obedience. A gold panel and mutated predicates could expose scope
blind spots but still share errors with the gold labels.

The manifest check is near-tautological if the same code builds the prompt
and the manifest, and without a blocking pre-call hook it is only an audit.
This is a proposed design, not an implemented guarantee. The note's
[evidence limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L105-L106)
say adjacent-field material was mostly summarized and no cited source tested
these mechanisms on coding agents. Independent reproduction and artifact
functionality are unknown; applicability depends on access to the actual
serialized request and enforcement surface.

### Test a checker, not only a traceability link

The author [proposes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L48-L68)
seeded violations to test observable checkers and warns that a computed
traceability matrix can link the wrong predicates. It cites a
[2006 XACML policy study](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L22-L22) in which reduced test sets lowered mutant-killing from 51.8% to
42.1%, so hit coverage alone is weak, and a partial read reporting 62.3%
false passes and 71.3% faithfulness for 94 model-written checking scripts.
Canaries would probe
delivery and attention but cannot establish obedience to real rules.
[Proposed experiments](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-designs/g2-verifying-mandatory-constraint-delivery.md#L81-L106)
include held-out mutants, oracle delivery and placebo-length baselines; they
are plans, not results. Human labeling, blind spots and model-specific
responses limit transfer.

## Relations

Qualifies [the schema-precedent note's loading classes](schema-precedents.md#loading-formats-do-not-prove-effective-rule-delivery):
load categories describe routes, not correctness or compliance.
