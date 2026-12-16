# Controls accumulate unless removal is as easy to justify as addition

Topics: [Decision governance](../TOPICS.md#decision-governance), [Context](../TOPICS.md#context)

## Insight and context

Rules, checks, gates and standing instructions are easier to add than to
remove. Rae et al. report this asymmetry, and propose a resulting ratchet, in
the organizations they studied; our own harnesses removed controls in campaigns, which suggests they had built up
beforehand. When a control is added,
decide how it could later be removed: what evidence would justify removal,
who may remove it, and what check would show that its protection survives.
This lesson concerns that asymmetry; [retire duplicate controls](retire-duplicate-controls.md)
covers how to remove one control safely.

## Observations and explanation

Rae et al. report, in all four of their studies, that adding or expanding
safety work was easier and more frequent than removing or reducing it, and
propose a ratchet in activity and complexity
([ratchet](../library/rae-2018-safety-clutter.md#addition-and-removal-pressures-produce-a-ratchet)).
Their organizations demanded evidence for removing a safety activity but not
for adding one
([evidence demand](../library/rae-2018-safety-clutter.md#removal-faced-a-higher-evidence-demand-than-addition)).
The causal account is the authors' interpretation of qualitative studies.

The first-hand cases show removal in bursts; none measures how controls grew
beforehand:

- Advance removed workflow and verification surfaces in stages from May to
  August 2026, including 67 test and documentation-infrastructure files,
  among them a gate requiring code citations for every specification
  requirement
  ([culls](../experiences/advance-mechanism-culls.md#example-dead-workflow-and-verification-surfaces-were-culled)).
- Advance's author reports cutting 18 instruction, command and agent files
  from 299,764 to 117,711 bytes in March; the main instruction file was cut
  again in April
  ([instruction budget](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)).
- Concord retired coordination, planning and coverage mechanisms from October
  to November 2026
  ([subtraction wave](../experiences/concord-subtraction-wave.md#example-other-coordination-surfaces-were-retired)).

Two Concord responses address the asymmetry directly. CD-0243 D3 lets
specified Concord-only deletions proceed through ordinary review and CI
without per-deletion operator approval, subject to exclusions and retained
gates ([subtraction wave](../experiences/concord-subtraction-wave.md#example-other-coordination-surfaces-were-retired)).
Concord's change author reports that profile generation now refuses
over-budget Concord-owned instruction load ([helper load](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)).
No record yet shows whether either prevents regrowth.

A size budget is itself a control, and these records do not show what it
costs or protects. Advance removed its ratcheting instruction line guard at
the user's request after repeated compression
([line guard](../experiences/advance-instruction-budget.md#example-repeated-compression-and-a-removed-line-guard)),
and Concord's change author reports that review of the change that set its
budgets restored five weakened obligations
([helper load](../experiences/concord-standing-load.md#example-helper-loads-shrink-and-profile-growth-is-bounded)).

## Applying the lesson

- When adding a control, record the failure it addresses and the evidence that
  would show it is no longer needed.
- Hold removal to the same standard of evidence as addition: an independent
  review and a check that the protected failure still surfaces, not a higher
  bar.
- Treat a size budget as a prompt to review, not as proof. It measures bytes,
  lines or tokens, not whether an obligation still holds
  ([preserve executable instructions](preserve-executable-instructions.md#observations-and-explanation)).
- Expect removal campaigns to carry their own risks. Rae et al. warn that
  redundancy can contribute to safety
  ([redundancy](../library/rae-2018-safety-clutter.md#redundancy-can-contribute-to-safety)),
  and that simplification can replace case-by-case judgment with broad rules
  ([ratchet](../library/rae-2018-safety-clutter.md#addition-and-removal-pressures-produce-a-ratchet)).

## Evidence and confidence

- Rae et al.: source quality limited; qualitative, participant-involved
  studies in safety organizations; independent replication unknown. The transfer to coding-agent
  harnesses is an analogy.
- First-hand cases: project-authored commits and decisions that record
  removals, not the rate of addition, operator time or accepted results.
  That growth preceded each campaign is inferred from what was removed.
- Confidence that controls accumulate in these harnesses: moderate: three
  removal campaigns across two projects, with growth inferred from them, are
  consistent with Rae et al. Confidence that a particular response prevents
  accumulation: none yet.

## Related research and revision

The [evolution synthesis](../syntheses/what-the-harness-evolution-selected-for.md#where-research-confirms-the-direction)
pairs Rae et al.'s ratchet with recorded removal reasons and notes that no
record shows they worked. Public vendor changelogs record removals but rarely
their reasons
([convergence limits](../syntheses/what-does-harness-convergence-show.md#interpretation-and-limits)).
A count of controls added and removed over time, or a case where a lowered
removal bar led to a lost protection, would change this lesson.
