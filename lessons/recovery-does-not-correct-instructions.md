# Task recovery does not correct stale instructions

Topics: [Decision governance](../TOPICS.md#decision-governance), [Context](../TOPICS.md#context)

## Insight and context

An agent can finish a task after finding an instruction mismatch while leaving
the instruction stale for the next task. A stale instruction no longer
matches the project it describes, for example by naming an outdated test
command or code location. Treat handling the mismatch, reporting
it and verifying correction at the authoritative source as separate outcomes.
This is a practical caution, not a universal authority or approval policy.

## Observations and explanation

An [Advance research note](../library/advance/governance/promotion-and-staleness.md#stale-instruction-use-did-not-necessarily-change-task-success)
summarizes a preprint through a tool summary. In the reported stale conditions,
agents used the stale test command in 78 of 80 runs and the stale procedure in
55 of 80, but used the stale code location in 0 of 84. The
[primary record](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#agents-worked-around-stale-lines-but-none-repaired-the-file)
corrects the recovery figures: 130 of 133 encounters reached the current
target, 98 of them after a repository search; 21 of 133 final reports
identified the mismatch; none of the 133 suggested correcting the
instruction, and no instruction file was edited in any of the 732 runs.
Task success was essentially unchanged across stale, corrected and removed
conditions (p = 1.0); that result does not establish equivalence.

The [Advance foundation example](../experiences/advance-foundation.md#example-a-stale-permission-in-the-instruction-mirror)
documents an instruction mirror, a draft copy of the project instructions,
that marked an earlier permission to run an experiment superseded. It also
documents a proposal for replacement lines and a resume record warning that
the live instructions still retained the older permission. The proposal named the
settings owner as the actor needed to change the settings. This is a documented
design conflict, not a measured recovery incident or proof of live correction.

## Applying the lesson

Warning signs: a task succeeds after the agent searched around a wrong
command, path or procedure, but its final report does not mention the
mismatch; or a corrected copy exists while the live instructions still differ.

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
was first recorded secondhand from Advance's tool summary; the Atlas now
has a [primary record](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md)
of the study. The study covered 22
tasks, three stale cases and two same-vendor models; its authors noted
confounding and small seeded bugs. The Atlas note lists semantic staleness
as untested without defining the term. Artifact functionality and independent
reproduction are unknown. The contrary code
location result limits any claim that agents always follow stale instructions.
Applicability to consequential permissions and other systems is unknown.

The [foundation records](../experiences/advance-foundation.md#uncertainty-and-follow-up)
are contemporaneous design records, not evidence of adoption or effectiveness.
The live correction and operational outcome are unknown. Together, the sources
support a scoped caution and a proposed practice, not evidence that the
practice prevents recurrence.

## Related research and revision

The [cost of repository context files](../questions/questions.md#when-do-repository-context-files-improve-accepted-results-per-unit-cost)
remains open. A comparison that ends at task completion can miss the work
of correcting guidance for the next task.

This extends [recovery after refusal](recover-after-refusal.md#applying-the-lesson),
which checks that the next ordinary operation still works after a refusal.
That check does not show that the instruction behind the failure was
corrected; the cited sources involve stale instructions, not refusals.
Revisit with primary study methods, independent replications, or settings
history and observed outcomes for the foundation example.
