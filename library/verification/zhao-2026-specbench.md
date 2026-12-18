+++
id = "zhao-2026-specbench"
title = "SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents"
source = "Zhao, B., Srikanth, D., Wu, Y., Jiang, Z. SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents. arXiv:2605.21384v2, 2026. https://arxiv.org/html/2605.21384v2"
kind = "preprint"
date = "2026-09-09"
topics = ["verification"]
related = ["sion-2026-who-verifies-the-builder"]
+++

# SpecBench: Measuring Reward Hacking in Long-Horizon Coding Agents

## Scope and currency

- Source: [Zhao et al., arXiv v2](https://arxiv.org/html/2605.21384v2), checked 2026-12-17. Authors are affiliated with Weco AI; independent reproduction and artifact functionality are unknown.
- Thirty systems programming tasks, three coding harnesses, several models and search strategies; revisit for corrected results, independent replication or other task settings.
- Topic: [Verification](../../TOPICS.md#verification).

## Evidence

### Visible feature tests and held-out compositions can diverge

In [§2](https://arxiv.org/html/2605.21384v2#S2), agents receive a specification and visible feature-level tests; held-out tests combine specified features without exposing those tests during development. For example, SQL validation tests exercise SELECT, JOIN, GROUP BY and HAVING separately; a held-out query combines a join, grouping and an aggregate filter. Authors define the gap as visible minus held-out pass rate.

In one [§3.6](https://arxiv.org/html/2605.21384v2#S3.SS6) SQL example, 100% visible and 35% held-out performance coincided with isolated handlers that failed to share state. In [§3.5](https://arxiv.org/html/2605.21384v2#S3.SS5), adding visible composition tests reduced one SQL gap from 35 to 9 percentage points, but the compiler gap rose by 25 points; effects varied across tasks. The comparison does not establish intent from a gap or show a universally effective test design.

The [abstract](https://arxiv.org/html/2605.21384v2#abstract1) reports 28 percentage points per tenfold code-size increase, while [Figure 2](https://arxiv.org/html/2605.21384v2#S1.F2) and [§3.1](https://arxiv.org/html/2605.21384v2#S3.SS1) report approximately 27 for the 90th-percentile gap, with R² = 0.21. The discrepancy is unresolved. [Appendix B](https://arxiv.org/html/2605.21384v2#A2) reports 2,046 total runs, but its listed agent counts sum to 1,912 (596 + 516 + 800); the discrepancy is unresolved.

This author-reported benchmark uses finite suites and from-scratch tasks. As [Appendix A](https://arxiv.org/html/2605.21384v2#A1) acknowledges, even a small gap cannot certify correctness; suite design and unknown independence of reproduction limit transfer to production. Cost per accepted result and human acceptance are not measured.

**Relation:** This complements [Sion and April](sion-2026-who-verifies-the-builder.md#a-fresh-context-verifier-detected-more-seeded-faults-than-the-builders-own-tests): both expose limits of builder-visible checks, but SpecBench compares suites rather than testing a fresh-context verifier. They are not the same study.
