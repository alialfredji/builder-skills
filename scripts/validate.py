#!/usr/bin/env python3
"""Check package structure, portable reference links, profiles, licenses, and Python syntax."""
import ast
import json
from pathlib import Path
import re
import sys


def validate(root):
    root = Path(root).resolve()
    errors = []
    catalog = json.loads((root / 'catalog.json').read_text())
    names = [s['name'] for s in catalog['skills']]
    if len(set(names)) != len(names):
        errors.append('Duplicate catalog names')
    actual = {p.name for p in (root / 'skills').iterdir() if p.is_dir()}
    if actual != set(names):
        errors.append('Catalog does not match skill directories')
    for profile, members in catalog['profiles'].items():
        if not members or len(set(members)) != len(members) or set(members) - set(names):
            errors.append(f'Invalid profile: {profile}')
    for name in names:
        skill = root / 'skills' / name
        entry = skill / 'SKILL.md'
        if not entry.is_file():
            errors.append(f'Missing entrypoint: {name}')
            continue
        text = entry.read_text()
        front = re.match(r'\A---\n(.*?)\n---\n', text, re.S)
        if not front or not re.search(r'^name: ' + re.escape(name) + r'$', front.group(1), re.M):
            errors.append(f'Invalid frontmatter name: {name}')
        if not front or not re.search(r'^description: .+', front.group(1), re.M):
            errors.append(f'Missing description: {name}')
        if not re.fullmatch(r'[a-z0-9-]{1,63}', name):
            errors.append(f'Invalid skill name: {name}')
        for required in ['LICENSE', 'NOTICE.md']:
            if not (skill / required).is_file():
                errors.append(f'Missing {required}: {name}')
        for file in skill.rglob('*'):
            if file.is_symlink():
                errors.append(f'Nonportable symlink: {file.relative_to(root)}')
            if file.suffix == '.md' and file.is_file():
                body = file.read_text()
                for link in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', body):
                    if re.match(r'(https?://|mailto:|#)', link):
                        continue
                    target = (file.parent / link.split('#')[0]).resolve()
                    if not target.is_relative_to(skill.resolve()) or not target.exists():
                        errors.append(f'Broken or external local link in {file.relative_to(root)}: {link}')
                if '../../references/' in body or '${CLAUDE_PLUGIN_ROOT}' in body:
                    errors.append(f'Host/repo-bound path: {file.relative_to(root)}')
    for file in root.rglob('*.py'):
        try:
            ast.parse(file.read_text(), filename=str(file))
        except SyntaxError as error:
            errors.append(str(error))
    # User-facing repository docs should not link to missing deliverables either.
    for file in [root / 'README.md', *(root / 'docs').glob('*.md')]:
        for link in re.findall(r'\[[^\]]*\]\(([^\s)]+)\)', file.read_text()):
            if re.match(r'(https?://|mailto:|#)', link):
                continue
            target = (file.parent / link.split('#')[0]).resolve()
            if not target.is_relative_to(root) or not target.exists():
                errors.append(f'Broken repository link: {file.name}: {link}')
    return errors


if __name__ == '__main__':
    root = Path(__file__).resolve().parents[1]
    problems = validate(root)
    if problems:
        print('\n'.join(problems), file=sys.stderr)
        sys.exit(1)
    count = len(json.loads((root / 'catalog.json').read_text())['skills'])
    print(f'PASS: {count} self-contained skills; catalog/profiles, local links, licenses, and Python syntax')
