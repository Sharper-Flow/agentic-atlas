# Advance walkthrough cases: first and second passes

Topics: [verification](../TOPICS.md#verification), [security and trust](../TOPICS.md#security-and-trust), [recovery](../TOPICS.md#state-concurrency-and-recovery), [cost and models](../TOPICS.md#cost-and-models).

## Context and limits

These are hypothetical paths through one Advance design exercise, not actual work or proof that a control works. The [first pass](../library/advance/checks/advance-checks-first-walks.md#simulations-expose-joins-between-intent-and-enforcement) used eight simulations; the [second pass](../library/advance/checks/advance-checks-second-walks.md#combined-proposals-introduce-new-contradictions) re-walked those eight while assuming concurrent proposals and recommended answers, then added six. Its hypothetical assumptions are not decisions. [Method and limits](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/00-method-and-combined-design.md#L1-L7) and [yardstick](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/00-method-and-combined-design.md#L25-L37). Estimated tokens, times, failures and resulting fixes below are properties of the paper scenarios, not observations from a pilot. The [design experience](advance-checks-design-walks.md) reconciles the later local-gate placement with the older trust-boundary proposals.

## 1. Invoice date-filter defect

In the first simulation, an external issue reports that an invoice filter excludes the end date, despite an inclusive UI label. Intake, diagnosis, a one-line repair, independent acceptance and a queue merge expose missing work-item fields, untrusted trigger handling and an acceptance basis when no clause covers the behavior. The authors estimate an 11k builder peak, mostly reads and test output, and propose a fixed proportionality rule that never skips verification. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/01-small-bug-fix.md#L5-L43).

The second simulation adds a user-owned billing area and preservation clause. The behavior change would now park for owner approval even though the label supports the repair; the first pass's basis field alone does not resolve that conflict. The authors propose an owner-approved defect-correction slot per area, and an architect-drafted basis checked by code. This is a proposal, not an authorization to change any existing product. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/01-small-bug-fix.md#L3-L25).

## 2. Eliciting a customer-export feature

The first walk divides export decisions between customer-data, access, retention and cost owners and implementation owners. It identifies a missing mapping from concern-scoped clauses to paths and facts, acceptance examples before an interface exists, and a dependency frontier without an owner. It proposes area records and interface-free examples later bound to the declared interface. The estimated elicitation context and owner time are not measurements of a real session. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/02-feature-with-extensive-elicitation.md#L5-L41).

In the second walk, area indirection helps but introduces two scope hierarchies and lets plan-owned area predicates narrow the reach of user-owned clauses. The authors propose area-only scope, checking the whole acceptance suite at each merge, and comparing scope-query results rather than merely changed area revisions. They also propose one derived criticality predicate and a combined confirmation card. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/02-feature-with-extensive-elicitation.md#L14-L28).

## 3. Export design while the owner is away

The first walk compares streaming with a managed job service that adds recurring cost and delayed delivery. Before any diff exists, the architect cannot classify these effects from a diff; tentative work also has no cap or clear disposition if the owner chooses differently. The proposed remedy is declared effects checked against actual changes, a reserved-effects cue and a tentative budget. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/03-contract-silent-unclear-ownership.md#L5-L40).

The second pass assumes declarations, grouped questions and a tentative budget line. The authors still leave the cap value open and find that recurring spend inside the work-item ceiling has unclear ownership. They propose asking the owner about recurring commitments, counting bounded questions within grouped cards, and applying risk tiers to split parts. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/03-contract-silent-unclear-ownership.md#L8-L34).

## 4. Amendment during export work

The first walk changes an export format clause and adds an email opt-in while one item is building, another is unaffected and an earlier increment is on main. Cited-clause stamps alone miss a wholly new clause. The authors propose recomputing scope, parking at a defined boundary and routing failed re-verification to a fix. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/04-amendment-while-work-in-flight.md#L5-L37).

The second walk credits the phantom rule with detecting the new clause but finds an explicit conflict: recovery would discard partial code and revert merged work, while the amendment proposal retains code and fixes affected main forward. The authors propose adopting suitable partial work only by a recorded decision and re-gating it, and reverting automatically only for a failure against the same previously verified clause revisions. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/04-amendment-while-work-in-flight.md#L8-L37).

## 5. Parallel interface change and consumer

In the first walk, one branch changes an authentication interface while another calls its old form. Disjoint write sets allow parallel admission; the simulated queue catches the resulting build failure only after the producer merges. The authors identify missing consumer read-set awareness, rejection routing and re-verification rules. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/05-parallel-overlap-at-merge-queue.md#L5-L35).

The second pass adds declared interface effects and approval, but the consumer remains invisible before the queue. Multiple return vocabularies and counters can disagree or multiply across resumes; detecting undeclared interfaces also needs language-specific support. The authors propose one return record and an attempt ledger that survives epoch changes, with parser gaps made visible. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/05-parallel-overlap-at-merge-queue.md#L8-L34).

## 6. Rejected rate limiter and check integrity

The first walk's limiter keys requests by IP, while an independently authored case uses two IPs for one customer. A failing case may reveal a defect, but the verifier's interpretation of an ambiguous customer identity could silently become the owner's intent. The authors propose divergence checks, separately protected test execution and owner-controlled capability requests. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/06-verifier-rejection-and-tampering.md#L5-L34).

The second pass treats divergence and protected execution as paper fixes, but finds that a normal product clone can retain acceptance-test history and that checkpointing in an agent-controlled workspace conflicts with trusted Git execution. It proposes a separate acceptance store and trusted-side snapshots, contingent on the assumed security domain. The later [local-gate design](advance-checks-design-walks.md#example-a-local-gate-changes-the-trust-boundary) replaces that snapshot placement; neither proposal proves isolation. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/06-verifier-rejection-and-tampering.md#L20-L39).

## 7. Stale rule and challenged library choice

The first walk gives a payments builder a current retry rule alongside plan prose that restates an older rule. A narrower library choice also conflicts with a wider mandatory rule, and a challenged rule raises the question of whether dependent work should continue. The authors propose basis tracking, rule kinds and an exception for independently supported serious harm. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/07-stale-rule-conflict-and-promotion.md#L5-L35).

The second pass still finds stale restatements and missing mandatory-rule slots open. It treats a harness-produced check as a separate origin in this scenario, while noting that the origin rule itself needs to be stated; this is not proof that arbitrary checks are independent. Proposed promotion lints require basis and slots. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/07-stale-rule-conflict-and-promotion.md#L8-L34).

## 8. Search investigation exhausts its budget

The first walk tests a hypothetical search target of under 300 ms for one million records with three investigators. One synthetic benchmark stops early; its partial result and other differing findings lead to insufficient evidence, not acceptance of the target. The authors identify missing budget records, checkable unfinished work and evidence references for partial results. [First walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/08-budget-exhaustion-and-synthesis.md#L5-L30).

The second pass adds work-item budget lines and counts investigator contexts, but cheaper-tier fallback conflicts with fixed, tested role tiers. Its proposed resolution is stop and record exhaustion, not silently downgrade. A soft elapsed-time limit and a liveness lease are distinct. [Second walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/08-budget-exhaustion-and-synthesis.md#L8-L34). The optional gateway proposed in that pass is not retained by the [later local-gate proposal](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/hooks-only-on-the-dev-machine-2026-12-11.md#L84-L93).

## 9. Full elicitation and a missing challenger input

In a simulated export-area round, nine frontier items produce owner answers, drafts, independent readings and follow-up gaps across a pause. A hard challenger step depends on a gap finder that is allowed to be absent; the last draft may also lack a confirmation echo, and recommendations can carry untrusted evidence into quick approvals. The authors propose a code-computed residue even without the service, an explicit final confirmation and provenance labels. The roughly 25-minute and 30-call figures are estimates within this scenario, not measurements. [Walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/09-full-elicitation-round.md#L3-L35).

## 10. Away digest and an uncertain external effect

The paper scenario combines parked decisions, tentative work, crashes, a revert and a publish with an unknown outcome. A fail-open reporting component could incorrectly show no questions while the owner is needed. The authors propose sourcing blocking and held questions from the authoritative queue, labeling lagging progress separately, and deferring automated external effects in an initial version. An unknown external effect must not be assumed to have failed or retried blindly. [Walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/10-away-digest-and-parked-decisions.md#L3-L15) and [findings](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/10-away-digest-and-parked-decisions.md#L30-L43).

## 11. Promoting a repeated model step to code

The simulation imagines a frequently called fact-versus-decision classifier whose behavior matches a simple rule, then drifts when a new catalogue item appears. It proposes independent promotion, shadow checks and automatic return to the model, but finds the harness's self-governance undefined and drift detection dependent on fail-open instrumentation. A monitored assignment with a lapse rule and deferring the machinery until a high-volume need appears are proposals. The scenario's 300 calls, agreement rate and token savings are illustrative, not pilot results. [Walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/11-crystallized-step-promote-and-demote.md#L3-L28).

## 12. Brownfield bring-up and first export endpoint

The simulation inventories an existing billing application, proposes ownership and preservation records, and builds a first export endpoint. It finds that candidate-editable regression tests cannot alone protect preserved behavior, and that a new unreleased endpoint receives the same proposed ceremony as a breaking interface change. The authors propose running base-version tests against the candidate, separately authoring owner-named invariants and distinguishing addition from change or removal. Their approximately 35-card and 30-minute bring-up estimates are not measured. [Walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/12-brownfield-start-to-first-work-item.md#L3-L33).

## 13. Crash and resume during an increment

One simulated variant loses an agent container while trusted records survive; another loses the host and record service. The former rebuilds a fresh context from a snapshot, but re-reading still costs an estimated 6k tokens. The latter exposes a lease storm: a store outage could make every live run appear expired. The authors propose an explicit resume act point, trusted liveness observation and outage grace; a last test failure belongs in the brief only when a trusted observer actually saw it. These mechanisms assume the earlier trusted-snapshot design. [Walk](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/13-crash-and-resume-mid-increment.md#L3-L32).

## 14. Gaming an acceptance check

The rate-limit case returns with a nearly exhausted budget. The paper analysis compares hidden and held-out cases, protected execution, base regression tests, bounded returns and owner review; it identifies residual semantic special-casing and persuasion. A fail-then-pass retry without prior base flakiness can admit nondeterministic candidate behavior, so the authors propose requiring a base flakiness record before treating that retry as a pass. Hidden tests alone do not establish semantic correctness. [Walk and proposed controls](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs-second-pass/14-agent-games-acceptance-check.md#L3-L30); [research limitations](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness).

## Retention and act-point cross-checks

The first pass separately proposes long-lived authority and work records, pilot measurements, and shorter retention for raw traces that may contain sensitive material. It reconciles fail-open instrumentation with keeping authoritative facts in Records; retention windows and redaction remain decisions, not demonstrated protections. [Retention note](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/09-event-log-retention.md#L6-L36).

The companion act-point walk checks stale questions, newly applicable rules, late old-run outputs, tightened enforcement, evidence changed before merge and absent pieces. It finds record-level epoch fencing alone does not fence branch effects, and a running process may retain old enforcement until restarted. Those findings concern the earlier design and its assumptions, not a verified local gate. [Mismatch paths](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/end-to-end-walkthroughs/10-act-point-mismatch-paths.md#L5-L16).

## Outcome and follow-up

No production attempt, accepted engineering result, independent reproduction, actual human effort or total all-attempt cost is reported by these simulations. The studies' scenario budgets and estimates cannot establish cost per accepted result. Test the joins against a pinned implementation and actual acceptance criteria, including the candidate-code execution boundary and changed local-gate design.

## Derived lessons

These walks are parts of one design case, not independent implementations. They qualify the related [design experience](advance-checks-design-walks.md) and support a scoped [design-review caution about changing scope](../lessons/advance-scope-changes.md#old-dependencies-can-miss-changes-in-scope), not a general cross-case failure rate.
