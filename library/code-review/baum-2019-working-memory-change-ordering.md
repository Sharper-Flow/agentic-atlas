+++
id = "baum-2019-working-memory-change-ordering"
title = "Working memory, change ordering and code review performance"
source = "Tobias Baum, Kurt Schneider and Alberto Bacchelli, Associating working memory capacity and code change ordering with code review performance, Empirical Software Engineering 24, 1762–1798 (2019), https://doi.org/10.1007/s10664-018-9676-8"
kind = "peer-reviewed paper"
date = "2019-01-02"
topics = ["verification"]
related = []
+++

# Working memory, change ordering and code review performance

## Scope and currency

The [paper](https://doi.org/10.1007/s10664-018-9676-8) reports a confirmatory experiment with 50 developers, 46 professionals, reviewing one small and two larger open-source changes with seeded defects. Last checked: 2026-12-14. Revisit with independent replications or changed review populations and tasks. Topic: [verification](../../TOPICS.md#verification).

## Evidence

### Small changes had higher defect detection in the experiment

Baum and colleagues report “the effectiveness of reviews is significantly larger for small code changes” (abstract). In RQ2, mean effectiveness was 59% for small and 35% for large reviews; for a comparable swapped-parameter defect, 38 of 50 found it in the small review versus 9 of 25 in the first large review. The changes also differed in complexity and defect context, so size alone is not isolated; seeded defects and one system limit generality. Peer review and a controlled experiment strengthen the source, but artifact functionality and independent reproduction are unknown. Human review partially applies to agentic workflows, not to an agent reviewer.

The target is defect-detection effectiveness, an engineering outcome, comparing small and large changes rather than accepted changes. Median total participant time was 84 minutes; acceptance criteria and counts for delivered software, retries and total cost are unknown.

### Working memory was associated with finding delocalized defects

The authors report “a moderate association between working memory capacity and the effectiveness of finding delocalized defects” (abstract); these defects require relating separated code parts. In RQ1, Kendall τB was 0.24 for delocalized defects among 45 participants with memory measurements, versus approximately zero for localized defects. Other factors, notably time, also matter; association is not a causal effect of memory. The peer-reviewed experiment is limited by its participants, tasks and seeded defects. Independent reproduction and artifact functionality are unknown. The result concerns human cognition, not the memory or behavior of agent reviewers. The measured outcome is detected defects, not software acceptance; retries, accepted results and total costs are unknown.
