# Goost contracts and inferred check results

Topics: [Intent](../TOPICS.md#intent), [Verification](../TOPICS.md#verification)

## Context

Goost's [README at the cited revision](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/README.md#L29-L46) frames goal drift as a risk when agents control todos and describes immutable criteria as a response. This is a design rationale, not a measured drift rate. The changes below date from January 2026; evidence was checked on 2026-12-15 UTC.

## Choices and rationale

Goost combined a contract-oriented workflow with inferred command results. Its [January 14 workflow change](https://github.com/JRedeker/goost/commit/c33a53efd11242a806b58e7da5a118c84c1ce4c3) replaced immediate implementation with contract confirmation, required red/green for logic-heavy work, and allowed simpler inspection for trivial documentation and similar work. This is guidance, not evidence that users followed it.

## Example: Missing exit status can yield a green inferred result

### Situation

Goost needed to interpret check output when an exit code was absent. In the [January 11 implementation](https://github.com/JRedeker/goost/blob/3fbf700acf66ec10012d3f21b82e0665db5da813/plugin/index.ts#L428-L445), the fallback inferred a result using an error substring. A [subsequent revision](https://github.com/JRedeker/goost/blob/74cb26793c65b85d409ebe5937c8750d444a1011/plugin/index.ts#L429-L441) changed the schema and patterns.

### Action

At [revision ee02a5d](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/plugin/index.ts#L448-L473), Goost infers results for recognized runners from output when no exit status is available; its [result type](https://github.com/JRedeker/goost/blob/ee02a5dde9420b233e2298a8cbcfb8eb0668ee05/plugin/types.ts#L278-L279) represents the result. The pattern still includes `ERROR`.

### Observed consequence

Static inspection of the cited revision indicates that malformed or empty output with no exit status can still yield green for recognized runners. This describes a possible code path, not an observed incident, an executed test or human acceptance.

## Outcome and cost

The cited evidence does not establish how often the path occurred or whether any result was accepted. Attempts, human effort and cost are unknown.

## Uncertainty and follow-up

The code and workflow text are primary evidence for their respective revisions; they do not establish adoption or runtime frequency. Independent reproduction is unknown. Revisit with execution traces or an independently run test, and when the inference implementation changes.

## Derived lessons

No lesson is linked yet. Compare inferred check results with cases that preserve explicit exit status and independently verified acceptance.
