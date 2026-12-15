# Recheck harness tuning after a major upgrade

Topics: [The landscape](../TOPICS.md#the-landscape),
[Cost and models](../TOPICS.md#cost-and-models)

## Insight and context

After a major [harness](../concepts/glossary.md#harness) upgrade, recheck each tuning choice against the new
version's source or behavior, not against the decision record that justified
it. A setting the new version ignores, drops or no longer needs usually fails
silently. The configuration still loads, and the decision record still reads
as current.

This applies to settings, environment variables and wrappers chosen for one
version of a fast-moving harness, especially when a converter carries the
configuration forward. Each original choice was reasonable: it was measured
or traced against the version then installed.

## Observations and explanation

In [one OpenCode host's move from 1.x to 2.5.1](../experiences/opencode-host-tuning-across-a-major-upgrade.md):

- The launcher's Code Mode flag
  [no longer existed](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-a-code-mode-flag-the-new-version-ignored),
  and Code Mode ran by default. The recorded rule that only [MCP tools](../concepts/glossary.md#mcp-tool) collapse
  into Code Mode was also out of date.
- The prune setting, the language-server switch and the formatter rationale
  [described removed or changed behavior](../experiences/opencode-host-tuning-across-a-major-upgrade.md#example-settings-whose-subject-was-removed).
  The new version dropped the prune key with only a diagnostic.
- Choices aimed at problems the new version still had held up: the
  project-database split, the shared MCP supervisor and the test queue.

The mechanism is an inference from this one case. Configuration conversion
preserves keys and values but not the reasons for them. A no-op setting causes
no error, so nothing prompts a recheck.

## Applying the lesson

- Warning signs: a converted configuration; an environment flag with
  `EXPERIMENTAL` in its name; a decision record that cites source lines or
  binary offsets from an older version; a disable switch that has never been
  exercised since the upgrade.
- Check each choice by asking whether its subject still exists, whether its
  default changed, and whether its measured premise still holds. Read the new
  source or run a probe; do not rely on the old record.
- When the setting no longer matters, record that in the decision record
  rather than silently deleting the setting. The old rationale still explains
  why later readers should not re-enable the behavior if it returns.
- Exception: a setting that only restates the new default is harmless. Rechecking
  it is still worthwhile when other choices depend on its premise, as a context
  cap did on the prune decision.

## Evidence and confidence

- Source quality: strong for the version facts, from the pinned
  [v2.5.1 source](../library/opencode-v2-5-1-source.md) and a binary search.
  First-hand and private for the host's decisions; this note publishes them
  only in generalized form.
- Independent reproduction: none. One host, one upgrade, one recheck.
- Applicability: partial for other harnesses and upgrades. The case shows
  silent staleness in one harness; it does not show how often that happens.
- Limitations: a single case supports this as a scoped caution, not as an
  anti-pattern.

## Related research and revision

Supports
[host configuration changes what loads](../library/charcoal/charcoal-tool-surface.md#host-configuration-changes-what-loads):
the [Charcoal](../concepts/glossary.md#charcoal) report asks for a host run before choosing a Code Mode setting,
and this case shows why that run should be repeated after an upgrade.

Extends
[retire duplicate controls by tracing what they protect](retire-duplicate-controls.md#insight-and-context):
that lesson asks what a control protects before removing it. This case adds
that after an upgrade the protected behavior may itself be gone, so a setting
can protect nothing even though nothing duplicates it. Revise
this lesson if other harness upgrades show tuning carried over correctly
without a recheck, or if harnesses begin warning loudly about ignored settings.
