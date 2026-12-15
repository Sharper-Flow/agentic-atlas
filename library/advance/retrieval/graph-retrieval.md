+++
id = "advance-retrieval-graph-retrieval"
title = "Advance review of semantic organization and graph retrieval"
source = "https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md"
kind = "research report"
date = "2026-12-11"
topics = ["information-organization", "context"]
related = ["advance-retrieval-naming", "charcoal-agent-tooling"]
+++

# Advance review of semantic organization and graph retrieval

## Scope and currency

This December 2026 Advance review compares lexical, embedding and graph retrieval for code and text; checked 2026-12-14. New evaluations, model versions or corrected source reports may change its conclusions. Topics: [Information organization](../../../TOPICS.md#information-organization), [Context](../../../TOPICS.md#context).

## Evidence

### Retrieval families have different failure modes

The Advance review reports that no retrieval family wins across tasks. Structural tools can help find hidden or multi-hop dependencies, while graph query cost, agents skipping an optional tool and failures on null queries can offset the benefit. In one graph-tool study the agent used the tool only 42% of the time, the prompt changed mid-study and figures were inconsistent. In text retrieval, graph construction cost far more than plain vector indexing. [Findings and limitations](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md#L11-L27), [graph and text comparisons](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md#L40-L50).

Among the code-graph studies, the review reports that [RepoGraph](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md#L44) gave a 32.8% average relative gain in resolve rate across four frameworks (Agentless 27.3 to 29.7), while flattened two-hop context hurt (26.0%). The author read RepoGraph only in part.

supports: [Locating a file is not resolving an issue](../../charcoal/10-agent-tooling.md#locating-a-file-is-not-resolving-an-issue) — Advance review, line 44; both are secondary accounts of the same RepoGraph paper, not independent evidence. Advance gives the 32.8% relative gain and the two-hop figure; Charcoal, from a reviewer report, calls the gains modest and says flattened multi-hop information was sometimes worse.

Source quality is limited: the author [read pages through a summarizing fetch tool](https://github.com/Sharper-Flow/Advance/blob/1b9ad6b937ebe029b6e14bfd380ba45185abfd21/backstock/research/semantic-graph-retrieval/semantic-organization-and-graph-retrieval.md#L5), not the original papers line by line, and flags that several 2026 preprint identifiers need rechecking. Artifact status and independent reproduction are unknown. The report applies to agent-output stores only indirectly; it does not show that a particular graph helps them. It **qualifies** [the naming review's reported navigation benefits](naming.md#names-and-navigation-aids-have-different-evidence) because retrieval performance depends on the task and method.
