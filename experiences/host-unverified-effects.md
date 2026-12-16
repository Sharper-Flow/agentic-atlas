# Deployed was not the same as in effect

Topics: [Verification](../TOPICS.md#verification), [State, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery)

## Context

In 2026 an OpenCode host supported multiple agent sessions. Avoiding controls
that only appeared to work is an inference from the incidents and subsequent
responses. The owner's private host records (cleared for summary; no public
locator) are first-hand, project-authored accounts; independent reproduction
is unknown.

## Choices and rationale

Configuration, instructions and deployment can suggest that a control is
available without demonstrating a live effect. The supplied records do not
state the original acceptance criteria or why each control was chosen.

## Example: An installed plugin and an imagined enforcer did nothing

### Situation

On August 23 an output-tone plugin was present on disk but never loaded:
configuration had zero references to the plugin. On September 3 two instruction
files cited an enforcement plugin that never existed.

### Action

Both instruction files were corrected to say that no tool enforced the policy.
The same review concluded that always-on prose did not bind tool selection,
and a gate at the tool-execution hook was added.

### Observed consequence

The records establish the configuration and instruction gaps and the added
gate, not a controlled comparison of policy compliance before and after it.

## Example: Maintenance could fail without an evident effect

### Situation

On September 8 nightly maintenance had been failing nightly while about
210 GB accumulated, and a temporary directory filled until launches failed.

### Action

Byte-bounded cleaning and visible staleness reporting followed. A later
automatic cleaner was bounded by bytes after it silently did nothing for
24 hours on a host that never became idle.

### Observed consequence

The reports identify two failures of maintenance to have its intended effect;
they do not quantify subsequent reliability or total recovery effort.

## Example: Registration was mistaken for live effect

### Situation

On September 24 a check stopped at “deployed and registered” although the
requested effect required a restart.

### Action

The incidents converged on a standing rule: deployment is not verification;
restart and verify the live effect.

### Observed consequence

The record distinguishes the deployment state from the requested live effect.
It does not establish that every later deployment was verified.

## Outcome and cost

The reports describe corrections and a standing rule, not accepted engineering
outcomes. Acceptance criteria, who applied them, attempt and acceptance counts,
human effort and total cost are unknown.

## Uncertainty and follow-up

The underlying private records are unavailable to public readers, and
independent reproduction is unknown. Revisit with live before-and-after
observations and evidence of whether the added checks catch comparable failures.

## Derived lessons

This case extends [checking what a grader actually tests](../lessons/check-the-grader.md#observations-and-explanation):
registration and disk presence answered a different question from live effect.
It is also a case of [proving the document instead of the behaviour](../anti-patterns/proving-the-document-instead-of-the-behaviour.md#cases-and-evidence).
The [host tuning case](opencode-host-tuning-across-a-major-upgrade.md#example-a-code-mode-flag-the-new-version-ignored)
records a related failure after an upgrade: a configured flag that no longer did anything.
The move from prose to a tool-execution gate is one uncontrolled instance of the
comparison in [when enforcing a rule prevents more violations than stating it](../syntheses/rule-text-and-enforcement.md#what-would-settle-the-comparison).

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#what-the-owner-was-finding-out)
reads these cases as trust moving from words to records derived from what ran.
