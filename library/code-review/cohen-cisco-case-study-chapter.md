+++
id = "cohen-cisco-case-study-chapter"
title = "Code review at Cisco Systems"
source = "Jason Cohen, Best Kept Secrets of Peer Code Review, chapter 5, Code Review at Cisco Systems, SmartBear, https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf"
kind = "book chapter"
date = ""
topics = ["verification"]
related = ["cohen-2006-cisco-largest-case-study"]
+++

# Code review at Cisco Systems

## Scope and currency

The [chapter](https://static1.smartbear.co/support/media/resources/cc/book/code-review-cisco-case-study.pdf) describes the same 2005–2006 Cisco MeetingPlace study as the [vendor report](cohen-2006-cisco-largest-case-study.md), not an independent replication. Publication date is unknown. Last checked: 2026-12-14. SmartBear's Code Collaborator supported human reviews before check-in. New analyses or corrections would warrant reassessment. Topic: [verification](../../TOPICS.md#verification).

## Evidence

### Most sampled Cisco reviews found no recorded defect

Cohen reports “61% of the reviews uncovered no defects” (p. 77). Because reviewers did not consistently log defects, the authors manually examined conversations in a random sample of 300 reviews. They defined a defect broadly as an improvement required for acceptance, not necessarily a production bug (pp. 76–77). This vendor analysis has a commercial conflict; classification reliability, artifacts, independent reproduction and the unknown defects missed in review remain unknown. The evaluation measures review-detected issues, not agentic engineering outcomes; acceptance counts, retries, total effort and cost are unknown.

### The Cisco size comparison assumes constant underlying defect density

Figure 21 and footnote 5 (p. 78) infer lower review effectiveness with larger changes while “assuming that true defect density is constant” across change sizes. Cohen acknowledges that some large changes could naturally contain fewer defects per line. The observational vendor analysis cannot isolate review size from differences between changes, and the manual sample contains many zero-defect reviews. Artifact functionality and independent reproduction are unknown. Human review on one product only partially applies to agentic workflows; the comparison is found defects per line, not a controlled acceptance outcome. Attempts, total effort, retries and cost are unknown.

### The Cisco chapter cannot fit a stable inspection rate for one reviewer

Cohen says “the assumptions of ANOVA are not met” (p. 72); the best-fit rate for reviewer 3 has R² = 0.29 (footnote 4). This does not establish that a universal rate limit improves detection. The vendor's observational analysis excludes 21% of reviews using its stated criteria (p. 69), limiting generality. Artifact functionality and independent reproduction are unknown; the human review data do not test agent reviewers. The target is review time versus change size, not accepted results; cost, retries and acceptance criteria are unknown.

### The Cisco chapter asserts a 60 minute fatigue effect

Cohen calls it a “well-established fact” that reviewers wear out after 60 minutes (p. 79). Footnote 6 points to the book's “Brand New Information” essay, rather than providing an empirical citation in this chapter; the chapter does not isolate fatigue in the Cisco data. Vendor interest limits source independence. Independent reproduction and artifacts for this assertion are unknown. Human fatigue cannot be transferred directly to agent reviewers, and no fatigue evaluation baseline, acceptance count, retry count or cost is supplied here.
