+++
id = "charcoal-multi-agent-failures"
title = "Multi-agent failures: distinguish handoff loss, stopping and bad verification"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md"
kind = "research synthesis"
date = ""
topics = ["orchestration", "verification", "state-concurrency-and-recovery"]
related = ["charcoal-planning-decisions"]
+++

# Multi-agent failures: distinguish handoff loss, stopping and bad verification

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Orchestration](../../TOPICS.md#orchestration), [Verification](../../TOPICS.md#verification), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### A taxonomy describes the traces used to build it

Cemri et al. developed the Multi-Agent System Failure Taxonomy (MAST) from 150 traces in five frameworks. Three annotators refining it on 15 traces reached Cohen’s κ = 0.88. An o1 judge annotated 1,642 traces across seven frameworks; against held-out human labels it achieved 94% accuracy, κ = 0.77, recall 0.77 and precision 0.83, so it misses about a quarter of human-labelled modes. The traces used GPT-4-series, Claude, Qwen and CodeLlama models. The paper says the taxonomy is not exhaustive; its frequencies characterize these coding, math and general traces. Charcoal checked the paper and uses arXiv v3 (26 October 2025). An older ar5iv rendering reports different frequencies, such as 11.65% rather than 6.8% for failing to ask for clarification, so the versions should not be combined.

[Charcoal, lines 7–9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L7-L9); [Charcoal, line 75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L75); [Cemri et al., “Why Do Multi-Agent LLM Systems Fail?”](https://arxiv.org/html/2503.13657v3); [NeurIPS 2025 Datasets and Benchmarks](https://proceedings.neurips.cc/paper_files/paper/2025/file/b1041e52d3be19f0a9bc491657488e4a-Paper-Datasets_and_Benchmarks_Track.pdf).

### Missing a stop condition differs from stopping early

Across the 1,642 traces, MAST v3 reports step repetition in 15.7%, reasoning–action mismatch in 13.2%, unawareness of termination conditions in 12.4% and disobeyed task specifications in 11.8%. Incorrect verification (9.1%), no or incomplete verification (8.2%) and premature termination (6.2%) are distinct modes. Charcoal’s linked table lists all 14 modes. Missing information may be lost, withheld or ignored. These observational shares are not forecasts for another system.

[Charcoal, lines 13–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L13-L35); [v3 analysis](https://arxiv.org/html/2503.13657v3).

extends: [Agent termination failures do not measure missing rollout plans](07-planning-decisions.md#agent-termination-failures-do-not-measure-missing-rollout-plans) — Charcoal line 35; the taxonomy separates not knowing the stop condition from stopping before it is met in the same traces.

### Prompts and review cycles had mixed effects

On 200 GSM-Plus problems run six times, AG2 MathChat with GPT-4 rose from 84.75% to 89.75% accuracy with a prompt adding a verification section. A topology change reached 85.50%, not significant (p = 0.4); both interventions were significant for GPT-4o (p = 0.03). In ChatDev, role prompts took a custom 32-task programming result from 25.0% to 34.4%; a cyclic topology with a review-completion gate reached 40.6%. HumanEval moved from 89.6% to 90.3% and 91.5%. The authors call these effects modest and variable, and the topology bundled changes. They name stronger verification, explicit communication protocols, uncertainty handling and memory or state management as structural needs.

[Charcoal, lines 39–41](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L39-L41); [Appendix H](https://arxiv.org/html/2503.13657v3).

### Compiling and passing review did not verify behavior

Charcoal cites a MAST example in which a ChatDev chess program compiled and passed review but had runtime bugs, because nothing checked it against the game’s rules. Charcoal concludes that compiling is not an oracle and that a clear prompt or an extra verifier role is not enough: a system must carry decisions between agents and check the actual outcome. It also judges that more agents, a verifier role or an elaborate topology do not fix a specification problem. The example is a single illustrative trace, not a measured rate.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L3); [Charcoal, line 54](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L54); [Charcoal, line 64](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L64); [MAST](https://arxiv.org/html/2503.13657v3).

### Define acceptance before delegation

Charcoal proposes setting acceptance criteria before delegation and requiring task-specific executable checks. Handoffs carry authority, scope, unresolved decisions and stop conditions; durable state preserves decisions and progress. This is design judgment for a strong planner with bounded implementers. No cited study tests that setup, and no evidence establishes the best agent count or that a handoff template prevents the observed failures.

[Charcoal, lines 56–65](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L56-L65); [Charcoal, line 75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L75).

### Finding the decisive step was harder than finding the agent

Across logs from 127 multi-agent systems, Who&When’s best method identified the responsible agent 53.5% of the time (51–55% across settings) but the decisive step only 14.2%. All three methods declined with longer logs. Charcoal checked this study and advises treating automated attribution as a lead rather than a verdict.

[Charcoal, line 69](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L69); [Charcoal, line 75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L75); [Who&When](https://arxiv.org/abs/2505.00212).

### Inputs and replay can change the diagnosis

TraceElephant’s abstract reports up to 76% better attribution accuracy with full rather than output-only traces. AgenTracer reports 4.8–14.2% gains from its 8B tracer’s feedback; generic CRITIC reflection degraded some runs. Who&When Pro injected faults in 12,326 traces: failure-mode classification reached 17% on text and 37% on video, and models labelled more than half of non-reasoning errors on multimodal traces as reasoning errors. FAMAS attributes failures from variation across repeated executions. Charcoal checked TraceElephant and FAMAS against their abstracts and the others against their text. It says Who&When Pro’s injected labels, full traces and task mix make its rates incomparable with MAST, and judges that a planner should not be blamed merely because its decisions appear in a failing trace.

[Charcoal, line 71](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L71); [Charcoal, line 75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L75); [TraceElephant](https://arxiv.org/abs/2604.22708); [AgenTracer](https://arxiv.org/abs/2509.03312); [Who&When Pro](https://arxiv.org/abs/2607.09996); [FAMAS](https://arxiv.org/abs/2509.13782).
