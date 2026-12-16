# Advance instruction budgets and their limits

Topics: [Context](../TOPICS.md#context), [Orchestration](../TOPICS.md#orchestration), [Cost and models](../TOPICS.md#cost-and-models)

## Context

In 2026 Advance repeatedly compressed instructions and removed duplicated
methodology. The inferred pressure was to reduce standing context and upkeep
while preserving useful agent behavior. The earlier
[Goost reduction](goost-instruction-budget.md#example-a-shorter-instruction-file-had-a-disputed-baseline-count)
had not established behavioral equivalence.

## Choices and rationale

Advance used concise text, deduplication and an instruction-size guard. Later,
it removed the guard and relied on skills as canonical methodology where they
shipped with commands. A shorter file is not itself proof of preserved behavior.

## Example: Repeated compression and a removed line guard

### Situation

The [March 17 change](https://github.com/Sharper-Flow/Advance/commit/2e1f3d25fb86a3111594da2127f6a8ddc10546d5)
describes a token-reduction effort across 18 instruction, command and agent files.

### Action

The author reports reducing those files from 299,764 to 117,711 bytes, with an
estimated 60% token reduction. On April 11, a
[further change](https://github.com/Sharper-Flow/Advance/commit/66b4ef743bcf1ccc1eefbbf13ec9651e548bc89f)
reduced the main instruction file from 499 to 268 lines and added advisory
budget tests.

On June 9, [a change](https://github.com/Sharper-Flow/Advance/commit/c8fafa3b62a96e6547184cb31ecb5464b1fe1eb2)
removed explicit TodoWrite declarations so default behavior applied and
removed forced TodoWrite steps. A [later change that day](https://github.com/Sharper-Flow/Advance/commit/f61218449b151d78b5768e1d7f2ce7e1d52c4d8c)
restored the reviewer grant expected by a test and removed the ratcheting
instruction line guard at the user's request.

### Observed consequence

The June removal commit reports 3,619 passing tests; it does not establish
behavioral equivalence of the shorter instructions. Removing explicit tool
declarations was not the same as denying the tool to every agent.

## Example: Skill-backed commands drop inline copies

### Situation

Thirteen commands loaded skills and repeated their methodology as fallback.

### Action

On August 6, [Advance removed those copies](https://github.com/Sharper-Flow/Advance/commit/ec8129ee0fe57a795318c41ddbf57b6bc18ba612).
The author reasoned that skills shipped with commands, making a missing skill
a broken deployment; the fallback instead told the agent to stop and report it.
Commands without corresponding skills kept their inline methodology.

### Observed consequence

The commit reports command files shrinking from 411,730 to 377,993 bytes and
114 selected tests passing. It does not report success rates after deployment.
The separate [task-loop case](advance-task-loop.md#example-softened-continuation-followed-by-explicit-loop-restoration)
shows why control-flow detail matters, but does not establish that compression
caused that earlier failure.

## Outcome and cost

Project reports provide byte counts and test results, not accepted task counts,
human effort or total cost. Those quantities are unknown.

## Uncertainty and follow-up

Independent reproduction and instruction-following equivalence are unknown.
Compare agent outcomes and missing-skill recovery under matched conditions.

## Derived lessons

This case supports [preserving executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation)
and qualifies [compressing away control flow](../anti-patterns/compressing-away-control-flow.md#cases-and-evidence):
the byte reductions alone do not prove that failure occurred.

The [evolution
synthesis](../syntheses/what-the-harness-evolution-selected-for.md#pressures-across-the-generations)
places the removed line guard under the pressure away from the standing cost of
instructions, where each cut was reported in size, not behaviour.
