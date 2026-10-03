import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('installer', ROOT / 'scripts/install.py')
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.project = Path(self.temp.name).resolve() / 'project'
        self.project.mkdir()

    def tearDown(self):
        self.temp.cleanup()

    def test_preview_is_read_only(self):
        result = installer.install(self.project)
        self.assertTrue(all(r['status'] == 'would-install' for r in result))
        self.assertEqual(list(self.project.iterdir()), [])

    def test_starter_copies_complete_skills(self):
        result = installer.install(self.project, apply=True)
        self.assertEqual(len(result), 6)
        self.assertTrue(all(r['status'] == 'installed' for r in result))
        for r in result:
            target = Path(r['path'])
            self.assertTrue((target / 'SKILL.md').is_file())
            self.assertTrue((target / 'LICENSE').is_file())
        self.assertTrue((self.project / '.agents/skills/browser-testing-with-devtools/references/performance.md').is_file())

    def test_preserves_existing_skills_and_project_guidance(self):
        directory = self.project / '.agents/skills/idea-definition'
        directory.mkdir(parents=True)
        (directory / 'SKILL.md').write_bytes(b'USER CONTENT\r\n')
        (self.project / 'AGENTS.md').write_bytes(b'ROOT USER RULES\r\n')
        result = installer.install(self.project, apply=True)
        self.assertEqual(result[0]['status'], 'preserved')
        self.assertEqual((directory / 'SKILL.md').read_bytes(), b'USER CONTENT\r\n')
        self.assertEqual((self.project / 'AGENTS.md').read_bytes(), b'ROOT USER RULES\r\n')

    def test_repeated_install_has_no_writes(self):
        first = installer.install(self.project, apply=True)
        file = Path(first[0]['path']) / 'SKILL.md'
        before = file.stat().st_mtime_ns
        second = installer.install(self.project, apply=True)
        self.assertTrue(all(r['status'] == 'preserved' for r in second))
        self.assertEqual(file.stat().st_mtime_ns, before)

    def test_destination_symlink_rejected_before_any_copy(self):
        outside = self.project.parent / 'outside'
        outside.mkdir()
        (self.project / '.claude').symlink_to(outside, target_is_directory=True)
        with self.assertRaises(ValueError):
            installer.install(self.project, agent='both', apply=True)
        self.assertFalse((self.project / '.agents').exists())
        self.assertEqual(list(outside.iterdir()), [])

    def test_skill_symlink_rejected(self):
        directory = self.project / '.agents/skills'
        directory.mkdir(parents=True)
        (directory / 'idea-definition').symlink_to(self.project.parent)
        with self.assertRaises(ValueError):
            installer.install(self.project, apply=True)

    def test_non_directory_destination_rejected(self):
        (self.project / '.agents').write_text('existing file')
        with self.assertRaises(ValueError):
            installer.install(self.project, apply=True)
        self.assertEqual((self.project / '.agents').read_text(), 'existing file')

    def test_unknown_skill_rejected_without_writes(self):
        with self.assertRaises(ValueError):
            installer.install(self.project, names=['../other'], apply=True)
        self.assertEqual(list(self.project.iterdir()), [])

    def test_missing_project_rejected(self):
        with self.assertRaises(ValueError):
            installer.install(self.project / 'missing', apply=True)

    def test_both_hosts_work(self):
        result = installer.install(self.project, agent='both', names=['context-and-handoff'], apply=True)
        self.assertEqual(len(result), 2)
        for r in result:
            self.assertTrue((Path(r['path']) / 'assets/handoff.md').is_file())

    def test_single_skill_search_runs_from_unrelated_directory(self):
        result = installer.install(self.project, names=['ui-ux-pro-max'], apply=True)
        search = Path(result[0]['path']) / 'scripts/search.py'
        proc = subprocess.run([sys.executable, str(search), 'safe area keyboard', '--stack', 'react-native'],
                              cwd=self.project.parent, capture_output=True, text=True)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn('react-native', proc.stdout)
        self.assertNotIn('Found: 0', proc.stdout)

    def test_every_single_skill_install_is_self_contained(self):
        names = [s['name'] for s in json.loads((ROOT / 'catalog.json').read_text())['skills']]
        for name in names:
            result = installer.install(self.project, names=[name], apply=True)
            target = Path(result[0]['path'])
            for source in (ROOT / 'skills' / name).rglob('*'):
                if source.is_file() and '__pycache__' not in source.parts and source.suffix != '.pyc':
                    self.assertEqual(source.read_bytes(), (target / source.relative_to(ROOT / 'skills' / name)).read_bytes())


if __name__ == '__main__':
    unittest.main()
