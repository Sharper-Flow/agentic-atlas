+++
id = "aptekar-cassels-2017-bogus-code-review-study"
title = "A bogus study on code review"
source = "Wesley Aptekar-Cassels, A bogus study on code review, 2017-12-19, https://blog.wesleyac.com/posts/bogus-code-review-data"
kind = "blog post"
date = "2017-12-19"
topics = ["verification"]
related = ["cohen-2006-cisco-largest-case-study", "cohen-cisco-case-study-chapter"]
+++

# A bogus study on code review

## Scope and currency

The [blog post](https://blog.wesleyac.com/posts/bogus-code-review-data) independently inspects a graph associated with the Cisco study, including the [chapter](cohen-cisco-case-study-chapter.md). Last checked: 2026-12-14. Revisit if the original data or a corrected analysis becomes available. Topic: [verification](../../TOPICS.md#verification).

## Evidence

### The recovered plot does not establish the 400 line limit

Aptekar-Cassels reports that a widely circulated graph has its scale “off by a factor of 4” relative to the chapter graph, and says only two plotted points exceed 400 lines. He imported the chapter PDF into Inkscape and counted approximately 213 vector points: 147 appear at zero density, 138 of those at 100 lines or fewer. He says this appears opposite to the study's claim, but acknowledges he did not export the points or calculate R² (footnote 5). The same footnote says he thinks the study's claims are “true, for the most part” and that the data provided does not prove them. Overlapping points, the missing points from the 300-review sample and different original defect densities remain unresolved.

This independent critique reexamines the original plot; it is not an independent replication of the reviews. The PDF is available, but Atlas has not verified the vector count or functional extraction. A blog analysis is weaker than a reproducible statistical reanalysis. The critique concerns the Cisco human-review graph, not agent reviewers. The graph's target is detected defects per line, not accepted results; review acceptance, effort and cost are unknown.

**Contradicts** [the Cisco report's 200–400 line limit](cohen-2006-cisco-largest-case-study.md#the-cisco-report-recommends-a-200-to-400-line-review-limit) — the post's plot analysis challenges the report's interpretation of the same study; sparse points and zero-density reviews do not prove small changes are worse generally. The scale error concerns the circulated graph, not necessarily the original chapter graph.
