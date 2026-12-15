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

Cemri et al. developed MAST from 150 traces in five frameworks. Human agreement reached κ = 0.88. An o1 judge annotated 1,642 traces across seven frameworks; against held-out labels it achieved 94% accuracy, κ = 0.77, recall 0.77 and precision 0.83. The coding, math and general tasks do not exhaust possible failures. Charcoal uses arXiv v3, not the older rendering with different frequencies.

[Charcoal, lines 7–9](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L7-L9); [Cemri et al., “Why Do Multi-Agent LLM Systems Fail?”](https://arxiv.org/html/2503.13657v3); [NeurIPS 2025 Datasets and Benchmarks](https://proceedings.neurips.cc/paper_files/paper/2025/file/b1041e52d3be19f0a9bc491657488e4a-Paper-Datasets_and_Benchmarks_Track.pdf).

### Missing a stop condition differs from stopping early

MAST v3 reports repetition at 15.7%, reasoning–action mismatch at 13.2%, missed termination conditions at 12.4% and task violations at 11.8%. Incorrect verification (9.1%), incomplete or missing verification (8.2%) and premature termination (6.2%) are distinct. The linked table lists all 14 modes. Missing information may be lost, withheld or ignored. These observational shares are not production forecasts.

[Charcoal, lines 13–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L13-L35); [v3 analysis](https://arxiv.org/html/2503.13657v3).

extends: [An agent stopping early is not a rollout failure rate](07-planning-decisions.md#an-agent-stopping-early-is-not-a-rollout-failure-rate) — The taxonomy distinguishes several ways to mishandle termination in the same underlying traces.

### Prompts and review cycles had mixed effects

On 200 GSM-Plus problems run six times, AG2 MathChat with GPT-4 rose from 84.75% to 89.75% with verification prompting. A topology change reached 85.50% (p = 0.4); both interventions were significant for GPT-4o (p = 0.03). In ChatDev, role prompts took a 32-task programming result from 25.0% to 34.4%; cyclic review reached 40.6%. HumanEval moved from 89.6% to 90.3% and 91.5%. The topology bundled changes.

[Charcoal, lines 39–41](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L39-L41); [Appendix H](https://arxiv.org/html/2503.13657v3).

### Define acceptance before delegation

Charcoal proposes handing off authority, scope, unresolved decisions and stop conditions, preserving decisions and progress in durable state and requiring executable checks. This is design judgment for a strong planner with bounded implementers. MAST does not establish the best agent count or that a template prevents the observed failures.

[Charcoal, lines 56–65](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L56-L65).

### Finding the decisive step was harder than finding the agent

Across logs from 127 multi-agent systems, Who&When’s best method identified the responsible agent 53.5% of the time but the decisive step only 14.2%. All three methods declined with longer logs. Charcoal checked this study and advises treating automated attribution as a lead rather than a verdict.

[Charcoal, lines 69–69](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L69-L69); [Who&When](https://arxiv.org/abs/2505.00212).

### Inputs and replay can change the diagnosis

TraceElephant’s abstract reports up to 76% improvement in attribution with full rather than output-only traces. AgenTracer reports 4.8–14.2% gains from its 8B tracer’s feedback; generic reflection harmed some runs. Who&When Pro injected faults in 12,326 traces: classification reached 17% on text and 37% on video. Different labels, modalities and tasks preclude comparing these percentages with MAST or blaming a planner from its presence alone.

[Charcoal, lines 71–75](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L71-L75); [TraceElephant](https://arxiv.org/abs/2604.22708); [AgenTracer](https://arxiv.org/abs/2509.03312); [Who&When Pro](https://arxiv.org/abs/2607.09996); [FAMAS](https://arxiv.org/abs/2509.13782).
