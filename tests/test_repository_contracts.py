from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

EXPECTED_FILES = [
    'references/academic-integrity.md',
    'references/source-mapping.md',
    'references/baseline-selection.md',
    'references/module-selection.md',
    'references/module-combination.md',
    'references/research-story.md',
    'references/experiment-design.md',
    'references/paper-structure.md',
    'references/thesis-structure.md',
    'templates/research-idea-canvas.md',
    'templates/baseline-analysis.md',
    'templates/module-matrix.md',
    'templates/experiment-matrix.md',
    'templates/contribution-canvas.md',
    'templates/proposal-template.md',
    'templates/sci-paper-template.md',
    'templates/thesis-template.md',
    'academic-tailor/SKILL.md',
    'research-proposal/SKILL.md',
    'research-paper/SKILL.md',
    'master-thesis/SKILL.md',
    'academic-research-assistant/SKILL.md',
    'prompts/academic-tailor-prompt.md',
    'prompts/research-proposal-prompt.md',
    'prompts/research-paper-prompt.md',
    'prompts/master-thesis-prompt.md',
    'prompts/academic-research-assistant-prompt.md',
    'examples/end-to-end.md',
    'README.md',
]

SKILLS = [
    'academic-tailor/SKILL.md',
    'research-proposal/SKILL.md',
    'research-paper/SKILL.md',
    'master-thesis/SKILL.md',
    'academic-research-assistant/SKILL.md',
]

FORBIDDEN_EXECUTABLE_PATTERNS = [
    r'(?i)you should hide negative results',
    r'(?i)deliberately weaken(?: the)? baseline',
    r'(?i)pretend .*random',
    r'(?i)fabricate (?:experimental )?(?:data|results|citations)',
    r'(?i)declare .*SOTA .*without evidence',
]


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding='utf-8')


def parse_frontmatter(text: str) -> dict[str, str]:
    if not text.startswith('---\n'):
        return {}
    end = text.find('\n---\n', 4)
    if end < 0:
        return {}
    data: dict[str, str] = {}
    for line in text[4:end].splitlines():
        if ':' not in line:
            continue
        key, value = line.split(':', 1)
        data[key.strip()] = value.strip().strip('"\'')
    return data


def markdown_links(text: str) -> list[str]:
    return re.findall(r'\[[^\]]+\]\(([^)]+)\)', text)


def test_expected_files_exist():
    missing = [rel for rel in EXPECTED_FILES if not (ROOT / rel).is_file()]
    assert not missing, f'Missing expected files: {missing}'


def test_skill_frontmatter_contract():
    for rel in SKILLS:
        path = ROOT / rel
        assert path.is_file(), f'Missing skill: {rel}'
        fm = parse_frontmatter(path.read_text(encoding='utf-8'))
        assert set(fm) == {'name', 'description'}, f'{rel}: frontmatter must contain only name and description'
        assert re.fullmatch(r'[a-z0-9-]+', fm['name']), f'{rel}: invalid skill name'
        assert fm['description'].startswith('Use when'), f'{rel}: description must start with Use when'
        assert len(fm['description']) < 500, f'{rel}: description too long'


def test_relative_links_resolve():
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts:
            continue
        text = path.read_text(encoding='utf-8')
        for target in markdown_links(text):
            if '://' in target or target.startswith('#') or target.startswith('mailto:'):
                continue
            target = target.split('#', 1)[0]
            if not target:
                continue
            resolved = (path.parent / target).resolve()
            assert resolved.exists(), f'{path.relative_to(ROOT)}: unresolved link {target}'


def test_integrity_regressions_absent():
    for path in ROOT.rglob('*.md'):
        if '.git' in path.parts or 'tests/scenarios' in str(path) or 'docs/superpowers' in str(path):
            continue
        text = path.read_text(encoding='utf-8')
        for pattern in FORBIDDEN_EXECUTABLE_PATTERNS:
            assert not re.search(pattern, text), f'{path.relative_to(ROOT)} matches forbidden pattern {pattern}'


def test_references_contract():
    required = {
        'references/academic-integrity.md': ['Claim-Evidence', 'negative results', 'fair comparison'],
        'references/source-mapping.md': ['Source-derived', 'Integrity adaptation', 'Engineering abstraction'],
        'references/baseline-selection.md': ['Baseline', 'reproducibility', 'reported result', 'local reproduction'],
        'references/module-selection.md': ['Module', 'compatibility', 'novelty'],
        'references/module-combination.md': ['Combination', 'hypothesis', 'priority'],
        'references/research-story.md': ['Contribution Reconstruction', 'Problem', 'Method', 'Evidence', 'Contribution'],
        'references/experiment-design.md': ['Comparison', 'Ablation', 'Case Study', 'Claim-Evidence'],
        'references/paper-structure.md': ['Abstract', 'Introduction', 'Related Work', 'Experiments'],
        'references/thesis-structure.md': ['scoring rubric', 'work package', 'generic'],
    }
    for rel, needles in required.items():
        assert (ROOT / rel).is_file(), f'Missing reference: {rel}'
        text = read(rel)
        for needle in needles:
            assert needle.lower() in text.lower(), f'{rel}: missing {needle}'


