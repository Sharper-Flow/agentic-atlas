+++
id = "boehm-basili-2001-defect-reduction-top-10"
title = "Software defect reduction top 10 list"
source = "Barry Boehm and Victor R. Basili, Software Defect Reduction Top 10 List, Computer 34(1), 135–137 (2001), https://doi.org/10.1109/2.962984"
kind = "magazine article"
date = "2001-01-31"
topics = ["verification", "code-review"]
related = ["menzies-2017-delayed-issue-effect"]
+++

# Software defect reduction top 10 list

## Scope and currency

The [IEEE Computer article](https://doi.org/10.1109/2.962984) is a Software Management magazine column, not established here as a refereed research paper. The [author-hosted copy](https://www.cs.umd.edu/users/basili/publications/journals/J81.pdf) is the basis for the claims below. Last checked: 2026-12-14. The column summarizes earlier findings rather than reporting a new comparative study. Reassess with the underlying studies, later data and changes in software development practice. Topics: [verification](../../TOPICS.md#verification), [code review](../../TOPICS.md#code-review).

## Evidence

### The column claims post-delivery fixes often cost 100 times as much

Boehm and Basili write that finding and fixing a problem after delivery is “often 100 times more expensive” than during requirements and design (p. 135, item one). They add that the factor is “more like 5:1” for small noncritical systems and that architecture can reduce escalation. The comparison is cost of finding and fixing, not solely resolution effort. The column references Boehm's 1987 list but does not provide the underlying datasets for this ratio at the claim. Its summary and uncertain selection of original evidence limit source quality; artifact availability, independent reproduction and exact populations are unknown. It does not test agentic review placement. Baseline is requirements and design versus post-delivery; acceptance criteria, attempts, total human effort and costs are unspecified.

### The column estimates 40 to 50 percent of effort is avoidable rework

Boehm and Basili write “40 to 50 percent of their effort” goes to avoidable rework (p. 135, item two), meaning difficulties that earlier discovery could have fixed less expensively or avoided. The authors also distinguish useful emergent requirements from avoidable defects. The column cites the COCOMO II book for a related behavioral analysis, but does not document a dataset or derivation for this percentage at the claim. It summarizes earlier material; reproduction and artifacts are unknown. The historical estimate is not direct evidence about agentic development. The target is project effort, not accepted results; baseline, attempts, acceptance, retries and total cost are unknown.

### The column estimates peer reviews catch a median 60 percent of defects

Boehm and Basili report peer reviews catch “from 31 to 93 percent” of defects, with a median around 60 percent (p. 136, item six). They say review type, system and defect type affect the percentage. The magazine column does not cite the individual studies behind the range at this item, so their populations, defect denominators and selection are unknown. This is a summary, not independent replication; artifact availability and reproduction are unknown. Human peer review of unspecified artifacts is only partial evidence for agentic code review. The outcome is defects detected, not software acceptance; baselines, attempts, effort, retries and total cost are unknown.
