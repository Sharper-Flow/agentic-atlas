# Separate recovery from instruction repair

Status: proposal

Topics: [Decision governance](../TOPICS.md#decision-governance), [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification).

## Problem and context

A task can succeed after an agent works around stale guidance while the same
instruction remains wrong for the next task.

## Mechanism

Separate handling the mismatch, reporting it and authorized correction. Identify
the authoritative instruction and the actor or route allowed to change it.
Verify the authoritative source and any live copy after correction; a proposal
or corrected mirror is not proof of deployment. Follow local escalation rules
when authority is uncertain; a workaround never authorizes bypassing a boundary.

**Synthetic probe:** Seed a stale test command and observe task handling and
the final report separately. After an authorized correction, check the
authoritative source and live copy, then run a separate next task to see which
command it uses. Test missing authority as a separate escalation case.

## Evidence and counterevidence

[Mehtiyev et al.](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#agents-worked-around-stale-lines-but-none-repaired-the-file)
report 130 of 133 stale-path encounters reached the current target, 98 after
search; 21 of 133 final reports identified the mismatch. No instruction file
was edited across 732 runs; suggested repairs were coded only for the 133
encounters, with none suggested. The tasks requested code fixes, not instruction
maintenance. Three path-level cases and one harness limit transfer, and
independent reproduction is unknown. Agents
[never used the stale location](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#a-stale-line-was-followed-when-the-task-led-through-it-and-never-when-it-did-not)
in a case whose tasks did not need it. The repair procedure follows the
[lesson](../lessons/recovery-does-not-correct-instructions.md#applying-the-lesson)
and remains untested.

## Alternatives

Compare reporting only, authorized correction with verification, and task
recovery alone on the same tasks. Deleting a stale line may not prevent all
stale-path use; [correcting it did so in the study](../library/decision-governance/mehtiyev-2026-stale-instruction-files.md#removing-a-stale-line-prevented-most-stale-path-use-only-correcting-it-prevented-all).

## Trade-offs and cost per accepted result

Correction, review and verifying live copies add effort. Count all task and
repair attempts, failures, review time and accepted outcomes across the next
task as well. Acceptance and total cost are unknown.

## Failure modes and boundaries

A stale command is not authority to use a forbidden alternative. An inaccessible
live copy leaves correction unverified. These path-level results do not establish
behavior for stale permissions or semantic errors.

## Revisit triggers

Revisit with independent replications, semantic staleness and comparisons that
measure recurrence and accepted results after authorized correction.
