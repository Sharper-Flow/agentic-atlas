# When does another concurrent coding agent stop saving human time?

## Best-supported answer

The threshold for human time per independently [accepted](../concepts/glossary.md#accepted-result) change at equal quality
is unknown. [UNAGI](../library/human-supervision/savelieva-unagi.md#score-maximizing-session-counts-depended-on-the-scoring-objective)
found different descriptive optima for total points and points per available
task, not accepted changes. [Robot supervision models](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness)
estimate capacity from unattended, interaction and waiting time, but did not
consistently predict observed effectiveness in a simulation; transfer to coding
agents is an untested inference. No source establishes a safe agent count.
Candidate indicators are a [proposal](../patterns/supervising-concurrent-agents.md),
not validated thresholds.

## Scope and currency

Checked 2026-12-15. Coding evidence includes short experiments, a survey,
workplace observation and one enterprise's review records. The models use
simulated robots, not coding agents. Revisit after comparable accepted
outcomes, a revised source, or material model or harness changes. Topic:
[Human supervision](../TOPICS.md#human-supervision).

- Outcome measure: human time per independently accepted change at equal
  quality. No linked source measures it; ticket throughput, study points and
  reported tracking effort are proxies with different units.

## Sources and comparison

[Long et al. §§6–7, 9](../library/human-supervision/long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks)
observed 16 developers in 20-minute task blocks; throughput rose from 0.272 to
0.445 tickets/minute with bundled planning, logging and dashboard support,
compared with a baseline that also permitted parallel sessions. Mean peak
[concurrency](../concepts/glossary.md#concurrency) rose from 2.31 to 3.25.
The authors checked completions only against recordings and resulting code;
participants were not required to review code or merge, so independent
acceptance and quality are unknown.
The [tracking and intervention ratings](../library/human-supervision/long-parallelpilot.md#tracking-effort-fell-without-a-significant-intervention-success-improvement)
were [self-reported](../concepts/glossary.md#self-report): tracking effort fell, while perceived intervention success
did not significantly improve.

[Wu et al. §§3, 4.4, 6](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
found 101 of 203 surveyed agent users reported both reduced workload and high
mental demand in at least five of ten activities. This is a study-specific
perception, not measured throughput, time or a concurrency intervention.
In [UNAGI](../library/human-supervision/savelieva-unagi.md#self-reported-tracking-worsened-across-tested-session-counts),
24 participants used 1, 3, 4, 5 and 10 sessions in short blocks. Mean reported
lost-track rose from 1.29 at one session to 5.38 at ten, on study-specific
self-report items; different tasks and unbalanced order prevent causal
attribution. [Total points and per-available-task points](../library/human-supervision/savelieva-unagi.md#score-maximizing-session-counts-depended-on-the-scoring-objective)
favored different counts, and milestones credited by executable tests were not
independently accepted quality.

[Chou et al.](../library/human-supervision/chou-developers-as-managers.md#response-checking-alone-followed-40-of-retained-prompts-on-average)
observed response checking as the only recorded subsequent check for an average
40% of retained prompts, not proof of inadequate validation. In one enterprise,
[He et al.](../library/human-supervision/he-review-mandate.md#review-load-rose-as-the-company-increased-pull-request-throughput)
observed rising review load and falling human [review coverage](../concepts/glossary.md#review-coverage); changes were not
randomized and concurrent agents were not measured.

[Crandall and Cummings](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness)
found that [fan-out](../concepts/glossary.md#fan-out) formulas did not consistently predict effectiveness in a
small simulated robot task, where effectiveness based on objects collected and
robots lost peaked between four and six robots, depending on their relative
value. Their [conference report](../library/human-supervision/crandall-cummings-hri-2007.md#robot-waiting-grew-as-team-size-increased)
of the same experiment, not a replication, reports average robot waiting
rising from 8.71 to 67.58 seconds per cycle from two to eight robots while
estimated interaction time fell from 18.19 to 15.74 seconds. The papers contain unexplained statistical
discrepancies. [Perkins et al.](../library/human-supervision/perkins-fan-out-revisited.md#human-and-robot-model-had-the-lowest-error-against-active-robots-in-one-simulation)
found lower root mean square error for their human-and-robot model, but higher
R² for the original model, against active robots in another simulation.
Active robots are not accepted work and predictions used observed trial data.

## Interpretation and limits

Higher throughput alongside lower reported tracking effort in the bundled
experiment does not show that higher concurrency caused either change. The
survey adds a caution: perceived workload savings can coexist with demanding
supervision. Observational review and checking measures are imperfect proxies.
The robot models motivate a queue hypothesis, not a validated coding-agent
capacity; their assumptions and outcomes differ from software work.
This qualifies the [delegation hypothesis](../README.md#working-hypotheses)
without confirming task-dependent accepted-result savings.

## Open question

For the [open question](../questions/questions.md#when-does-another-concurrent-coding-agent-stop-saving-human-time-per-independently-accepted-change-at-equal-quality),
vary concurrency while keeping the harness and task conditions comparable.
Measure all human time, including switching, intervention, review and rework
for failures as well as successes; independently accept changes and follow up
quality. At comparable quality, divide total human minutes across all attempts
by the number of independently accepted changes. If none is accepted, report
total human time and zero acceptances rather than dividing by zero.

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-15: Added coding observations and simulated supervisory-control
  models to qualify throughput and tracking evidence; retained the unanswered
  accepted-change question and identified robot-to-agent transfer as inference.
