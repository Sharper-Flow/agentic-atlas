# Concord coordination scope

Topics: [Orchestration](../TOPICS.md#orchestration), [Cost and models](../TOPICS.md#cost-and-models), [Verification](../TOPICS.md#verification)

## Context

During August–December 2026, [Concord](../concepts/glossary.md#goost-advance-and-concord) changed model routing and reduced coordination machinery. The changes addressed specific dispatch, maintenance and [delegation](../concepts/glossary.md#delegation) costs; the evidence does not establish universal savings.

## Choices and rationale

The replacements moved model selection to the host, removed unused or costly workflow machinery, and judged inline edits by scope rather than a fixed edit-size cutoff. Independent review and selected coordination observations remained.

## Example: host routing replaces named providers

### Situation

As reported in [pull request 348](https://github.com/Sharper-Flow/concord/pull/348), named providers left single-model installations unable to dispatch.

### Action

The change shifted routing to the host and logged the actual model reported by the host. Reviewer and implementer distinctness remained checked through readback.

### Observed consequence

The change addressed dispatch in single-model installations but lost detection of silent model substitution. Host readback retained a distinctness check, not the removed substitution detection.

## Example: simplifying coordination without removing every check

### Situation

[Pull request 1672](https://github.com/Sharper-Flow/concord/pull/1672) described a 54-PR simplification that landed on main on October 12. It removed the planning mirror, the terminal launcher TUI and four live workflow families, among other breaking changes.

### Action

The pull request's comparison against v13.4.0 reported published request schema size falling from 379,059 to 107,488 bytes, Go packages from 24 to 19, and median `--version` startup from 458 to 13 ms. The comparison covers the combined work, not one change.

### Observed consequence

On October 29, [pull request 2163](https://github.com/Sharper-Flow/concord/pull/2163) removed features including resource claims and external conditions, reporting no live rows for removed features. Successor links and publication observations remained in use. [Pull request 2159](https://github.com/Sharper-Flow/concord/pull/2159) retired six paperwork checks and the readiness ledgers. As a boundary on removal, [pull request 2191](https://github.com/Sharper-Flow/concord/pull/2191) restored a required Go dependency scan that had existed only in a disabled nightly. The record does not establish that pull request 2159 caused the scan gap.

## Example: delegation cutoff replaced by scope

### Situation

[Pull request 2528](https://github.com/Sharper-Flow/concord/pull/2528) described the earlier inline-edit exception: a single-file fix of at most five changed lines, at most three per session. A 10–30-line correction therefore required a full [brief](../concepts/glossary.md#brief), helper and report.

### Action

The December 9 change let the driving agent edit inline only when the change adds no behavior, obligation, file, public contract or schema and restructures no code. Changes outside that test, and any change needing investigation the driving agent has not already done, still go to a helper. Independent review remained required. The stated reason was that line count measures size, not risk.

### Observed consequence

Line and edit counts no longer decided whether a small correction needed a helper. The report does not measure universal time savings or establish that every small change is low risk.

## Outcome and cost

The linked changes report dispatch and coordination tradeoffs, plus aggregate size and startup measurements. Attribution to individual simplifications, acceptance counts, total effort and cost per accepted result are unknown.

## Uncertainty and follow-up

The engineering reports describe the changes and reported measurements; independent reproduction and broader deployment outcomes are unknown. Revisit if host routing, active coordination needs or required scan coverage changes.

## Derived lessons

Host routing lost silent substitution detection while retaining a distinctness check, supporting [tracing what each control protects before retiring it](../lessons/retire-duplicate-controls.md#observations-and-explanation). The dependency-scan gap is another boundary on simplification, not a proven consequence of a particular removal.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#where-research-challenges-it)
cites the restored dependency scan under the caution that a control that looks
redundant may carry load.
