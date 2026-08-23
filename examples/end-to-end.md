# End-to-End Example: From Direction to Thesis

This is a **hypothetical** AI research workflow. It demonstrates artifact handoff; **no measured results are invented**.

## 1. academic-research-assistant — classify the stage

User state:
- direction: multimodal sentiment analysis;
- problem idea: model performance appears sensitive to noisy visual features;
- Baseline: unknown / not provided;
- experiments: none;
- proposal due later;
- target venue: unknown / not provided;
- school rubric: unknown / not provided.

Router output:
- stage: direction fixed, **no Baseline**;
- blocker: no reproducible starting point;
- route: `academic-tailor`;
- next action: collect recent reproducible candidate Baselines and compatible datasets/metrics.

## 2. academic-tailor — build the method plan

Assume the user later supplies three candidate papers and code repositories. The workflow would:
1. score the candidates for task fit, reproducibility, architecture clarity, compute, and extensibility;
2. choose one defensible Baseline;
3. identify a bottleneck such as noisy/irrelevant visual features only if literature or local evidence supports it;
4. shortlist Modules such as gating, cross-modal attention variants, or noise-aware regularization with proper attribution;
5. propose combinations such as `Baseline + A`, `Baseline + B`, `Baseline + A + B`;
6. design Comparison and Ablation experiments;
7. keep every expected improvement labeled as a hypothesis until runs exist.

Research Asset handoff:
- Baseline: selected candidate + provenance;
- Modules: A/B candidates + compatibility notes;
- experiments: planned matrix;
- contribution: provisional, evidence pending.

## 3. research-proposal — turn the idea into planned work

With a Baseline and candidate method, `research-proposal` builds:
- title and scope;
- background and evidence-supported gap;
- objectives and research questions;
- Work Package 1: Baseline reproduction and bottleneck diagnosis;
- Work Package 2: targeted Module design/integration;
- technical route: data → Baseline → modification → Comparison/Ablation → evidence;
- feasibility/risks;
- milestone schedule;
- defense Q&A.

Because experiments are not yet complete, wording stays in future/plan tense: “will evaluate”, “plans to compare”, “is expected to test”.

## 4. research-paper — organize real evidence after experiments

Later, suppose the user supplies actual experiment tables, ablations, and example outputs. `research-paper` then:
- profiles the chosen venue or uses a generic structure;
- reconstructs Problem → Method → Evidence → Contribution;
- creates a Figure-first plan;
- maps main results to Comparison, components to Ablation, and concrete behavior to Case Study;
- produces a Claim-Evidence Matrix;
- drafts only sections whose claims are supported by supplied observations;
- flags missing robustness/efficiency/sensitivity evidence when the intended claim requires it.

No result value appears in this example because no real result table was supplied.

## 5. master-thesis — integrate multiple work packages

Assume the student eventually has:
- Work I: reproducible Baseline + targeted noise-handling Module;
- Work II: a genuinely related extension that builds on or complements Work I;
- school template/scoring rubric.

`master-thesis` would:
1. build the Requirement Matrix;
2. inventory Work I/II and assess their genuine connection;
3. design a coherent thesis storyline and Table of Contents;
4. make the literature review converge to the shared thesis problem;
5. assign method/experiment/analysis evidence to each work chapter;
6. identify figure/experiment gaps against the rubric;
7. run blind-review, citation, formatting, and consistency checks.

If the two works are actually unrelated, the skill must not fabricate a Method-I → Method-II inheritance chain. It should instead propose a truthful common scope or flag coherence risk.

## Lifecycle summary

`academic-research-assistant` → `academic-tailor` → `research-proposal` → `research-paper` → `master-thesis`

At every transition the Research Asset carries only known facts, provenance, hypotheses, evidence, and explicit unknowns.
