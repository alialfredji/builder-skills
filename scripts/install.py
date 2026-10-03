#!/usr/bin/env python3
"""Copy selected, self-contained skills into a project, preserving existing files."""
import argparse
import json
from pathlib import Path
import shutil
import sys

PACKAGE = Path(__file__).resolve().parents[1]
DESTINATIONS = {'codex': '.agents/skills', 'claude': '.claude/skills'}


def check_path(path):
    """Reject symlinked destinations and non-directory ancestors before writing."""
    for item in [*reversed(path.parents), path]:
        if item.is_symlink():
            raise ValueError(f'Refusing destination symlink: {item}')
        if item.exists() and not item.is_dir():
            raise ValueError(f'Destination is not a directory: {item}')


def selected_skills(package, profile, names):
    catalog = json.loads((package / 'catalog.json').read_text())
    available = {s['name'] for s in catalog['skills']}
    selected = list(dict.fromkeys(names or catalog['profiles'][profile]))
    unknown = set(selected) - available
    if unknown:
        raise ValueError(f'Unknown skills: {", ".join(sorted(unknown))}')
    for name in selected:
        source = package / 'skills' / name
        if not (source / 'SKILL.md').is_file():
            raise ValueError(f'Missing skill: {name}')
        if any(p.is_symlink() for p in [source, *source.rglob('*')]):
            raise ValueError(f'Symlink in source skill: {name}')
    return selected


def install(project, profile='starter', agent='codex', names=None, apply=False, package=PACKAGE):
    project = Path(project).expanduser().absolute()
    check_path(project)
    if not project.is_dir():
        raise ValueError(f'Project must already exist: {project}')
    selected = selected_skills(package, profile, names)
    hosts = list(DESTINATIONS) if agent == 'both' else [agent]
    destinations = [(name, host, project / DESTINATIONS[host] / name)
                    for host in hosts for name in selected]
    # Preflight every path so an invalid second destination does not cause a partial install.
    for _, _, target in destinations:
        check_path(target)
    results = []
    for name, host, target in destinations:
        status = 'preserved' if target.exists() else 'would-install'
        if apply and not target.exists():
            check_path(target)
            target.parent.mkdir(parents=True, exist_ok=True)
            check_path(target)
            try:
                # copytree creates the destination exclusively and never merges existing files.
                shutil.copytree(package / 'skills' / name, target,
                                ignore=shutil.ignore_patterns('__pycache__', '*.pyc', '.DS_Store'))
                status = 'installed'
            except FileExistsError:
                status = 'preserved'
        results.append({'skill': name, 'agent': host, 'path': str(target), 'status': status})
    return results


def main():
    profiles = json.loads((PACKAGE / 'catalog.json').read_text())['profiles']
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project', required=True)
    parser.add_argument('--profile', choices=profiles, default='starter')
    parser.add_argument('--agent', choices=[*DESTINATIONS, 'both'], default='codex')
    parser.add_argument('--skills', nargs='+', help='Explicit selection instead of profile')
    parser.add_argument('--apply', action='store_true', help='Apply the previewed copy; existing skills stay untouched')
    args = parser.parse_args()
    try:
        print(json.dumps(install(args.project, args.profile, args.agent, args.skills, args.apply), indent=2))
    except (ValueError, OSError) as error:
        print(str(error), file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
