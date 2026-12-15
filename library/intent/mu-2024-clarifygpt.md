+++
id = "mu-2024-clarifygpt"
title = "ClarifyGPT: A Framework for Enhancing LLM-Based Code Generation via Requirements Clarification"
source = "Mu, F., Shi, L., Wang, S., Yu, Z., Zhang, B., Wang, C., Liu, S., Wang, Q. ClarifyGPT: A Framework for Enhancing LLM-Based Code Generation via Requirements Clarification. Proceedings of the ACM on Software Engineering 1(FSE), 2024. DOI 10.1145/3660810. arXiv:2310.10996"
kind = "peer-reviewed paper"
date = "2024-07-12"
topics = ["intent", "verification"]
related = []
+++

# ClarifyGPT: Requirements Clarification for Code Generation

## Scope and currency

- Source date: published in Proceedings of the ACM on Software Engineering
  1(FSE), 2024-07-12 (Crossref); arXiv v1, titled "ClarifyGPT: Empowering
  LLM-based Code Generation with Intention Clarification", 2023-10-17.
- Last checked: 2026-12-15, arXiv v1 HTML full text and Crossref metadata.
  Figures come from the arXiv version; the published version was not
  compared.
- Stale triggers: current models, which may ask or disambiguate unprompted;
  repository-scale tasks.
- Topics: [Intent](../../TOPICS.md#intent),
  [Verification](../../TOPICS.md#verification).

## Evaluation setup

- Evaluation target: whether asking clarifying questions, only when sampled
  programs disagree, raises the share of generated functions that pass the
  benchmark tests.
- Method (section 3): generate test inputs by prompting and type-aware
  mutation; sample several programs for the requirement and run them on
  those inputs; if outputs differ, treat the requirement as ambiguous, ask
  targeted questions, and generate code from the refined requirement.
- Human study: ten participants answered questions for GPT-4 on
  MBPP-sanitized and MBPP-ET (section 5.1).
- Automated study: simulated user answers for GPT-4 and ChatGPT on HumanEval,
  HumanEval-ET, MBPP-sanitized and MBPP-ET (section 5.2).
- Acceptance: Pass@1 on the benchmark tests; review and merge are not
  measured.
- Run budget and total effort: the cost of sampling, test generation and
  asking is not reported; participants' time is not reported; unknown.
- Source quality: limited. Peer-reviewed with a described method, but a small
  human study and a larger result that relies on simulated answers. The
  authors are at the Chinese Academy of Sciences, Beihang, York University and
  Huawei; the Huawei affiliation is noted, with no product claim made.
- Artifacts and reproduction: not checked; independent reproduction unknown.

## Evidence

### Asking clarifying questions when sampled programs disagreed raised pass rates

- Author's claim, source and locator: with ten participants on
  MBPP-sanitized, GPT-4 Pass@1 rose from 70.96% to 80.80%. With simulated
  answers across four benchmarks, average Pass@1 rose from 68.02% to 75.75%
  for GPT-4 and from 58.55% to 67.22% for ChatGPT (abstract; sections 5.1
  and 5.2).
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: function-level tasks with short requirements whose outputs
  can be compared; the authors say the method does not suit complex inputs
  such as images or files, or code without return values (section 6.2).
- Limitations and unknowns: benchmark leakage into training data is a stated
  threat (section 6.3); the added cost per accepted function is unknown.
- Relations: none.

## Findings

On function-level benchmarks with older models, disagreement among sampled
programs was a usable trigger for asking, and asking raised pass rates. The
cost of that gain and its value on larger tasks are not measured.
