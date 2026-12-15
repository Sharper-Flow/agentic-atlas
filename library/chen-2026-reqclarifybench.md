+++
id = "chen-2026-reqclarifybench"
title = "Don't Guess, Just Ask: Evaluating Interactive Requirement Clarification for Repository-Level Software Development"
source = "https://arxiv.org/abs/2610.13022v1"
kind = "preprint"
date = "2026-10-09"
topics = ["intent", "verification"]
related = ["charcoal-research-and-elicitation-loops"]
+++

# Don't Guess, Just Ask: Evaluating Interactive Requirement Clarification for Repository-Level Software Development

## Scope and currency

Atlas checked Chen et al., arXiv v1, on 2026-12-14 in full-text HTML,
including the tables below and the discussion of Figure 8, but not the data
inside that figure. [Charcoal’s account](charcoal/08-research-and-elicitation-loops.md)
describes the same evaluation, not a separate run. Revisit on a new version or
evidence with real clients. Topics: [Intent](../TOPICS.md#intent),
[Verification](../TOPICS.md#verification).

## Evidence

### A draft helped before the first answer

[Table 5, §5.5](https://arxiv.org/html/2610.13022v1#S5.SS5) reports code-generation
scores with Codex and GPT-5.6-Sol under three inputs: brief intent, a draft
without answers, and a document after clarification. GameCraft scores were
0.012, 0.273 and 0.418; MiniApp scores 0.451, 0.543 and 0.943; WebGen scores
0.271, 0.384 and 0.659. Compare within each row only: the three benchmarks use
different metrics. The corpus contains 341 greenfield tasks (140, 100 and 101
respectively); initial intents average 13 tokens and human-validated reference
documents average 193 atomic requirements.

The controlled input comparison supports a gain in this benchmark setup,
not a causal claim about document length or the value of each question. Only
one harness–model pairing generated code, and scores are not human acceptance,
merge, or cost per accepted result. Human work and total delivery cost were
not evaluated here. Independent reproduction and artifact functionality are
unknown to Atlas.

### Better questions did not guarantee a better requirements document

[Table 4 and §5.2](https://arxiv.org/html/2610.13022v1#S5.SS1) compare six
models with three simulated user personas and a 20-round cap. GPT-5.6-Sol
had the lowest average effective question rate (0.196) and the best
requirement alignment (0.727). Gemini-3.1-Pro scored 0.334 and 0.357 respectively.
[Section 5.4](https://arxiv.org/html/2610.13022v1#S5.SS4) reports that Claude Code
and Codex asked more effective questions than their base models but produced
lower alignment scores; for Expert Nitpicker the prose reports declines of
15.2% and 24.0% respectively.

The authors use a simulated client and model judge, not a human deciding
whether the document is usable. The comparison separates question scoring
from document scoring but does not isolate which harness behavior caused the
difference. It supports reviewing the document, not choosing a universal
question count or forbidding a harness during clarification.
