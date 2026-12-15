+++
id = "parasuraman-manzey-2010-complacency-and-bias"
title = "Complacency and Bias in Human Use of Automation: An Attentional Integration"
source = "Raja Parasuraman and Dietrich H. Manzey, Complacency and Bias in Human Use of Automation: An Attentional Integration, Human Factors 52(3), 381–410 (2010), https://doi.org/10.1177/0018720810376055"
kind = "research paper"
date = ""
topics = ["human-supervision", "verification"]
related = ["bainbridge-1983-ironies-of-automation", "wu-action-approval"]
+++

# Complacency and Bias in Human Use of Automation

## Scope and currency

Checked 2026-12-15. This [integrative review](https://api-depositonce.tu-berlin.de/server/api/core/bitstreams/cafd2873-814b-4c59-bab1-addd42e249d2/content)
analyzes empirical studies and proposes an attention-based account; it does
not recruit a new sample. Studies include laboratory simulations, students,
pilots and controllers. Sample sizes vary and are not established here.
Revisit for later replications and coding-agent-specific evidence. Topics:
[Human supervision](../../TOPICS.md#human-supervision) and
[Verification](../../TOPICS.md#verification).

## Evidence

### Competing manual tasks can reduce detection of automation failure

Parasuraman and Manzey report a study by Parasuraman, Molloy and Singh
(1993): participants tracked and managed fuel manually while monitoring
automated engine gauges. Mean automation-failure detection was 82% with
variable reliability and 33% with constant reliability; a separate
single-task condition had much higher detection (pp. 383–384). These figures
are **second-hand** reports from the 2010 review, not measurements made by
the review. The authors report that the original study did not directly
measure attention or trust (p. 388).

The controlled simulation supports a context-specific comparison, but the
review notes unusually high automation failure rates and artificial tasks
(pp. 384, 386). The sample size, original artifacts and their functional
status are unknown. The review reports that Singh et al. (1997) repeated the
reliability pattern after moving the monitored task to the display center
(p. 384); independence and use of original artifacts are unknown. A separate
study reviewed on p. 383 found no reliable complacency effect in a simpler
single-task setting.

**Applicability — interpretation:** Competing work during parallel coding
agents could reduce attention to failures, but engine-gauge detection is not
code review. The result **extends** [Bainbridge's monitoring argument](bainbridge-1983-ironies-of-automation.md#monitoring-a-reliable-automated-process-can-miss-abnormal-events)
with a simulated comparison rather than reproducing her broader claim.

### Experience and ordinary practice did not eliminate observed complacency

The review reports complacency effects in simulated tasks with pilots and
experienced air traffic controllers, as well as student participants; one
reviewed study found no reduction after up to 60 minutes of task training
(p. 387). This is a synthesis of specific studies, not proof that all
training fails. The review also reports a trend toward improvement with
variable-priority training (p. 387). Study samples, artifact status and
independent reproduction of the training result are unknown.

**Applicability — interpretation:** Experience supervising coding agents
alone should not be assumed to remove monitoring risk; the reviewed
experiments did not test coding-agent supervisors.

### Imperfect decision aids can produce omission and commission errors

The review defines omission as failing to act when an aid misses an alert,
and commission as following an incorrect recommendation (p. 391). Its
abstract reports both kinds of automation bias and states that training or
instructions do not prevent the effect (p. 381). That conclusion summarizes
the reviewed conditions, not a proof that no intervention can work. The
review's source quality is useful for mapping studies and mechanisms, but
the original studies and independent reproduction of each intervention
were not assessed here; artifact status is unknown.

**Applicability — interpretation:** Approving an agent action and noticing
an agent's missing warning are different supervision problems. This
distinction **extends** [Wu et al.'s reported mental demand](wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
with error categories from other tasks; it does not quantify errors in Wu
et al.'s survey.
