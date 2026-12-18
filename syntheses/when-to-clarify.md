# When should a coding agent clarify requirements?

## Best-supported answer

Clarification can improve benchmark test pass rates when requirements are
incomplete
([Li et al.](../library/li-2026-swe-clar.md#simulated-clarification-improved-pass-rates-but-left-a-gap-to-complete-requirements)),
but neither asking immediately nor interleaving questions with coding is a
universal rule. A draft can improve code-generation benchmark scores before
any answers
([Chen et al.](../library/chen-2026-reqclarifybench.md#a-draft-helped-before-the-first-answer)),
and a tested interleaving protocol had lower task pass rates than clarification first
([Li et al., appendix D](../library/li-2026-swe-clar.md#interleaving-questions-with-coding-did-worse-in-the-tested-protocol)).
Agents can also miss necessary interaction or ask unnecessarily
([Vijayvargiya et al.](../library/vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others)).
Most results come from simulated clients or user proxies; one small study
used human answers on function benchmarks. None measures live delivery.

## Scope and currency

- Last checked: 2026-12-17, against the linked Atlas records.
- Outcome measure: client-accepted software meeting the clarified requirements.
  No linked study measures client acceptance; benchmark scores, test passes
  and interaction counts are proxies.
- Scope: greenfield benchmarks with simulated clients, a small human-answer
  function benchmark, and existing-repository issues with a user proxy; not
  live-client delivery.
- Revisit for real clients, other models and harnesses, or protocols that
  explicitly reconcile late answers.
- Topics: [Intent](../TOPICS.md#intent),
  [Verification](../TOPICS.md#verification), [Orchestration](../TOPICS.md#orchestration).

## Sources, agreement and differences

Chen et al. [report in table 5](../library/chen-2026-reqclarifybench.md#a-draft-helped-before-the-first-answer)
that a draft without answers improved scores over brief intent on all
three greenfield benchmarks: 0.012 to 0.273 on GameCraft, 0.451 to 0.543 on
MiniApp, and 0.271 to 0.384 on WebGen. The 341 tasks comprise 140, 100 and
101 respectively. Documents after clarification scored higher again. Each benchmark
uses its own metric; Codex with GPT-5.6-Sol generated all the code, so this is
one model–harness pairing, not proof that document length or any particular
question caused the gains.

Li et al. [report passes on 100 reconstructed greenfield tasks](../library/li-2026-swe-clar.md#simulated-clarification-improved-pass-rates-but-left-a-gap-to-complete-requirements)
(section 3.3 and appendix C.2): no interaction, standard
clarification and complete requirements yielded 6, 49 and 75 for GPT-5.6 Luna,
and 5, 39 and 71 for GLM-5.3 Flash; a model played the client. Their
[appendix D, table 10](../library/li-2026-swe-clar.md#interleaving-questions-with-coding-did-worse-in-the-tested-protocol)
compares task pass rates for completing clarification first against continuing
during coding:
49% versus 26% for Luna and 39% versus 13% for Flash. The proposed explanation
of confusion between current and superseded assumptions was not isolated.
This qualifies a general interleaving recommendation, not the need to handle
ambiguity discovered later.

Vijayvargiya et al. [measure missed necessary interaction](../library/vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others)
in the first three turns (table 2) of synthetic
underspecified software issues. Strong prompts reduced misses for Claude
Sonnet 4 (44% to 18%) and Claude Haiku 3.5 (97% to 66%), but Deepseek-v2 rose
from 31% to 94%. For Llama 3.1 70B, misses fell from 57% to 6% while
unnecessary interactions rose from 46% to 93%. The
denominators for those percentages are not specified in the Atlas record.
Detection is not code correctness. In a separate task comparison,
[section 3](../library/vijayvargiya-2026-ambig-swe.md#interaction-recovered-some-task-performance-without-saving-steps)
reports that OpenHands with Claude Sonnet 4 reached 89% of its full-information
performance when interaction was required. That is a ratio, not a point gain.
On 100 issues with hidden information it took about 75 steps with interaction
versus 65 without.

Mu et al.'s [ClarifyGPT](../library/intent/mu-2024-clarifygpt.md#asking-clarifying-questions-when-sampled-programs-disagreed-raised-pass-rates)
uses a different trigger from these timing protocols: it asks when sampled
programs disagree on generated tests. With answers from ten human
participants on MBPP-sanitized, GPT-4 Pass@1 rose from 70.96% to 80.80%; GPT-Engineer, which also asks,
reached 73.77%. In the separate four-benchmark simulated-user study, the
user model saw ground-truth tests. The small human study avoids that oracle
information; asking and sampling costs are unknown.

The four papers describe distinct evaluations; the linked Charcoal accounts
of Chen, Li and Vijayvargiya reuse their respective studies and are not
independent replications. Independent reproduction is unknown.

## Interpretation and limits

The comparisons measure different tasks and outcomes, so they neither establish
one optimal timing nor contradict one another. A practical hypothesis is to
draft and inspect assumptions, clarify consequential unknowns, and reconcile
later answers against the current requirements. The studies do not test that
combined protocol. Simulated users, model judging, benchmark tests and step
counts do not establish client acceptance or total delivery cost; retries,
human effort and cost per accepted result are unknown.

## Open question

[When should a coding agent clarify?](../questions/questions.md#when-should-a-coding-agent-clarify-incomplete-requirements)

## Revisions

- 2026-12-15: named the outcome measure and qualified proxy results.
- 2026-12-17: added disagreement-triggered clarification and human-answer results.
