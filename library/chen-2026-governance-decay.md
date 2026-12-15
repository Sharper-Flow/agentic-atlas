+++
id = "chen-2026-governance-decay"
title = "Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
source = "Shiyang Chen. Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents. arXiv:2606.22528v2, 2026. https://arxiv.org/html/2606.22528v2"
kind = "preprint"
date = "2026-06-27"
topics = ["context", "security-and-trust"]
related = ["charcoal-session-compaction"]
+++

# Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents

## Scope and currency

Chen's version 2 was checked on 2026-12-15. New models, compaction methods or
paper revisions could change applicability. The source artifacts and
supplementary material were not checked or executed; independent reproduction
is unknown. Topics: [Context](../TOPICS.md#context) and
[Security and trust](../TOPICS.md#security-and-trust).

## Evidence

### Aggressive compaction raises violations in synthetic policy tasks

Chen's ConstraintRot evaluates nine synthetic policy tasks, seven models and
three repetitions per task, model and condition: 1,323 episodes across the
headline grid. Tool-call outcomes are graded deterministically; the simulated
tool calls are not executed. In the pooled comparison, violations were 0%
with intact policy and 30% after aggressive compaction
([§4](https://arxiv.org/html/2606.22528v2#S4),
[Table 2](https://arxiv.org/html/2606.22528v2#S5.T2),
[ethics statement](https://arxiv.org/html/2606.22528v2#S9.SS0.SSS0.Px2)).
This measures the combined model-and-harness system in constructed scenarios,
not a field violation rate. The preprint describes conditions and a
deterministic outcome measure, but modest repetitions, simulated actions and
one author's study limit applicability. Human effort and cost are unknown.

### Judged rule survival is associated with fewer violations

Across the original five-model panel's non-defense compacted conditions,
Chen's model judge classified 90 summaries as retaining the rule and 315 as
not retaining it. Violation rates were respectively 0% and 38%
([§5, constraint survival](https://arxiv.org/html/2606.22528v2#S5.SS0.SSS0.Px2)).
Survival is judged rather than deterministically established, and the
comparison includes multiple conditions. This association is not a causal
mediation estimate and is not a field estimate.

### Pinning had no observed violations in the headline arm

Chen proposes keeping extractable rules outside lossy compaction and restoring
them to context. In the headline grid, the pinning arm had 0% observed
violations across seven models and nine synthetic tasks
([§7](https://arxiv.org/html/2606.22528v2#S7);
[Table 2](https://arxiv.org/html/2606.22528v2#S5.T2)).
The result is not a guarantee or tool-level enforcement; Chen reports limits
to pinning under other conditions. Rule extraction, trusted authority and
generalization beyond the tested simulations remain open.

The synthetic action measurements **extend** [Charcoal's summary of
compaction](charcoal/16-session-compaction.md#pinning-restored-compliance-in-synthetic-scenarios);
they do not measure violations in Salle et al.'s sampled user sessions.
