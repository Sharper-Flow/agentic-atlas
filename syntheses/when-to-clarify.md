# When should a coding agent clarify requirements?

## Best-supported answer

Clarification can improve benchmark outcomes when requirements are incomplete,
but neither asking immediately nor interleaving questions with coding is a
universal rule. A draft can improve results before any answers, and a tested
interleaving protocol performed worse than clarification first. Agents can also
miss necessary interaction or ask unnecessarily.

## Scope and currency

- Last checked: 2026-12-15, against the linked Atlas records.
- Scope: greenfield benchmarks with simulated clients and existing-repository
  benchmark issues with a user proxy; not live-client delivery.
- Revisit for real clients, other models and harnesses, or protocols that
  explicitly reconcile late answers.
- Topics: [Intent](../TOPICS.md#intent),
  [Verification](../TOPICS.md#verification), [Orchestration](../TOPICS.md#orchestration).

## Sources, agreement and differences

Chen et al. [table 5](../library/chen-2026-reqclarifybench.md#a-draft-helped-before-the-first-answer)
reports that a draft without answers improved scores over brief intent on all
three greenfield benchmarks: 0.012 to 0.273 on GameCraft, 0.451 to 0.543 on
MiniApp, and 0.271 to 0.384 on WebGen. The 341 tasks comprise 140, 100 and
101 respectively. Fully clarified documents scored higher again. Each row
uses its own metric; this is one code-generation model–harness pairing, not
proof that document length or any particular question caused the gains.

Li et al. [section 3.3 and appendix C.2](../library/li-2026-swe-clar.md#simulated-clarification-improved-pass-rates-but-left-a-gap-to-complete-requirements)
report passes on 100 reconstructed greenfield tasks: no interaction, standard
clarification and complete requirements yielded 6, 49 and 75 for Luna, and
5, 39 and 71 for Flash. Their [appendix D, table 10](../library/li-2026-swe-clar.md#interleaving-questions-with-coding-did-worse-in-the-tested-protocol)
compares completing clarification first against continuing during coding:
49% versus 26% for Luna and 39% versus 13% for Flash. The proposed explanation
of confusion between current and superseded assumptions was not isolated.
This qualifies a general interleaving recommendation, not the need to handle
ambiguity discovered later.

Vijayvargiya et al. [table 2](../library/vijayvargiya-2026-ambig-swe.md#strong-prompting-reduced-missed-clarification-for-some-models-and-worsened-it-for-others)
measure missed necessary interaction in the first three turns of synthetic
underspecified software issues. Strong prompts reduced misses for some models,
but Deepseek-v2 rose from 31% to 94%. For Llama 3.1 70B, misses fell from
57% to 6% while unnecessary interactions rose from 46% to 93%. The
denominators for those percentages are not specified in the Atlas record.
Detection is not code correctness. In a separate task comparison,
[section 3](../library/vijayvargiya-2026-ambig-swe.md#interaction-recovered-some-task-performance-without-saving-steps)
reports interaction recovered some test performance but increased Sonnet 4's
steps from about 65 to 75 on the hidden condition.

The three papers describe distinct evaluations; the linked Charcoal accounts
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
