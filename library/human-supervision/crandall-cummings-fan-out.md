+++
id = "crandall-cummings-fan-out"
title = "Identifying Predictive Metrics for Supervisory Control of Multiple Robots"
source = "Jacob W. Crandall and M. L. Cummings, Identifying Predictive Metrics for Supervisory Control of Multiple Robots, IEEE Transactions on Robotics 23(5):942–951, October 2007, https://doi.org/10.1109/TRO.2007.907480"
kind = "research paper"
date = ""
topics = ["human-supervision"]
related = ["perkins-fan-out-revisited", "crandall-cummings-hri-2007"]
+++

# Identifying Predictive Metrics for Supervisory Control of Multiple Robots

## Scope and currency

Checked 2026-12-14 against the [author's journal manuscript](https://faculty.cs.byu.edu/~crandall/papers/CrandallCummingsTRO2007_Final.pdf). The experiment used simulated homogeneous robots in an eight-minute maze collection task; revisit if an independent replication or source correction appears. Topic: [Human supervision](../../TOPICS.md#human-supervision).

The [HRI 2007 paper](crandall-cummings-hri-2007.md) reports the same experiment, not an independent replication. Its §5.1 reports the objects-collected ANOVA as F=(15,3)=2.737, p=.06, whereas the journal §V-A reports F(3,15)=24.44, p<.001. For robot losses the conference reports χ²=14.12, df=3, p=.033, and the journal reports χ²=13.71, df=6, p=.033. The reason for these differences is unknown.

## Evidence

### Fan-out formulas did not consistently predict observed effectiveness

Crandall and Cummings report that 12 participants controlled teams of 2, 4, 6 and 8 simulated robots in counterbalanced sessions. More robots collected more objects up to a plateau, but larger teams also lost more robots; the authors locate the highest effectiveness between four and six robots, depending on the relative value of objects and robots (§§IV–V). This is a task-dependent effectiveness estimate, not a universal capacity.

The classic fan-out (FO) prediction is FO = NT / IT + 1; the wait-adjusted prediction is FO = NT / (IT + WT) + 1, with WT = WT_Q + WT_SA (journal §VI-A, equations 4–5; [HRI 2007 paper](https://faculty.cs.byu.edu/~crandall/papers/CrandallCummingsHRI2007.pdf) §5.2.2, equation 5). IT is interaction time, NT is neglect time, WT_Q is queue wait and WT_SA is wait caused by loss of situation awareness. In the study NT ended at the earlier of renewed interaction or arrival at the goal (§V-B), so it is not necessarily inherent robot capability.

None of four evaluated methods consistently predicted the observed four-to-six range (§VI-A). An average-active-robots method and the classic estimate both rose with the measured team size, although each gave a plausible estimate from the larger measured teams. Wait adjustment was relatively consistent but too low. A performance-based method predicted three robots from 2-, 4- and 8-robot measurements, and five from six. Methods and comparisons are documented but the small simulated study limits source strength for other tasks. The authors expressly say the results do not generalize to real robots (§IV-C). Artifact availability and independent reproduction are unknown.

For the shared study's estimated waiting and interaction times, see the [conference report's Table 1](crandall-cummings-hri-2007.md#robot-waiting-grew-as-team-size-increased).
