+++
id = "bailey-iqbal-interruption-timing"
title = "Leveraging Changes in Mental Workload during Task Execution to Mitigate Effects of Interruption"
source = "Brian P. Bailey and Shamsi T. Iqbal, Leveraging Changes in Mental Workload during Task Execution to Mitigate Effects of Interruption, University of Illinois technical report UIUCDCS-R-2005-2623, August 2005, 47 pages, https://orchid.cs.illinois.edu/publications/UIUCDCS-R-2005-2623.pdf"
kind = "technical report"
date = ""
topics = ["human-supervision", "state-concurrency-and-recovery"]
related = []
+++

# Leveraging Changes in Mental Workload during Task Execution to Mitigate Effects of Interruption

## Scope and currency

Checked 2026-12-14 against the [technical report](https://orchid.cs.illinois.edu/publications/UIUCDCS-R-2005-2623.pdf), particularly study 3 (§§6–8). Revisit for independent reproduction or corrected reporting. Topics: [Human supervision](../../TOPICS.md#human-supervision), [State, concurrency and recovery](../../TOPICS.md#state-concurrency-and-recovery).

## Evidence

### Lower-workload boundaries reduced resumption lag in three prescribed tasks

Bailey and Iqbal (§§6–7) report a repeated-measures study with 12 participants performing route planning, document editing and email classification. An experimenter delivered a modal news-reading interruption at a previously identified low-workload boundary (Best), high-workload boundary (Worst), or randomly; a no-interruption condition was also included. The boundaries came from earlier workload-aligned task models, not real-time workload measurement in study 3.

Mean resumption lag was 2.06 seconds at Best, 6.69 at Worst and 5.66 at Random; Best differed significantly from both, while Worst showed no measurable improvement over Random (§§7.2, 8). Lag ran from closing the interruption to the first goal-directed mouse or keyboard action (§6.6), not verified task completion. The small, prescribed-task study documents its comparison but does not establish automatic boundary detection, performance on open-ended work or an optimal delay for urgent interruptions. Artifact availability and independent replication are unknown.

### No interruption produced the lowest annoyance and highest perceived respect

In Bailey and Iqbal's 12-person interruption study, participants rated annoyance and the interrupting system's respect for the primary task on continuous least-to-most scales, plotted from 0 to 5 (§6.6, figures 15–16). No interruption had mean annoyance 1.26 and perceived respect 4.02. Best, Worst and Random interruptions had annoyance 1.69, 2.07 and 2.35 and respect 3.02, 1.85 and 2.17 respectively (§§7.3–7.4). No interruption differed from each interrupted condition. Best versus Worst and Random annoyance comparisons were reported at p<.079 and p<.052, and Best versus Random respect at p<.086; these do not establish conventional p<.05 differences. Ratings are subjective and the experiment used prescribed tasks and a modal interruption; independent reproduction and artifact status are unknown.
