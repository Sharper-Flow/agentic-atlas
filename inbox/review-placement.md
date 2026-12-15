# Review placement and reviewer independence: Exa search batch

- Origin: two Exa search sessions, of 31 and 16 queries, run on 2026-12-14
  for the question
  [Where should review sit in an agentic development workflow, and what makes
  it independent?](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent)
  The operator approved Exa search and direct page fetch as the only backends.
  Only public query text was sent.
- Search: Exa `web_search_exa`, 5–8 results per query, followed by direct
  fetch of candidate pages. One search covered human code review and the other
  agent and AI review. Exact queries are listed under [Queries](#queries).
  Exclusions: vendor marketing pages were excluded as outcome evidence; a
  claim supported only by a search-result highlight was not curated. Other
  limits, such as Exa's index coverage and ranking, are unknown.
- Curation: each curated record's quotes were checked again by direct fetch
  before writing. Records list any claim that could be read only at abstract
  level.

## Dispositions

### Curated

Human code review:

- [Cohen 2006, SmartBear Cisco case study](https://static1.smartbear.co/support/media/resources/cc/episode_4_thelargestcasestudyofcodereviewever.pdf):
  curated — [record](../library/code-review/cohen-2006-cisco-largest-case-study.md);
  introduces the vendor origin of the 200–400 line review-size heuristic.
- [Cohen, Cisco case study chapter](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf):
  curated — [record](../library/code-review/cohen-cisco-case-study-chapter.md);
  a second report of the same study, adding its sampling method and stated
  assumptions.
- [Aptekar-Cassels 2017](https://blog.wesleyac.com/posts/bogus-code-review-data):
  curated — [record](../library/code-review/aptekar-cassels-2017-bogus-code-review-study.md);
  challenges the Cisco size claim from the published figure's data.
- [Baum, Schneider and Bacchelli 2019](https://doi.org/10.1007/s10664-018-9676-8):
  curated — [record](../library/code-review/baum-2019-working-memory-change-ordering.md);
  introduces experimental support for more effective review of small changes.
- [di Biase et al. 2019](https://peerj.com/articles/cs-193/): curated —
  [record](../library/code-review/di-biase-2019-change-decomposition.md);
  qualifies the small-change claim: decomposition improved precision, not
  defects found.
- [Boehm and Basili 2001](https://www.cs.umd.edu/users/basili/publications/journals/J81.pdf):
  curated — [record](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md);
  states the cost-escalation claim often used to justify early review.
- [Menzies et al. 2017](https://doi.org/10.1007/s10664-016-9469-x): curated —
  [record](../library/code-review/menzies-2017-delayed-issue-effect.md);
  challenges cost escalation for issue-resolution effort in 171 projects.
- [Bacchelli and Bird 2013](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/ICSE202013-codereview.pdf):
  curated — [record](../library/code-review/bacchelli-bird-2013-modern-code-review.md);
  introduces what modern review produces besides defect findings.
- [Sadowski et al. 2018](https://doi.org/10.1145/3183519.3183525): curated —
  [record](../library/code-review/sadowski-2018-code-review-at-google.md);
  introduces review size, reviewer count and latency at Google.
- [Rigby and Bird 2013](https://doi.org/10.1145/2491411.2491444): curated —
  [record](../library/code-review/rigby-bird-2013-convergent-review-practices.md);
  introduces converged review parameters and knowledge spread across projects.
- [McIntosh et al. 2016](https://doi.org/10.1007/s10664-015-9381-9): curated —
  [record](../library/code-review/mcintosh-2016-review-practices-software-quality.md);
  introduces associations of coverage, participation and expertise with
  post-release defects.

Model self-review and agent review:

- [Huang et al. 2024](https://arxiv.org/abs/2310.01798): curated —
  [record](../library/code-review/huang-2024-llms-cannot-self-correct.md);
  introduces evidence that intrinsic self-correction lowered reasoning accuracy.
- [Kamoi et al. 2024](https://aclanthology.org/2024.tacl-1.78/): curated —
  [record](../library/code-review/kamoi-2024-when-llms-self-correct.md);
  qualifies self-correction by the availability of reliable external feedback.
- [Panickssery, Bowman and Feng 2024](https://arxiv.org/abs/2404.13076):
  curated — [record](../library/code-review/panickssery-2024-self-preference.md);
  introduces self-preference in models judging their own output.
- [Xiang et al. 2026](https://arxiv.org/html/2607.21656): curated —
  [record](../library/code-review/xiang-2026-cross-model-code-review.md);
  introduces one controlled comparison of same-model and cross-model code
  review.
- [Islam, Ali and Parvez 2024](https://aclanthology.org/2024.acl-long.269/):
  curated — [record](../library/code-review/islam-2024-mapcoder.md);
  introduces an ablation of an execution-backed debugging agent.
- [Vijayvergiya et al. 2024](https://arxiv.org/abs/2405.13565): curated —
  [record](../library/code-review/vijayvergiya-2024-autocommenter.md);
  introduces a randomized deployment of AI review comments at Google.
- [Lin et al. 2026](https://arxiv.org/abs/2607.03316): curated —
  [record](../library/code-review/lin-2026-coderabbit-reviews-in-the-wild.md);
  introduces developer responses to an AI pull-request reviewer.
- [Claude Code best practices](https://code.claude.com/docs/en/best-practices):
  curated — [record](../library/code-review/claude-code-best-practices-review.md);
  introduces one vendor's documented placement of a reviewer subagent.

### Deferred

- Model-judge and critic follow-ups: [Chen et al., CTRL](https://arxiv.org/abs/2502.03492)
  and [arXiv:2609.33987](https://arxiv.org/abs/2609.33987) were seen only as
  search highlights. Later self-preference papers
  ([2410.21819](https://arxiv.org/abs/2410.21819),
  [2508.06709](https://arxiv.org/abs/2508.06709),
  [2512.05379](https://arxiv.org/abs/2512.05379)) were read only as abstracts.
- Multi-agent frameworks: [ChatDev](https://aclanthology.org/2024.acl-long.810/)
  pools all roles in its ablation and reports values only in a chart.
  [AgentCoder](https://arxiv.org/abs/2312.13010) ablation values were not
  retrieved.
- Pull-request AI review:
  [SWE-PRBench](https://arxiv.org/abs/2603.26130) authorship was not verified;
  [Atlassian RovoDev](https://doi.org/10.1145/3786583.3786851) figures came
  from a publisher's automated summary, not the authors' text;
  [Ericsson](https://arxiv.org/abs/2507.19115) outcome figures were not
  extracted; [SWR-Bench](https://doi.org/10.1145/3808144) was read at
  abstract level; [Meta RADAR](https://arxiv.org/abs/2605.30208) concerns
  replacing human review of low-risk changes, a separate question.
- Other vendor documentation:
  [GitHub Copilot code review](https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/code-review)
  and [OpenAI Codex code review](https://learn.chatgpt.com/docs/third-party/github)
  document pull-request review without comparing placements. Only one vendor
  page was curated, so vendor practice is unevenly represented.
- Agent-authored pull requests: [Nachuma and Zibran](https://doi.org/10.1145/3793302.3793561),
  [Ordonez Peralta et al.](https://doi.org/10.1145/3793302.3793575),
  [Watanabe et al.](https://doi.org/10.1145/3798166),
  [Domingues et al.](https://doi.org/10.1145/3793302.3793570) and
  [Ehsani et al.](https://doi.org/10.1145/3793302.3793579) measure merge
  outcomes, not review placement or reviewer independence.
- Human review bias and independence:
  [Myers 1978](https://doi.org/10.1145/359588.359602),
  [Baysal et al. 2016](https://doi.org/10.1007/s10664-015-9366-8),
  [Ford et al. 2019](https://doi.org/10.1109/ICSE-SEIS.2019.00014),
  [ICPC 2024 urgency study](https://doi.org/10.1145/3643916.3644425) and
  [Ciancarini et al. 2023](https://doi.org/10.3389/fcomp.2023.1178040) concern
  human social and urgency effects; a later batch could test their transfer to
  agent reviewers.
- Pair programming as continuous review:
  [Hannay et al. 2009](https://doi.org/10.1016/j.infsof.2009.02.001),
  [di Bella et al. 2013](https://doi.org/10.1109/TSE.2012.68) and
  [Salge and Berente 2016](https://doi.org/10.1109/HICSS.2016.667) compare
  pairs with solo programmers, not review placement.
- [Haskins et al. 2004](https://ntrs.nasa.gov/api/citations/20100036670/downloads/20100036670.pdf):
  a spacecraft-system re-derivation of cost escalation;
  [Boehm and Basili 2001](../library/code-review/boehm-basili-2001-defect-reduction-top-10.md)
  holds the claim for this batch.
- [Ram et al. 2018](https://doi.org/10.1145/3236024.3236080): the preprint
  returned HTTP 403. [Google small CLs guide](https://google.github.io/eng-practices/review/developer/small-cls.html):
  practice guidance, not evidence.
- Not located through the search: Foka et al. 2013 and 2016,
  Kalliamvakou et al. 2014 and Krohn et al. 2019. A later search could retry.
- [Practitioner proposal, anthropics/claude-code#72206](https://github.com/anthropics/claude-code/issues/72206):
  a user report without measurement.
- [Bossavit, The Leprechauns of Software Engineering](https://leanpub.com/leprechauns):
  the cost-of-change chapter could not be read.

### Rejected

- [Madeyski 2008, "Impact of pair programming on thoroughness and fault
  detection effectiveness of unit test suites"](https://doi.org/10.1002/spip.382):
  measures test-suite coverage and mutation score, not review. Read only as
  search highlights.
- [Kumar et al., "Automated Code Review in DevOps Pipelines using Artificial
  Intelligence", ICICIT 2026](https://ieeexplore.ieee.org/document/11634200):
  the abstract reports one framework's precision, recall and developer
  acceptance, not review placement or reviewer independence; its controlled
  study had 48 developers. Read at abstract level.
- [MetaGPT](https://arxiv.org/abs/2308.00352): its role ablation does not
  isolate the QA role, so it cannot speak to a reviewer's contribution.

## Knowledge changes

- [Review placement synthesis](../syntheses/review-placement.md): new.
- [Review placement question](../questions/questions.md#where-should-review-sit-in-an-agentic-development-workflow-and-what-makes-it-independent):
  new, status open.
- [How are results independently checked and escalated?](../questions/questions.md#how-are-results-independently-checked-and-escalated):
  evidence now links the synthesis and the narrower question; status
  unchanged.
- [Verification](../TOPICS.md#verification) and
  [Orchestration](../TOPICS.md#orchestration) link the new records;
  [Cost and models](../TOPICS.md#cost-and-models) links the cross-model
  review record and [Adoption](../TOPICS.md#adoption) the AutoCommenter
  record.
- [Feedback and acceptance](../syntheses/feedback-and-acceptance.md): the
  review records support its account of when a check helps; no change was
  needed.
- No glossary change was needed.
- Remaining gaps: no source compared review inside the loop with
  pull-request review using the same reviewer and outcome. No source varied
  reviewer independence and measured defects in production code.

## Queries

Human code review search, all run on 2026-12-14 with Exa:

1. `SmartBear code review best practices study 200 to 400 lines of code effective defect detection`
2. `Boehm defect fix cost grows factor of 10 each phase later in software lifecycle empirical study`
3. `Bacchelli Bird 2013 Expectations outcomes and challenges of modern code review ICSE Microsoft`
4. `Sadowski modern code review a case study at Google ICSE 2018`
5. `Imperial Kang McIntosh Recognizing and Evaluating Code Review Participation MSR 2019 review coverage`
6. `Boehm Basili 1984 SEQUENCES software testing quality assurance integrated software cost estimation defect fixing cost multiplier`
7. `pair programming meta-analysis effectiveness defect detection software quality empirical study`
8. `Foka 2013 How do we improve the quality of code reviews study of 60 code reviews Apache Hadoop MSR`
9. `Krohn McIntosh Sadowski A case study of wait times and turnover in modern code review MSR 2019`
10. `Google engineering practices code review developer guide small CLs lines of code recommendation`
11. `Bacchelli Bird Expectations outcomes and challenges of modern code review Microsoft Research technical report MSR-TR-2013-07 pdf`
12. `Foka Tonella Bacchelli An empirical study of code review bias findings socially distant reviewers`
13. `NASA cost estimating handbook appendix C error cost escalation through the project life cycle`
14. `Bossavit leprechauns software engineering cost of fixing bugs late`
15. `di Bella Fronza Phaphoom Sillitti Succi Vlasenko Pair Programming and Software Defects large industrial case study results findings`
16. `Hannay Dybå Arisholm Sjøberg 2009 effectiveness of pair programming meta-analysis results effect size`
17. `"Leprechauns of Software Engineering"`
18. `Foka Tonella Bacchelli 2016 code review bias reviewer verdict social ties weighted criticality Empirical Software Engineering pdf`
19. `Kalliamvakou Fard McIntosh Adams insights large-scale study code review practices and challenges Google 2014 full text pdf`
20. `Ram 2018 reviewability model change size code review empirical repository`
21. `LLM code review agent evaluation on real pull requests empirical study 2024 accuracy precision detecting real defects`
22. `SmartBear CodeCollaborator Cisco case study cited peer-reviewed research defect density review size`
23. `code review change size small pull requests defect rate empirical GitHub Gerrit study number of comments per review`
24. `Baum Schneider Bacchelli 2019 evidence code review more effective on smaller changes paper`
25. `Foka code review bias reviewers approve patches socially close author weighted criticality empirical study findings`
26. `Ford Behroozi Serebrenik Parnin Beyond the Code Itself How Programmers Really Look at Pull Requests eye tracking pdf findings`
27. `"Best Kept Secrets of Peer Code Review" Cohen chapter 5 Cisco case study data defect density`
28. `independent code review versus self review defect detection study software engineering`
29. `independent replication of SmartBear Cisco code review case study defect density versus review size critique of vendor sponsored study`
30. `experiment large code change versus small code change reviewer defect detection effectiveness controlled study lines of code threshold`
31. `code review when defects are found early versus late in the pipeline empirical measurement rework cost percentage of effort Boehm 40 to 50 percent`

Agent and AI review search, all run on 2026-12-14 with Exa:

1. `arxiv paper Large Language Models Cannot Self-Correct Reasoning Yet Huang 2023 intrinsic self-correction`
2. `self-preference bias LLM self-evaluation judge favors own outputs paper arxiv`
3. `different model as critic improves code generation compared with self-correction cross-model critique study`
4. `ChatDev multi-agent software development reviewer role ablation study communicative dehallucination`
5. `MetaGPT multi-agent software company role ablation code reviewer contribution`
6. `AgentCoder MapCoder multi-agent code generation tester agent ablation contribution evaluation`
7. `empirical evaluation LLM code review pull request comments acceptance rate precision defects caught`
8. `industrial study LLM automated code review at scale Google Meta Ericsson acceptance rate deployed`
9. `Anthropic Claude Code best practices use separate subagent to review code before merge`
10. `GitHub Copilot code review documentation how it works pull request comments author accept`
11. `OpenAI Codex code review product documentation review agent pull request`
12. `study pull requests authored by AI coding agents GitHub merge acceptance rate humans review`
13. `RADAR Meta automating low-risk code review risk calibration arxiv 2026 AutoCommenter Google LLM code review FSE 2024 arxiv`
14. `When Can LLMs Actually Correct Their Own Mistakes critical survey self-correction LLMs Kamoi TACL 2024`
15. `LLM automated code review comments precision false positive rate real pull requests human annotated empirical study 2025`
16. `reproducibility independent replication critique of Cross-Model LLM Code Review Claude Codex review`
