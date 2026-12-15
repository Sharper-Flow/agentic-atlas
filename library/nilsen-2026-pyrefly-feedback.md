+++
id = "nilsen-2026-pyrefly-feedback"
title = "Talk: Type Checking in Agentic Workflows"
source = "https://pyrefly.org/blog/type-checking-agentic-workflows/"
kind = "vendor experiment report"
date = "2026-06-09"
topics = ["verification", "adoption"]
related = ["charcoal-static-checks"]
+++

# Talk: Type Checking in Agentic Workflows

## Scope and currency

Conner Nilsen's [Pyrefly talk transcript](https://pyrefly.org/blog/type-checking-agentic-workflows/) was last checked on 2026-12-14. Recheck when the source, models, checkers or harness change. Topics: [Verification](../TOPICS.md#verification), [Adoption](../TOPICS.md#adoption).

## Evidence

### Type coverage and feedback delivery affected the reported agent behavior

In [Findings](https://pyrefly.org/blog/type-checking-agentic-workflows/#findings), Nilsen reports that low type coverage produced distracting errors in adjacent code, while a separate conversation step delivering feedback on each edit helped agents address errors. With an end-only check, the reported agents did not revisit fixes. This compares the behavior of a custom agent workflow, not a universal rule about check timing.

The vendor's account has a material interest in type checking. Its [experiment setup](https://pyrefly.org/blog/type-checking-agentic-workflows/#experiment-setup) used Pyrefly and Claude Sonnet 4.5 or GPT-5.3 on generally less-typed SWE-bench Verified, but Pyre and Claude Opus on the better-typed internal MetaSWEBench. Checker, model and corpus therefore change together. Per-cell sample sizes, accepted-result counts, budgets, human effort and total cost are not specified in the transcript. The claimed numerical improvement's attribution is inconsistent between Findings and [Open Questions](https://pyrefly.org/blog/type-checking-agentic-workflows/#open-questions), so it is not a usable baseline here. Artifact availability, functionality and independent reproduction are unknown; applicability outside these configurations is uncertain.

extends: [Diagnostics depend on repository quality and actual use](charcoal/13-static-checks.md#diagnostics-depend-on-repository-quality-and-actual-use) — the same vendor report, not an independent study; the primary account identifies the differing setups and limits attribution.
