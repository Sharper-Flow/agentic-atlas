+++
id = "chien-operator-attention-scheduling"
title = "Scheduling Operator Attention for Multi-Robot Control"
source = "Shih-Yi Chien, Michael Lewis, Siddharth Mehrotra, Nathan Brooks and Katia Sycara, Scheduling Operator Attention for Multi-Robot Control, IROS 2012, pp. 473–479, https://doi.org/10.1109/IROS.2012.6386019"
kind = "research paper"
date = ""
topics = ["human-supervision", "orchestration"]
related = []
+++

# Scheduling Operator Attention for Multi-Robot Control

## Scope and currency

Checked 2026-12-14 against the [authors' paper](https://publications.ri.cmu.edu/storage/publications/pub_files/2012/10/Chien_IROS12_Final_Version.pdf). Revisit for independent replication or a correction. Topics: [Human supervision](../../TOPICS.md#human-supervision), [Orchestration](../../TOPICS.md#orchestration).

## Evidence

### Queue discipline changed missed victims and false positives in opposite directions

Chien et al. (§§II–III) studied 30 university-community participants in a counterbalanced within-person experiment with eight simulated search-and-rescue robots. Each participant used an open queue showing all failures, a first-in-first-out queue showing one failure, and a priority queue showing one failure using shortest estimated repair first. Each condition lasted 15 minutes, and no participant had prior robot-control experience. Shortest-repair order came from a 10-person pretest of repair times. Victim marking was the primary task and robot recovery the secondary task.

The number of victims identified did not differ significantly (p=.896). Open, FIFO and priority conditions respectively averaged 15, 11 and 13 missed victims; all pairwise differences were significant. False positives were 1.13, 2 and 1.2 respectively; FIFO differed significantly from both other conditions, while open and priority did not (§III-A, figures 4–5). A missed victim had appeared in a robot's field of view but was not marked. This controlled comparison supports a trade-off in this simulation, not equality of all performance measures. Small sample, simulated environment and short sessions limit application; artifact availability and independent reproduction are unknown.

### Priority scheduling balanced recovery and victim-marking measures without proving compliance

In the 30-person simulated rescue experiment, Chien et al. (§III-B–D) report mean resolved failures of 17.8, 15.7 and 17 for open, FIFO and priority queues respectively. The open–FIFO difference was significant; priority–FIFO was marginal (p=.057). Accumulated select-to-mark time, an indirect situation-awareness proxy, was 389, 583 and 478 seconds respectively; open differed significantly from FIFO. Overall NASA-TLX workload did not differ, while open was rated more frustrating than the forced queues. The authors describe priority-queue performance as balanced and never poorest across their measures (§IV-A); priority was intermediate on missed victims and select-to-mark time. These outcomes measure different aspects of the combined interface and human performance, not compliance with queue recommendations.

The authors discuss possible compliance and attention-allocation explanations (§IV) but do not report a direct compliance measure. The study cannot establish those explanations or establish an optimal policy outside its simulated task. Artifact status and independent reproduction are unknown.
