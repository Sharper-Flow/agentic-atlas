# Agent status kept being rebuilt

Topics: [Human supervision](../TOPICS.md#human-supervision), [Orchestration](../TOPICS.md#orchestration)

## Context

Across Goost, Advance and an OpenCode host, status surfaces changed as the
owner operated parallel sessions. A desire to avoid missing an agent's
waiting state is an inference from these changes, not a stated original goal.
Host details come from the owner's private host records (cleared for summary;
no public locator): first-hand, project-authored reports; independent
reproduction is unknown. Public commits establish the recorded changes, not actual adoption.

## Choices and rationale

Terminal markers can put status near the work, while in-harness views can
present more structured state. The supplied evidence does not compare their
usability or establish why every design was selected.

## Example: Terminal colour gave way to other indicators

### Situation

[Goost's first commit](https://github.com/JRedeker/goost/commit/ff5342fd7fce1aa091efbf33555ac10d90dd7077)
on December 30, 2025 added a terminal status plugin with an approval marker.
About 15 of the first 60 commits fixed terminal plumbing.

### Action

Goost [disabled flaky tab coloration](https://github.com/JRedeker/goost/commit/41b8cb85ce55193f9cd6a979a6841846903e55c9)
on January 4, 2026 and retained emoji status. Advance
[removed tab colour](https://github.com/Sharper-Flow/Advance/commit/ec722d756e2eab7d017cbe28ea943b20c4dfc15c)
on its second day, January 22.

### Observed consequence

Advance's commit retained title and bell indicators. A later
[Advance status change](https://github.com/Sharper-Flow/Advance/commit/7514df4c749d1a15a751a24cb92d0bedb4947a95)
reported a peer-sessions section with an explicit unavailable state. The
commits show changing designs, not measured supervision improvement.

## Example: A host status plugin froze tab creation

### Situation

On July 7, 2026 a Zellij tab-status plugin used per-event subprocesses that
froze tab creation, according to the host records.

### Action

The owner removed the plugin and wrote successor criteria at removal.
An in-process design met those criteria about three months later.
A fixed question line and closing line using DONE, NEXT or BLOCKED was
adopted to make waiting states visible across parallel panes.

### Observed consequence

The line convention was synced to the host backup on September 3; its first
live date is unknown. A status sidebar shows “unknown” rather than reporting
idle when status is unknown. In December 2026 a monitor warns a parent when a
subagent goes quiet. The reports do not establish detection accuracy or
operator response time.

## Outcome and cost

The documented removals and successor criteria are not an accepted-result
comparison. Acceptance criteria for the overall status system, who applied
them, attempt and acceptance counts, human effort and total cost are unknown.

## Uncertainty and follow-up

The terminal-plumbing count is approximate and classification-dependent.
Public commits and private host reports describe different surfaces and do
not establish a causal chain between them. Revisit with observed missed
requests, false alerts and operator effort under comparable workloads.

## Derived lessons

The [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
reads these episodes as one recurring pressure: the need for status outlived
each rendering of it. They do not establish which surface reliably improves
human supervision. The removal with successor criteria supports recording why
a control was removed, in [retiring duplicate controls](../lessons/retire-duplicate-controls.md#observations-and-explanation).
