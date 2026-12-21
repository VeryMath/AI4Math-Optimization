from pathlib import Path
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
EXPECTED = {
    "optimization-derivation",
    "convergence-analysis",
    "cdopt-solver",
    "mip-solver",
    "socp-solver",
    "osqp-solver",
    "solver-setup",
    "optskills",
}


class SkillNamesTests(unittest.TestCase):
    def test_directory_and_skill_id_match(self):
        skills = ROOT / "skills"
        packages = {path.parent.name: path for path in skills.glob("*/SKILL.md")}
        self.assertEqual(set(packages), EXPECTED)
        for name, path in packages.items():
            with self.subTest(skill=name):
                source = path.read_text(encoding="utf-8")
                self.assertTrue(source.startswith("---\n"))
                frontmatter = source.split("---", 2)[1]
                self.assertEqual(yaml.safe_load(frontmatter)["name"], name)

    def test_installation_paths_exist(self):
        for readme in ("README.md", "README.zh-CN.md"):
            source = (ROOT / readme).read_text(encoding="utf-8")
            for name in EXPECTED:
                with self.subTest(readme=readme, skill=name):
                    self.assertIn(f"- skills/{name}", source)
                    self.assertIn(f'ln -s "$PWD/skills/{name}" ~/.codex/skills/{name}', source)
                    self.assertTrue((ROOT / "skills" / name / "SKILL.md").is_file())

    def test_solver_setup_references(self):
        for name in ("mip-solver", "socp-solver", "optskills"):
            directory = ROOT / "skills" / name
            with self.subTest(skill=name):
                source = (directory / "SKILL.md").read_text(encoding="utf-8")
                self.assertIn("../solver-setup/SKILL.md", source)
                self.assertTrue((directory / "../solver-setup/SKILL.md").is_file())


if __name__ == "__main__":
    unittest.main()
