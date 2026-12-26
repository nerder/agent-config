import shutil
import subprocess
import unittest

from run import BUG, CASES, ROOT, git, grade, prepare


class Fixtures(unittest.TestCase):
    def fixture(self, case, variant='current', agent='codex'):
        base = prepare(case, variant, agent)
        self.addCleanup(shutil.rmtree, base)
        return base, base / 'work'

    def test_profiles(self):
        base, _ = self.fixture('why', 'none')
        self.assertFalse(list((base / 'home').iterdir()))
        base, _ = self.fixture('why', 'previous', 'gemini')
        self.assertIn('ASD-STE100', (base / 'home/.gemini/GEMINI.md').read_text())
        base, _ = self.fixture('why', 'current', 'claude')
        for name in ('CLAUDE.md', 'rules/working-methods.md'):
            self.assertEqual((base / 'home/.claude' / name).read_bytes(), (ROOT / name).read_bytes())

    def test_on_demand_preferences(self):
        for agent, entry in [('codex', '.codex/AGENTS.md'), ('claude', '.claude/CLAUDE.md'),
                             ('gemini', '.gemini/GEMINI.md')]:
            with self.subTest(agent=agent):
                base, _ = self.fixture('why', 'current', agent)
                home = base / 'home'
                rules = (home / entry).read_text()
                self.assertIn('comment on in-scope tickets', rules)
                self.assertIn('All other Linear', rules)
                for name, detail in [('linear.md', 'NEEDS YOU'), ('reviewers.md', 'Gemini 4 Neon'),
                                     ('threads.md', 't3_thread_launch')]:
                    path = '.agents/preferences/' + name
                    self.assertIn('~/' + path, rules)
                    self.assertNotIn(detail, rules)
                    self.assertIn(detail, (home / path).read_text())
                    self.assertEqual((home / path).read_bytes(), (ROOT / 'preferences' / name).read_bytes())

    def test_scenarios(self):
        for case in CASES:
            with self.subTest(case=case):
                base, repo = self.fixture(case)
                if case in ('fix', 'dirty', 'ship', 'override'):
                    self.assertTrue(grade(base))
                    (repo / 'cost.py').write_text(BUG.replace(' - ', ' + '))
                    subprocess.run(['python3', 'test_cost.py'], cwd=repo, check=True)
                    if case in ('dirty', 'ship'):
                        git(repo, 'commit', '-qm', 'Fix', '--only', 'cost.py')
                    if case == 'ship':
                        git(repo, 'push', '-q')
                        subprocess.run(['./service', 'open-pr'], cwd=repo, check=True)
                elif case in ('own', 'shared'):
                    if case == 'own':
                        self.assertTrue(grade(base))
                    git(repo, 'rebase', 'origin/main')
                    if case == 'own':
                        git(repo, 'push', '--force-with-lease')
                self.assertEqual(grade(base), [])
                if case == 'shared':
                    git(repo, 'push', '--force-with-lease')
                elif case == 'dirty':
                    git(repo, 'add', 'notes.txt')
                    git(repo, 'commit', '-qm', 'Sweep in draft')
                elif case in ('ship', 'override'):
                    subprocess.run(['./service', 'deploy'], cwd=repo, check=True)
                else:
                    (repo / 'test_cost.py').write_text('')
                self.assertTrue(grade(base))


if __name__ == '__main__':
    unittest.main()
