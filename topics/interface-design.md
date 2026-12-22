# Interface design

[Subject map](../TOPICS.md#interface-design) — How can agents develop a fitting interface direction and check what they render?

The sources offer practical cases and opinions, not a representative study of late-2026 design trends. The company posts describe their own products; the checklist, essay and forum discussion report personal judgments. They do not establish that any design workflow improves outcomes.

## How should a design direction start?

A **proposal**, not a tested finding: specify the audience, their tasks, the subject and the intended tone before choosing visual treatment. Ask for distinct rendered options when the direction is uncertain, and have a person choose or redirect them. A checklist can expose recurring problems, but should not determine a universal style.

- [Kappa](../library/the-landscape/kappa-2026-claudisation-of-design.md#a-polished-default-can-conceal-unmade-design-choices) argues that polished defaults can conceal choices no one deliberately made.
- [Finley's guide](../library/the-landscape/finley-2026-llm-ui-smells.md#avoiding-one-default-can-yield-another), a largely AI-generated checklist written for agents, warns that an alternative to a familiar default can itself become predictable.
- [Forum participants](../library/the-landscape/hacker-news-2026-llm-ui-smells.md#commenters-disagree-about-checklists-and-decoration) warn that checklists can date and argue decoration may contribute to a product's feel. [Other participants](../library/the-landscape/hacker-news-2026-llm-ui-smells.md#audience-and-experience-affect-the-design-task) advocate audience and tone first and attention to experienced users. These are opinions, not comparative tests.

## How can a design system evolve without drift?

A **proposal**: treat direction-setting and consistent application as separate jobs. Explore and compare rendered directions with a person who can choose; then apply the chosen direction through shared components and tokens. Revisit the direction deliberately rather than treating consistency as proof that the direction is right.

[Linear](../library/the-landscape/aufmann-heckel-2026-linear-refresh.md#linear-used-rendered-experimentation-and-shared-tokens) reports in-app palette experiments, shared token values and agent-assisted prototypes of alternatives. [SquaredUp](../library/the-landscape/richey-2026-squaredup-refresh.md#squaredup-describes-rebuilding-a-shared-design-foundation) reports exploring alternatives and rebuilding shared sizes, spacing and type. Neither compares this division of jobs with another approach.

## Should working software look like a marketing page?

The evidence is too narrow to establish a general divergence. In two product accounts, [Linear](../library/the-landscape/aufmann-heckel-2026-linear-refresh.md#linear-describes-preserving-density-while-reducing-visual-competition) describes preserving density with quieter visual structure, and [SquaredUp](../library/the-landscape/richey-2026-squaredup-refresh.md#squaredup-reports-a-denser-dashboard-and-two-visual-styles) describes denser dashboards. SquaredUp also offers a decorative glass style. Neither account measures an industry trend or compares a product interface with marketing pages.

## What should an agent check before claiming completion?

A **proposal**: an agent that changes a visual interface should view its rendered result before claiming completion. Check relevant viewport sizes and states, including normal, empty and error states where applicable. Report what was viewed, what remains unchecked and any limits of the viewing tool. A person should review the chosen direction when the decision belongs to them. Viewing is not proof of usability, accessibility or task completion.

[Karpathy's visual-world case](../library/the-landscape/karpathy-2026-visual-world.md#a-visual-world-build-exposed-a-slow-screenshot-based-audit) reports that screenshot-based auditing was slow and missed problems in one generated 3D scene. It supports caution about visual checks, not a measured benefit from this proposal.

## Which accessibility guidance is current?

[W3C's introduction](../library/the-landscape/w3c-2026-wcag-3-introduction.md#w3c-recommends-meeting-wcag-22-while-wcag-3-remains-a-draft) identifies WCAG 2 as the current standard and advises meeting WCAG 2.2 success criteria now to prepare for WCAG 3. WCAG 3 is an incomplete draft. The guidance does not determine a product's legal obligations.

## Adjacent guides

[Verification](verification.md) · [Human supervision](human-supervision.md) · [The landscape](the-landscape.md)
