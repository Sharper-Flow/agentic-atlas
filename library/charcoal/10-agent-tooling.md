+++
id = "charcoal-agent-tooling"
title = "Agent tooling: selection, feedback and the cost of exposure"
source = "https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md"
kind = "research synthesis"
date = ""
topics = ["the-landscape", "verification", "cost-and-models"]
related = ["charcoal-communicating-with-agents", "vijayvargiya-2026-ambig-swe", "barber-2026-language-server-feedback", "anthropic-2025-code-execution-with-mcp"]
+++

# Agent tooling: selection, feedback and the cost of exposure

## Scope and currency

Source: [Charcoal report](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md). Last checked: 2026-12-14.

Atlas checked the Charcoal report and the original Ambig-SWE and Barber
comparisons linked below. Other results retain their stated check depth.
Atlas did not rerun the studies.

Topics: [The landscape](../../TOPICS.md#the-landscape), [Verification](../../TOPICS.md#verification), [Cost and models](../../TOPICS.md#cost-and-models).

See [Charcoal’s verification tiers](sources.md). Shared evidence is not independent.

## Evidence

### The same model can perform differently across harnesses

Zhao et al. report differences of up to 44 percentage points in resolution for the same model across a comparison of three lightweight models and six harnesses. Charcoal relays this through reviewers. The comparison does not isolate tool count, interface design or any one harness feature.

[Charcoal, line 3](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L3); [Zhao et al.](https://arxiv.org/abs/2610.32131).

### An ask tool does not ensure clarification

In [Ambig-SWE's detection test](../vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others), Qwen 3 Coder missed every necessary interaction across the tested prompts. In the separate [test-resolution comparison](../vijayvargiya-2026-ambig-swe.md#interaction-recovered-some-task-performance-without-saving-steps), Deepseek-v2 and Llama 3.1 70B recovered 59% and 54% of full-information performance when the prompt required interaction with a GPT-4o user proxy, versus 89% for Sonnet 4. These fractions are not percentage-point gains. Charcoal recommends pausing for consequential ambiguity rather than relying on tool availability.

[Charcoal, lines 9–11](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L9-L11); [Ambig-SWE](https://arxiv.org/abs/2502.13069); [AskUserQuestion](https://code.claude.com/docs/en/tools-reference).

extends: [Coding performance does not predict asking for clarification](02-communicating-with-agents.md#coding-performance-does-not-predict-asking-for-clarification) — Charcoal, lines 9–11. These recovery figures add an outcome to the missed questions in the same benchmark.

### Locating a file is not resolving an issue

On SWE-bench Lite, Agentless reported correct localization of 20.7% at line level, 50.3% at function level and 69.7% at file level. AutoCodeRover reported 19% resolution with syntax-aware search. RepoGraph reported modest gains, with flattened multi-hop information sometimes worse. These reviewer reports do not compare like outcomes. Charcoal recommends targeted symbol and reference search and a compact map over a sprawling graph or repository dump.

[Charcoal, lines 15–17](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L15-L17); [Agentless](https://arxiv.org/abs/2407.01489); [AutoCodeRover](https://arxiv.org/abs/2404.05427); [RepoGraph](https://arxiv.org/abs/2410.14684).

### Planning saved cost mainly for stronger models

Fan et al. report little change in accuracy and cost savings concentrated
among stronger models. Charcoal treats a plan tool as an aid to coordination,
not evidence of a sound design. The reviewer report gives no basis for
estimating the savings on a particular project.

[Charcoal, line 17](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L17); [Fan et al.](https://arxiv.org/abs/2609.20804).

### Editing interfaces helped but one search design hurt

SWE-agent reported GPT-4 Turbo resolving 18% of 300 SWE-bench Lite issues with its interface versus 11% with shell alone. Its iterative search tool did worse than no search tool in one ablation. At least one lint rejection occurred in 51.7% of trajectories; eventual edit success fell from 90.5% to 57.2% after a failed edit. These reviewer-reported single-run ablations and associations do not isolate general effects. The Codex prompting guide recommends its trained `apply_patch` format and shell, and says custom tools such as semantic search need more tuning.

[Charcoal, lines 21–27](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L21-L27); [SWE-agent](https://arxiv.org/html/2405.15793); [Codex prompting guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide).

### A required check differed from unsolicited diagnostics

[Barber’s checker grid](../barber-2026-language-server-feedback.md#a-submission-gate-caught-defects-that-edit-triggered-feedback-missed)
reports bad completions accepted on 11 of 12 seeded defects without checking
or with edit-triggered diagnostics, versus 1 of 12 with a submission gate.
The edit trigger rarely fired. Two comparisons still inherited from Charcoal
secondhand are a Qwen2.5-Coder-32B agent that ran validation in only 52.3% of
failing cases, and patches that passed agent-run validation but failed developer
tests. These illustrate skipped or insufficient feedback, not a general gain
from blocking every turn.

[Charcoal, lines 27–29](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L27-L29); [To Run or Not to Run](https://arxiv.org/abs/2606.26978); [A patch validation study](https://arxiv.org/abs/2503.15223).

### Tool selection and valid output are different failure points

Only 5 of 1,000 raw responses in a study of models under 2B parameters parsed
directly as JSON. Bellam et al. report less use of semantic search when more
tools competed. LongFuncEval reports worse selection as the number of functions
grew, especially for smaller models. These reviewer reports neither establish
a tool-count ceiling nor show whether an agent notices a missing tool.

[Charcoal, line 37](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L37);
[line 57](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L57);
[raw responses](https://arxiv.org/abs/2609.07370), [Bellam et al.](https://arxiv.org/abs/2610.33958), [LongFuncEval](https://arxiv.org/abs/2505.10570).

### Expose a small task-shaped surface

Charcoal proposes deferring rarely used definitions, separating reads from writes, validating inputs and reporting actionable failures. Treat Model Context Protocol (MCP) annotations as untrusted hints; the MCP schema defaults to `readOnlyHint: false` and `destructiveHint: true`. In reviewer-reported vendor material, Anthropic describes one MCP example that cut tool-definition context from 150,000 to 2,000 tokens through code execution and progressive disclosure; that example does not establish a general performance gain. The vendor post has its own record, [code execution with MCP](../orchestration/anthropic-2025-code-execution-with-mcp.md#anthropic-proposes-that-agents-call-tools-by-writing-code-so-intermediate-data-stays-out-of-the-models-context), which reads it directly; same source, not independent evidence. Charcoal’s proposed minimum is file read, bounded text and symbol search, a model-compatible edit tool, shell, a focused test runner, lint and type checks, diff, status and history, and a compact plan, with versioned documentation lookup when an external API matters. It would run required checks automatically. Charcoal found no primary study varying tool count with model and harness fixed. The minimum set is a design proposal, not an evaluated bundle or optimum.

[Charcoal, lines 55–69](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/10-agent-tooling.md#L55-L69); [MCP schema](https://github.com/modelcontextprotocol/specification/blob/main/schema/2026-07-28/schema.ts); [Anthropic MCP example](https://www.anthropic.com/engineering/code-execution-with-mcp).
