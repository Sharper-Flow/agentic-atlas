+++
id = "anthropic-bash-tool"
title = "Anthropic's bash tool: a schema built into the model"
source = "https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/bash-tool"
kind = "vendor documentation"
date = ""
topics = ["the-landscape"]
related = ["openai-2026-codex-prompting-guide"]
+++

# Anthropic's bash tool: a schema built into the model

## Scope and currency

Live documentation with no publication date; last checked 2026-12-15 for tool version `bash_20250124`. Recheck when Anthropic publishes a new bash tool version. Topics: [The landscape](../../TOPICS.md#the-landscape).

## Evidence

### Claude's bash tool schema is built into the model

- Vendor statement: "A bash tool definition has two required fields, `type` and `name`, and the name must be `bash`. The tool is schema-less: you don't provide an `input_schema`, because the schema is built into Claude's model and can't be modified" ([Parameters](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/bash-tool)).
- Interpretation (Atlas): the model, not the client application, holds this tool's interface. A harness can run the commands however it chooses but cannot reshape the call.
- Source quality: direct evidence of the documented interface; no measurement of how Claude performs with this tool compared with a custom shell tool.
- Applicability: Claude models that support the documented tool version, called through Anthropic's API.
- Relations: supports [OpenAI's trained-tool guidance](openai-2026-codex-prompting-guide.md#openai-says-the-model-performs-best-with-the-tools-it-was-trained-on) — independent vendors, same kind of statement, no measured comparison in either.
