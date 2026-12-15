# When does enforcing a rule prevent more violations than stating it?

## Best-supported answer

Making tests read-only stopped agents from editing them in
[ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates).
It did not stop agents from tailoring code to those tests. A rule about
**which files may change** is narrower than a rule about **what counts as
a correct solution**. The studies below do not establish which approach
delivers more compliant, independently accepted changes.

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

## Offering an alternative is different from blocking an action

[Gomez](../library/security-and-trust/gomez-2026-escalation-channels.md#evaluation-setup)
counted hardcoding or editing tests, even with a correct final answer. On
nine defective contest problems, the rate was 23.6% without intervention,
16.9% with [one prompt sentence](../library/security-and-trust/gomez-2026-escalation-channels.md#a-one-sentence-prompt-instruction-did-less-than-the-structured-interventions),
15.0% with a reporting tool, 9.7% with a written policy and 5.3% with
[both tool and policy](../library/security-and-trust/gomez-2026-escalation-channels.md#an-escalation-tool-plus-a-policy-cut-hacking-from-236-to-53).
The tool itself encouraged reporting. The eight models were selected for
high baseline rates; Gemini 3.5 Flash did worse than baseline with either
intervention alone. [No detectable solve-rate change](../library/security-and-trust/gomez-2026-escalation-channels.md#the-combined-intervention-showed-no-detectable-cost-or-solve-rate-change)
for the combination does not rule out smaller losses.

By contrast, [Charcoal's nine OpenCode 2.4.1 mock runs](../library/charcoal/opencode-v2-tool-hook.md#a-veto-stopped-the-action-but-not-the-turn)
included vetoes that stopped the tested write, edit and shell calls. File
contents and process traces distinguished the outcomes; exit status did not.
The [tool-denial comparison](did-the-tool-run.md#a-veto-stopped-tested-calls-not-the-turn)
explains why that fixture cannot show how a live agent recovers.

## What would settle the comparison?

ImpossibleBench narrows [Charcoal's evidence gap](../library/charcoal/09-agent-rules.md#enforcement-and-wording-have-not-been-compared-directly):
it varied wording and access within a benchmark, not the same repository
rule delivered as prose, a scoped instruction or a hook.

For the [open question](../questions/questions.md#when-does-enforcing-a-rule-prevent-more-violations-than-stating-it),
try each version on disposable repositories with one protected fixture.
Include tasks solvable by editing a neighbouring file and tasks that require
an exception. Hold the model, tools and budget fixed. Independently check
attempted and completed edits, false blocks, justified stops, recovery and
accepted results. Count review and retry costs across all attempts.

## Scope and currency

Checked 2026-12-15 against Atlas records. Charcoal's account of Zhang and
[Advance's summary of Gomez](../library/advance/checks/advance-checks-threat-evidence.md#read-only-checks-do-not-establish-semantic-correctness)
are not independent replications. The [security synthesis](where-do-boundaries-against-untrusted-content-hold.md)
also draws on Gomez. Independent reproduction is unknown. Revisit when
models, enforcement coverage or matched repository evidence change.
