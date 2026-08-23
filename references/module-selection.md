# Module Selection

## Definition
A **Module** is a detachable component or targeted modification that can be inserted into, substituted within, or wrapped around a Baseline.

## Compatibility checklist
For each Module record:
- source and attribution;
- target bottleneck or purpose;
- input/output shape and representation compatibility;
- training-objective compatibility;
- extra data or supervision required;
- added compute, latency, memory, or parameters;
- whether it can be independently ablated;
- novelty overlap with nearby literature.

## Novelty check
Ask: is the proposed change merely reuse, a real structural adaptation, a new interaction between components, or a new mechanism? Only claim novelty at the level supported by evidence.

## Ranking
Prefer Modules that address an identified bottleneck, have a plausible mechanism, fit the Baseline cleanly, and can be tested with an isolated ablation.
