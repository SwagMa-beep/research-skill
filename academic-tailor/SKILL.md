---
name: academic-tailor
description: Use when an AI or computer-science research task has a direction but needs a defensible Baseline, bottleneck analysis, candidate modules, method combinations, ablations, or contribution framing.
---

# Academic Tailor

## Overview
Construct a research idea from a defensible **Baseline**, targeted **Modules**, controlled **Combinations**, and evidence. The source-inspired “academic tailoring” idea is used as an engineering workflow, not as permission to manipulate comparisons or invent a story.

Read first: [integrity](../references/academic-integrity.md), [baseline selection](../references/baseline-selection.md), [module selection](../references/module-selection.md), [module combination](../references/module-combination.md), [research story](../references/research-story.md), and [experiment design](../references/experiment-design.md).

## When to Use
Use for baseline/model selection, “how can I improve this model?”, module mining, combination design, innovation-point analysis, or method planning before a proposal/paper.

Do not use as the primary skill for writing a complete proposal, submission, or thesis.

## Workflow
1. Frame task, dataset, metrics, constraints, and available evidence.
2. Build and score Baseline candidates. Separate **reported literature results** from **local reproduction results**.
3. If no defensible Baseline exists, **stop combination work** and return a search/reproduction plan.
4. Decompose the selected Baseline and identify observable bottlenecks.
5. Mine Modules tied to those bottlenecks; check interface, cost, attribution, and novelty risk.
6. Build single-module then multi-module Combination candidates with explicit hypotheses.
7. Rank by scientific plausibility, information gain, compute cost, and ablation clarity.
8. Design Comparison, Ablation, and relevant Case Study experiments.
9. Apply Contribution Reconstruction: Problem → Method → Evidence → Contribution.
10. Run an **integrity stop** before any strong novelty, SOTA, or causal claim.

## Output Contract
Return, in order:
1. Baseline recommendation and evidence limits.
2. Baseline decomposition and bottlenecks.
3. Module Matrix.
4. Combination Matrix with priority.
5. Experiment and ablation plan.
6. Contribution Canvas and Claim-Evidence gaps.
7. Risks, failure conditions, and next experiment.

Use the reusable [idea canvas](../templates/research-idea-canvas.md), [baseline analysis](../templates/baseline-analysis.md), [module matrix](../templates/module-matrix.md), [experiment matrix](../templates/experiment-matrix.md), and [contribution canvas](../templates/contribution-canvas.md) when helpful.

## Missing Information
- Abstract/snippet only → state that implementation and compatibility evidence is limited.
- No code/reproduction → do not imply reproducibility.
- No results → generate hypotheses and experiments, not result prose.
- Unknown compute budget → rank options conditionally by cost.

## Common Mistakes
- Choosing a baseline because it is easy to beat rather than scientifically relevant.
- Treating a borrowed Module as original.
- Combining modules before diagnosing a bottleneck.
- Comparing non-equivalent settings without disclosure.
- Turning a plausible mechanism into a factual claim before evidence exists.
