# ADLC model

Status: proposal

The model is the part meant to stay stable. Tools, templates and stage
guides can change without changing it. Part of the
[agentic development lifecycle](README.md).

## Nouns

| Noun | What it is | Lifetime | Authoritative |
| --- | --- | --- | --- |
| Spec | The durable description of what the product is and must keep being | Life of the product | Yes |
| Rule | One must-hold statement in the spec, with its enforcer | Until superseded | Yes |
| Decision | A record of a consequential choice: what, why, rejected options, enforcer | Until superseded; kept after for history | Yes, while current |
| Plan | Working material for one change: options, research, questions, sequencing | One change | No |
| Question | An open item that blocks a decision, with its owner | Until answered | No |
| Zone | A place with one trust level: `spec/` or `planning/` | Life of the repository | Set by zone |
| Mode | The stance a project is in, which sets which zones exist | Changes rarely | Not applicable |

The spec is made of rules, decisions and descriptive reference (domain
glossary, data model, contracts, operating limits). Plans and questions live
only in the planning zone, or outside the repository.

## Verbs

| Verb | From | To | Who acts | Who approves |
| --- | --- | --- | --- | --- |
| Capture | Conversation or research | Planning zone | Agent | No one |
| Decide | Open question with options | Decision record (draft) | Agent drafts | Domain owner |
| Promote | Draft decision or rule | Spec | Agent | Reviewer or owner, in one reviewed change |
| Supersede | Current rule or decision | Replaced by a newer one | Agent | Owner |
| Discard | Planning material | Version history only | Agent | No one, by default |
| Check | Any record | Pass or a specific rejection | Deterministic code | Not applicable |
| Retire | A control or gate | Removed, with its protection traced | Agent | Owner |

## Invariants

1. Nothing in `planning/` is cited as current truth by the spec or by
   implementation. The spec may link a decision's rejected options only
   through the decision record.
2. Every rule names an enforcer or a review owner.
3. A decision is either current or superseded, never edited into a new
   meaning. Superseding links both ways.
4. A promotion moves content in one reviewed change and removes or marks the
   planning source in the same change.
5. A checker rejects; it never edits content. Judgment about what belongs
   stays with the agent and owner.
6. A summary of the spec never becomes a second authority. When a summary
   and its source disagree, the source wins and the summary is fixed.

## The Git analogy and its limit

Git keeps a small object model of blobs, trees, commits and references that
has changed little, while the commands and workflows around it keep evolving.
The ADLC aims for the same split: stable nouns and verbs, replaceable tools.
This is an analogy for design intent, not evidence that the model is right;
see [Evidence and hypotheses](evidence.md).