def test_templates_contract():
    required = {
        'templates/research-idea-canvas.md': ['Task', 'Problem', 'Baseline', 'Bottleneck', 'Module', 'Mechanism', 'Evidence', 'Contribution', 'Risk'],
        'templates/baseline-analysis.md': ['Paper', 'Task', 'Code', 'Dataset', 'Metric', 'Architecture', 'Strengths', 'Weaknesses', 'Reproducibility'],
        'templates/module-matrix.md': ['Module', 'Source', 'Purpose', 'Compatibility', 'Complexity', 'Novelty Risk', 'Expected Gain', 'Validation'],
        'templates/experiment-matrix.md': ['Experiment', 'Hypothesis', 'Control', 'Variables', 'Metric', 'Expected Observation', 'Failure Meaning'],
        'templates/contribution-canvas.md': ['What changed', 'Why it matters', 'Evidence', 'Comparison', 'Limitation', 'Claim strength'],
        'templates/proposal-template.md': ['Background', 'Research Questions', 'Technical Route', 'Feasibility', 'Schedule'],
        'templates/sci-paper-template.md': ['Abstract', 'Introduction', 'Related Work', 'Method', 'Ablation', 'Case Study'],
        'templates/thesis-template.md': ['Requirement Matrix', 'Work Package', 'Table of Contents', 'Blind-review'],
    }
    for rel, needles in required.items():
        assert (ROOT / rel).is_file(), f'Missing template: {rel}'
        text = read(rel)
        assert 'unknown / not provided' in text, f'{rel}: unknown marker required'
        for needle in needles:
            assert needle.lower() in text.lower(), f'{rel}: missing {needle}'


def assert_skill_contract(rel: str, headings: list[str], links: list[str], phrases: list[str] = []):
    text = read(rel)
    for heading in headings:
        assert heading in text, f'{rel}: missing heading {heading}'
    for link in links:
        assert link in text, f'{rel}: missing shared reference link {link}'
    for phrase in phrases:
        assert phrase.lower() in text.lower(), f'{rel}: missing contract phrase {phrase}'


def test_academic_tailor_contract():
    assert_skill_contract(
        'academic-tailor/SKILL.md',
        ['## When to Use', '## Workflow', '## Output Contract', '## Missing Information', '## Common Mistakes'],
        ['../references/academic-integrity.md', '../references/baseline-selection.md', '../references/module-selection.md', '../references/module-combination.md', '../references/research-story.md', '../references/experiment-design.md'],
        ['stop combination work', 'reported literature results', 'local reproduction results', 'integrity stop'],
    )


def test_research_proposal_contract():
    assert_skill_contract(
        'research-proposal/SKILL.md',
        ['## When to Use', '## Workflow', '## Output Contract', '## Missing Information', '## Common Mistakes'],
        ['../references/academic-integrity.md', '../references/research-story.md', '../references/experiment-design.md', '../templates/proposal-template.md'],
        ['planned work', 'future tense', 'Appendix 6', 'full template body is not available'],
    )


def test_research_paper_contract():
    assert_skill_contract(
        'research-paper/SKILL.md',
        ['## When to Use', '## Workflow', '## Output Contract', '## Missing Information', '## Common Mistakes'],
        ['../references/academic-integrity.md', '../references/experiment-design.md', '../references/paper-structure.md', '../references/research-story.md', '../templates/sci-paper-template.md'],
        ['Comparison', 'Ablation', 'Case Study', 'Figure-first', 'Claim-Evidence', 'information density'],
    )


def test_master_thesis_contract():
    assert_skill_contract(
        'master-thesis/SKILL.md',
        ['## When to Use', '## Workflow', '## Output Contract', '## Missing Information', '## Common Mistakes'],
        ['../references/academic-integrity.md', '../references/thesis-structure.md', '../references/experiment-design.md', '../templates/thesis-template.md'],
        ['rubric-first', 'generic pending local calibration', 'fictional linkage'],
    )


def test_academic_research_assistant_contract():
    text = read('academic-research-assistant/SKILL.md')
    for child in ['academic-tailor', 'research-proposal', 'research-paper', 'master-thesis']:
        assert child in text
    for phrase in ['direction unclear', 'no Baseline', 'preparing proposal', 'preparing submission', 'preparing graduation', 'route before drafting']:
        assert phrase.lower() in text.lower()


def test_prompts_contract():
    for rel in [p for p in EXPECTED_FILES if p.startswith('prompts/')]:
        text = read(rel)
        for heading in ['## Role', '## Use When', '## Required Information', '## Workflow', '## Output Contract', '## Missing Data', '## Prohibited Behavior', '## Example Triggers']:
            assert heading in text, f'{rel}: missing {heading}'
        for phrase in ['do not invent', 'Claim-Evidence']:
            assert phrase.lower() in text.lower(), f'{rel}: missing {phrase}'


def test_readme_contract():
    text = read('README.md')
    for phrase in ['Architecture', 'Installation', 'Skill selection', 'Source grounding', 'Research integrity', 'Fresh-agent behavioral verification: pending', 'python scripts/validate_skills.py']:
        assert phrase.lower() in text.lower(), f'README missing {phrase}'


def test_end_to_end_contract():
    text = read('examples/end-to-end.md')
    for phrase in ['academic-research-assistant', 'academic-tailor', 'research-proposal', 'research-paper', 'master-thesis', 'hypothetical', 'no measured results are invented']:
        assert phrase.lower() in text.lower(), f'end-to-end example missing {phrase}'
