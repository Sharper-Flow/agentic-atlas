+++
id = "advance-governance-transfer-screen"
title = "Advance: evidence corrections and transfer screen"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md"
kind = "research note"
date = "2026-12-11"
topics = ["verification", "orchestration", "context"]
related = ["advance-execution-verification", "advance-checks-threat-evidence", "charcoal-test-strategy", "charcoal-agent-rules", "charcoal-communicating-with-agents", "sion-2026-who-verifies-the-builder"]
+++

# Evidence corrections and transfer screen

## Scope and currency

The [Advance index](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/README.md#L19) dates this report series to 2026-12-11. The individual publication date is unknown.

The [December 2026 Advance v2 redesign](../../../inbox/advance-v2.md)'s round-eight research note was checked 2026-12-14 at the
pinned revision above. It [calls itself](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L3)
research only, with nothing agreed. Its external reads were
[summaries, not raw full texts](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L5-L15);
several figures and appendices remained unavailable. Revisit with full primary
sources and replications. Topics: [Verification](../../../TOPICS.md#verification),
[Orchestration](../../../TOPICS.md#orchestration) and
[Context](../../../TOPICS.md#context).

## Evidence

### Small studies do not separate context and model independence

The author [corrects](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62)
an earlier Advance claim that a different-provider verifier added nothing.
The summarized study, *Who Verifies the Builder?* (arXiv 2610.28667), seeded
46 faults into three small Python services, with five runs per service. The
builder's own tests detected 85.1% of faults and a same-model two-phase
verifier 95.4%. The same two-phase verifier on the other provider's model
detected 85.1%. That model replaced the original verifier rather than being
added to it, and it was weaker, so provider and capability are confounded.
The author therefore downgrades "context independence is more valuable than
model independence" to a low-confidence hypothesis; a fresh-context result is
not proof that provider independence is less useful.

The note reports only 12 informative faults, with the effect concentrated in
one third-party service plus the authors' own service and no difference for
the Loans service. A harness bug invalidated 282 of 323 tests. On raw
evidence the release gate blocked a correct program in 14 of 15 units, against
none for builder-only checking, so a fresh-context approver can over-reject.
The author grades the evidence L-M from a summary read of one preprint;
artifact functionality and independent reproduction are unknown.

Atlas reads the full text in
[Sion and April](../../verification/sion-2026-who-verifies-the-builder.md#a-verifier-from-another-provider-detected-fewer-faults-than-the-same-model-verifier);
same study, not independent evidence. It confirms the replacement design and
the provider-capability confound. The harness bug affected 282 of the 323
tests counted as invalid, not 282 of all 323 verifier tests (§VI-E).

### Protected tests and parallelism have bounded evidence

The [summary of ImpossibleBench](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L40-L45)
reports that read-only tests curbed one test-editing strategy but did not
prevent special-casing, and that an abort option helped some models much more
than others. Adversarial tasks and per-model figure values the tool could not
read limit transfer to normal development; the author grades it M.
This **qualifies** [Charcoal's account of a passing score rewarding the wrong behavior](../../charcoal/15-test-strategy.md#a-passing-score-can-reward-the-wrong-behavior):
the Advance summary describes the limits of read-only tests in the same
ImpossibleBench study. The records report the same work through different
secondary sources, not independent evidence. The
[verification record](../execution/verification.md#hidden-tests-trade-off-benchmark-cheating-and-legitimate-performance)
holds an earlier Advance read of the same benchmark, and the
[threat-model record](../checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
reuses this summary; neither is a further study.

The [parallel-work comparison](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L47-L51)
corrects a headline gain for CAID (+14.7 on Commit0, +25.6 on PaperBench):
those were MiniMax 2.5 gains, while Sonnet 4.5 gained 6.0 and 6.1 and GLM 4.7
gained 3.6 and 7.4. On Commit0-Lite, STORM's macro score on DeepSeek V4 Pro fell
below a single agent (63.2 against 65.2), and plain worktrees fell below a
single agent on Qwen (57.4 against 75.3) and DeepSeek (44.0 against 65.2). Neither paper reports run-level variance. These are second-hand
summary reads, not independently reproduced results.

### Instruction-count effects do not establish a universal file-size effect

The note [distinguishes](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L29-L38)
two studies. IFScale (arXiv 2507.11538) gave 20 models up to 500 simultaneous
keyword instructions in a synthetic report; at 500, scores ranged from 68.9
for the best model to 6.7 for llama-4-scout, and primacy and decay shape
varied by model. A coding study of one easy rule (arXiv 2605.10039) found no
detectable effect of rule-file length, position or a conflicting instruction.
The author reads these as compatible rather than contradictory, because the
tasks differ. The [transfer screen](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L67-L85)
rates five claims in Advance's approved design; verdicts range from L-M to
M, and every claim rests on one or two preprints without run-level variance.
The author calls for task-specific validation.

This **supports** [Charcoal's account of faster degradation for weaker models](../../charcoal/09-agent-rules.md#keep-weaker-models-focused-on-local-constraints):
[R8-E lines 31–32](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L31-L32)
give per-model scores and decay shapes, while
[Charcoal, lines 28–34](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/09-agent-rules.md#L28-L34)
reports faster degradation for Llama 4 Scout without figures. Both are
secondary accounts of IFScale, not independent evidence: Advance read a tool
summary of the whole paper, and Charcoal's register marks IFScale
reviewer-reported. The [primary IFScale record](../../jaroslawicz-2025-ifscale.md#keyword-inclusion-declined-at-high-instruction-counts-in-report-generation)
identifies these scores as mean shares of terms included, not perfect reports.
[Charcoal's tone and reasoning account](../../charcoal/02-communicating-with-agents.md#tone-and-reasoning-rituals-do-not-reliably-transfer)
also cites IFScale's declining compliance
([Charcoal, lines 24–31](https://github.com/Sharper-Flow/charcoal/blob/1a17b17e48da8c4f422e56ad4eac9e4a67fc4905/.concord/docs/research/agentic-coding-context/02-communicating-with-agents.md#L24-L31)).

## Relations

Qualifies [the verification report's provider claim](../execution/verification.md#fresh-verification-context-is-not-the-same-as-a-different-provider)
— [R8-E lines 58–62](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/gap-closure-round8/R8-E-full-text-reads-and-transfer-screen.md#L58-L62);
the other provider was tested only as a weaker replacement, not as an added
verifier, so the study cannot show that it adds no detection. Both notes
summarize the same *Who Verifies the Builder?* study; they are not
independent evidence or a reproduction.
