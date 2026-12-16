# Proving the document instead of the behaviour

Topics: [Verification](../TOPICS.md#verification), [Decision governance](../TOPICS.md#decision-governance)

## Temptation and mechanism

Checking a document is cheap and deterministic. A gate can confirm that a
requirement is cited, that a decision's hash is unchanged or that a plugin is
registered, and the result looks like proof.

The proposed mechanism is substitution: the document check answers whether the
text or configuration is in place, and readers take that as an answer about
what the system does. The check then costs upkeep whenever the text moves,
while saying nothing about whether the behaviour exists or is live.

## Cases and evidence

- **Advance: a citation gate and documentation-content tests.** On August 5,
  2026 Advance [deleted 67 test and documentation-infrastructure files](https://github.com/Sharper-Flow/Advance/commit/83dae423bee9a72f174ab25b4d2ad3c7f0927f86),
  including a gate requiring code citations for every specification
  requirement. The author described the content assertions as enforcing prose
  consistency, not runtime correctness, and as requiring changes across
  multiple surfaces ([mechanism culls](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled)).
  The commit reports 7,703 behavioural tests passing; that does not establish
  equivalent protection against lost instructions or requirements.
- **Concord: per-decision coverage records.** [CD-0249](https://github.com/Sharper-Flow/concord/blob/4c2fd90bd35de14dc169b5aa6170df5ad7c8afad/.concord/law/decisions/CD-0249-decisions-carry-no-coverage-records.md#L37-L59)
  retired per-law coverage records and kept tests named in decisions and
  reachability rules. Its stated reason: "A hash proves a document is
  unchanged; it does not prove the implementation meets the document"
  ([subtraction wave](../experiences/concord-subtraction-wave.md#example-planning-copies-and-per-decision-proof-ledgers-retire)).
  This is the decision author's reasoning, not a measured harm.
- **Host layer: present, registered or cited, but not in effect.** The owner's
  private host records report a plugin on disk that configuration never
  loaded, instruction files citing an enforcement plugin that did not exist
  ([installed plugin](../experiences/host-unverified-effects.md#example-an-installed-plugin-and-an-imagined-enforcer-did-nothing)),
  and a check that stopped at "deployed and registered" when the effect needed
  a restart ([registration](../experiences/host-unverified-effects.md#example-registration-was-mistaken-for-live-effect)).
  These records have no public locator.

The three cases come from different projects. The Advance and Concord cases
are parallel rejections of document bookkeeping; no causal link between them
is established. Only the host case reports an observed failure of effect; the
Advance and Concord cases report upkeep and reasoning. Independent
reproduction is unknown for all three.

## Warning signs and costs

- A gate fails on moved or reworded text when no executable code changed.
- A check confirms that a rule, plugin or setting is present or registered,
  not that it acts on a violating input.
- A feature change requires edits to several ledgers or citation tables.
- A verification report arrives before the changed path has run or the
  service has restarted.

Reported costs are maintenance across surfaces (Advance) and controls that
appeared to exist but had no effect (host layer). Accepted-result costs are
unknown.

## Alternatives and exceptions

Test behaviour at the boundary where it acts: seed a known violation and a
compliant case, and confirm the live effect after deployment. The related
lesson [check the grader as well as the subject](../lessons/check-the-grader.md#applying-the-lesson)
applies the same idea to rubrics. [Overclaiming an acknowledgement](overclaiming-an-acknowledgement.md)
is a neighbouring mechanism: a status promises more than its reader can
retrieve. [Treating a check label as sufficient proof](treating-a-check-label-as-sufficient-proof.md)
is another: there a pass label or digest stands in for the run it should
identify, while here the check itself examines only text or configuration.
After an upgrade, settings can also stay in place with no effect;
see [recheck harness tuning after a major upgrade](../lessons/recheck-harness-tuning-after-a-major-upgrade.md#observations-and-explanation).

Document checks remain appropriate when the document is the product, such as
a published schema or reference, and for link and syntax validity. Removing a
document check does not by itself supply the behavioural proof; the Advance
case shows that gap. Rae et al. describe the wider pattern of visible safety
activity standing in for operational safety
([visible activity](../library/rae-2018-safety-clutter.md#visible-safety-activity-can-displace-evidence-of-operational-safety)).
A case where a document check caught a real behavioural defect would narrow
this assessment.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
cites this note under the pressure away from "done" that was not done.
