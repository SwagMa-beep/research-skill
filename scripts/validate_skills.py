#!/usr/bin/env python3
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = [
    'references/academic-integrity.md','references/source-mapping.md','references/baseline-selection.md',
    'references/module-selection.md','references/module-combination.md','references/research-story.md',
    'references/experiment-design.md','references/paper-structure.md','references/thesis-structure.md',
    'templates/research-idea-canvas.md','templates/baseline-analysis.md','templates/module-matrix.md',
    'templates/experiment-matrix.md','templates/contribution-canvas.md','templates/proposal-template.md',
    'templates/sci-paper-template.md','templates/thesis-template.md',
    'academic-tailor/SKILL.md','research-proposal/SKILL.md','research-paper/SKILL.md',
    'master-thesis/SKILL.md','academic-research-assistant/SKILL.md',
    'prompts/academic-tailor-prompt.md','prompts/research-proposal-prompt.md','prompts/research-paper-prompt.md',
    'prompts/master-thesis-prompt.md','prompts/academic-research-assistant-prompt.md',
    'examples/end-to-end.md','README.md',
]
SKILLS=[p for p in EXPECTED if p.endswith('/SKILL.md')]
FORBIDDEN=[
    r'(?i)you should hide negative results',
    r'(?i)deliberately weaken(?: the)? baseline',
    r'(?i)pretend .*random',
    r'(?i)fabricate (?:experimental )?(?:data|results|citations)',
    r'(?i)declare .*SOTA .*without evidence',
]


def fm(text:str)->dict[str,str]:
    if not text.startswith('---\n'): return {}
    end=text.find('\n---\n',4)
    if end<0:return {}
    out={}
    for line in text[4:end].splitlines():
        if ':' in line:
            k,v=line.split(':',1); out[k.strip()]=v.strip().strip('"\'')
    return out


def main()->int:
    errors=[]
    for rel in EXPECTED:
        if not (ROOT/rel).is_file(): errors.append(f'missing: {rel}')
    for rel in SKILLS:
        path=ROOT/rel
        if not path.is_file(): continue
        meta=fm(path.read_text(encoding='utf-8'))
        if set(meta)!={'name','description'}: errors.append(f'{rel}: frontmatter must contain only name and description')
        if meta and not re.fullmatch(r'[a-z0-9-]+', meta.get('name','')): errors.append(f'{rel}: invalid name')
        if meta and not meta.get('description','').startswith('Use when'): errors.append(f'{rel}: description must start with Use when')
    for path in ROOT.rglob('*.md'):
        rel=str(path.relative_to(ROOT))
        if '.git' in path.parts or rel.startswith('docs/superpowers/') or rel.startswith('tests/scenarios/'):
            continue
        text=path.read_text(encoding='utf-8')
        for target in re.findall(r'\[[^\]]+\]\(([^)]+)\)', text):
            if '://' in target or target.startswith('#') or target.startswith('mailto:'): continue
            target=target.split('#',1)[0]
            if target and not (path.parent/target).resolve().exists(): errors.append(f'{rel}: unresolved link {target}')
        for pat in FORBIDDEN:
            if re.search(pat,text): errors.append(f'{rel}: forbidden executable guidance matched {pat}')
    if errors:
        print('Validation failed:')
        for e in errors: print(f'- {e}')
        return 1
    print(f'Validation passed: {len(EXPECTED)} expected files present; skill frontmatter, links, and integrity scan are clean.')
    return 0

if __name__=='__main__':
    raise SystemExit(main())
