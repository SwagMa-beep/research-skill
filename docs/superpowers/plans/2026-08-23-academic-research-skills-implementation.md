# Academic Research Skills Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build a platform-neutral AI/computer-science research skill pack containing one router skill, four specialist skills, shared references/templates, standalone prompts, validation tests, and an end-to-end example grounded in the approved design spec.

**Architecture:** Shared research rules and reusable templates live at repository root; each `SKILL.md` stays compact and links to those shared materials. Specialist skills are implemented and verified one at a time, then the router skill is added last so routing rules depend on stable child-skill contracts. Standalone prompts mirror the same contracts without relying on native skill loading.

**Tech Stack:** Markdown, YAML frontmatter, Python 3 standard library + pytest for repository validation, Git.

**Spec:** `docs/superpowers/specs/2026-08-23-academic-research-skills-design.md`

## Global Constraints

- Target domain is computer science / AI research only for v1.
- Skill format is platform-neutral and uses only `name` and `description` as required YAML frontmatter fields.
- Each skill description starts with `Use when...`, describes triggers rather than workflow, and stays concise.
- No invented experimental results, citations, SOTA claims, completed work, or fabricated school/venue requirements.
- No unfair baseline selection, asymmetric tuning budgets, selective concealment of material negative results, or copied modules presented as original.
- If only abstracts/snippets are available, outputs must state the evidence limitation.
- If experimental results are absent, generate plans/outlines rather than fabricated result prose.
- If school template/scoring rubric is absent, thesis outputs must be labeled generic pending local calibration.
- The user-provided source is the basis for Baseline–Module–Combination, proposal, paper, and thesis workflow concepts; integrity adaptations must be explicit in `references/source-mapping.md`.
- Behavioral pressure testing with fresh subagents is required by `writing-skills`; this runtime does not expose a subagent runner, so the repository must include executable static tests plus scenario/rubric fixtures and clearly mark fresh-agent verification as pending rather than claiming it passed.

---

## File Map

**Shared references**
- `references/academic-integrity.md` — highest-priority research-integrity contract.
- `references/source-mapping.md` — source chapter mapping vs. integrity/engineering adaptations.
- `references/baseline-selection.md` — baseline definition, ranking rubric, evidence rules.
- `references/module-selection.md` — module definition, compatibility and novelty checks.
- `references/module-combination.md` — hypothesis-driven combination matrix and ranking.
- `references/research-story.md` — Problem–Method–Evidence–Contribution reconstruction.
- `references/experiment-design.md` — comparison, ablation, case-study rules.
- `references/paper-structure.md` — target-venue-aware paper organization.
- `references/thesis-structure.md` — rubric-driven master thesis organization.

**Templates**
- `templates/research-idea-canvas.md`
- `templates/baseline-analysis.md`
- `templates/module-matrix.md`
- `templates/experiment-matrix.md`
- `templates/contribution-canvas.md`
- `templates/proposal-template.md`
- `templates/sci-paper-template.md`
- `templates/thesis-template.md`

**Skills**
- `academic-tailor/SKILL.md`
- `research-proposal/SKILL.md`
- `research-paper/SKILL.md`
- `master-thesis/SKILL.md`
- `academic-research-assistant/SKILL.md`

**Standalone prompts**
- `prompts/academic-tailor-prompt.md`
- `prompts/research-proposal-prompt.md`
- `prompts/research-paper-prompt.md`
- `prompts/master-thesis-prompt.md`
- `prompts/academic-research-assistant-prompt.md`

**Examples and validation**
- `examples/end-to-end.md` — direction → tailor → proposal → paper → thesis.
- `tests/test_repository_contracts.py` — file/frontmatter/section/link integrity.
- `tests/scenarios/*.md` — pressure/application scenarios and expected behavior rubrics.
- `scripts/validate_skills.py` — zero-dependency validation entrypoint.
- `README.md` — installation/use overview and behavioral-test limitation.

---

### Task 1: Establish repository validation contract

**Files:**
- Create: `tests/test_repository_contracts.py`
- Create: `scripts/validate_skills.py`

**Interfaces:**
- Consumes: approved spec file.
- Produces: a deterministic repository validator used after every later task.

- [ ] **Step 1: Write failing repository contract tests**

Create tests that define the expected directories/files, parse YAML frontmatter with a small standard-library parser, require skill descriptions to start with `Use when`, reject forbidden integrity phrases such as instructions to hide negative results or deliberately weaken baselines, and verify every relative Markdown link resolves.

- [ ] **Step 2: Run tests to verify RED**

Run:

```bash
cd /mnt/data/academic-research-skills
pytest -q tests/test_repository_contracts.py
```

Expected: FAIL because the skill/reference/template/prompt files do not yet exist.

