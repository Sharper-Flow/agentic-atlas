+++
id = "crandall-cummings-hri-2007"
title = "Developing Performance Metrics for the Supervisory Control of Multiple Robots"
source = "Jacob W. Crandall and M. L. Cummings, Developing Performance Metrics for the Supervisory Control of Multiple Robots, HRI 2007, pp. 33–40, https://doi.org/10.1145/1228716.1228722"
kind = "research paper"
date = "2007-03-10"
topics = ["human-supervision"]
related = ["crandall-cummings-fan-out"]
+++

# Developing Performance Metrics for the Supervisory Control of Multiple Robots

## Scope and currency

Checked 2026-12-14 against the [author's conference manuscript](https://faculty.cs.byu.edu/~crandall/papers/CrandallCummingsHRI2007.pdf). The manuscript has eight PDF pages; its proceedings page range is not stated. Revisit for a source correction or independent replication. Topic: [Human supervision](../../TOPICS.md#human-supervision).

The [journal paper](crandall-cummings-fan-out.md) reports the same simulated robot experiment, not an independent replication. Conference §5.1 gives the objects-collected ANOVA as F=(15,3)=2.737, p=.06 and robot losses as χ²=14.12, df=3, p=.033; journal §V-A gives F(3,15)=24.44, p<.001 and χ²=13.71, df=6, p=.033 respectively. The reason for these differences is unknown.

## Evidence

### Robot waiting grew as team size increased

Crandall and Cummings (§§4–5, Table 1) studied 12 people supervising 2, 4, 6 or 8 simulated robots in an eight-minute maze collection task. Estimated interaction time (IT) was 18.19, 16.86, 15.82 and 15.74 seconds respectively; average wait time (WT) per interaction-neglect cycle was 8.71, 26.88, 45.03 and 67.58 seconds. IT included about 1.7 seconds of estimated switching time. WT was time after goal arrival until service; the authors assigned no wait when an operator returned before arrival (§5.2.1).

The conference paper reports only 17 samples from the 6-robot condition because of technical difficulties (§5.1, footnote 3). The [journal report](crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness) discusses the same experiment and reports a small but statistically significant IT difference across sizes (§V-B), not exact invariance. The documented measurement method supports this descriptive comparison, but the small simulated study does not establish results for real robots or other tasks. Artifact availability and independent reproduction are unknown.
