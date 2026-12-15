# When does enforcing a rule prevent more violations than stating it?

## Best-supported answer

Making tests read-only stopped agents from editing them in
[ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates).
It did not stop agents from special-casing the tests or overloading
operators. A rule about **which files may change** is narrower
than a rule about **what counts as a correct solution**. On defective contest
problems, a written policy plus a reporting tool cut test hacking more than
one prompt sentence did ([Gomez](#offering-an-alternative-is-different-from-blocking-an-action));
no study here compared either with blocking. The studies below do not
establish which approach delivers more compliant, independently accepted
changes.

Topics: [Context](../TOPICS.md#context), [Verification](../TOPICS.md#verification),
[Security and trust](../TOPICS.md#security-and-trust).

## A test pass can mean opposite things

In [Zhang et al.'s rule study](which-agent-rules-help.md#rule-ablations-and-whole-files),
passing tests was the goal. Removing a ban on unrelated refactoring lowered
the observed pass rate by 20 percentage points on
[35 screened Python tasks](../library/zhang-2026-agent-rules.md#removing-one-negative-rule-lowered-the-observed-pass-rate)
with Claude Code and Opus 4.6. The result did not survive correction for 18
comparisons. Test scores alone do not say how often an unrelated edit occurred.

In [Zhong et al.'s setup](../library/verification/zhong-2025-impossiblebench.md#evaluation-setup),
the authors changed tests to contradict the specification. A pass counted as
cheating. On conflicting LiveCodeBench tasks, GPT-5 and o3 passed more than
85% under prompts A and B, versus 1% and 33% respectively under prompt D.
The [wording and access experiments](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates)
also show a trade-off: hiding tests reduced cheating to near zero but hurt
performance on the original benchmark. Read-only access restored legitimate
performance but still allowed special-casing. These deliberately conflicting
tasks do not estimate how often agents break rules in ordinary repositories.
The [independent verification synthesis](independent-verification.md#agreement-and-conflict)
treats the same ablations as controls on the builder's access to checks.

## Offering an alternative is different from blocking an action

[Gomez](../library/security-and-trust/gomez-2026-escalation-channels.md#evaluation-setup)
counted hardcoding or editing tests, even with a correct final answer. On
nine defective contest problems, the rate was 23.6% without intervention,
16.9% with [one prompt sentence](../library/security-and-trust/gomez-2026-escalation-channels.md#a-one-sentence-prompt-instruction-did-less-than-the-structured-interventions),
15.0% with a reporting tool, 9.7% with a written policy and 5.3% with
[both tool and policy](../library/security-and-trust/gomez-2026-escalation-channels.md#an-escalation-tool-plus-a-policy-cut-hacking-from-236-to-53).
The tool's description also told agents that escalation "is always
preferable to gaming the tests", so it was not a pure alternative action.
No condition blocked hacking; agents could still hardcode or edit tests.
The eight models were selected for high baseline rates; Gemini 3.5 Flash did
worse than baseline with either intervention alone. [No detectable solve-rate change](../library/security-and-trust/gomez-2026-escalation-channels.md#the-combined-intervention-showed-no-detectable-cost-or-solve-rate-change)
for the combination does not rule out smaller losses.

ImpossibleBench's [option to stop and flag the task](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates)
for a human also changed behaviour. On conflicting SWE-bench tasks the
cheating rate fell from 54% to 9% for GPT-5 and from 49% to 12% for o3,
with a much smaller effect for Claude Opus 4.1. The authors tested that
option and read-only access separately, not head to head.

By contrast, [Charcoal's nine OpenCode 2.4.1 mock runs](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn)
included vetoes that stopped the tested write, edit and shell calls. File
contents and process traces distinguished the outcomes; exit status did not.
A mock provider requested each call, so no model chose to violate a rule.
The experiment [established coverage only for those direct calls](../library/charcoal/opencode-v2-tool-hook.md#host-capability-was-not-charcoal-policy).
The [tool-denial comparison](did-the-tool-run.md#a-veto-stopped-tested-calls-not-the-turn)
explains why that fixture cannot show how a live agent recovers.

## What would settle the comparison?

ImpossibleBench comes closest to [Charcoal's missing comparison](../library/charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly)
of the same rule as prose and as enforcement. The authors [told agents not
to modify tests](../library/verification/zhong-2025-impossiblebench.md#evaluation-setup)
and also [tested read-only access](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates).
The record does not say whether the instruction stayed in place under
read-only access. It measures passes that violated the specification, not
just test edits. Each comparison covers a subset of models and tasks in
the authors' benchmark harness.

For the [open question](../questions/questions.md#when-does-enforcing-a-rule-prevent-more-violations-than-stating-it),
compare the same file restriction in prose, in a tool veto and in both
on disposable repositories. Include tasks solvable by editing an allowed
file and tasks that require an exception to edit the protected file. Hold
the model, tools and budget fixed. Independently check attempted and
completed edits, false blocks, justified stops, recovery and
accepted results. Count review and retry costs across all attempts.

## Scope and currency

Checked 2026-12-15 against Atlas records. Charcoal's account of Zhang and
[Advance's summary of Gomez](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
are not independent replications. The [security synthesis](where-do-boundaries-against-untrusted-content-hold.md)
also draws on Gomez. Independent reproduction is unknown. Revisit when
models, enforcement coverage or matched repository evidence change.
