# Synthetic first requests: omp and OpenCode

On 2026-12-16 UTC, Atlas captured two fresh first requests per harness
against a local stub. In this setup, omp's system text plus tool definitions
were larger than OpenCode's. The counts describe a synthetic
[context](../../TOPICS.md#context) proxy, not model cost or task quality.

| Measure | omp 19.4.11 | OpenCode 2.5.1 |
| --- | ---: | ---: |
| System text, characters / tokens | 14,372 / 3,414 | 6,679 / 1,507 |
| Compact tool JSON, characters / tokens | 20,605 / 5,401 | 13,522 / 2,821 |
| System + tools, separately encoded, characters / tokens | 34,977 / 8,815 | 20,201 / 4,328 |
| Compact messages JSON, characters / tokens | 14,871 / 3,636 | 6,912 / 1,654 |
| Whole wire body, characters / tokens | 35,616 / 9,069 | 20,560 / 4,503 |
| Tool definitions | 11 | 12 |

Tokens use `tiktoken` 0.14.0 `o200k_base` as a common proxy, not a billing count.
The sum encodes system text and compact tool JSON separately; JSON wrapping and
token boundaries mean it is not the whole-body count.

## Method and results

The [probe](probe.py) sent the same synthetic greeting request to `mock-model`
through a loopback OpenAI-compatible stub. Both harnesses had fresh homes and
blank projects and default tools. Both model configurations specified 128,000
context tokens and 1,024 output tokens. OpenCode ran standalone; omp used
offline and ephemeral-session flags.
The stub returned a short fixed answer and requested no tool calls.

All four trials exited successfully. Each selected request had one system and
one user message; messages and tools matched across the two trials of each
harness. The user text matched, though omp added a date and working-directory
reminder. Private inspection found no unrelated project or personal context.
The probe selected the unique tool-bearing request to `/v1/chat/completions`
with the configured model and the exact prompt in a user message. Of the
POSTs the stub parsed, omp sent one; OpenCode sent two and the second matched.
The first OpenCode POST was not identified or counted in the comparison.

omp advertised `read`, `bash`, `edit`, `eval`, `glob`, `grep`, `task`, `wait`,
`todo`, `web_search`, and `write`. OpenCode advertised `edit`, `glob`, `grep`,
`question`, `read`, `shell`, `skill`, `subagent`, `webfetch`, `websearch`,
`write`, and `execute`. omp's edit definition advertised Hashline; OpenCode's
advertised exact text replacement. No edit was executed, so these definitions
do not establish editing reliability. A larger tool surface may offer different
capabilities as well as more request text.

This capture **extends** Advance's
[constructed omp baseline](../../library/advance/harness/first-requests.md#pi-and-omp-counts-used-library-construction-instead-of-capture)
with a wire request under different conditions. It also **qualifies** the
[five-tool OpenCode capture](../../library/advance/harness/first-requests.md#four-single-stub-captures-measured-main-request-characters):
this OpenCode request had 12 tools. The experiment does not isolate why the
surfaces differ. It measures neither [cost](../../TOPICS.md#cost-and-models)
nor accepted work, and has no independent replication. Real models, projects,
configurations, and later versions may produce different requests.

## Reproduce offline

To check the probe's input and isolation guards without either CLI, run
`python3 -B -m unittest discover -s examples/first-request -p test_probe.py`
from the repository root. The [tests](test_probe.py) use synthetic inputs.

Pre-stage an absolute `INPUTS` directory outside any checkout with the probe as
`probe.py`, executable `omp` and `opencode` binaries, `pkg/` containing
`tiktoken==0.14.0` and its dependencies, and `encoding/` containing the cached
`o200k_base` data. Install `pkg/` with `pip install --target` for CPython 3.13
on Linux x86_64, because `tiktoken` ships a compiled extension. Fill `encoding/`
by loading `o200k_base` once with `TIKTOKEN_CACHE_DIR` set to it. Preload
`python:3.13-slim`; no installer or network access is needed during the run.
Keep inspection output private.

```sh
docker run --rm --pull never --network none --read-only --user "$(id -u):$(id -g)" \
  --cap-drop ALL --security-opt no-new-privileges \
  --tmpfs /lab:exec,mode=1777 --tmpfs /tmp:exec \
  --mount "type=bind,src=$INPUTS,dst=/inputs,readonly" \
  -w /lab -e HOME=/tmp -e PYTHONPATH=/inputs/pkg \
  -e TIKTOKEN_CACHE_DIR=/inputs/encoding python:3.13-slim \
  python -B /inputs/probe.py --omp /inputs/omp --opencode /inputs/opencode --inspect
```

The reported run used Linux x86_64, Python 3.13.17 and a read-only container
with writable `/lab` and `/tmp` tmpfs mounts. The
[omp release](https://github.com/can1357/oh-my-pi/releases/tag/v19.4.11)
Linux x64 binary SHA-256 was
`677e13a5741fbb7b5485799f90e2c5493d3aec9cc22ccb98bd8fe81cdac344e7`;
the installed OpenCode binary matched the executable in the
[OpenCode 2.5.1 Linux x64 archive](https://github.com/anomalyco/opencode/releases/download/v2.5.1/opencode-linux-x64.tar.gz)
byte for byte. Its executable SHA-256 was
`68a16c6e3c1ee6d1872bfdc8d5f42aeedfed863cfff3fc4a69e895678d9e025b`.
The image digest was
`python@sha256:27b7c9d4f13ca20bb1170148f02095d50a5dfce1f7f2dabf5ca273727e43b7ea`.
