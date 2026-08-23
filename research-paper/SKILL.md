---
name: research-paper
description: Use when AI or computer-science methods and experiments need to be organized into a journal or conference paper, including venue-aware structure, figures, comparisons, ablations, case studies, and claim-evidence checks.
---

# Research Paper

## Overview
Turn research assets into a paper whose structure, figures, experiments, and claims match the evidence. The source-derived paper skeleton and three experiment families are preserved; deceptive comparison or wording imitation is not.

Read: [integrity](../references/academic-integrity.md), [experiment design](../references/experiment-design.md), [paper structure](../references/paper-structure.md), [research story](../references/research-story.md), and the [SCI paper template](../templates/sci-paper-template.md).

## When to Use
Use for SCI/conference paper planning, section design, target-venue adaptation, experiment organization, Figure-first planning, Comparison/Ablation/Case Study design, or transforming completed research assets into draftable sections.

## Workflow
1. Build a target-venue profile from author guidelines and recent same-task papers when available.
2. Build a reference-structure matrix: section order, information density, figure/table types, and experiment families.
3. Reconstruct the contribution: Problem → Method → Evidence → Contribution.
4. Check that every claimed contribution has a validating experiment.
5. Create a **Figure-first** plan before long prose.
6. Build the experiment evidence map:
   - **Comparison** for overall competitiveness;
   - **Ablation** for component effects;
   - **Case Study** for concrete behavior;
   - efficiency/robustness/sensitivity when claims require them.
7. Draft Method from actual implementation details.
8. Draft Experiments from actual protocols and observations.
9. Draft Introduction and Related Work to motivate only the supported problem/contribution.
10. Draft Abstract and Conclusion last.
11. Run **Claim-Evidence** and consistency checks.
12. Run venue-format and submission checklist.

Target-paper imitation is limited to **information density**, section granularity, figure/table types, and argument order. Never copy wording or use a published paper as a sentence template.

## Output Contract
Return:
1. Venue profile or generic-structure notice.
2. Reference-structure matrix.
3. Paper storyline and contribution list.
4. Figure Plan.
5. Experiment Evidence Map.
6. Detailed section outline.
7. Claim-Evidence Matrix.
8. Draftable content for sections supported by provided evidence.
9. Missing evidence/experiment list.
10. Pre-submission checklist.

## Missing Information
- No venue → use the generic structure and state what remains venue-dependent.
- No full papers → state that venue/style analysis is based on limited evidence.
- No experiments → generate an experiment plan, not result prose.
- Mixed protocols → separate tables or qualify conclusions rather than presenting direct equivalence.

## Common Mistakes
- Writing Abstract/Introduction before the contribution and evidence are stable.
- Calling a selected Case Study “random”.
- Mixing literature-reported and locally reproduced numbers without labels.
- Using only weak baselines or incomparable protocols.
- Claiming novelty because two known Modules were placed together without checking related work.
