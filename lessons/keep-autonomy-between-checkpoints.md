# Name the operator's checkpoints and let agents work between them

Topics: [Human supervision](../TOPICS.md#human-supervision), [Decision governance](../TOPICS.md#decision-governance)

## Insight and context

Approval failed in both directions across these harnesses. Removing the last
human confirmation let work proceed without a final check of its success
criteria. Requiring another session's approval for every item kept an item's
agent from finishing its own work, and a coordinator could spend an operator
decision on a question its own investigation should settle. A named set of
operator checkpoints, with agents free to work between them, is meant to
address both. The cases bound the two failures; they do
not measure where the boundary should sit.

## Observations and explanation

- **Goost removed a checkpoint and restored it.** A December 30, 2025 change
  treated invoking apply as approval of the generated contract. A January 14
  proposal described apply instructions that lost final criteria
  confirmation, and a later change restored a user confirmation question
  ([Goost confirmation](../experiences/goost-loop-guard.md#example-strict-apply-instructions-lost-human-confirmation)).
  Whether the revision reduced friction in use is not established.
- **Concord removed per-item coordinator approval and named reserved classes.**
  CD-0129 states that a coordinator can spend an operator decision on a
  question its own investigation should settle. An October 19, 2026 change
  made the coordinating role optional, and CD-0243 defined six classes the
  operator keeps: product direction, UI/UX, production application data,
  security, increased spending and legal obligations
  ([approval boundary](../experiences/concord-approval-boundary.md#example-investigation-and-coordination-do-not-substitute-for-approval)).
  The change reports describe rules, not measured decision quality.
- **A host session tightened its boundary.** The owner's private host records
  report that a request to fix something was treated as approval to write
  code, and that agents merged on their own. The owner added stricter rules
  for that one session and relaxed the merge rule a day later
  ([session boundary](../experiences/concord-approval-boundary.md#example-a-host-imposed-a-narrower-session-specific-boundary)).
  This is a session-specific counter-move without a public locator.

The proposed mechanism: a checkpoint protects intent only if the agent knows
where it is. A request to investigate or fix is not approval at a checkpoint,
and an approval nobody needed costs attention.

## Applying the lesson

- Write down which transitions need the operator, such as merging, spending
  or touching production data, and let agents search, edit and test freely
  within the approved scope.
- Treat a request to look into or fix something as permission for the work it
  names, not for later checkpoints such as merge.
- Remove approvals that only repeat another agent's judgment, but keep the
  final confirmation of success criteria.
- Expect familiar approvals to be skimmed. A short list does not guarantee
  careful review; present each checkpoint with the change and its evidence.

The lesson may not apply where every action is irreversible or costly, or
where agents cannot reliably tell which class a decision falls in.

## Evidence and confidence

Confidence is moderate for the two failure modes and low for any particular
boundary. The evidence is project commits, decision records and a cleared
private summary; independent reproduction, acceptance counts and operator
time are unknown.

## Related research and revision

Bravo-Lillo et al. found that repeated dialogs reduced responses to a changed
instruction ([habituation](../library/human-supervision/bravo-lillo-2014-pop-up-fatigue.md#repeated-control-dialogs-reduced-responses-to-a-changed-instruction)),
which supports cutting approvals that carry no information. Yan found that
fewer runtime prompts did not reliably reduce total intervention time and
that user-authored policies blocked less simulated overreach
([intervention time](../library/human-supervision/yan-2026-permission-policies.md#fewer-prompts-did-not-reliably-reduce-total-intervention-time),
[overreach](../library/human-supervision/yan-2026-permission-policies.md#user-authored-policies-blocked-less-simulated-overreach)).
Parasuraman and Manzey report that experience did not remove complacency
([experience](../library/human-supervision/parasuraman-manzey-2010-complacency-and-bias.md#experience-and-ordinary-practice-did-not-eliminate-observed-complacency)).
None of these studies tests coding-agent approval classes; see the open
[approval question](../questions/questions.md#does-narrowing-operator-approval-to-a-few-classes-preserve-oversight-quality-or-does-familiarity-erode-it).
Observed decisions under the reserved classes, including missed or
unnecessary approvals, would revise this lesson.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from approving everything, without
losing the checkpoint.
