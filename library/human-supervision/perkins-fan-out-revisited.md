+++
id = "perkins-fan-out-revisited"
title = "Fan-Out Revisited: The Impact of the Human Element on Scalability of Human Multi-Robot Teams"
source = "Lawrence Dale Perkins, Matthew Johnson, Hakki Erhan Sevil and Michael A. Goodrich, Fan-Out Revisited: The Impact of the Human Element on Scalability of Human Multi-Robot Teams, ICRA 2025, pp. 4280–4286, https://doi.org/10.1109/ICRA55743.2025.11128358"
kind = "research paper"
date = ""
topics = ["human-supervision"]
related = ["crandall-cummings-fan-out"]
+++

# Fan-Out Revisited: The Impact of the Human Element on Scalability of Human Multi-Robot Teams

## Scope and currency

Checked 2026-12-14 against the [authors' paper](https://faculty.cs.byu.edu/~mike/mikeg/papers/Fan-Out_Revisited_The_Impact_of_the_Human_Element_on_Scalability_of_Human_Multi-Robot_Teams.pdf). Revisit for independent replication or a corrected paper. Topic: [Human supervision](../../TOPICS.md#human-supervision).

## Evidence

### Separating robot capability from human return time changes the model

Perkins et al. (§§II–III, equations 1–8) distinguish robot self-sufficient time RST from human estimation time HET, operationalized as time between interactions. Interaction time is IT; neglect time NT is the time a robot can be ignored before its performance falls below a threshold, though studies often measure it as time between interactions. The original model is FO = NT/IT + 1; the wait model adds queue wait WT_Q and situation-awareness wait WT_SA: FO = NT/(IT + WT_Q + WT_SA) + 1. Interaction wait is already part of IT.

The proposed reframing gives robot wait RWT = HET − RST when HET > RST, and human wait HWT = RST − HET when RST > HET. It substitutes RST for NT in the original model: potential fan-out PFO = RST/IT + 1; it approximates the wait model as RST/(IT + RWT) + 1. The proposed actual fan-out is AFO = RST/(IT + |HET − RST|) + 1. HET reflects return timing, not necessarily estimation alone (§VI). These are model definitions and predictions, not a measured universal ceiling.

This model **extends** [Crandall and Cummings' fan-out prediction comparison](crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness) (§III) by representing early and late return separately. The two studies used different simulated tasks and definitions of fan-out; this is not independent reproduction.

### Human-and-robot model had the lowest error against active robots in one simulation

In the [paper](https://faculty.cs.byu.edu/~mike/mikeg/papers/Fan-Out_Revisited_The_Impact_of_the_Human_Element_on_Scalability_of_Human_Multi-Robot_Teams.pdf) §§IV–V and Table II, 20 adults completed six escape-room simulation trials with 4, 6 or 8 homogeneous robots and high or low self-sufficient time. High time always preceded low time, so trial order and condition are confounded. Average robots active was 2.46. Across trials the reported root mean square errors against average active robots were 4.22 for the original model, 1.44 for the wait model and 0.45 for the human-and-robot model. Linear-regression R² against active robots was instead highest for the original model: 0.78, 0.49 and 0.56 respectively. The authors say figure 6 shows the original model missing important nuances despite that correlation, and use error to compare accuracy (§V). No significance test of the error differences is reported. No participant kept eight robots active. Active robots are a proxy, not puzzle completion or independently accepted quality.

The authors derived HET from interaction intervals after direct participant estimates proved unreliable. Predictions use observed interaction data from the evaluated trials, so the comparison does not establish prospective performance. The small study, passive robots, constrained visibility and artificial nonoverlap of interaction and self-sufficiency limit applicability (§VI). The paper links its code and data at [the authors' repository](https://git.ihmc.us/dperkins/human-multirobot-teaming); accessibility and functionality were not checked, and independent reproduction is unknown.
