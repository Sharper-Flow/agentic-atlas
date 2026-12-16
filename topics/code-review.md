# Code review

[Subject map](../TOPICS.md#code-review) — Who reviews a change, when, and with what information?

Start with the [review placement synthesis](../syntheses/review-placement.md) and its [open question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent). No curated source directly compares review inside the development loop with pull-request review under matched conditions.

Terms: [Review placement](../concepts/glossary.md#review-placement) · [Review coverage](../concepts/glossary.md#review-coverage) · [Cross-model review](../concepts/glossary.md#cross-model-review) · [Independent verification](../concepts/glossary.md#independent-verification) · [Self-correction](../concepts/glossary.md#self-correction) · [Self-preference](../concepts/glossary.md#self-preference)

## Who reviews, and what does review do?

- Human review has several purposes. [Microsoft](../library/code-review/bacchelli-bird-2013-modern-code-review.md), [Google](../library/code-review/sadowski-2018-code-review-at-google.md) and [convergent practices](../library/code-review/rigby-bird-2013-convergent-review-practices.md) describe review practices and expectations; reviewer counts do not establish an optimal count.
- [Coverage, discussion and expertise](../library/code-review/mcintosh-2016-review-practices-software-quality.md) examines associations with post-release defects, not a causal effect of review.
- A [review mandate](../library/human-supervision/he-review-mandate.md) reports falling human review coverage and rising reviewer load at one enterprise, not review quality.
- [Human reviewers given ChatGPT comments](../library/code-review/tufano-2024-assisted-review.md) and those starting from scratch found the same median share of injected issues. Equal medians do not establish equivalence.
- Practitioners describe [shadowing a migration](../library/verification/lesse-2026-how-anthropic-builds-software.md), [varying inspection with risk](../library/verification/hashimoto-2026-great-engineer-ai-era.md) and [keeping human owners for critical areas](../library/verification/wu-shihipar-2026-claude-code-fireside.md). None measures missed defects across placements.
- [CODEOWNERS assignments](../library/adoption/lulla-2025-codeowners-review-assignments.md) measure owner participation in popular public repositories; hidden team membership can understate participation, and review requirements are unknown.

## What does evidence say about review size and timing?

- [CRBugBench](../library/code-review/yang-2026-crbugbench.md) separates bugs found before and after merge, not early and late AI review. The [worked example and proposed timing comparison](../examples/verification/README.md#what-if-the-code-changes-after-review) distinguish early feedback from reusing an outdated verdict.
- The Cisco [report](../library/code-review/cohen-2006-cisco-largest-case-study.md) recommends a line limit; its [study chapter](../library/code-review/cohen-cisco-case-study-chapter.md) relies on a defect-density assumption and an independent [critique](../library/code-review/aptekar-cassels-2017-bogus-code-review-study.md) challenges the interpretation.
- An experiment found greater detection of seeded defects on [small changes](../library/code-review/baum-2019-working-memory-change-ordering.md), but complexity also differed; a [different experiment](../library/code-review/di-biase-2019-change-decomposition.md) found fewer false positives but no increase in detected defects when splitting one change. The null result does not prove equal detection.
- The [defect reduction list](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md) claims large late-fix costs; the [delayed issue study](../library/code-review/menzies-2017-delayed-issue-effect.md), read at abstract level, finds later resolution did not consistently take more effort. Measures differ.

## Which model should review, and with what feedback?

- [SWE-PRBench](../library/code-review/kumar-2026-swe-prbench.md) compares richer prompts, [AACR-Bench](../library/code-review/zhang-2026-aacr-bench.md) compares retrieval methods and [Luo et al.](../library/code-review/luo-2026-trajectory-informed-review.md) show reviewers how the code was written. [What information helps?](../syntheses/review-placement.md#what-information-helps-a-reviewer) separates the measures.
- [Terminal agent review](../library/code-review/charoenwet-2026-terminal-agent-review.md#two-terminal-reviewers-had-higher-benchmark-comment-match-rates-not-universal-precision): on selected historical changes, two terminal reviewers' comment-match rates exceeded the static reviewers' range, one fell within it, and one fell below it. A match is not developer acceptance.
- [Cross-model code review](../library/code-review/xiang-2026-cross-model-code-review.md) reports differing effects by writer and reviewer on single-file contest tasks without reviewer test execution; review also regressed some passing drafts and added cost.
- [Intrinsic self-correction](../library/code-review/huang-2024-llms-cannot-self-correct.md) tests reasoning; the [self-correction survey](../library/code-review/kamoi-2024-when-llms-self-correct.md) summarizes broader feedback research, with only its abstract checked. Both are indirect evidence for repository review. [Self-preference](../library/code-review/panickssery-2024-self-preference.md) measures model preference in summarization without controlling for ground-truth human quality; it is indirect evidence for review independence.
- As a contrast to static review, [MapCoder debugging](../library/code-review/islam-2024-mapcoder.md) runs sample cases. See [independent checking](verification.md#does-a-check-made-apart-from-the-builder-catch-more) for test-based verification.
- Anthropic's [Claude Code guidance](../library/code-review/claude-code-best-practices-review.md) distinguishes fresh context from a stronger model. Cognition's [review loop](../library/orchestration/cognition-2026-multi-agents-working.md) and Anthropic's [adversarial workflows](../library/orchestration/anthropic-2026-dynamic-workflows.md) are vendor accounts without controlled measurements.
- A [reading of Concord review records](../library/advance/harness/concord-review.md) distinguishes recorded identity from verified independence; it did not test the system at runtime.

## What happens in pull-request review?

- Google's [AutoCommenter rollout](../library/code-review/vijayvergiya-2024-autocommenter.md) found no significant change in review time or iterations in the randomized comparison.
- In [CodeRabbit feedback](../library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md), developers rejected over half of comments they replied to; selected replies are not all comments and rejection is not a defect ground truth.
- [RovoDev](../library/code-review/tantithamthavorn-2026-rovodev.md) measures changes to commented lines and pull-request duration, not whether a comment fixed a defect. See the [review placement synthesis](../syntheses/review-placement.md#best-supported-answer) for the comparison and limits.

## Adjacent guides

[Verification](verification.md) · [Human supervision](human-supervision.md) · [Orchestration](orchestration.md) · [Adoption](adoption.md)
