+++
id = "rigby-bird-2013-convergent-review-practices"
title = "Convergent contemporary software peer review practices"
source = "Rigby and Bird, ESEC/FSE 2013, https://doi.org/10.1145/2491411.2491444"
kind = "peer-reviewed paper"
date = ""
topics = ["verification", "orchestration"]
related = []
+++

# Convergent contemporary software peer review practices

## Scope and currency

[Author copy](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/rigby2013convergent.pdf). Last checked: 2026-12-14. The study examines Android, Chromium OS, Bing, Office, SQL and AMD, with earlier Lucent inspection and six open-source projects as comparison data. It studies human review, not AI models or harnesses. New processes or a source revision may change applicability. Topics: [verification](../../TOPICS.md#verification), [orchestration](../../TOPICS.md#orchestration).

## Evidence

### Median participation was two reviewers across studied projects

Rigby and Bird report “Two reviewers involved in review in the median case” (section 4.2, Figure 5). Android, Chrome, AMD and three Microsoft projects had a median of two participants other than the author; Microsoft invited medians of three, three and four. The authors describe fast, small, frequent reviews and variable reviewer counts for complex changes (section 7).

The peer-reviewed observational comparison describes practice. Settings and measurement differ; reviewer invitations are not actual participants. Artifacts, functionality and independent reproduction are unknown. Human-review counts do not establish the optimal number or independence of agent reviewers.

### The authors call two reviewers optimal, citing earlier inspection studies

Rigby and Bird state the convergent practice “Two reviewers find an optimal number of defects” (section 4.2). They base it on earlier inspection studies, including one that found two reviewers discovered as many defects as four. The section's own data count reviewers, comments and review rounds, not defects found: with more active reviewers, the authors report only a minimal increase in comments and no increase in review rounds.

In this peer-reviewed paper, the optimality rests on the cited inspection literature, not on a controlled test; the paper does not measure detection by reviewer count in the review settings it studies. This batch did not read the cited inspection studies, and their reproduction is unknown. Human-review results do not establish the optimal number of agent reviewers.

### File exposure through review is a proxy for knowledge spread

Rigby and Bird report that review “increases the number of distinct files a developer knows about by 66% to 150%” across projects (section 7). In section 5, the authors calculate files seen through modification and review; Android's median increase is 66%.

This peer-reviewed analysis measures file exposure as a proxy, not tested understanding or causal knowledge gain. Developer participation and project populations differ. Artifacts, functionality and independent reproduction are unknown. Applying the proxy to an agent's actual understanding or retained knowledge is unsupported.
