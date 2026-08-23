# Experiment Design

## 1. Comparison
**Question:** Is the complete method competitive under a fair protocol?

Requirements:
- same dataset/split/metric where possible;
- comparable preprocessing and evaluation;
- clear provenance for literature-reported vs local reproduction results;
- disclose non-equivalent settings;
- include strong and relevant baselines rather than cherry-picking only weak ones.

## 2. Ablation
**Question:** Which component causes which effect?

Default matrix:
- Baseline
- Baseline + A
- Baseline + B
- Baseline + A + B

Add interaction, sensitivity, efficiency, or robustness tests when a contribution depends on them.

## 3. Case Study
**Question:** What does the method do on concrete examples beyond aggregate metrics?

State how cases were selected. “Random” is used only when selection was genuinely random. If examples are illustrative or hand-picked, say so.

## Claim-Evidence rule
Every experimental section must state the hypothesis, control, variable, metric, observation, and what failure would mean. Do not write result prose before observations exist.
