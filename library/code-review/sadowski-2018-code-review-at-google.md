+++
id = "sadowski-2018-code-review-at-google"
title = "Modern code review: a case study at Google"
source = "Sadowski, Söderberg, Church, Sipko and Bacchelli, ICSE-SEIP 2018, https://doi.org/10.1145/3183519.3183525"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "orchestration"]
related = ["rigby-bird-2013-convergent-review-practices", "bacchelli-bird-2013-modern-code-review"]
+++

# Modern code review: a case study at Google

## Scope and currency

[Author copy](https://www.ifi.uzh.ch/dam/jcr:d3de75f7-1464-4463-a539-dde7714f0035/icse2018seip.pdf). Last checked: 2026-12-14. Google human review logs cover approximately nine million eligible committed changes from January 2014 to July 2016; the authors also conducted 12 interviews and surveyed 44 respondents. AI models and harnesses were not studied. A source revision or changes in tooling and work practices may change applicability. Topics: [verification](../../TOPICS.md#verification), [orchestration](../../TOPICS.md#orchestration).

## Evidence

### Google changes had a median of one reviewer

Sadowski and colleagues report “fewer than 25% of changes have more than one reviewer” and a median of one (section 5, number of reviewers and comments). The eligible logged changes excluded uncommitted changes and those with zero source-line delta.

The peer-reviewed large log analysis describes this organization, not an optimal reviewer count or defect detection rate. Access to logs and artifacts, their functionality, and independent reproduction are unknown. Human practices do not settle how many independent agents should review.

**Qualifies** [median participation was two reviewers](rigby-bird-2013-convergent-review-practices.md#median-participation-was-two-reviewers-across-studied-projects): section 5 contrasts Google internal reviews with Rigby and Bird's other project populations; the counts are not universal.

### Google changes were small and review latency varied with size

Sadowski and colleagues report that “the median number of lines modified is 24” (section 5, review size). Initial feedback took a median under one hour for small changes and about five hours for very large changes; the overall median for the entire review process was under four hours (section 5, review frequency and speed).

These are observational timing and size measures from eligible Google changes, not an experiment demonstrating that small changes cause fast or effective review. The peer-reviewed logs give scale but not other organizations' experience. Artifacts, functionality and independent reproduction are unknown; transfer to agent workflows and current latency is unknown.

### Review expectations include education and norms as well as defect prevention

Sadowski and colleagues identify “education, maintaining norms, gatekeeping, and accident prevention” in Google interview coding (section 4.2). Their survey concerned a recent review; interviewees emphasized readability and learning, while welcoming defect finding. Reviewer relationships affected the themes.

This peer-reviewed qualitative account reports perceptions, not measured learning or defect prevention, and 12 interviews and 44 survey responses cannot represent all projects. Artifacts, functionality and independent reproduction are unknown. Human educational and gatekeeping roles do not establish equivalent agent outcomes.

**Supports** [defect comments were less frequent than improvement comments](bacchelli-bird-2013-modern-code-review.md#defect-comments-were-less-frequent-than-improvement-comments-in-sampled-discussions): section 4.2 reports Google expectations beyond defect finding, consistent with Microsoft's non-defect comment majority; the Google evidence is interview and survey perception, whereas the Microsoft claim classified discussion comments.

### Interviewees perceived distance as a source of review breakdowns

Sadowski and colleagues report that geographical and organizational distance were “perceived as the cause of delays” or misunderstandings (section 6, distance). This is an interview theme, not a measured causal effect of distance. The peer-reviewed study's small qualitative sample limits transfer; artifacts, functionality and independent reproduction are unknown. Agent handoffs may differ materially from geographically separated human teams.
