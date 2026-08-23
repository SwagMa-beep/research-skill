# Baseline Selection

## Definition
A **Baseline** is the defensible starting method against which proposed changes are understood and evaluated. It may be a standard model or a recent open/reproducible paper implementation.

## Candidate rubric
Score each candidate 1–5 on:
- task match;
- dataset and metric compatibility;
- code availability and reproducibility;
- architecture clarity;
- compute feasibility;
- extensibility and module insertion points;
- recency and community relevance;
- strength of the reported result.

Do not optimize only for the strongest number. A slightly older but reproducible, well-understood baseline can be better for research iteration than an opaque result that cannot be reproduced.

## Evidence provenance
Keep separate columns for:
- **reported result** from the source paper;
- **local reproduction** result under the user's environment;
- environment differences;
- confidence in reproduction.

## Selection rule
Choose the baseline that is strong enough to be meaningful, reproducible enough to be testable, and structurally clear enough to support controlled modification.

## Stop condition
If no candidate is defensible, stop downstream combination work and return a baseline-search/reproduction plan first.
