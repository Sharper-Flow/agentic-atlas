+++
id = "charcoal-context-quality-cafes"
title = "Context quality: judge what an agent receives"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md"
kind = "research synthesis"
date = ""
topics = ["context", "information-organization", "security-and-trust"]
related = ["charcoal-repository-structure", "charcoal-plans-versus-durable-docs"]
+++

# Context quality: judge what an agent receives

## Scope and currency

The Charcoal chapter's publication date is unknown; pinned revision checked 2026-12-14. The [CAFE(S) article](https://doi.org/10.1145/3847288) is dated 24 September 2026. New research, model behavior or source revisions could change the interpretation. Topics: [context](../../TOPICS.md#context), [information organization](../../TOPICS.md#information-organization), [security and trust](../../TOPICS.md#security-and-trust). Charcoal says the CAFE(S) article and Storey preprint were read in full, and its [source register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md) marks both as primary text read; Atlas has not independently checked those texts or reproduced results.

## Evidence

### Five properties are review prompts, not a score

[Houck and colleagues' CAFE(S) framework](https://doi.org/10.1145/3847288), as described in [the five properties](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#the-five-properties), defines clarity as interpretability, actionability as knowing how to proceed and stop, fidelity as trustworthiness, efficiency as focus on relevant signal, and security as whether the agent should receive the context. Charcoal recommends using these as review prompts, not a weighted score. This is an expert definition, not an outcome-validated measurement system; no cited result ties property levels to outcomes. It applies as a diagnostic framing, not evidence that a particular audit improves performance.

### Reachability and existence precede context quality

Charcoal reports that [CAFE(S)](https://doi.org/10.1145/3847288) requires information to exist, be reachable, and be findable before its five properties apply. The authors recommend correcting missing, stale and incorrect context before optimizing brevity. [Storey's intent-debt account](https://queue.acm.org/doi/10.1145/3807966) describes missing or eroded goals, rationale and constraints and argues for capturing intent when decisions occur. These practitioner frameworks are not experiments showing a quantified effect; see [intent debt and prerequisites](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#intent-debt-and-prerequisites).

### Evaluate context in the location where it is received

[Location changes quality](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#location-changes-quality) judges that a rarely relevant file-specific instruction can be noise in an always-loaded root file but useful near its subject. This is Charcoal's placement judgment, not a measured comparison. It **extends** [the repository placement proposal](05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root) by applying context-quality questions at the receiving location. It also **supports** [linking a canonical rule rather than creating competing authority](14-plans-versus-durable-docs.md#a-compact-plan-summary-does-not-replace-canonical-authority), although both are judgments from the same report and neither chapter tests the practice.

### Vendor case studies are not independent benchmarks

[Intent becomes context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#intent-becomes-context) reports that CAFE(S) cites Notion claiming roughly 90% lower cost with unchanged output quality through prompt caching, and Meta claiming roughly 40% fewer tool calls and tokens from precomputed context for a pipeline spanning multiple repositories and over 4,100 files. Baselines, acceptance criteria, effort, total cost and versions are not given in the chapter. These are vendor case-study claims, not independent benchmarks. Atlas has not checked or replicated either.

Charcoal’s [chapter](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L80)
says the figures were checked as CAFE(S) reported them. The
[register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L168)
labels the case studies “Reported by reviewer”. Neither establishes a check
against Notion’s or Meta’s originals.

### Context failure patterns include security and goal drift

[Context smells](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#context-smells) lists 18 CAFE(S) diagnostic patterns, including indirect prompt injection, stale guidance, contradictory context, goal drift and negative-constraint fragility: stating a prohibition without an action to take instead. The pattern names are not measured frequencies.

[Intent becomes context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L9) reports that the article treats poor context as a liability as well as a cost. It cites the 2024 Air Canada chatbot ruling, EchoLeak (CVE-2025-32711) against Microsoft 365 Copilot, and CamoLeak (CVE-2025-59145), in which hidden pull-request instructions reached GitHub Copilot Chat. The chapter says these incident references were not individually checked, and the [register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L167) labels them “Reported by reviewer”, checked as the article reports them rather than against the rulings or advisories. They illustrate the security property; they do not measure how often it fails.

### Shared context needs an owner and review in proportion to reach

Under [practice at each level](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L59-L61), Charcoal reports the article’s advice: brief an agent with the goal, how to know it is solved, what is off limits and why, and when to return. Teams should maintain shared context like code, agree where each kind belongs, and review it in proportion to reach, so a root instruction file deserves more review than a two-person note. Organizations should give each shared source an owner and a review cadence, and keep personal context out of shared files. The article says good context makes autonomy reasonable but does not grant authority. These are practitioner recommendations without a measured effect.

### Template advice conflicts across sources

Under [tensions and limits](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#tensions-and-limits), Charcoal notes that the CAFE(S) article cautions that elaborate templates and rigid formats lose value as models improve, while Charcoal's own elicitation-methods and session-compaction chapters recommend fixed templates for small models. Charcoal proposes a template that fixes required content but not format. That is a proposed reconciliation, not a measured result; the article does not evaluate small-model differences.
