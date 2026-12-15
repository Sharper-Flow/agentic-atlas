+++
id = "charcoal-research-and-elicitation-loops"
title = "Research and elicitation: carry answers into the specification"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md"
kind = "research synthesis"
date = ""
topics = ["intent", "orchestration", "verification"]
related = ["charcoal-communicating-with-agents", "charcoal-greenfield-context"]
+++

# Research and elicitation: carry answers into the specification

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md). Last checked: 2026-12-14.

The evidence below comes from the published Charcoal report. Atlas checked the report, not the underlying studies or runs. Independent reproduction is unknown. Recheck after changes to the cited tasks, models, tools or methods. Where not reported, budgets, retries, human effort and cost per accepted result are unknown.

Topics: [Intent](../../TOPICS.md#intent), [Orchestration](../../TOPICS.md#orchestration), [Verification](../../TOPICS.md#verification).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### Investigate facts and ask about consequential unknowns

Charcoal proposes a repeating loop: inspect the task, code and tests; ask about intent and external constraints; research remaining technical unknowns; draft requirements and a compact plan; then implement and verify one bounded slice. It labels the sequence judgment, not a measured workflow. Charcoal reports that Ambig-SWE found interaction improved performance on underspecified tasks by up to 74% over non-interactive settings, depending on task and model, with a simulated user. That result does not test the proposed sequence or justify asking users for facts the repository supplies.

[Charcoal, lines 7–17](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L7-L17); [Ambig-SWE](https://arxiv.org/abs/2502.13069).

### Drafting helped before the first answer

Charcoal reports that Chen et al. (ReqClarifyBench) evaluated 341 greenfield tasks (100 MiniApp, 140 GameCraft, 101 WebGen) with a GPT-5.6-Sol user simulator and a 20-round session cap. Initial intents averaged 13 tokens; human-validated reference documents averaged 2,380 tokens and 193 atomic requirements. In table 5, code-generation scores moved from intent alone to a draft without answers to a clarified document: GameCraft 0.012 → 0.273 → 0.418, MiniApp 0.451 → 0.543 → 0.943 and WebGen 0.271 → 0.384 → 0.659. Each benchmark uses its own metric, so compare within a benchmark only; clarified values average three simulated personas. Only Codex with GPT-5.6-Sol generated code. Charcoal’s register records the primary text as read.

[Charcoal, lines 21–35](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L21-L35); [Chen et al., “Don't Guess, Just Ask”](https://arxiv.org/html/2610.13022v1); [table 5](https://arxiv.org/html/2610.13022v1#S5.SS5).

supports: [A requirements draft helped before clarification](03-greenfield-context.md#a-requirements-draft-helped-before-clarification) — Charcoal, lines 29–33; this gives the per-benchmark figures for the same ReqClarifyBench result, so it is not independent confirmation.

### Question quality and final alignment can diverge

Charcoal reports that in Chen et al., average ReqAlign, an atomic-requirement alignment measure on a −1 to 1 scale, rose from 0.212 to 0.494 across six clarification models; the chapter does not name the baseline condition. GPT-5.6-Sol had the lowest effective question rate, 0.196, but the highest ReqAlign, 0.727; Gemini-3.1-Pro had the highest effective question rate, 0.334, but ReqAlign of 0.357. Average ReqAlign was about 0.609 with the Expert Nitpicker persona, 0.433 with Vague Requester and 0.439 with Mind Changer. In section 5.2, GPT-5.6-Sol stopped after roughly 2–3 rounds with experts, about six with Mind Changers and 14–15 with vague users; Charcoal advises surfacing unknowns rather than guessing when answers stay vague. A DeepSeek-V4.1-Flash judge scored alignment, and all users were simulated.

[Charcoal, lines 21–23](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L21-L23); [Charcoal, lines 39–43](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L39-L43); [section 5.3](https://arxiv.org/html/2610.13022v1#S5.SS3); [table 4](https://arxiv.org/html/2610.13022v1#S5.SS1); [section 5.2](https://arxiv.org/html/2610.13022v1#S5.SS2).

### Agent harnesses asked better questions but wrote worse documents

Charcoal reports that in Chen et al. section 5.4, Claude Code and Codex harnesses asked more effective questions than their base models but generally produced worse final requirements documents. With the Expert Nitpicker persona, ReqAlign fell 15.2% for Claude and 24.0% for GPT relative to the base models. Charcoal concludes that more visible questioning is not proof that the agent incorporated the answers. The comparison uses simulated users and a model judge.

[Charcoal, line 45](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L45); [section 5.4](https://arxiv.org/html/2610.13022v1#S5.SS4).

### Reconcile changed answers before continuing

Charcoal reports that in SWE-Clar appendix D, GPT-5.6 Luna and GLM-5.3 Flash scored 23 and 26 points lower on implementation, and 12.8 and 22.3 points lower on requirement answers, when questions continued during coding than when clarification ended first. The authors suggest interleaved replies led agents to confuse superseded assumptions with current requirements; that cause is a hypothesis. This two-model greenfield comparison with a simulated client does not prohibit asking after implementation begins. Charcoal recommends updating the requirements and affected design when an answer changes them.

[Charcoal, line 54](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L54); [SWE-Clar appendix D](https://arxiv.org/html/2610.31854v1).

qualifies: [Complete requirements beat simulated clarification in SWE-Clar](02-communicating-with-agents.md#complete-requirements-beat-simulated-clarification-in-swe-clar) — Charcoal, line 54; in the same study and models, the benefit of clarification also depended on when questions ended.

### Persona recognition is not realism

Charcoal notes that ReqClarifyBench used reconstructed reference requirements and simulated users. Human annotators classified the simulated personas with 95.8% accuracy (κ=0.892), which checks that personas are distinguishable, not that they are realistic; the model judge reached 91.5% accuracy on 200 annotated cases. Ambig-SWE and SWE-Clar also used simulated users. Charcoal states that these studies do not establish an optimal question count or which requirement categories gain most.

[Charcoal, line 61](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/08-research-and-elicitation-loops.md#L61).
