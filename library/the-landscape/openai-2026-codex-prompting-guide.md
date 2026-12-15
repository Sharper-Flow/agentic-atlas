+++
id = "openai-2026-codex-prompting-guide"
title = "OpenAI's Codex prompting guide: tools the model was trained on"
source = "MacCallum, N., Fioca, B. (OpenAI). Codex Prompting Guide. 2026-02-25. https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide"
kind = "vendor documentation"
date = "2026-02-25"
topics = ["the-landscape", "cost-and-models"]
related = ["anthropic-bash-tool"]
+++

# OpenAI's Codex prompting guide: tools the model was trained on

## Scope and currency

- Source date: 2026-02-25, written for the GPT-5-series Codex models. Last checked 2026-12-15. The guide names `gpt-5.3-codex`, since deprecated; OpenAI's [apply_patch guide](https://developers.openai.com/api/docs/guides/tools-apply-patch) still lists the tool for later models. Recheck when a newer Codex guide appears.
- The guide states the vendor's training and recommendations. It publishes no comparison of trained and untrained tool formats.
- Topics: [The landscape](../../TOPICS.md#the-landscape), [Cost and models](../../TOPICS.md#cost-and-models).

## Evidence

### OpenAI says the model performs best with the tools it was trained on

- Vendor statements, [Tools](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide#tools): "We strongly recommend using our exact `apply_patch` implementation as the model has been trained to excel at this diff format. For terminal commands we recommend our `shell` tool, and for plan/TODO items our `update_plan` tool should be most performant."
- [Dedicated terminal-wrapping tools](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide#dedicated-terminal-wrapping-tools): results are best "when the name of the tool, the arguments, and the output are as close as possible to those from the underlying command, so it's as in-distribution as possible for the model (which was primarily trained using a dedicated terminal tool)."
- [Other custom tools](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide#other-custom-tools-web-search-semantic-search-memory-etc): "The model hasn't necessarily been post-trained to excel at these tools"; for semantic search, MCP or other custom tools the guide recommends precise names and arguments.
- Source quality: direct evidence of the vendor's stated training targets and advice; limited evidence of effect size, since no measurements are given.
- Independent reproduction: unknown.
- Applicability: OpenAI Codex models used through the Responses API or a custom harness. The guide recommends Codex's tool shapes when a builder wires the model into a different harness; it does not forbid that use.
- Relations: supports [Anthropic's built-in bash schema](anthropic-bash-tool.md#claudes-bash-tool-schema-is-built-into-the-model) — two vendors describe models trained on specific tool interfaces; the statements are independent but neither publishes a measured comparison.
