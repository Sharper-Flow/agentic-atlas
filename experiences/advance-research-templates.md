# Advance research prompt templates

Topics: [Orchestration](../TOPICS.md#orchestration), [Context](../TOPICS.md#context)

## Context

In March 2026, [Advance](../concepts/glossary.md#goost-advance-and-concord) compressed command, agent and instruction files, then
restored research subagent prompt templates. The model, execution environment
and acceptance criteria for research delegation are unknown.

## Choices and rationale

The [March 18 (UTC) compression change](https://github.com/Sharper-Flow/Advance/commit/2e1f3d25fb86a3111594da2127f6a8ddc10546d5)
reported reducing 18 files from 299,764 to 117,711 bytes, describing the change
as a 60% token reduction. It reported two reviews and 952 passing tests.
Reducing prompt size was the stated direction; the relation between bytes and
actual token usage is not independently measured here.

## Example: Research delegation failed after template compression

### Situation

A [later March 18 (UTC) change](https://github.com/Sharper-Flow/Advance/commit/21a8abde381ca8994c2d37fe0b75804c23c074a7)
reported that `/adv-research` failed to spawn subagents because prompt templates
had been treated as verbose prose.

### Action

The change restored templates, the full-context instruction, failure detection,
retry and fallback. It reports the restored sections taking `adv-research.md`
from 212 to 310 lines.

### Observed consequence

The reported failure prevented research delegation. The restoration is a
reported response; the source does not establish a controlled post-change success
rate. Passing tests reported for the earlier compression did not establish that
this particular delegation path worked.

## Outcome and cost

The source reports two reviews and 952 passing tests for compression, not
acceptance of the restored research workflow. Attempts, accepted results,
human effort and total cost are unknown.

## Uncertainty and follow-up

These are project-authored reports, not controlled runs or independent
reproductions. The stated cause is not independently established. Revisit with
reproducible delegation attempts and actual token measurements across versions.

## Derived lessons

The reported failure to spawn research [workers](../concepts/glossary.md#worker) supports [preserving executable instructions](../lessons/preserve-executable-instructions.md#observations-and-explanation) and illustrates [compressed-away control flow](../anti-patterns/compressing-away-control-flow.md#cases-and-evidence). The reported cause and post-restoration success were not independently established.
