+++
id = "gnu-grep-exit-status"
title = "GNU grep exit status"
source = "https://www.gnu.org/software/grep/manual/html_node/Exit-Status.html"
kind = "documentation"
date = ""
topics = ["verification"]
related = ["cli-interface-guidelines"]
+++

# GNU grep exit status

## Scope and currency

Source date and manual version unknown; checked 2026-12-14. A GNU grep or manual
revision may change applicability. Topic: [verification](../TOPICS.md#verification).

## Evidence

### GNU grep distinguishes no match from error with a quiet-mode exception

The GNU grep manual, [section 2.3](https://www.gnu.org/software/grep/manual/html_node/Exit-Status.html),
states that normally status 0 means a selected line, 1 no selected lines, and 2
an error. With `-q`, a selected line yields 0 even if an error occurred. Other
grep implementations may use error statuses above 2.

This vendor manual is authoritative for the documented GNU grep contract, not
an observed run. Applicability to other commands or grep implementations is
partial or unknown. Executable artifact availability, functional status and
independent reproduction are unknown. No comparative result is established.
This claim qualifies [the CLI guidelines' exit-code recommendation](cli-interface-guidelines.md#cli-guidelines-recommend-success-and-failure-exit-codes)
— section 2.3; a no-match status is nonzero but not a failure.
