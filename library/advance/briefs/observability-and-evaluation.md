+++
id = "advance-briefs-observability-and-evaluation"
title = "Advance research on observability and evaluation"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md"
kind = "research overview"
date = "2026-12-09"
topics = ["verification", "orchestration"]
related = ["charcoal-multi-agent-failures"]
+++

# Advance research on observability and evaluation

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L8) dates this report series to 2026-12-09. The individual publication date is unknown.

The report surveys agent traces and evaluations; this record checked the pinned report on 2026-12-14. The report used model-written extracts of stored papers, not verified full texts. New models, harnesses, benchmark versions or full-text checks could change the findings. Topics: [verification](../../../TOPICS.md#verification), [orchestration](../../../TOPICS.md#orchestration).

## Evidence

### Replaying a local trace window does not establish global causation

The report attributes to TraceElephant, on 220 failed traces, a relative step-attribution improvement of 76% from fuller traces versus output-only traces, and a best step accuracy of 33.3% using replay and counterfactual checks. A three-step replay window confirms local responsibility, not that a step caused the entire failure. The evaluation targets attribution of system failures, not engineering productivity. The source is limited: figures came from incomplete summarized extracts, and the report says the authors could not reproduce several earlier methods. Artifacts' functionality and independent reproduction of these results are unknown; capture and replay costs and applicability to recursive delegating systems remain open. [Report, results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L51-L61); [local-causality limit](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L83-L91); [source limitations](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L159-L166).

This **qualifies** [Charcoal's account of inputs and replay in diagnosis](../../charcoal/18-multi-agent-failures.md#inputs-and-replay-can-change-the-diagnosis) with the local replay limit and reported 33.3% best step accuracy. The [Advance report](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L51-L61) gives a 76% relative improvement; [Charcoal, line 71](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/18-multi-agent-failures.md#L71) reports up to 76%. Both describe the same TraceElephant study, not independent evidence; Charcoal also discusses other studies.

### A successful task can fail a process criterion

The report says TraceTrial-Bench found that 31.1% of successful runs failed at least one harness criterion. The report also notes that the observability component had only seven tasks and verification one, limiting component-level conclusions. The benchmark measures a combined agent-harness system; the excerpt does not establish human acceptance, total attempt cost or transfer to other harnesses. Results are from summarized extracts, and independent reproduction and artifact functionality are unknown. [Report, harness results](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L69-L75); [component sample limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L83-L89).

### Harness optimization can regress after an early peak

The report says Evo-Bench used a 160-task validation suite to evolve harnesses and scored the frozen result on 448 disjoint tasks. The same report also relays gains: evolved harnesses lifted a weak policy model from 13.9 to 27.9–29.2 overall, and improvements of up to 16.6 points transferred across policy models. Top evolvers peaked early and later made harmful edits; all experiments were single runs, and evolved harnesses did not beat the hand-built harness on search or office tasks. This is an evaluation of harness changes under those tasks, not proof of general overfitting. Source extracts were incomplete; independent reproduction, full costs and accepted engineering outcomes are unknown. [Report, gains](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L75-L75); [evaluation details](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L83-L91); [source caveat](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/briefs/topics/13-observability-and-evaluation.md#L182-L184).
