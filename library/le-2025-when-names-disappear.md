+++
id = "le-2025-when-names-disappear"
title = "When Names Disappear: Revealing What LLMs Actually Understand About Code"
source = "Le, C. C., Pham, M. V. T., Van, C. D., Phan, H. N., Phan, H. N., Nguyen, T. N. When Names Disappear: Revealing What LLMs Actually Understand About Code. arXiv:2510.03178, v1 2025-10-03. https://arxiv.org/abs/2510.03178"
kind = "preprint"
date = "2025-10-03"
topics = ["information-organization"]
related = ["shen-2026-face-off-lexical-superstition", "advance-retrieval-naming"]
+++

# When Names Disappear: Revealing What LLMs Actually Understand About Code

## Scope and currency

- Source date: v1, 2025-10-03; no later version on the abstract page.
- Last checked: 2026-12-15, abstract page and HTML full text, including
  appendix A (prompts, qualitative examples and a statement that language
  models helped polish the writing).
- Version, model, harness, task and environment: see
  [evaluation setup](#evaluation-setup). Single model calls on code snippets
  and classes, not coding agents working in repositories.
- Publication status: preprint; the arXiv record lists no venue or comment.
- Stale triggers: a later version, or a repository-level agent study of
  renaming.
- Topics: [Information organization](../TOPICS.md#information-organization).

## Evaluation setup

Shared by the claims below (sections 4.1 and 5.1).

- Evaluation target: the model alone, given one program and a prompt.
- Data: ClassEval (Python classes with descriptive names) and LiveCodeBench
  (competitive-programming solutions with short names). For execution
  prediction the authors keep only complex samples: 37 ClassEval instances
  (cyclomatic complexity at least 15) and 96 LiveCodeBench solutions (at
  least 6). The number of summarization samples is not stated in the text read.
- Models: GPT-4o, Qwen3-Coder 480B, DeepSeek V3 0324 and Llama 4 Maverick
  for summarization; the execution table also lists all four.
- Manipulation: semantics-preserving renaming. The summarization experiment
  uses one obfuscation; the execution experiment compares four: placeholder
  names (`class1`, `var1`), visually ambiguous tokens (`llllIII`), terms from
  an unrelated field, and names that imply the wrong behaviour.
- Measures: summaries are scored by GPT-4o as judge on a five-dimension
  rubric normalized to 0–100; execution prediction is Pass@1 and Pass@3
  over five runs per sample.
- Not reported in the text read: significance tests, confidence intervals,
  human checks of the judge, and cost.
- Source quality: limited. The renaming is controlled and the authors release
  a benchmark site, but samples are small for execution, the summary judge,
  GPT-4o, is also one of the models under test and so grades its own
  summaries (section 4.1), and no uncertainty is reported. Authors are from
  FPT Software AI Center, part of a software company, Nanyang Technological
  University and the University of Texas at Dallas; the paper states no
  product or funding interest.
- Artifacts and reproduction: the ClassEval-Obf benchmark is said to be
  available at classeval-obf.site (not checked). Independent reproduction:
  unknown; no direct replication checked.

## Evidence

### Removing descriptive names lowered class-level summary scores by 11 to 29 points

- Author's claim, source and locator: on ClassEval, class-level summary
  scores fell after obfuscation by between 11 points (DeepSeek V3, 87.7 to
  76.7) and almost 29 points (GPT-4o, 87.3 to 58.7); method-level scores fell
  by about 4 to 21 points. Summaries of obfuscated classes often became
  line-by-line narration (section 4.2, table 2).
- Evidence and conditions: [evaluation setup](#evaluation-setup); scores are
  a model judge's rubric ratings, not human judgments.
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: partial. It shows that single-call summaries of intent-rich
  code depend on names; it does not measure an agent finding or changing code.
- Limitations and unknowns: judge validity unchecked; sample count unstated.
- Relations: none.

### Short-named competitive code was summarized about as well without names

- Author's claim, source and locator: on LiveCodeBench, where names are
  already short (median length about 2 against about 8 in ClassEval),
  summary scores changed by less than about 6 points and rose for one model
  (section 4.2, table 2, figure 2). The text says Llama 4 Maverick rose from
  77.5 to 80.2; table 2 shows 78.2. The discrepancy is the source's.
- Evidence and conditions: [evaluation setup](#evaluation-setup).
- Source quality and rationale: limited; see
  [evaluation setup](#evaluation-setup).
- Independent reproduction: unknown.
- Applicability: names matter most where they carry domain intent; this is
  the boundary on the previous claim.
- Limitations and unknowns: judge validity unchecked and sample count
  unstated, as for ClassEval summaries; appendix A.3.1 shows two
  LiveCodeBench cases summarized correctly after renaming, which is
  illustration, not a count.
- Relations: none.

### Renaming also lowered execution prediction, and misleading names were not consistently the worst

- Author's claim, source and locator: every obfuscation reduced Pass@1 for
  most models on both datasets, although obfuscation preserves behaviour
  (section 5.2, table 3). On LiveCodeBench, Llama 4 Maverick fell from 80.2
  to 56.4 under ambiguous tokens. Visually ambiguous tokens were usually the
  most damaging; names implying the wrong behaviour were not consistently
  worse than placeholders (for example GPT-4o on ClassEval, 71.1 against
  70.2 Pass@1). A few cells matched or beat the original.
- Evidence and conditions: 37 and 96 complex samples, five runs each; no
  significance tests.
- Source quality and rationale: limited; small samples and no uncertainty
  reported.
- Independent reproduction: unknown.
- Applicability: partial; single-call output prediction, not agent work.
- Limitations and unknowns: per-cell differences of a few points may be
  noise at this sample size.
- Relations: qualifies
  [Face/Off's finding that donor names were the most damaging condition](shen-2026-face-off-lexical-superstition.md#names-taken-from-unrelated-code-lowered-performance-most-on-four-tasks)
  — table 3; in this study's execution-prediction task, names implying wrong
  behaviour were not consistently worse than placeholders. The tasks, models
  and misleading-name constructions differ, so this narrows generalization
  rather than contradicting it.
  Qualifies
  [the Advance naming review's report that misleading identifiers hurt more than anonymous names](advance/retrieval/naming.md#names-and-navigation-aids-have-different-evidence)
  — table 3; that secondary account cites this paper, and the full text
  shows the ordering did not hold consistently for execution prediction.

### The authors attribute part of the execution drop to names cueing memorized outputs

- Author's claim, source and locator: when given new inputs, models sometimes
  returned the original dataset's outputs for the original code, and this
  happened far less after obfuscation (section 5.2, table 4). The authors
  interpret names as retrieval keys for memorized patterns and release
  ClassEval-Obf to reduce that effect (section 6).
- Evidence and conditions: new inputs generated by GPT-4o; small-output
  cases removed.
- Source quality and rationale: limited; the memorization reading is the
  authors' interpretation of match counts.
- Independent reproduction: unknown.
- Applicability: a benchmark-validity point, not a measure of naming quality
  in a working repository.
- Limitations and unknowns: counts are small.
- Relations: none.

## Findings

In single model calls, descriptive names carried much of what models reported
as a class's intent: class-level summary scores fell by 11 to 29 points
without them. Where names were already short, removing them changed little.
Execution prediction also fell, which the authors attribute partly to names
cueing memorized answers. In this study, names implying the wrong behaviour
were not consistently worse than neutral placeholders. None of this measures
a coding agent navigating or editing a repository.
