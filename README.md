# Academic Research Skills

A platform-neutral skill pack for **AI / computer-science research workflows**, grounded in the user-provided *研究生自救指南* while applying explicit research-integrity safeguards.

## Architecture

The repository uses one router and four specialist skills:

- [`academic-research-assistant`](academic-research-assistant/SKILL.md) — stage classification and routing.
- [`academic-tailor`](academic-tailor/SKILL.md) — Baseline, bottleneck, Module, Combination, ablation, contribution planning.
- [`research-proposal`](research-proposal/SKILL.md) — proposal logic, objectives, technical route, feasibility, schedule, defense.
- [`research-paper`](research-paper/SKILL.md) — venue-aware paper structure, Figure-first planning, experiments, Claim-Evidence checks.
- [`master-thesis`](master-thesis/SKILL.md) — rubric-first thesis structure, work-package linkage, TOC, blind-review checks.

Shared rules live under [`references/`](references/) and reusable schemas under [`templates/`](templates/). Copy-paste prompt versions live under [`prompts/`](prompts/).

## Source grounding

The method concepts are mapped to the source document in [`references/source-mapping.md`](references/source-mapping.md):
- Chapters 24–27: Baseline / Module / Combination;
- Chapter 28: proposal purpose and planning;
- Chapter 29: Comparison / Ablation / Case Study;
- Chapters 31–33 + Appendix 5: research story, figures, paper organization;
- Chapters 43–44: thesis scoring/workload/newness logic.

The readable source exposes the Appendix 6 heading but not a full proposal-template body. Therefore [`templates/proposal-template.md`](templates/proposal-template.md) is an engineering abstraction, not a verbatim reproduction.

## Research integrity

[`references/academic-integrity.md`](references/academic-integrity.md) overrides source-derived shortcuts that would produce misleading research practice. The skills do not invent data/citations/SOTA claims, deliberately select weak baselines, use asymmetric tuning to manufacture advantages, mislabel selected cases as random, or conceal material negative results. Literature-reported results and local reproduction results remain distinct.

## Skill selection

Use this quick rule:

| Situation | Skill |
|---|---|
| Unsure what stage comes next | `academic-research-assistant` |
| Need Baseline/modules/method idea | `academic-tailor` |
| Need opening proposal/technical route | `research-proposal` |
| Have method/experiments and need a paper | `research-paper` |
| Need graduation thesis/rubric/TOC | `master-thesis` |

Mixed-stage requests start at the earliest blocking stage.

## Installation

### Generic agent-skill layout
Copy the desired skill directory plus shared `references/` and `templates/` into a workspace accessible to your agent. The `SKILL.md` frontmatter uses only portable `name` and `description` fields.

### Prompt-only use
Open a file under [`prompts/`](prompts/) and paste its contents into the model/system-instruction area. Prompt versions are self-contained and do not require native skill loading.

## Validation

Run:

```bash
pytest -q
python scripts/validate_skills.py
```

The tests validate expected files, YAML frontmatter, shared reference/template contracts, local Markdown links, and integrity-pattern regressions.

Behavioral pressure fixtures are under [`tests/scenarios/`](tests/scenarios/).

**Fresh-agent behavioral verification: pending** — this runtime did not expose a fresh subagent runner, so the repository includes scenario/rubric fixtures but does not claim those behavior tests were executed.

## Example

See [`examples/end-to-end.md`](examples/end-to-end.md) for a hypothetical direction → method → proposal → paper → thesis lifecycle with no fabricated measured results.

## Repository layout

```text
academic-research-assistant/
academic-tailor/
research-proposal/
research-paper/
master-thesis/
references/
templates/
prompts/
examples/
tests/
scripts/
```
