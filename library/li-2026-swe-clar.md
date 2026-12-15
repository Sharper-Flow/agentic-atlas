+++
id = "li-2026-swe-clar"
title = "SWE-Clar: Can Coding Agents Clarify Incomplete Client Requirements and Deliver Greenfield Software?"
source = "https://arxiv.org/abs/2610.31854v1"
kind = "preprint"
date = "2026-10-22"
topics = ["intent", "verification"]
related = ["charcoal-communicating-with-agents", "charcoal-research-and-elicitation-loops"]
+++

# SWE-Clar: Can Coding Agents Clarify Incomplete Client Requirements and Deliver Greenfield Software?

## Scope and currency

Atlas checked Li et al., arXiv v1, on 2026-12-14 in full-text HTML, including
§3.3 and the appendix tables. The study reconstructs 100 greenfield Upwork
commissions worth at least US$4,000 each. A model plays the client, and another
model reviews its replies. [Charcoal’s account](charcoal/02-communicating-with-agents.md)
uses the same evaluation. Revisit for other models, existing-repository work,
or real-client studies. Topics: [Intent](../TOPICS.md#intent),
[Verification](../TOPICS.md#verification).

## Evidence

### Simulated clarification improved pass rates but left a gap to complete requirements

[Section 3.3 and Appendix C.2](https://arxiv.org/html/2610.31854v1#S3.SS3)
compare three conditions: no interaction, the standard clarification protocol
and complete requirements. GPT-5.6 Luna passed 6, 49 and 75 of 100 tasks.
GLM-5.3 Flash passed 5, 39 and 71. Paired bootstrap intervals exclude zero
for both steps and both models. The tests measure benchmark implementation;
they do not establish client satisfaction or delivery at the actual commission.

The matched tasks and stated pass criterion support the comparison for these
two models. Real commissions supply task material, not live clients. Budgets,
retries and human acceptance costs are not established by these rates.
The [benchmark artifacts](https://github.com/upwork/SWE-Clar) are linked;
functionality and independent reproduction were not checked by Atlas.

### Interleaving questions with coding did worse in the tested protocol

[Appendix D, Table 10](https://arxiv.org/html/2610.31854v1#A4) compares
finishing clarification before coding with continued clarification during
coding. Luna’s task pass rate fell from 49% to 26%; Flash’s fell from 39%
to 13%. Requirement-answer scores fell 12.8 and 22.3 points respectively.
The authors suggest confusion between superseded and current assumptions,
but do not isolate that cause.

The comparison supports testing a separate clarification stage for similar
work. It does not compare every way to reconcile a late answer or show that
an agent should ignore a newly discovered ambiguity.
