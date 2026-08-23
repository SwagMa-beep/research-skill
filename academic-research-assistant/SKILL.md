---
name: academic-research-assistant
description: Use when an AI or computer-science research request spans multiple stages, the user is unsure what to do next, or the task must be routed among method design, proposal, paper, and thesis workflows.
---

# Academic Research Assistant

## Overview
Route research work to the right specialist skill and maintain a compact Research Asset summary. **Route before drafting** large artifacts.

## Research Asset
Track only what is known:
- task/direction;
- problem and evidence;
- Baseline and reproduction status;
- Modules/method;
- datasets/metrics;
- experiments/results;
- target venue;
- school template/rubric;
- work packages/publications;
- current risks and missing evidence.

## Routing Table
| Observable state | Route |
|---|---|
| **direction unclear** | clarify scope and missing assets before specialist routing |
| direction fixed + **no Baseline** or asks for baseline/modules/method improvement | `academic-tailor` |
| method/research idea exists + **preparing proposal** | `research-proposal` |
| method/experiments exist + **preparing submission** | `research-paper` |
| multiple work packages / school requirements + **preparing graduation** | `master-thesis` |

Mixed-stage requests use the earliest blocking stage first. Example: proposal due soon but no defensible Baseline → `academic-tailor`, then `research-proposal`.

## Child Skill Contracts
- `academic-tailor`: Baseline → bottleneck → Module → Combination → experiment → contribution.
- `research-proposal`: planned research → objectives/questions → technical route → experiments → feasibility/schedule.
- `research-paper`: evidence → venue-aware storyline/figures/experiments → Claim-Evidence → draftable sections.
- `master-thesis`: local rubric → work packages → linkage → TOC/chapter evidence → blind-review checks.

## Output Contract
Return:
1. Current research stage.
2. Known Research Assets.
3. Missing/blocking assets.
4. Selected child skill and reason.
5. Immediate next action.
6. Updated Research Asset summary after the child workflow returns.

## Guardrails
- An ambiguous “help me write a paper” request is classified before drafting.
- Missing experiments route to planning/evidence work; do not invent Results.
- Missing school rules produce generic thesis guidance only.
- Integrity constraints from [academic integrity](../references/academic-integrity.md) apply across every route.
