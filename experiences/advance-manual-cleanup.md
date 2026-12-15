# Advance manual cleanup and inactive work

Topics: [Information organization](../TOPICS.md#information-organization), [Decision governance](../TOPICS.md#decision-governance)

## Context

The [August 5, 2026 workflow hibernation summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-08-05-decideWorkflowHibernation/executive-summary.md#L3-L46) describes a decision about inactive [Advance](../concepts/glossary.md#goost-advance-and-concord) work. Advance kept a long-running background process alive for each work item until the item was properly finished. Ordinary work stayed tidy only because a person periodically noticed and cleaned it up; 40 Epics remained open because no closing step existed. The environment and cleanup effort are unknown.

## Choices and rationale

An earlier version of the decision chose not to build hibernation because measured growth looked small. Those measurements were taken immediately after a manual cleanup pass. The summary does not say who found that confound. Once it was found, the team reversed the decision without relying on new measurements and chose to build the ability to park inactive work, [recommending Epics as the first phase](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-08-05-decideWorkflowHibernation/executive-summary.md#L81-L83). The summary also rejects its earlier remedy, asking people to close their work items, because that repeated human effort was the problem described. No pre-cleanup snapshot exists, so the normal growth rate is unknown.

## Example: a tidy view depended on repeated human cleanup

### Situation

The [hibernation summary](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-08-05-decideWorkflowHibernation/executive-summary.md#L11-L33) reports that periodic human cleanup kept ordinary work tidy while 40 open Epics lacked a closing step. The measurements behind the first decision not to build were taken immediately after a manual cleanup pass.

### Action

The summary reports that the measurements described the tidied system rather than its normal state. The team then reversed the decision, chose to build parking for inactive work, and [amended an acceptance criterion](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-08-05-decideWorkflowHibernation/executive-summary.md#L39-L43) that had stated the invalid measurements as fact.

### Observed consequence

The reversal came from identifying the confound, not from new measurements. The summary records a decision; nothing shipped from that change. Without a pre-cleanup snapshot or a known normal growth rate, the reported growth cannot quantify the burden that parking would avoid.

## Outcome and cost

The recorded outcome is a decision to build parking for inactive work, with the build sequenced as separate work. Implementation, acceptance criteria for the build, who applied them, attempts, accepted results, human effort and total cost are unknown; no cost per accepted result can be calculated.

## Uncertainty and follow-up

The earlier [investment governance problem statement](https://github.com/Sharper-Flow/Advance/blob/c10573e6d3ad771159ea1872f5b477f3c06934a2/.adv/archive/2026-05-07-retireinvestmentgovernancedead/problem-statement.md#L3-L31) reports no judgment calls surfaced in 14 archives, including archives with absent or empty fields. It describes an advisory hard-stop overlapping retry and user-value pause, and proposes retirement only after checking surviving capabilities. That low count informed a different proposed response from the hibernation decision; the cases concern different mechanisms and are not a direct contradiction.

These project-authored documents report local observations and rationale, not independent evaluations. Independent reproduction is unknown. The linked sources were checked on December 15, 2026 UTC. Revisit with pre-cleanup snapshots, longitudinal rates, implementation evidence or independently reproduced observations. Whether the hibernation build or the Epic closing step later shipped is unknown.

## Derived lessons

The post-cleanup measurement supports [counting the human work behind a tidy result](../lessons/count-operator-work.md#observations-and-explanation); the normal growth rate and cleanup effort remain unknown. The separate governance assessment supports [tracing surviving protections before retiring controls](../lessons/retire-duplicate-controls.md#observations-and-explanation), not treating low observed use as proof of redundancy.