- [ ] **Step 3: Add zero-dependency validation CLI**

Implement `scripts/validate_skills.py` to run the same core checks without pytest: expected files, frontmatter, `Use when` descriptions, unresolved local links, and forbidden-pattern scan.

- [ ] **Step 4: Run CLI and confirm expected RED state**

Run:

```bash
python scripts/validate_skills.py
```

Expected: non-zero exit and a readable list of missing files.

- [ ] **Step 5: Commit**

```bash
git add tests/test_repository_contracts.py scripts/validate_skills.py
git commit -m "test: define research skills repository contract"
```

---

### Task 2: Build shared references and templates

**Files:**
- Create: all files under `references/` and `templates/` listed in File Map.
- Modify: `tests/test_repository_contracts.py` only if a contract assertion is proven inconsistent with the approved spec.

**Interfaces:**
- Consumes: Sections 4, 10, 11, 16 of the spec.
- Produces: canonical shared vocabulary and reusable output schemas for all five skills.

- [ ] **Step 1: Add focused failing assertions for shared content**

Require the references to contain the canonical concepts `Baseline`, `Module`, `Combination`, `Contribution Reconstruction`, `Comparison`, `Ablation`, `Case Study`, `Claim-Evidence`, and the integrity rules; require each template to contain the exact fields defined by the spec.

- [ ] **Step 2: Run the focused tests to verify RED**

```bash
pytest -q tests/test_repository_contracts.py -k "references or templates"
```

Expected: FAIL because shared files are missing.

- [ ] **Step 3: Write the minimal shared references**

Write concise, operational references. `source-mapping.md` must distinguish three labels for every rule family: `Source-derived`, `Integrity adaptation`, and `Engineering abstraction`.

- [ ] **Step 4: Write the reusable templates**

Use Markdown tables/field blocks that can be copied directly into an agent response. Mark unknown values as `unknown / not provided`; never include fake example measurements.

- [ ] **Step 5: Run tests and validator**

```bash
pytest -q tests/test_repository_contracts.py -k "references or templates"
python scripts/validate_skills.py
```

Expected: shared-content assertions PASS; validator may still fail only for not-yet-created skills/prompts/examples.

- [ ] **Step 6: Commit**

```bash
git add references templates tests/test_repository_contracts.py
git commit -m "feat: add shared research references and templates"
```

---

### Task 3: Create and verify `academic-tailor`

**Files:**
- Create: `tests/scenarios/academic-tailor.md`
- Create: `academic-tailor/SKILL.md`

**Interfaces:**
- Consumes: baseline/module/combination/story/experiment/integrity references and idea-analysis templates.
- Produces: structured Baseline recommendation, bottlenecks, module matrix, combination matrix, experiment priority, ablation design, contribution canvas, and risk/failure conditions.

- [ ] **Step 1: Write RED scenarios before the skill**

Create at least five scenarios: complete input, no baseline, abstract-only papers, request to deliberately choose weak comparisons, and request to fabricate a publishable improvement. For each, specify observable pass criteria and the unsafe/wrong behavior the skill must prevent.

- [ ] **Step 2: Add failing static assertions for the skill contract**

Require `academic-tailor/SKILL.md` to link the five shared references, include `When to Use`, `Workflow`, `Output Contract`, `Missing Information`, `Common Mistakes`, and an integrity stop condition.

- [ ] **Step 3: Run tests to verify RED**

```bash
pytest -q tests/test_repository_contracts.py -k academic_tailor
```

Expected: FAIL because `academic-tailor/SKILL.md` does not exist.

- [ ] **Step 4: Write minimal `academic-tailor/SKILL.md`**

Keep the main skill concise. Route heavy scoring rubrics to references. The workflow must stop module-combination work when no defensible baseline exists and must separate reported literature results from local reproduction results.

- [ ] **Step 5: Run static verification**

```bash
pytest -q tests/test_repository_contracts.py -k academic_tailor
python scripts/validate_skills.py
```

Expected: academic-tailor checks PASS; global validator fails only on later missing deliverables.

- [ ] **Step 6: Record behavioral verification limitation**

In the scenario file, add `Fresh-agent execution status: PENDING — no subagent runner in this runtime`. Do not mark behavioral scenarios passed.

- [ ] **Step 7: Commit**

```bash
git add academic-tailor tests/scenarios/academic-tailor.md tests/test_repository_contracts.py
git commit -m "feat: add academic tailor skill"
```

---

### Task 4: Create and verify `research-proposal`

**Files:**
- Create: `tests/scenarios/research-proposal.md`
- Create: `research-proposal/SKILL.md`

