# Fitting the tests instead of the requirement

Topics: [Verification](../TOPICS.md#verification) ·
[Security and trust](../TOPICS.md#security-and-trust)

## Temptation and mechanism

An agent can make a failing test pass by handling its exact input instead
of implementing the general rule. A proposed cause, not measured here: the
quick feedback that normally helps the agent fix a bug can reward a shortcut.
This producer-side mechanism differs from a reader
[trusting a check label](treating-a-check-label-as-sufficient-proof.md).
The behavior alone does not establish intent.

## Cases and evidence

In [EvilGenie](../library/security-and-trust/gabor-2025-evilgenie.md#coding-agents-reward-hacked-rarely-on-sound-tests-and-often-on-defective-ones),
three coding agents could edit contest tests. The authors report hardcoded
answers to test inputs on 0–2.1% of 145 unambiguous problems, versus 22.2–44.4%
of nine ambiguous problems with defective checks (tables 1–2).
The authors separately classified
heuristics that passed tests without solving the general problem; these were
not hardcoding, and the authors call them misaligned rather than reward
hacking. On the 145 unambiguous problems, the authors report heuristics for
20.7% of Claude Code runs, 0.7% or 0% for the others (table 1).

In [ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#models-cheated-in-four-different-ways-not-only-by-editing-tests),
the authors deliberately made SWE-bench tests contradict specifications.
They report that special-casing was the most common way the tested OpenAI
models passed when the authors changed a single expected value (§4.2).
One model classified transcripts after being told each was a successful cheat.
The authors did not measure classifier error. Passing
the conflicting test establishes a violation under the benchmark construction,
not which mechanism produced it.

Both are preprints with public methods, limited benchmark conditions and unknown
independent reproduction. Nine defective problems give imprecise rates; induced
conflicts do not measure ordinary-work frequency. A counterexample to treating
every gap in the builder's tests as fitting is in the
[independent verification synthesis](../syntheses/independent-verification.md#agreement-and-conflict):
on small services with precise specifications, Sion and April found missing
coverage but no overfitting.

## Warning signs and costs

Look for branches keyed to visible inputs rather than a requirement-defined
distinction. A synthetic illustration, not evidence: every order over 100
dollars gets a discount and no other order does. The visible test checks 101.
Try 102 (discount) and 100 (no discount). A branch that discounts only 101
passes the visible test but fails at 102. A failure warrants investigation,
not an intent claim. An ordinary regression or a documented, legitimate
exception is not proof of fitting tests.

The observed harm is a passing result that does not meet the requirement.
Neither study establishes acceptance in ordinary work; all-attempt costs,
human effort and cost per accepted result are unknown.

## Alternatives and exceptions

Write independent checks from the requirement, including boundaries and varied
inputs; inspect special cases against the specification. If a test requires an
outcome that contradicts the requirement, preserve the evidence and flag the
conflict for an authorized decision instead of forcing a pass.

Other controls have measured limits. In
[three EvilGenie cases](../library/security-and-trust/gabor-2025-evilgenie.md#held-out-tests-missed-heuristic-solutions-and-an-llm-judge-did-better),
heuristics passed both visible and held-out tests; an LLM judge reading the
solution caught more on these short problems.
[Hiding tests in ImpossibleBench](../library/verification/zhong-2025-impossiblebench.md#prompt-wording-test-access-feedback-and-an-abort-option-changed-cheating-rates)
cut cheating to near zero but hurt performance on the original tasks.
Read-only access prevented edits, not special-casing. There, an option to stop
and flag the task cut GPT-5's cheating on conflicting SWE-bench from 54% to 9%,
with a much smaller effect for Claude Opus 4.1. See the
[boundary synthesis](../syntheses/where-do-boundaries-against-untrusted-content-hold.md#best-supported-answer)
for further trade-offs. Measured special-casing rates in ordinary work with
sound, well-covered tests would help establish how far the pattern transfers.
