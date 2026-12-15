+++
id = "boluk-2026-snapcompact"
title = "Snapcompact: SoTA compaction — instant, local, free. Pick 3"
source = "Can Bölük, Snapcompact: SoTA compaction — instant, local, free. Pick 3, 2026-06-10. https://blog.can.ac/2026/06/10/snapcompact/"
kind = "practitioner experiment"
date = "2026-06-10"
topics = ["context", "state-concurrency-and-recovery", "cost-and-models"]
related = ["oh-my-pi", "kwartler-2026-guardrail-survival-self-summarization"]
+++

# Snapcompact: carrying compacted context as text bitmaps

## Scope and currency

- Source date: 2026-06-10. Last checked: 2026-12-15.
- Author: Can Bölük, the maintainer of the omp coding agent. The post
  appears under Stencil Labs branding, and the technique ships in omp as the
  `@oh-my-pi/snapcompact` package, added to the repository the same day
  ([Oh My Pi record](oh-my-pi.md#the-maintainer-published-harness-experiments-and-shipped-them-as-packages)).
  The author therefore has a product interest in the result. At omp v19.6.1
  the settings reference lists the default compaction order as `remote,
  snapcompact, handoff, shake, soft`, so snapcompact runs when provider-side
  compaction is unavailable or fails
  ([settings, line 937](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/docs/settings.md#L937)).
- Models: the post names Claude Fable 5, Claude Opus 4.8, GPT-5.5 and
  Gemini 3.5 Flash for the API grid, and a local Qwen2.5-VL-7B-Instruct for
  representation probes. Provider billing formulas, image downscaling and
  vision stacks are material conditions; a change to any of them can make the
  cost and accuracy figures stale.
- Task: extractive question answering over SQuAD v1.1 passages, not coding
  work. Topics: [context](../TOPICS.md#context),
  [state, concurrency and recovery](../TOPICS.md#state-concurrency-and-recovery),
  [cost and models](../TOPICS.md#cost-and-models).
- Artifacts: the post links its evaluation code to `can1357/omp`, which
  returned HTTP 404 from the GitHub API on 2026-12-15. The research scripts,
  including `final.py`, and prompt files exist in the public repository at
  [`packages/snapcompact/research` in omp v19.6.1](https://github.com/can1357/oh-my-pi/tree/5ab17fa19e9128932c8cf8a923704e82870fd913/packages/snapcompact/research).
  The post says that location holds per-question records, but Atlas found no
  committed per-question result files there and did not run the scripts.

## Evidence

### Summary-based compaction scored far below a text bitmap for three of four models in an extractive QA test

- Claim and locator: the author packed SQuAD passages into chunks, asked 30
  questions per chunk, and compared four carriers: the verbatim text, a
  handoff document, compaction, and the text rendered into pixel-font PNG
  images. In the published script, compaction for GPT-5.5 is OpenAI's remote
  compaction; for the other three models it is a summary the same model
  writes from a compaction prompt
  ([`final.py`, lines 176–207](https://github.com/can1357/oh-my-pi/blob/5ab17fa19e9128932c8cf8a923704e82870fd913/packages/snapcompact/research/final.py#L176-L207)). Models answered `UNREADABLE` when they
  could not extract a fact. The first grid reports SQuAD F1
  ([Thinking…](https://blog.can.ac/2026/06/10/snapcompact/#thinking)):

  | Carrier | Fable 5 | Opus 4.8 | GPT-5.5 | Gemini 3.5 Flash |
  |---|---|---|---|---|
  | Text (ceiling) | 0.904 | 0.911 | 0.861 | 0.898 |
  | Handoff | 0.540 | 0.248 | 0.368 | 0.889 |
  | Compact | 0.406 | 0.000 | 0.896 | 0.000 |
  | Image, 6×10 font, colored by sentence | 0.882 | 0.601 | 0.822 | 0.805 |

  The author reports that from those summaries Gemini answered `UNREADABLE`
  240 times out of 240 and Opus 209 times, and summarizes that "the summaries
  preserve what you were doing, not what you knew"
  ([token table and conclusions](https://blog.can.ac/2026/06/10/snapcompact/#tokens-inputoutputthinking)).
  OpenAI's remote compaction scored 0.896, close to its text ceiling. The
  scores are answer F1, not a count of facts retained.
- Source quality: a single author's practitioner experiment with prompts and
  scripts available but no published per-question data in the public tree.
  The number of runs per cell, variance and retries are not reported.
- Independent reproduction: unknown. The post states that `final.py`
  reproduces the API grid for about $35 without a cache; Atlas has not run it.
- Applicability: partial. Extractive recall of passage facts is one thing a
  coding agent needs after compaction; the test does not measure task
  outcome, constraint compliance or accepted work.
- Limitations: the image carrier did not reach the text ceiling for Opus 4.8
  in this grid. The headline figure uses several tuned renderers, including
  `6×12 dim` for the Fable 5 cost result. A separate renderer, `doc-8on16`,
  aligned to the vision patch grid, is reported as setting "new records on
  5/6 models", but the post shows that grid only in an interactive figure,
  so Atlas has not checked its per-model values.
- Relations: **supports**
  [Rules survived summarization more often than prominence-matched facts, but most were still dropped](intent/kwartler-2026-guardrail-survival-self-summarization.md#rules-survived-summarization-more-often-than-prominence-matched-facts-but-most-were-still-dropped)
  — [Bölük, token table](https://blog.can.ac/2026/06/10/snapcompact/#tokens-inputoutputthinking);
  Kwartler et al. found that few incidental facts survived one strong
  summarization, and this post reports that summaries written from a
  compaction prompt left Opus 4.8 and Gemini 3.5 Flash at 0.000 F1, with
  209 and 240 abstentions. The tasks, models and measures differ,
  and this post does not test rules, so it bears only on the fact side of
  that comparison.

### Image carriers cut input tokens while decoding output rose for some models

- Claim and locator: the author reports that a 1568×1568 PNG holds about
  40,000 characters in a 6×10 font, roughly 10,000 text tokens, billed as
  3,279 image tokens (opening section of the
  [post](https://blog.can.ac/2026/06/10/snapcompact/)). In the first grid,
  image input was 11,816 tokens against 37,793 for text on the Anthropic
  models. Output changed by model: with the 6×10 colored image, Fable 5's
  output rose from 2,410 to 10,437 tokens, while Opus 4.8's fell from 931 to
  877. The author attributes Fable's rise to reasoning while decoding the
  image, calls it about five times the text output "in this example", and
  says that at Anthropic output prices "the decode tax can eat the input
  savings in a single pass"
  ([token table](https://blog.can.ac/2026/06/10/snapcompact/#tokens-inputoutputthinking)).
  The headline figure reports a full-run cost for Fable 5 of $1.67 with
  snapcompact against $3.31 with plain text at F1 parity after renderer
  tuning, and context carried falling from 170K to 46K tokens.
- Evidence and conditions: costs are per run of the stated corpus and
  questions, at list prices the post prints; GPT-5.5 bills a flat ~2,900
  tokens per image, so density effects differ by provider.
- Source quality: author-reported, with the per-run costs visible in the first
  grid; the headline cost comparison is in an interactive figure.
- Independent reproduction: unknown.
- Limitations: the author notes that the decode happens once per compaction,
  not every turn, and that the test sizes (about 40K tokens) are smaller than
  the contexts at which agents usually compact. Whether savings hold across a
  long session with repeated compaction is not measured.

### A local vision model formed similar answer states from text and image carriers

- Claim and locator: on Qwen2.5-VL-7B-Instruct with one SQuAD chunk and 12
  questions, the author compared hidden states at the last prompt token for
  the text and image versions of each question. After centering per carrier,
  matched pairs had cosine 0.66 at layer 19 against −0.06 for mismatched
  pairs, and nearest-neighbour retrieval matched the same question 12 of 12
  times from layer 2 onward. For one question, aligning glyphs to the
  28×28-pixel token windows and repeating lines raised the probability of
  one answer-token fragment, read from a visual patch's hidden state through
  the model's output head, from 0.39 to 1.00; all six renderings produced
  the correct answer
  ([Two carriers, one state](https://blog.can.ac/2026/06/10/snapcompact/#two-carriers-one-state)).
- Source quality: a white-box probe on one model, one chunk and 12 questions;
  the probability result is one illustrated question and measures a token
  fragment, not the probability of generating the full answer.
- Independent reproduction: unknown; the post says these runs need a local
  GPU.
- Applicability: mechanism evidence for one open model. It does not show that
  frontier models process images the same way.

## Findings

- The post documents a change in the author's position: the author had held
  that frequent compaction signals a bad plan, but reports that sessions now
  routinely exceed 500K tokens and that "compaction stays"
  ([The case against compaction](https://blog.can.ac/2026/06/10/snapcompact/#the-case-against-compaction)).
- In this extractive QA test, answer quality depended on the compaction
  method: OpenAI's remote compaction scored 0.896 F1, the model-written
  summaries 0.000 to 0.406, and the 6×10 bitmap carrier 0.601 to 0.882.

## Hypotheses

- Carrying discarded history as images may preserve facts that prose summaries
  drop, at lower input cost. Counterevidence would be a coding-task evaluation
  where image carriers fail to improve accepted results or constraint
  compliance over a good summary at equal total cost, or a provider change that
  removes the image-token price advantage.
