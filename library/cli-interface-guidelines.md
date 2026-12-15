+++
id = "cli-interface-guidelines"
title = "Command Line Interface Guidelines"
source = "https://clig.dev/"
kind = "practitioner guidance"
date = ""
topics = ["information-organization", "verification"]
related = []
+++

# Command Line Interface Guidelines

## Scope and currency

Aanand Prasad, Ben Firshman, Carl Tashian and Eva Parish authored this guide.
Publication date and revision are unknown; checked 2026-12-14. A guide revision
or changed CLI environment could make recommendations stale. Topics:
[information organization](../TOPICS.md#information-organization) and
[verification](../TOPICS.md#verification).

## Evidence

### CLI guidelines recommend a parser and separated output streams

In [The Basics](https://clig.dev/#the-basics), the authors recommend an
argument-parsing library where possible, primary output and anything
machine-readable on stdout, and log messages and errors on stderr. In
[Output](https://clig.dev/#output), they
prioritize human-readable output, recommend machine-readable output where
compatible with usability, and suggest `--plain` when human formatting breaks
line-based scripting. They also recommend formatted JSON when `--json` is passed.

These are practitioner recommendations for CLI interfaces, not a demonstrated
universal contract. The guide calls The Basics essential and later sections
nice-to-haves, and accepts departures a program's authors judge justified. Its
[philosophy](https://clig.dev/#human-first-design) is human-first and it does
not address model or agent callers, so applicability to them is unknown. The
guide is available; a tested implementation, comparative method and independent
reproduction of these recommendations are unknown.

### CLI guidelines recommend success and failure exit codes

In [The Basics](https://clig.dev/#the-basics), the authors recommend zero on
success and nonzero on failure, mapping nonzero codes to the most important
failure modes.

This is practitioner guidance, not a universal command contract. The guide is
available; tested implementations, comparative method and independent
reproduction are unknown. Applicability depends on the command and its callers.
[GNU grep's specific exit status contract](gnu-grep-exit-status.md#gnu-grep-distinguishes-no-match-from-error-with-a-quiet-mode-exception)
qualifies this general recommendation: GNU grep documents a no-match status and
a `-q` exception.

### CLI guidelines recommend noninteractive input behavior

In [Interactivity](https://clig.dev/#interactivity), the authors recommend
prompting only when stdin is a terminal and disabling prompts with
`--no-input`; when required input is then missing, the command should fail and
tell the user how to pass it as a flag.

This is practitioner guidance, not proof that existing commands comply.
Applicability depends on the command's interface and callers. The guide is
available; tested implementations, comparative method and independent
reproduction are unknown.
