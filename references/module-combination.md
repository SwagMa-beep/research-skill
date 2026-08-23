# Module Combination

A **Combination** is a planned Baseline-plus-Module configuration evaluated under a stated hypothesis.

## Combination Matrix
For each candidate such as `Baseline + A`, `Baseline + B`, `Baseline + A + B`, record:
- hypothesis;
- bottleneck addressed;
- expected mechanism;
- implementation complexity;
- compute cost;
- dependency between Modules;
- comparison control;
- ablation route;
- priority;
- failure meaning.

## Priority heuristic
Start with single-Module variants, then combinations only when individual behavior is understood. Rank by expected information gain, scientific plausibility, cost, and ability to isolate causality.

## Failure analysis
A failed Combination is useful when it tells you that the mechanism is wrong, the interface is incompatible, the training regime is unstable, or the cost/benefit is poor. Record the reason instead of hiding the run.
