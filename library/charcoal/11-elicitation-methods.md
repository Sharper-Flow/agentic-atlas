+++
id = "charcoal-elicitation-methods"
title = "Elicitation methods: turn an interview into checkable obligations"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md"
kind = "research synthesis"
date = ""
topics = ["intent", "verification"]
related = ["charcoal-constraints-by-role", "charcoal-research-and-elicitation-loops"]
+++

# Elicitation methods: turn an interview into checkable obligations

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Separate interviewing from specification writing

Charcoal describes Matt Pocock’s grilling skill, launched by grill-me, as mapping a design tree and asking the decisions whose prerequisites are settled, numbering questions and recommending an answer for each. It looks up facts rather than asking, stops when no such decision remains and waits for the user to confirm shared understanding. According to its changelog, the current version batches independent questions where an older version asked one at a time, so this description can go stale. A separate to-spec step writes the specification without interviewing again. Charcoal treats these as practitioner methods, not comparative evidence.

[Charcoal, lines 7–11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L7-L11); [grill-me](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grill-me/SKILL.md); [grilling](https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/grilling/SKILL.md); [changelog](https://raw.githubusercontent.com/mattpocock/skills/main/CHANGELOG.md); [workflow](https://github.com/mattpocock/skills/blob/main/docs/engineering/to-spec.md); [to-spec skill](https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/to-spec/SKILL.md).

### Behavioral obligations mattered more than formatting

Charcoal reports that in Onagh and Nayebi’s ICSE 2026 experiment, 72 participants implemented Python tasks with an LLM. Requiring explicit behavioral obligations, including invariants, negative requirements, edge cases and exception handling, cut hidden-test failures by 47.2%; lightweight structure alone cut them by 8.7%. The chapter does not state the comparison baseline. Charcoal’s register records the primary text as read. The result supports reviewing what a specification obliges, not requiring one syntax.

[Charcoal, line 24](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L24); [Charcoal register, line 52](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L52); [Onagh and Nayebi](https://arxiv.org/pdf/2611.20195).

supports: [Implementers need the contract at the edit](12-constraints-by-role.md#implementers-need-the-contract-at-the-edit) — Charcoal, line 24; this quantifies the same experiment, so it is not independent support, and it does not test where an implementer should receive the obligations.

### Batch only independent questions

Charcoal cites reviewer reports: CLARITI reports an 8B clarification model matching GPT-5’s resolution rate with 41% fewer questions, and Prism found batching worked best when independent questions were grouped and dependent ones deferred, but studied web intent rather than software requirements. Charcoal judges that questions should go one at a time when trade-offs are hard or an answer reshapes the next question. No cited study compares one-at-a-time with batched questions for software requirements. Recent LLM clarification benchmarks have little human-user replication, and several use simulated users.

[Charcoal, line 26](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L26); [Charcoal, line 85](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L85); [CLARITI](https://arxiv.org/abs/2604.14624); [Prism](https://arxiv.org/abs/2601.08653).

### Pair an obligation with a counterexample

Charcoal recommends pairing each rule with examples, counterexamples and acceptance checks: EARS-style statements for concise system obligations and Given/When/Then scenarios for observable behavior, so that concrete cases expose disagreements hidden by abstract wording. It cites Onagh and Nayebi’s report of 66.1% fewer invariant violations with explicit obligations; Example Mapping, EARS and Kiro are reviewer-reported format sources. Charcoal notes that neither template makes a requirement set complete.

[Charcoal, line 30](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L30); [Onagh and Nayebi](https://arxiv.org/pdf/2611.20195); [Example Mapping](https://medium.com/@mattwynne/introducing-example-mapping-42ccd15f8adf); [EARS](https://ieeexplore.ieee.org/document/5328509); [Kiro](https://kiro.dev/docs/specs/feature-specs/requirements-first/).

### Stop when the remaining uncertainty cannot change the work

Charcoal proposes inspecting existing contracts, drafting requirements,
asking about decisions whose prerequisites are settled, writing obligations
and examples, then checking contradictions, hidden assumptions and testability
before the user confirms understanding. Its stopping rule: no open choice
materially changes scope or behavior, every critical requirement has an
observable check and remaining unknowns have named impacts. A reservation
confirmation example illustrates why a scenario still needs definitions of
validity, persistence and relevant failures. The sequence is not a tested bundle.

[Charcoal, lines 34–75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L34-L75).

### A narrower interview still needs review

For weaker models, Charcoal suggests a small question budget, an explicit “fact or decision?” classification, one decision per turn when dependency is uncertain, a fixed specification template and a requirement-to-example checklist. It cites reviewer reports that CLARITI’s 8B model clarified effectively in its evaluated setup and that ClarifyCodeBench found clarification skill varies independently of coding strength, with performance falling as ambiguity accumulates. Charcoal judges that these guardrails do not replace checking the final document; the scaffold itself was not evaluated.

[Charcoal, lines 79–85](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/11-elicitation-methods.md#L79-L85); [CLARITI](https://arxiv.org/abs/2604.14624); [ClarifyCodeBench](https://arxiv.org/abs/2607.00711).

extends: [Agent harnesses asked better questions but wrote worse documents](08-research-and-elicitation-loops.md#agent-harnesses-asked-better-questions-but-wrote-worse-documents) — Charcoal, lines 79–85; the proposed check of the final document addresses lost answers, but that comparison did not test it as a remedy.