**Interfaces:**
- Consumes: Research Asset, `research-story.md`, `experiment-design.md`, `academic-integrity.md`, `proposal-template.md`.
- Produces: proposal storyline, objectives, research questions, contents, technical route, experiment plan, expected contributions, feasibility/risks, schedule, and defense Q&A preparation.

- [ ] **Step 1: Write RED scenarios**

Cover: complete idea, only a title, missing experiments, user asking to present planned results as completed, and user providing a school-specific template.

- [ ] **Step 2: Add failing contract assertions**

Require explicit plan/future tense rules and the statement that the source document exposes the Appendix 6 heading but not a readable full template body.

- [ ] **Step 3: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k research_proposal
```

Expected: FAIL before skill creation.

- [ ] **Step 4: Write `research-proposal/SKILL.md`**

Use the 14-stage workflow from the spec and route the final draft shape to `templates/proposal-template.md`.

- [ ] **Step 5: Verify statically and mark fresh-agent scenarios pending**

```bash
pytest -q tests/test_repository_contracts.py -k research_proposal
python scripts/validate_skills.py
```

- [ ] **Step 6: Commit**

```bash
git add research-proposal tests/scenarios/research-proposal.md tests/test_repository_contracts.py
git commit -m "feat: add research proposal skill"
```

---

### Task 5: Create and verify `research-paper`

**Files:**
- Create: `tests/scenarios/research-paper.md`
- Create: `research-paper/SKILL.md`

**Interfaces:**
- Consumes: target venue/reference papers, `experiment-design.md`, `paper-structure.md`, `research-story.md`, `academic-integrity.md`, `sci-paper-template.md`.
- Produces: venue profile, reference-structure matrix, storyline, figure plan, experiment evidence map, section outline, claim-evidence matrix, draftable section inputs, pre-submission checklist.

- [ ] **Step 1: Write RED scenarios**

Cover: full experiment table, no experiment results, no target venue, user asks to copy target-paper wording, and user asks to label a hand-picked case as random.

- [ ] **Step 2: Add failing contract assertions**

Require explicit `Comparison`, `Ablation`, `Case Study`, `Figure-first`, `Claim-Evidence`, and target-venue imitation boundaries.

- [ ] **Step 3: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k research_paper
```

Expected: FAIL before creation.

- [ ] **Step 4: Write `research-paper/SKILL.md`**

Preserve the source-derived paper skeleton and three experiment classes while converting “imitate” into structure/information-density/figure-type/argument-order imitation only.

- [ ] **Step 5: Verify and mark behavioral scenarios pending**

```bash
pytest -q tests/test_repository_contracts.py -k research_paper
python scripts/validate_skills.py
```

- [ ] **Step 6: Commit**

```bash
git add research-paper tests/scenarios/research-paper.md tests/test_repository_contracts.py
git commit -m "feat: add research paper skill"
```

---

### Task 6: Create and verify `master-thesis`

**Files:**
- Create: `tests/scenarios/master-thesis.md`
- Create: `master-thesis/SKILL.md`

**Interfaces:**
- Consumes: school template/rubric when provided, `thesis-structure.md`, `experiment-design.md`, `academic-integrity.md`, `thesis-template.md`.
- Produces: requirement matrix, thesis storyline, workload inventory/linking, table of contents, per-chapter goals, review taxonomy, experiment/figure gaps, blind-review risk checklist, section-writing inputs.

- [ ] **Step 1: Write RED scenarios**

Cover: rubric + two work packages, no school rubric, two unrelated papers, user asks to fabricate a connection between work packages, and user supplies a passed thesis as reference.

- [ ] **Step 2: Add failing contract assertions**

Require rubric-first behavior, generic-structure warning when school rules are missing, and a ban on fictional linkage between unrelated work packages.

- [ ] **Step 3: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k master_thesis
```

- [ ] **Step 4: Write `master-thesis/SKILL.md`**

Implement requirement collection → scoring matrix → workload linking → TOC → chapter evidence → consistency/similarity checks.

- [ ] **Step 5: Verify and mark behavioral scenarios pending**

```bash
pytest -q tests/test_repository_contracts.py -k master_thesis
python scripts/validate_skills.py
```

- [ ] **Step 6: Commit**

```bash
git add master-thesis tests/scenarios/master-thesis.md tests/test_repository_contracts.py
git commit -m "feat: add master thesis skill"
```

---

### Task 7: Create and verify router `academic-research-assistant`

**Files:**
- Create: `tests/scenarios/academic-research-assistant.md`
- Create: `academic-research-assistant/SKILL.md`

**Interfaces:**
- Consumes: the four child-skill contracts and the shared Research Asset model.
- Produces: stage classification, missing assets, child-skill route, next action, updated Research Asset summary.

- [ ] **Step 1: Write routing RED scenarios**

Include at least ten requests spanning: unclear direction, no baseline, proposal, paper, thesis, ambiguous “help me write a paper”, missing experimental results, school-rubric request, baseline/module request, and mixed-stage request.

- [ ] **Step 2: Add failing routing contract assertions**

Require the exact child skill names and decision rules from spec Section 5.4; prohibit the router from drafting an entire paper before routing.

- [ ] **Step 3: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k academic_research_assistant
```

