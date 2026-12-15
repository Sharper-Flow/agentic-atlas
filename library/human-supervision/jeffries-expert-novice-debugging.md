+++
id = "jeffries-expert-novice-debugging"
title = "A Comparison of the Debugging Behavior of Expert and Novice Programmers"
source = "Robin Jeffries, A Comparison of the Debugging Behavior of Expert and Novice Programmers, paper presented at the AERA Annual Meeting, March 1982, http://iiif.library.cmu.edu/file/Newell_box00089_fld06106_doc0001/Newell_box00089_fld06106_doc0001.pdf"
kind = "unpublished conference paper"
date = ""
topics = ["human-supervision", "verification"]
related = ["zi-beginners-llm-code"]
+++

# Expert and Novice Debugging

## Scope and currency

Checked 2026-12-15 against the [CMU Libraries archive copy](http://iiif.library.cmu.edu/file/Newell_box00089_fld06106_doc0001/Newell_box00089_fld06106_doc0001.pdf). This unpublished conference paper is not peer reviewed. Jeffries analyzed think-aloud protocols of four novices finishing or just past their first programming course and six advanced computer science graduate students debugging two short, well-commented Pascal programs (pp. 4–5). Thirty injected bugs were local and each correctable with one statement; experimenter-selected test runs were presented iteratively, with unlimited time. The study used human-written code, not AI output. Revisit for independent replications, modern languages and agent-generated code. Topics: [Human supervision](../../TOPICS.md#human-supervision) and [Verification](../../TOPICS.md#verification).

## Evidence

### Experts missed fewer injected bugs and found more before symptoms

[Jeffries, pp. 5–6](http://iiif.library.cmu.edu/file/Newell_box00089_fld06106_doc0001/Newell_box00089_fld06106_doc0001.pdf) reports that the four novices missed 21% and the six experts missed 8% of the injected bugs; experts found 31% before symptoms appeared, compared with 18% for novices. Experts spent less than half as long. Among bugs missed by at least one expert, the missed percentages were 63% versus 67% for novices and experts on CHANGE, and 69% versus 29% on MONEYPRINT. The two CHANGE bugs were cosmetic output errors both groups failed to notice as errors.

These are descriptive counts from ten participants, without inferential statistics, in two small 1982 Pascal programs with curated test runs; they do not establish an advantage for modern agent-output review. Independent reproduction and availability of original study materials are unknown.

### Experts used layered representations and familiar patterns when debugging

[Jeffries, pp. 7–10, 12, 15](http://iiif.library.cmu.edu/file/Newell_box00089_fld06106_doc0001/Newell_box00089_fld06106_doc0001.pdf) describes experts building hierarchical program representations and recognizing code blocks as familiar patterns, while novices struggled to connect output flaws to code. For a faulty change-making loop all six experts recognized the missing update, while one of four novices found it after trial and error. Jeffries interprets poor comprehension and encoding as major obstacles for novices; the protocols do not isolate these processes as causes of the group difference.

The qualitative interpretation is limited by the ten participants, selected local bugs and human-written Pascal code; independent reproduction is unknown. This **extends** [Zi et al.'s generated-code comprehension observation](zi-beginners-llm-code.md#beginners-predicted-all-three-code-outputs-less-often-than-all-three-prompt-outputs) to an earlier human-written-code debugging comparison, not a replication or a study of experts judging AI output.
