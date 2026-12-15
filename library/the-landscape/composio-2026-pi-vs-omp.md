+++
id = "composio-2026-pi-vs-omp"
title = "Pi versus omp on one model"
source = "Shrijal (Composio). Pi vs OMP. 2026-09-01. https://composio.dev/content/pi-vs-omp"
kind = "vendor benchmark"
date = "2026-09-01"
topics = ["the-landscape", "cost-and-models"]
related = ["oh-my-pi", "boluk-2026-harness-problem"]
+++

# Pi versus omp on one model

## Scope and currency

- Source date: 2026-09-01. Last checked 2026-12-15.
- Author interest: Composio sells agent tooling; neither harness is its product.
- Conditions: DeepSeek V4 Flash, 30 tasks from Composio's own tool-use evaluation. Attempts per task and harness versions are not stated in the checked text.
- Topics: [The landscape](../../TOPICS.md#the-landscape), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### The minimal parent passed more tasks at lower cost than the integrated fork

- Reported result: Pi passed 20 of 30 tasks with a 132.2 s median, 558,885 average tokens per task and $0.028 per success; omp passed 17 of 30 with a 272.4 s median, 742,283 average tokens and $0.103 per success. omp's 17 was second among the eight harnesses tested on the same model, ahead of Claude Code and Codex (16 each) and OpenCode (14).
- Author's caveat: Pi ran with high rather than maximum reasoning, and 24 of its 30 trials used the official DeepSeek API rather than OpenRouter; the author asks readers to weigh the cost figures with that in mind.
- Source quality: limited. One model, 30 tasks, unequal reasoning and routing settings, no reported intervals, and the task set's acceptance criteria are Composio's own.
- Independent reproduction: unknown.
- Applicability: partial. The comparison concerns whole harnesses: omp's larger built-in surface, with its language server and debugger, against Pi's four tools. The [omp README at 19.6.1](../oh-my-pi.md#omp-builds-its-tools-language-server-and-debugger-into-one-release) counts 31 built-in tools; the tested omp version is unstated. It does not isolate which component cost time or tokens.
- Relations: qualifies [Bölük's edit-format gains](../boluk-2026-harness-problem.md#hashline-beat-patch-for-14-of-16-models-on-mutation-reversal-tasks) — a better-tuned edit tool inside a larger integrated surface did not make that surface cheaper or more successful than the minimal parent on this model and task set.