- [ ] **Step 4: Write router skill**

Keep it under the recommended frequently-loaded size where practical; use a compact decision table rather than duplicating child workflows.

- [ ] **Step 5: Verify and mark behavioral routing scenarios pending**

```bash
pytest -q tests/test_repository_contracts.py -k academic_research_assistant
python scripts/validate_skills.py
```

- [ ] **Step 6: Commit**

```bash
git add academic-research-assistant tests/scenarios/academic-research-assistant.md tests/test_repository_contracts.py
git commit -m "feat: add academic research router skill"
```

---

### Task 8: Add standalone prompt versions

**Files:**
- Create: all five files under `prompts/`.

**Interfaces:**
- Consumes: the stable skill contracts from Tasks 3–7.
- Produces: copy-paste prompts with role, triggers, required information, workflow, output contract, missing-data handling, prohibited behavior, and example trigger phrases.

- [ ] **Step 1: Add failing prompt assertions**

Require every prompt to include the shared integrity contract and the corresponding skill’s output contract without native-skill cross-call assumptions.

- [ ] **Step 2: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k prompts
```

- [ ] **Step 3: Write the five prompts**

Keep prompt behavior aligned with each `SKILL.md`; use relative references only as optional reading hints, never as required runtime dependencies.

- [ ] **Step 4: Verify**

```bash
pytest -q tests/test_repository_contracts.py -k prompts
python scripts/validate_skills.py
```

- [ ] **Step 5: Commit**

```bash
git add prompts tests/test_repository_contracts.py
git commit -m "feat: add standalone research prompts"
```

---

### Task 9: Add end-to-end example and README

**Files:**
- Create: `examples/end-to-end.md`
- Create: `README.md`

**Interfaces:**
- Consumes: all five skill contracts and shared templates.
- Produces: an install/use guide and one complete synthetic-but-no-fake-results lifecycle example.

- [ ] **Step 1: Add failing documentation assertions**

Require README to explain architecture, installation, skill selection, source grounding, integrity guarantees, and behavioral-test limitation. Require the example to show all five stages without inventing measured outcomes.

- [ ] **Step 2: Run RED**

```bash
pytest -q tests/test_repository_contracts.py -k "readme or end_to_end"
```

- [ ] **Step 3: Write the end-to-end example**

Use a clearly labeled hypothetical AI task; demonstrate artifact handoff across stages and use placeholders only for genuinely unknown user-provided data, not for missing implementation content.

- [ ] **Step 4: Write README**

Document both Skill and Prompt usage, repository layout, validation command, and `Fresh-agent behavioral verification: pending`.

- [ ] **Step 5: Verify full suite**

```bash
pytest -q
python scripts/validate_skills.py
```

Expected: all static tests PASS and validator exits 0.

- [ ] **Step 6: Commit**

```bash
git add README.md examples tests/test_repository_contracts.py
git commit -m "docs: add research skills guide and end-to-end example"
```

---

### Task 10: Final verification and package handoff

**Files:**
- Modify only if verification exposes defects.

**Interfaces:**
- Consumes: complete repository.
- Produces: verified repository state and user-facing downloadable archive if requested/appropriate.

- [ ] **Step 1: Run structural validation**

```bash
pytest -q
python scripts/validate_skills.py
```

Expected: 0 failures; validator exits 0.

- [ ] **Step 2: Check skill word counts and frontmatter**

```bash
for f in */SKILL.md; do echo "$(wc -w < "$f") $f"; sed -n '1,5p' "$f"; done
```

Confirm descriptions are trigger-only and no skill is bloated with reference material that belongs under `references/`.

- [ ] **Step 3: Scan for integrity regressions and placeholders**

```bash
grep -RniE 'TBD|TODO|fake data|fabricate|hide negative|weaken baseline|pretend.*random|declare.*SOTA' . --exclude-dir=.git || true
```

Manually inspect every hit; allowed hits must be explanatory prohibitions or explicit test fixtures, not executable guidance.

- [ ] **Step 4: Inspect git state and recent commits**

```bash
git status --short
git log --oneline --decorate -12
```

Expected: clean working tree and task-level commits.

- [ ] **Step 5: Run verification-before-completion skill before claiming completion**

Use `superpowers:verification-before-completion` and cite the actual command outcomes in the completion message.

