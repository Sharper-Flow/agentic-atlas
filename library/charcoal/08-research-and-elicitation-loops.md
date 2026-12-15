+++
id = "charcoal-research-and-elicitation-loops"
title = "Research and elicitation: carry answers into the specification"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md"
kind = "research synthesis"
date = ""
topics = ["intent", "orchestration", "verification"]
related = ["charcoal-communicating-with-agents"]
+++

# Research and elicitation: carry answers into the specification

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Orchestration](../../TOPICS.md#orchestration), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Investigate facts and ask about consequential unknowns

Charcoal proposes inspecting code and tests, asking about intent, researching specific uncertainties, drafting requirements and a compact plan, then implementing a bounded slice. Ambig-SWE reports up to 74% improvement with interaction over non-interactive settings depending on task and model. This does not test the proposed sequence or justify interrupting for facts the repository supplies.

[Charcoal, lines 9–17](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L9-L17).

### Drafting helped before the first answer

Chen et al. tested 341 greenfield tasks. From intent alone to an unanswered draft to a clarified document, GameCraft scores went 0.012 → 0.273 → 0.418, MiniApp 0.451 → 0.543 → 0.943 and WebGen 0.271 → 0.384 → 0.659. Compare only within a benchmark. Charcoal read the paper. Only Codex with GPT-5.6-Sol generated code, not all six clarification models.

[Charcoal, lines 21–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L21-L35); [Chen et al., “Don't Guess, Just Ask”](https://arxiv.org/html/2610.13022v1); [table 5](https://arxiv.org/html/2610.13022v1#S5.SS5).

### Question quality and final alignment can diverge

Chen et al. report mean alignment with atomic requirements (ReqAlign, −1 to 1) rising from 0.212 to 0.494. GPT-5.6-Sol had the lowest effective question rate (0.196) but the highest alignment (0.727). Gemini-3.1-Pro scored 0.334 and 0.357 respectively. Alignment also varied with simulated persona: about 0.609 for Expert Nitpicker versus 0.433 for Vague Requester.

[Charcoal, lines 39–43](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L39-L43); [section 5.3](https://arxiv.org/html/2610.13022v1#S5.SS3); [table 4](https://arxiv.org/html/2610.13022v1#S5.SS1); [Section 5.2](https://arxiv.org/html/2610.13022v1#S5.SS2).

### Better questions did not guarantee better documents

In the same study, Claude Code and Codex asked more effective questions than their base models but generally produced worse final documents. With Expert Nitpicker, alignment fell 15.2% for Claude and 24.0% for GPT. Charcoal recommends inspecting the written requirements for incorporated answers rather than using question counts as proof.

[Charcoal, lines 45–45](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L45-L45); [section 5.4](https://arxiv.org/html/2610.13022v1#S5.SS4).

### Reconcile changed answers before continuing

In SWE-Clar, GPT-5.6 Luna and GLM-5.3 Flash lost 23 and 26 implementation points respectively when questions continued during coding instead of ending first. Requirement-answer scores fell 12.8 and 22.3 points. Confusion about superseded assumptions is a hypothesis. Charcoal recommends updating affected requirements and design, not banning mid-course questions.

[Charcoal, lines 54–54](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L54-L54); [SWE-Clar appendix D](https://arxiv.org/html/2610.31854v1).

qualifies: [Complete requirements beat simulated clarification in SWE-Clar](02-communicating-with-agents.md#complete-requirements-beat-simulated-clarification-in-swe-clar) — Timing also mattered in this two-model comparison from the same study.

### Persona recognition is not realism

Charcoal notes that ReqClarifyBench used reconstructed references and simulated users. Human persona classification reached 95.8% accuracy, while a model judge reached 91.5% accuracy on 200 annotated cases. Neither establishes real-client behavior. Ambig-SWE and SWE-Clar also used simulated users. These studies do not determine an optimal question count.

[Charcoal, lines 61–61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L61-L61).
