# Task recovery does not correct stale instructions

Topics: [Decision governance](../TOPICS.md#decision-governance), [Context](../TOPICS.md#context)

## Insight and context

An agent can finish a task after finding an instruction mismatch while leaving
the instruction stale for the next task. Treat handling the mismatch, reporting
it and verifying correction at the authoritative source as separate outcomes.
This is a practical caution, not a universal authority or approval policy.

## Observations and explanation

An [Advance research note](../library/advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success)
summarizes a preprint through a tool summary. In the reported stale conditions,
agents used the stale test command in 78 of 80 runs and the stale procedure in
55 of 80, but used the stale code location in 0 of 84. Agents searched to
recover in 130 of 133 encounters; 21 of 133 final reports mentioned the
mismatch. None of 732 runs edited the instruction file or proposed a fix.
Task success was essentially unchanged across stale, corrected and removed
conditions (p = 1.0); that result does not establish equivalence.

The [Advance foundation example](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror)
documents a mirror that marked an earlier experiment clearance superseded, a
proposal for replacement lines, and a resume record warning that live
instructions still retained the older permission. The proposal named the
settings owner as the actor needed to change the settings. This is a documented
design conflict, not a measured recovery incident or proof of live correction.

## Applying the lesson

When an instruction conflicts with observed conditions, identify the mismatch
and its authority before choosing a response. A low-stakes discovery workaround
may let a task continue where the applicable rules allow it; finding another
route does not grant permission to bypass a restriction. If permission or
authority is uncertain, use the applicable escalation route instead.

Report the mismatch and the action taken separately from the task result.
Identify the authoritative source and the actor or route able to correct it
under the rules of that setting. A proposed edit, a corrected mirror or a
successful task is not verification: check the authoritative source after an
authorized correction, or report that correction remains unverified. This
follow-up has a cost; use a proportionate route for low-impact mismatches
without treating that choice as permission to ignore a safety boundary.

## Evidence and confidence

The [staleness result](../library/advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success)
is secondhand: Advance read the study as a tool summary. The study covered 22
tasks, three stale cases and two same-vendor models; its authors noted
confounding and small seeded bugs. Semantic staleness was not tested. Artifact
functionality and independent reproduction are unknown. The contrary code
location result limits any claim that agents always follow stale instructions.
Applicability to consequential permissions and other systems is unknown.

The [foundation records](../experiences/advance-foundation.md#uncertainty-and-follow-up)
are contemporaneous design records, not evidence of adoption or effectiveness.
The live correction and operational outcome are unknown. Together, the sources
support a scoped caution and a proposed practice, not evidence that the
practice prevents recurrence.

## Related research and revision

This extends [recovery after refusal](recover-after-refusal.md#applying-the-lesson):
restoring an ordinary operation and correcting a stale instruction are distinct
checks. Revisit with primary study methods, independent replications, or
settings history and observed outcomes for the foundation example.
