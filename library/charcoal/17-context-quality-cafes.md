+++
id = "charcoal-context-quality-cafes"
title = "Context quality: judge what an agent receives"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md"
kind = "research synthesis"
date = ""
topics = ["context", "information-organization", "security-and-trust"]
related = ["charcoal-repository-structure", "charcoal-plans-versus-durable-docs", "houck-2026-cafes-context-quality", "ganeriwal-2026-meta-precomputed-context-files", "gloaguen-2026-evaluating-agents-md"]
+++

# Context quality: judge what an agent receives

## Scope and currency

The Charcoal chapter's publication date is unknown; pinned revision checked 2026-12-14. The [CAFE(S) article](https://doi.org/10.1145/3847288) is dated 24 September 2026. New research, model behavior or source revisions could change the interpretation. Topics: [context](../../TOPICS.md#context), [information organization](../../TOPICS.md#information-organization), [security and trust](../../TOPICS.md#security-and-trust). Charcoal says the CAFE(S) article and Storey preprint were read in full, and its [source register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md) marks both as primary text read. Atlas records the CAFE(S) article separately from its full text in [Houck et al.](../houck-2026-cafes-context-quality.md), and Meta's cited post in [Ganeriwal et al.](../ganeriwal-2026-meta-precomputed-context-files.md); this record cites Charcoal for its interpretation and as a secondary report of those claims. Atlas has not checked the Storey preprint, and no result has been reproduced. The article reports no new data, so it has no result to reproduce.

## Evidence

### Five properties are review prompts, not a score

[Houck and colleagues' CAFE(S) framework](../houck-2026-cafes-context-quality.md#five-properties-judge-assembled-context-clarity-actionability-fidelity-efficiency-and-security), as described in [the five properties](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#the-five-properties), defines clarity as interpretability, actionability as knowing how to proceed and stop, fidelity as trustworthiness, efficiency as focus on relevant signal, and security as whether the agent should receive the context. Charcoal recommends using these as review prompts, not a weighted score. The authors state that [CAFE(S) is a definition, not a measurement system](../houck-2026-cafes-context-quality.md#cafes-defines-context-quality-and-is-not-a-measurement-system), and the article reports no new data; no cited result ties property levels to outcomes. It applies as a diagnostic framing, not evidence that a particular audit improves performance.

### Reachability and existence precede context quality

Charcoal reports that [CAFE(S)](https://doi.org/10.1145/3847288) requires information to exist, be reachable, and be findable before its five properties apply; Atlas's record of the article does not cover that prerequisite, so it rests on Charcoal's report. The authors [recommend fixing missing, wrong and stale content before optimizing for length](../houck-2026-cafes-context-quality.md#efficiency-means-signal-to-noise-not-the-smallest-context), a prescription without a threshold or measure. [Storey's intent-debt account](https://queue.acm.org/doi/10.1145/3807966) describes missing or eroded goals, rationale and constraints and argues for capturing intent when decisions occur. These practitioner frameworks are not experiments showing a quantified effect; see [intent debt and prerequisites](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#intent-debt-and-prerequisites).

### Evaluate context in the location where it is received

[Location changes quality](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#location-changes-quality) reports the CAFE(S) judgment that a rarely relevant file-specific instruction can be noise in an always-loaded root file but useful near its subject. Atlas records this as the article's claim that [context quality depends on where it lives and when it is loaded](../houck-2026-cafes-context-quality.md#context-quality-depends-on-where-it-lives-and-when-it-is-loaded): a worked example and recommendation with no data. Charcoal adopts it as a placement judgment; neither source measures the placement effect. It **extends** [the repository placement proposal](05-repository-structure.md#put-mandatory-constraints-in-mechanisms-and-a-map-at-the-root) by applying context-quality questions at the receiving location. It also **supports** [linking a canonical rule rather than creating competing authority](14-plans-versus-durable-docs.md#a-compact-plan-summary-does-not-replace-canonical-authority), although both are judgments from the same report and neither chapter tests the practice.

### Vendor case studies are not independent benchmarks

[Intent becomes context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#intent-becomes-context) reports that CAFE(S) cites Notion claiming roughly 90% lower cost with unchanged output quality through prompt caching, and Meta claiming roughly 40% fewer tool calls and tokens from precomputed context for a pipeline spanning multiple repositories and over 4,100 files. Baselines, acceptance criteria, effort, total cost and versions are not given in the chapter. These are vendor case-study claims, not independent benchmarks.

Charcoal’s [chapter](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L80)
says the figures were checked as CAFE(S) reported them. The
[register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L168)
labels the case studies “Reported by reviewer”. Neither establishes a check
against Notion’s or Meta’s originals.

Atlas records Meta’s original separately as
[about 40% fewer tool calls and tokens on six tasks](../ganeriwal-2026-meta-precomputed-context-files.md#meta-reports-about-40-fewer-tool-calls-and-tokens-on-six-tasks):
“preliminary tests” on six tasks from the team’s own pipeline, with no named
model, an implied rather than specified baseline, and no task-success counts.
The units are tool calls and tokens consumed per task, not inference spending
or task success, so the figure is not comparable with inference cost per
instance in [Gloaguen et al.](../gloaguen-2026-evaluating-agents-md.md#context-files-raised-inference-cost-per-instance).
The multi-repository, 4,100-file scope rests on Charcoal’s report of CAFE(S);
Atlas’s Meta record does not cover it. Atlas has not checked
Notion’s original, and neither case study has been reproduced.

### Context failure patterns include security and goal drift

[Context smells](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#context-smells) lists 18 CAFE(S) diagnostic patterns, including indirect prompt injection, stale guidance, contradictory context, goal drift and negative-constraint fragility: stating a prohibition without an action to take instead. Atlas records the catalogue from the article as [many context failures come from information that is present but unfit](../houck-2026-cafes-context-quality.md#many-context-failures-come-from-information-that-is-present-but-unfit). The smells are illustrated, not counted, so the pattern names are not measured frequencies.

[Intent becomes context](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L9) reports that the article treats poor context as a liability as well as a cost. It cites the 2024 Air Canada chatbot ruling, EchoLeak (CVE-2025-32711) against Microsoft 365 Copilot, and CamoLeak (CVE-2025-59145), in which hidden pull-request instructions reached GitHub Copilot Chat. The chapter says these incident references were not individually checked, and the [register](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/sources.md#L167) labels them “Reported by reviewer”, checked as the article reports them rather than against the rulings or advisories. They illustrate the security property; they do not measure how often it fails.

### Shared context needs an owner and review in proportion to reach

Under [practice at each level](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#L59-L61), Charcoal reports the article’s advice: brief an agent with the goal, how to know it is solved, what is off limits and why, and when to return. Teams should maintain shared context like code, agree where each kind belongs, and [review it in proportion to reach](../houck-2026-cafes-context-quality.md#context-quality-depends-on-where-it-lives-and-when-it-is-loaded), so a root instruction file deserves more review than a two-person note. Organizations should give each shared source an owner and a review cadence, and keep personal context out of shared files. The article says good context makes autonomy reasonable but does not grant authority. These are practitioner recommendations without a measured effect.

### Template advice conflicts across sources

Under [tensions and limits](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/17-context-quality-cafes.md#tensions-and-limits), Charcoal notes that the CAFE(S) article cautions that elaborate templates and rigid formats lose value as models improve, while Charcoal's own elicitation-methods and session-compaction chapters recommend fixed templates for small models. Charcoal proposes a template that fixes required content but not format. That is a proposed reconciliation, not a measured result; the article does not evaluate small-model differences.
