# When does another concurrent coding agent stop saving human time?

## Best-supported answer

The threshold for human time per independently accepted change at equal quality
is unknown. Neither [Long et al.](../library/human-supervision/long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks)
nor [Wu et al.](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
measured that outcome. This is not a staffing rule or evidence for a safe
agent count.

## Scope and currency

Checked 2026-12-14. Two coding-agent studies: a short Copilot CLI/Chat
experiment and a survey across varied tools. Revisit after comparable accepted
outcomes, a revised source, or material model or harness changes. Topic:
[Human supervision](../TOPICS.md#human-supervision).

## Sources and comparison

[Long et al. §§6–7, 9](../library/human-supervision/long-parallelpilot.md#bundled-supervision-support-increased-measured-ticket-throughput-in-short-tasks)
observed 16 developers in 20-minute task blocks; throughput rose from 0.272 to
0.445 tickets/minute with bundled planning, logging and dashboard support,
compared with a baseline that also permitted parallel sessions. Mean peak
concurrency rose from 2.31 to 3.25.
The authors checked completions only against recordings and resulting code;
participants were not required to review code or merge, so independent
acceptance and quality are unknown.
The [tracking and intervention ratings](../library/human-supervision/long-parallelpilot.md#tracking-effort-fell-without-a-significant-intervention-success-improvement)
were self-reported: tracking effort fell, while perceived intervention success
did not significantly improve.

[Wu et al. §§3, 4.4, 6](../library/human-supervision/wu-action-approval.md#reported-workload-reduction-coexisted-with-mental-demand)
found 101 of 203 surveyed agent users reported both reduced workload and high
mental demand in at least five of ten activities. This is a study-specific
perception, not measured throughput, time or a concurrency intervention.
The sources examine different populations and outcomes; neither replicates or
contradicts the other on a shared outcome. Their study independence is not
evidence of independent reproduction.

## Interpretation and limits

Higher throughput alongside lower reported tracking effort in the bundled
experiment does not show that higher concurrency caused either change. The
survey adds a caution: perceived workload savings can coexist with demanding
supervision. Neither establishes whether attention, interruptions, trust
calibration, decision fatigue or situational awareness determine a threshold.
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
