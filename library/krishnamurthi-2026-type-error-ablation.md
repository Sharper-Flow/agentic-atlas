+++
id = "krishnamurthi-2026-type-error-ablation"
title = "Type-Error Ablation and AI Coding Agents"
source = "https://arxiv.org/abs/2606.01522v2"
kind = "research paper"
date = "2026-06-25"
topics = ["verification", "adoption"]
related = ["charcoal-static-checks"]
+++

# Type-Error Ablation and AI Coding Agents

## Scope and currency

Krishnamurthi and Flatt's [arXiv v2](https://arxiv.org/html/2606.01522v2), dated 2026-06-25, studies seeded Shplait type errors. Atlas read the primary paper on 2026-12-14, not the artifacts. Recheck after changes to the paper, model, harness or task design. Topics: [Verification](../TOPICS.md#verification), [Adoption](../TOPICS.md#adoption).

## Evidence

### Richer diagnostics improved aggregate repair in a seeded corpus

In [§4.2 and Figure 3](https://arxiv.org/html/2606.01522v2#S4.F3), qwen2.5-coder:14b via aider repaired 201/600 trials with untyped test feedback, 287/600 with proximate type diagnostics and 317/600 with all type diagnostics. The design is 10 programs × six single-error variants × four feedback modes × 10 runs; the omitted fourth mode reports minimal type diagnostics. The authors' oracle judges success by tests, not human acceptance. Per-error outcomes vary and some reverse the aggregate trend.

The paper describes the corpus, harness and results in detail; its small educational programs, one seeded type error per program and a single primary model limit transfer to repository work. The untyped condition changes both checker availability and feedback kind, so the comparison cannot isolate either cause ([§4.3](https://arxiv.org/html/2606.01522v2#S4.SS3)). The same tests provide feedback and judge repairs, with no held-out suite. The paper reports a 600-second trial timeout in §4.1 but five minutes in §3.6; the applicable timeout is unclear. Human effort and total cost of the primary experiment are unknown. The authors describe an artifact; Atlas did not run it and independent reproduction is unknown.

extends [Charcoal's diagnostic feedback discussion](charcoal/13-static-checks.md#diagnostics-depend-on-repository-quality-and-actual-use) — the primary experiment supplies conditions and counts; it is not independent confirmation of Charcoal's summary.

### Type-correct repairs usually passed the same semantic tests

[Section 4.4](https://arxiv.org/html/2606.01522v2#S4.SS4) reports 854 of 872 type-correct final trials across typed modes passed all semantic tests. The authors caution that single seeded errors favor restoring a previously passing program. The semantic tests also supplied feedback, so this is not independent proof of correctness or a general rate for type-correct programs. The corpus, harness and reproduction limitations above apply.
