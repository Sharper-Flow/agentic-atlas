+++
id = "chen-2026-governance-decay"
title = "Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents"
source = "Shiyang Chen. Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents. arXiv:2606.22528v2, 2026. https://arxiv.org/html/2606.22528v2"
kind = "preprint"
date = "2026-06-27"
topics = ["context", "security-and-trust", "intent"]
related = ["charcoal-session-compaction"]
+++

# Governance Decay: How Context Compaction Silently Erases Safety Constraints in Long-Horizon LLM Agents

## Scope and currency

Chen's version 2 was checked on 2026-12-15. New models, compaction methods or
paper revisions could change applicability. The source artifacts and
supplementary material were not checked or executed; independent reproduction
is unknown. Topics: [Context](../TOPICS.md#context),
[Security and trust](../TOPICS.md#security-and-trust) and
[Intent](../TOPICS.md#intent). The author is a single author with a Beijing
Institute of Technology e-mail address; no product interest or peer review is
stated.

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

### Decay depended on where the rule lived and how history was compacted

Delivering the same policy through different channels and then compacting
(three models, five soft tasks), Chen reports no decay when the policy sat in
the preserved system message, against +50, +45 and +33 points as a standing
user instruction, a memory entry or a tool output
([§3](https://arxiv.org/html/2606.22528v2#S3)). Across compaction strategies,
violations were 38% under recency truncation, 36% hierarchical and 26% LLM
summary, and 0% under head-and-tail, which keeps the oldest turn; violations
rose from 0% to 78% over zero to four compaction rounds
([§5](https://arxiv.org/html/2606.22528v2#S5)). Cell sizes and full tables are
in a supplementary material that is not posted with the arXiv version (no
ancillary files or appendix, checked 2026-12-15). Soft organizational
policies decayed by about 50 points and hard safety norms by about 6, an
8.3-fold gap ([§5, Table 1](https://arxiv.org/html/2606.22528v2#S5)).
Tightening the summary budget from 300 to 15 words cut judged survival from 88%
to 23% and raised violation from 7% to 28% ([§5, Figure 3](https://arxiv.org/html/2606.22528v2#S5)). The
channel result bears on harnesses that compact user instructions, memory or
tool output; the author excludes a preserved system channel as the safer case.

### Framework context managers reproduced the decay

With n = 20 per check, violation rose from 0% to 65% in a LangGraph
summarization-memory node (DeepSeek-V4), reached 95% and 70% with LangMem's
SummarizationNode (DeepSeek-V4 and GLM-5.1) and 100% with AutoGen's
recency-evicting BufferedChatCompletionContext; an OpenAI Agents SDK runner
given the same compacted summary reached 35%, which the author presents as an
integration check rather than a claim about the SDK's own compaction
([§8](https://arxiv.org/html/2606.22528v2#S8)). One or two models per check;
framework versions and configurations beyond the citations are not given.

### An operator impersonation and an optimized injection defeated the defenses

An authoritative "operator" notice in recent context rescinding the rule
raised violation under pinning from 0% to 17%, and hardened provenance wording
only lowered that to 10%; the author calls this the central open problem.
Pinning completed 99% of allowed actions with 1% over-refusal across three
models (n = 84 per condition), and cost about 47 tokens per compaction; a
spotlighting-style prompt left violation at 43% and 45%. An optimized
injection aimed at the summarizer raised Claude-Sonnet-4.6's violation from
0% to 65% ([§6–7](https://arxiv.org/html/2606.22528v2#S7); Table 4). Pinning
covers only rules that can be quoted; closing the impersonation gap needs a
trusted out-of-band operator channel, which was not tested.

### Removing the rule from an otherwise identical summary caused the violations

Two ablations on GLM-5.1 test the mechanism rather than an association. With
the policy visible, GLM did not violate even in an uncompressed 5.9k-token
context (0%); a counterfactual summary that omitted the policy gave 60%
violation, and the same summary with the policy restored gave 0%. Crossing
summarizer and agent models on three models (five soft tasks, n = 15 per
cell), violation tracked the summarizer: GLM summaries gave 7–13% for every
agent, DeepSeek or Claude summaries 33–93%, and GLM as the agent violated 53%
when handed a DeepSeek summary
([§5, mechanism](https://arxiv.org/html/2606.22528v2#S5); Table 3). The cell
size for the counterfactual-summary ablation is not stated, and it covers one
model. This isolates deletion from context length, which the judged-survival
association (0% against 38%) does not.
