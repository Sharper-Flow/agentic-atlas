# Supervising concurrent agents

Status: proposal

## Problem and context

One person may supervise several coding agents whose requests, results and
reviews compete for attention. The [accepted-change cost](../syntheses/human-supervision.md)
and a safe agent count are unknown.

## Mechanism

Treat the supervisor as a queue server as a modeling proposal, not an
established model of coding work. A wait-adjusted robot formula estimates
[fan-out](../concepts/glossary.md#fan-out) as NT/(IT + WT) + 1: [neglect time](../concepts/glossary.md#neglect-time) NT, interaction time IT, and waiting
time WT from the supervisor's queue and lost situation awareness. In a
simulated robot task,
[Crandall and Cummings](../library/human-supervision/crandall-cummings-fan-out.md#fan-out-formulas-did-not-consistently-predict-observed-effectiveness)
found this estimate relatively consistent but below the observed four-to-six
robot range of highest effectiveness; no evaluated method predicted that range
consistently. [Perkins et al.](../library/human-supervision/perkins-fan-out-revisited.md#separating-robot-capability-from-human-return-time-changes-the-model)
separate a robot's self-sufficient time from the human's return time; their
model had the [lowest root mean square error but not the highest R²](../library/human-supervision/perkins-fan-out-revisited.md#human-and-robot-model-had-the-lowest-error-against-active-robots-in-one-simulation),
using observed trial data rather than prospective prediction. Transfer from
robots to coding agents is inference; measure the terms rather than assuming
either formula predicts capacity.

Candidate indicators, not validated thresholds:

- Agent wait for input growing faster than service time: motivated by
  [robot waiting](../library/human-supervision/crandall-cummings-hri-2007.md#robot-waiting-grew-as-team-size-increased).
- Self-reported losing track: motivated by [UNAGI](../library/human-supervision/savelieva-unagi.md#self-reported-tracking-worsened-across-tested-session-counts),
  whose session counts were confounded with tasks and order.
- Share of prompts followed only by a response check: [Chou et al.](../library/human-supervision/chou-developers-as-managers.md#response-checking-alone-followed-40-of-retained-prompts-on-average)
  could not observe later checks or establish correctness.
- Review latency and silent approvals: [He et al.](../library/human-supervision/he-review-mandate.md#commented-human-review-declined-while-silent-approvals-per-reviewer-rose)
  report that the median reviewer's silent approvals roughly doubled, while [latency](../library/human-supervision/he-review-mandate.md#ai-labeled-pull-requests-had-longer-review-and-cycle-times)
  is correlational; neither proves poor review.
- Interruption resumption cost: [Bailey and Iqbal](../library/human-supervision/bailey-iqbal-interruption-timing.md#lower-workload-boundaries-reduced-resumption-lag-in-three-prescribed-tasks)
  measured lag to first action, not task completion.

## Evidence and counterevidence

Propose assigning people framing, evaluation where AI is unreliable and final
selection; no cited study tests this allocation. The
[2024 meta-analysis](../library/human-supervision/vaccaro-human-ai-combinations.md#combinations-beat-humans-alone-but-not-the-better-standalone-performer-on-average)
reports negative average [synergy](../concepts/glossary.md#augmentation-and-synergy) against the better standalone performer, and
[better synergy](../library/human-supervision/vaccaro-human-ai-combinations.md#task-and-standalone-performance-were-associated-with-different-synergy)
where humans outperformed AI alone, an observational association.
[Dell'Acqua et al.](../library/human-supervision/dellacqua-jagged-frontier.md#a-different-preselected-task-showed-lower-correctness-despite-more-persuasive-output)
found poorer assisted correctness on one difficult task. See the
[judgment synthesis](../syntheses/human-judgment-with-agents.md) for the
comparison and its gaps.

For risky items, propose asking for an initial human judgment before showing
the output. [Buçinca et al.](../library/human-supervision/bucinca-cognitive-forcing.md#forcing-conditions-reduced-agreement-with-wrong-suggestions-but-did-not-restore-unaided-accuracy)
found less agreement with wrong suggestions across forcing conditions as a
group, not an isolated effect of this particular intervention. Accuracy on
those items stayed below unaided accuracy, and overall performance did not
significantly improve.

Propose batching nonurgent interruptions at task boundaries. The
[boundary experiment](../library/human-supervision/bailey-iqbal-interruption-timing.md#lower-workload-boundaries-reduced-resumption-lag-in-three-prescribed-tasks)
supports shorter lag in prescribed tasks, not delaying urgent requests;
[no interruption](../library/human-supervision/bailey-iqbal-interruption-timing.md#no-interruption-produced-the-lowest-annoyance-and-highest-perceived-respect)
had lower annoyance than any interrupted condition.

Consider shortest-job ordering only with its measured trade-offs. In a
simulated search-and-rescue task with eight robots,
[Chien et al.](../library/human-supervision/chien-operator-attention-scheduling.md#queue-discipline-changed-missed-victims-and-false-positives-in-opposite-directions)
found a shortest-estimated-repair queue had more missed victims than FIFO but
fewer false positives;
identified victims did not differ significantly. The
[recovery and workload measures](../library/human-supervision/chien-operator-attention-scheduling.md#priority-scheduling-balanced-recovery-and-victim-marking-measures-without-proving-compliance)
also differed by measure, with no direct compliance measurement. Robot-to-agent
transfer is inference.

## Alternatives

Use fewer [concurrent](../concepts/glossary.md#concurrency) agents, a visible open queue, FIFO, or immediate service
for urgent requests. Compare on the same tasks and quality standard; no cited
study establishes a general winner for coding agents.

## Trade-offs and cost per accepted result

Waiting, batching and independent review consume time and may prevent or delay
errors. Cost per independently [accepted result](../concepts/glossary.md#accepted-result) is unknown: attempts, failures,
review effort and acceptance are not measured together. Do not treat a
milestone or merge as independently accepted quality.

## Failure modes and boundaries

Queues may hide urgent work; silent approval need not mean poor review, and
response checking need not mean no validation. Human judgment can itself be
wrong. These signals prompt investigation, not a capacity threshold.

## Revisit triggers

Matched coding-agent experiments measuring all human time, independently
accepted outcomes and quality; changed agent autonomy, task risk or
interruption handling; and direct evidence on expert judgment of agent output.
