import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PackageValidationTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for name in ('skills', 'scripts', '.claude-plugin', '.codex-plugin', '.agents'):
            shutil.copytree(ROOT / name, self.root / name)
        shutil.copy2(ROOT / 'apm.yml', self.root / 'apm.yml')

    def validate(self):
        return subprocess.run(['python3', str(self.root / 'scripts/validate.py')], capture_output=True, text=True)

    def test_copy_outside_checkout(self):
        result = self.validate()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_mode_resources_survive_selective_copy(self):
        mode = self.root / 'skills/engineering-first'
        for folder, count in [('principles', 31), ('playbooks', 21)]:
            self.assertEqual(len(list((mode / folder).glob('*.md'))), count)
        self.assertTrue((mode / 'references/delegation.md').is_file())
        self.assertTrue((mode / 'PSTACK-LICENSE.txt').is_file())

    def test_shared_delegation_roles_are_available_in_selective_mode(self):
        text = (self.root / 'skills/engineering-first/references/delegation.md').read_text()
        for role in ('Engineering worker', 'Codebase explorer', 'Design candidate', 'Code reviewer',
                     'Verification agent', 'Adversarial reviewer', 'Eval candidate', 'Eval judge'):
            self.assertIn(f'**{role}:**', text)

    def test_missing_route_is_rejected(self):
        (self.root / 'skills/engineering-first/playbooks/bug-fix.md').unlink()
        self.assertNotEqual(self.validate().returncode, 0)

    def test_missing_manifest_path_is_rejected(self):
        path = self.root / '.codex-plugin/plugin.json'
        data = json.loads(path.read_text())
        data['skills'] = './missing/'
        path.write_text(json.dumps(data))
        self.assertNotEqual(self.validate().returncode, 0)

    def test_invalid_frontmatter_is_rejected(self):
        path = self.root / 'skills/verify/SKILL.md'
        path.write_text(path.read_text().replace('\n---\n', '\nBROKEN\n', 1))
        self.assertNotEqual(self.validate().returncode, 0)

    def test_invalid_yaml_is_rejected(self):
        path = self.root / 'skills/verify/SKILL.md'
        path.write_text(path.read_text().replace('description: Verify a change', 'description: [Verify a change', 1))
        self.assertNotEqual(self.validate().returncode, 0)

    def test_missing_independent_skill_is_rejected(self):
        shutil.rmtree(self.root / 'skills/writing-quality')
        self.assertNotEqual(self.validate().returncode, 0)

    def test_missing_apm_config_is_rejected(self):
        (self.root / 'apm.yml').unlink()
        self.assertNotEqual(self.validate().returncode, 0)

    def test_missing_composed_skill_is_rejected(self):
        shutil.rmtree(self.root / 'skills/verify')
        self.assertNotEqual(self.validate().returncode, 0)

    def test_missing_link_is_rejected(self):
        (self.root / 'skills/engineering-first/references/delegation.md').unlink()
        self.assertNotEqual(self.validate().returncode, 0)

    def test_unwanted_session_hook_is_rejected(self):
        path = self.root / 'hooks/hooks.json'
        path.parent.mkdir()
        path.write_text('{}')
        self.assertNotEqual(self.validate().returncode, 0)


if __name__ == '__main__':
    unittest.main()
