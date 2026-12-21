from pathlib import Path
import unittest

import numpy as np
from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]


class DocumentedOptimizationExamples(unittest.TestCase):
    def test_mip_examples(self):
        source = (ROOT / "skills" / "mip-solver" / "examples.md").read_text(encoding="utf-8")
        snippets = [token.content for token in MarkdownIt().parse(source)
                    if token.type == "fence" and token.info.strip() == "python"]
        self.assertEqual(len(snippets), 2)
        for index, snippet in enumerate(snippets):
            with self.subTest(example=index):
                exec(compile(snippet, f"mip_example_{index}", "exec"), {})

    def test_socp_examples(self):
        source = (ROOT / "skills" / "socp-solver" / "examples.md").read_text(encoding="utf-8")
        snippets = [token.content for token in MarkdownIt().parse(source)
                    if token.type == "fence" and token.info.strip() == "python"]
        self.assertEqual(len(snippets), 10)
        for number, snippet in enumerate(snippets, 1):
            with self.subTest(example=number):
                result = {}
                exec(compile(snippet, f"socp_example_{number}", "exec"), result)
                problem = result["prob"]
                if number == 6:
                    self.assertEqual(problem.status, "infeasible")
                    self.assertAlmostEqual(result["min_probability"], 0.1236066944, places=9)
                    self.assertIsNone(result["w"].value)
                    self.assertIsNone(result["t"].value)
                    continue
                self.assertEqual(problem.status, "optimal")
                for constraint in problem.constraints:
                    self.assertLessEqual(np.max(constraint.violation()), 1e-6)
                if number == 3:
                    self.assertAlmostEqual(result["optimal_sharpe"], (9131 / 14455)**0.5, places=6)
                if number == 7:
                    self.assertAlmostEqual(result["original_objective"], result["reference"].value, places=5)
                if number == 8:
                    self.assertAlmostEqual(result["variance"], 4279 / 501000, places=8)


if __name__ == "__main__":
    unittest.main()
