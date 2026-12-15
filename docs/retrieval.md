# Manual retrieval checks

Use this lightweight check on an actual batch of curated notes, not on imagined
records. Markdown is the source of truth; Graphify is optional. This is a
manual method, not software or an automation requirement.

1. Select the batch and record its scope.
2. Choose applicable prompts, adapting their terms to the batch. Prompts are
   research questions that guide navigation, not inputs to Graphify or another
   tool:
   - What evidence argues against independent verification, or identifies its costs?
   - When does delegation cost more than its benefit per accepted result?
   - Which results depend on a tool or model version?
   - Where do sources disagree, and on what conditions?
3. Before navigating, list from the curated notes the expected source records
   and specific claims for each prompt, including contrary evidence and
   disagreement. Record when the notes contain no relevant evidence; do not
   invent an expected answer.
4. Navigate linked Markdown for each prompt. Record what was found, missed or
   returned without relevance, and the time or effort spent. Check claims in
   their source notes rather than treating a link as evidence by itself.
5. If using Graphify, update the graph after notes change as described in the
   [README](../README.md#navigate-with-graphify). For the same prompts, navigate
   with `graphify explain` and `graphify path` from the notes and headings each
   prompt points to. Compare expected and retrieved records and claims,
   misses, false positives, and time or effort with Markdown. Report a lack of
   relevant evidence separately from a retrieval miss.

For a navigation baseline, the [verification question](../questions/questions.md#how-are-results-independently-checked-and-escalated)
links directly to [Verification](../TOPICS.md#verification) in Markdown. With
Graphify 0.9.130 and backend `none`, the path from
`How are results independently checked and escalated?` to `Verification` ran
through files in five edges. Do not assume heading-to-heading edges or infer
claim labels from a graph path; inspect the linked notes.
