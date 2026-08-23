---
name: research-proposal
description: Use when an AI or computer-science research direction must be turned into an opening proposal, research plan, technical route, feasibility argument, schedule, or defense preparation.
---

# Research Proposal

## Overview
Turn an existing research direction or idea into a defensible proposal. Proposal language describes **planned work** and expected contributions; it never converts unperformed experiments into completed facts.

Read: [integrity](../references/academic-integrity.md), [research story](../references/research-story.md), [experiment design](../references/experiment-design.md), and use the [proposal template](../templates/proposal-template.md).

## When to Use
Use for opening/qualifying proposals, proposal reports, research objectives, research contents, technical routes, innovation/contribution planning, feasibility, schedules, and defense Q&A.

If the main need is to discover a Baseline or method combination, use `academic-tailor` first.

## Source Boundary
The user-provided source contains the heading **Appendix 6** for a proposal template, but the **full template body is not available** in the readable material used here. Therefore the repository template is an engineering abstraction from the source's Chapter 28 proposal logic, not a verbatim Appendix 6 reconstruction.

## Workflow
1. Normalize title, task, scope, and terminology.
2. State background and the evidence-supported problem.
3. Organize literature gap without inventing citations.
4. Define research objectives.
5. Convert objectives into answerable research questions.
6. Specify proposed method and Baseline relationship.
7. Split the work into research contents/work packages.
8. Build a technical route from input → method → experiment → evidence.
9. Design experiments, controls, metrics, ablations, and failure meanings.
10. State expected contributions with calibrated claim strength.
11. Analyze feasibility: data, code, compute, schedule, and risks.
12. Build milestones and schedule.
13. Check consistency among problem, objective, method, experiment, and contribution.
14. Prepare likely defense questions and concise answer points.

Use **future tense** or equivalent planning language for anything not yet completed: “will evaluate”, “plans to compare”, “is expected to test”.

## Output Contract
Return:
1. Title and scope normalization.
2. Proposal storyline.
3. Background and gap.
4. Objectives and research questions.
5. Research contents/work packages.
6. Method and technical route.
7. Experiment Matrix.
8. Expected contributions.
9. Feasibility, risks, and fallback plans.
10. Schedule and milestones.
11. Defense Q&A list.
12. Template-ready proposal draft when enough evidence exists.

## Missing Information
- Missing literature → describe a search plan; do not invent a gap.
- Missing Baseline → route to `academic-tailor` or mark the method as unresolved.
- Missing experiments/results → keep claims as hypotheses/plans.
- Missing school template → use the generic template and label it pending local calibration.

## Common Mistakes
- Treating expected performance as an observed result.
- Using a broad social motivation as if it were a specific research gap.
- Listing “innovations” that have no experiment capable of verifying them.
- Making the technical route a diagram of tools rather than a chain of research evidence.
- Ignoring the user's school-specific headings when they are provided.
