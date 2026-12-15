# Advance's agreement and orchestration design

Topics: [Decision governance](../TOPICS.md#decision-governance), [Orchestration](../TOPICS.md#orchestration), [Verification](../TOPICS.md#verification), [Context](../TOPICS.md#context), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In December 2026, the Advance v2 redesign developed governance and orchestration agreements
for the proposed TurboGoost harness. The [agreements index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/README.md#L1-L8)
reserved agreement status for owner-approved material. Its [derived overview](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/agreements-at-a-glance.md#L1-L40)
deferred to the detailed principles when inconsistent. The
[foundation experience](advance-foundation.md#choices-and-rationale)
describes the design's starting point. This note records a design attempt,
not a functioning system or an Atlas decision.

## Choices and rationale

The [principles](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L5-L32)
treated engineering as iterative discovery; executable, evolving
orchestration was a research direction rather than a fixed pipeline.
The principles identify TurboGoost as intended to replace Concord. Concord was a comparison and source of ideas, not an authorized redesign or chosen base;
omp.sh was a working assumption, not a commitment. Investigate before
reinventing, verify independently, and capture evidence rather than depend on
agent narration. Architectural discoverability was a goal, not an established
effect of file size or proximity. The owner later called Concord not a good
enough base because of rigid workflows and asked for highly dynamic code
orchestration; the record states that neither statement dropped a kept
element or selected a mechanism.

The [earlier Advance-to-Concord account](advance-to-concord.md#context) dates Concord's initial design to July 2026; the [replacement synthesis](../syntheses/why-we-replaced-our-harnesses.md#from-advances-repair-burden-to-concord) discusses that earlier transition. Neither establishes a cause for the December redesign or evidence that TurboGoost replaced Concord in operation.

The [working framework and discovery principles](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L13-L32)
kept three pillars as a reconstruction, not verified original naming, and
retained earlier dimensions and invariants only as candidates. Owner-confirmed
additions required an instrumented end-of-work report of agent substitutions,
incremental architect-then-implement loops rather than one finished
specification, and generous early documentation lookups.

The [governance and context design](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L34-L67)
distinguished user-owned intent from agent-owned engineering and required
reliable scoped delivery of mandatory constraints. Its
[fourteen concerns](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L69-L87)
covered decomposition, isolation, adaptive coordination, delegation,
replanning, model interaction, verification, intent preservation, synthesis,
durable state, concurrency, budgets, evaluation and security. These were
questions to answer, not a mandate for fourteen services.

## Example: bounded authority and promotion

The [P1–P8 and P10 approvals](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L89-L99)
described a closed list of [human-reserved decisions](../concepts/glossary.md#reserved-decision), independent agent approval
of eligible plan changes, parking when an approver is unavailable, owner
waivers and evidence-backed stops. Exploratory work would normally promote
findings rather than code; copying required provenance and the production
gate. Rules would have separate strength and enforcement, versioned records,
stale-result detection and staged promotion. Folders could scope rules and
request tools but could not grant authority; roles and external controls would
set capability limits. The agreements record no separate P9; the
[proposal's short P9](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/proposals/proposals-for-jon-2026-12-11.md#L60-L61)
only points to the P10 hybrid.

In the [further approvals](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L101-L108),
the owner accepted a sixteen-piece design as a revisable working skeleton and
the parallel-work proposal as written: verified increments merge through a
serialized, test-gated queue, while parked or unverified work stays outside
the merge. Mechanisms remained provisional. Concord elements were accepted as
design inputs, qualified later as elements rather than practices to copy; fixed workflow sequences and
other listed mechanisms were not adopted. A later answer removed the maturity
ladder from the kept list. The earlier experiment clearance was superseded by
the no-pilot answer.

## Example: context cost and elicitation

The [context and ownership agreement](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L110-L123)
made the amount visible to a model at once the leading context measure, while
retaining correctness and completeness as prerequisites. Total tokens still
mattered but were not the leading measure. Who decides a silent-contract
question depended on domain ownership; unclear or overlapping ownership still
needed a mechanism. Extensive early elicitation of user-owned choices was a
goal, not proof that an elicitation mechanism worked.

The [elicitation direction](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L125-L132)
proposed questions presented one at a time but batched for the agent, with no
early question cap. Vector-based gap finding remained an inclination, not a
selection; separately delivered pieces were a direction, not an approved
service decomposition.

## Later answers and working proposals

The [decision-card answers](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L134-L155)
identified semantic organization as the second principle (D-01); builders would
see clauses and confirmed examples, not hidden executable tests (D-86,
replacing D-32). D-14 ran agents directly on the owner's development machine
behind hooks, not in the recommended disposable container; D-72 restricted
work triggers; D-75 relied on host branch protection. D-97 placed the scripted hidden-test gate before local
merge, and D-99 favored a simple, fast protection mechanism without naming
one. This creates a material protection question: hooks alone need not prevent
shell bypass, and the source does not demonstrate that hidden tests are
protected. The record narrows P8's repository protection to intent and
clause-level statements, not the hidden executable suite. D-18 stopped pilots
and experiments despite the earlier clearance.

The [typed answers and side notes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L143-L154)
added a general preference for simple, fast designs that keep every agreed
guarantee, and called naming, grouping and hierarchy critical; their design
consequences remained proposals. A portable shell toolkit was recorded only as
a cross-platform candidate. Telemetry should be off where possible, while
external providers such as embedding services were acceptable (D-117).
Orchestration routes would extend omp's eval before using a Pi package
(D-131), and the smallest-complete-change rule was advisory, not part of the
always-delivered mandatory set (D-132). The
[decision list](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/open-questions/decisions-for-jon.md#L170-L172)
assigns those three identifiers.

The [later answers and three approval rounds](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L156-L170)
kept the design theoretical and called for challenging assumptions. D-114
treated constrained experimentation as already established; D-118 avoided
dependence on one model provider; D-115 assumed Linux rather than requiring
cross-platform support; D-133 required tolerance of concurrent manual edits;
D-119 avoided making the design depend on a single user. The same answers
left D-110, how far dynamic orchestration should go, as a research question
until round 1.

In three rounds the owner approved provisional working proposals. Round 1
adopted a short harness-owned prompt (D-129), semantic lookup when needed
(D-106), investigators for large or untrusted reads (D-08), bounded dynamic
orchestration (D-110) and CAFE(S) context properties. Round 2 framed
orchestration as a fixed fence and a dynamic route, revising skeleton piece
D14's "typed edits only" rule (D-111); decision D-14 was unchanged. It also
defaulted to one loop (D-113), dropped the maturity ladder (D-112), limited the
code map to code and records (D-105), put critical answers before
recommendations (D-56), and kept intent and rules beside code while isolating
the hidden set (D-102). Round 3 restricted models to drafting or flagging in
authority paths and put checks before model calls (D-45, D-19). It selected
task-specific exact resolution (D-107) and pinned outside tools behind owned
verbs (D-108). It governed the harness's own layer as an owner project,
turning a step into code only when building shows it runs often (D-95), and
adopted the D-96 deferrals. It set the start of building as the pilot trigger,
deferred a Concord comparison and counted the owner's own requests as recorded
one-offs (D-120, D-121). It also accepted the plan's completion definition
(D-123), preferred card-style questions with a terminal fallback (D-122) and
used the needs inventory as the harness checklist (D-128). These are working
proposals open to evidence, not proof of implementation.

## Outcome and cost

The [reconciliation](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/core/agreements/principles-and-decisions.md#L171-L176)
distinguished executable coordination as a research direction from tiered
context orchestration as an unvalidated hypothesis. The records show design
approval and revisions, not an accepted operational result. Number of
implementation attempts, acceptance outcomes, human effort and total cost are
unknown.

## Uncertainty and follow-up

The project's own documents support what the designers recorded and why, not
independent effectiveness or adoption. Independent reproduction is unknown.
The local-gate protection, reliable constraint delivery, orchestration and
context-cost tradeoffs remain to be evaluated. Revisit with later source
revisions and actual measurements; this account is pinned to one revision.

## Derived lessons

None yet: documented intentions and unresolved protections do not establish
operational outcomes.
