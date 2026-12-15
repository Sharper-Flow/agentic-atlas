+++
id = "cohen-2006-cisco-largest-case-study"
title = "The largest case study of code review"
source = "Jason Cohen, Lightweight Code Review Episode 4: The Largest Case Study of Code Review, Ever, SmartBear Software, https://static1.smartbear.co/support/media/resources/cc/episode_4_thelargestcasestudyofcodereviewever.pdf"
kind = "vendor report"
date = ""
topics = ["verification"]
related = ["cohen-cisco-case-study-chapter", "aptekar-cassels-2017-bogus-code-review-study"]
+++

# The largest case study of code review

## Scope and currency

The [report](https://static1.smartbear.co/support/media/resources/cc/episode_4_thelargestcasestudyofcodereviewever.pdf) describes a study ending in May 2006; publication date is unknown and the fetched document says copyright 2010. Last checked: 2026-12-14. It covers Cisco MeetingPlace, 50 developers, 2,500 reviews and 3.2 million lines over ten months, using SmartBear CodeCollaborator before check-in. The [book chapter](cohen-cisco-case-study-chapter.md) describes the same study, not an independent replication. Reassess against corrections, independent analyses or different review settings. Topic: [verification](../../TOPICS.md#verification).

## Evidence

### The Cisco report recommends a 200 to 400 line review limit

Cohen recommends “200 LOC is a good limit; 400 is the absolute maximum” (p. 4), interpreting defects found per thousand lines as review effectiveness. The observational comparison has no common known defect inventory; code size and true defect density may differ across changes. Page 3 explicitly says the short report presents conclusions without statistical methods or treatment of control issues. SmartBear sold the tool, a material conflict of interest. Artifacts and independent reproduction are unknown. This field study of human review only partially applies to agent-generated code and does not test agent reviewers.

The target is review defect detection, an engineering outcome; there is no randomized size baseline. The tool logged reviews, not accepted engineering results as defined by an external criterion. Attempts, acceptance criteria, total human effort, retries and cost per accepted result are unknown. See the [independent critique](aptekar-cassels-2017-bogus-code-review-study.md#the-recovered-plot-does-not-establish-the-400-line-limit) for the graph's sparse large-change data and zero observations.

### The Cisco report recommends reviewing below 500 lines per hour

Cohen writes “Take your time (<500 LOC/hour)” (pp. 4–5), associating slower inspection with higher detected defect density in the same observational Cisco reviews. Review speed and change difficulty may both affect detection; the report does not establish a causal speed threshold. The vendor's financial interest and the omitted methods limit source quality. Artifact functionality and independent reproduction are unknown. Human review of this product is only partial evidence for an agentic workflow. The evaluation target is detected defects per code volume, not accepted results; an experimental baseline, acceptance criteria, retries, total effort and cost are unknown.
