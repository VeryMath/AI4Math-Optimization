from pathlib import Path
import unittest

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]


class DocumentedOptimizationExamples(unittest.TestCase):
    def test_mip_examples(self):
        source = (ROOT / "skills" / "mixed-integer-programming" / "examples.md").read_text(encoding="utf-8")
        snippets = [token.content for token in MarkdownIt().parse(source)
                    if token.type == "fence" and token.info.strip() == "python"]
        self.assertEqual(len(snippets), 2)
        for index, snippet in enumerate(snippets):
            with self.subTest(example=index):
                exec(compile(snippet, f"mip_example_{index}", "exec"), {})

    def test_group_lasso_cone(self):
        source = (ROOT / "skills" / "second-order-cone-programming" / "examples.md").read_text(encoding="utf-8")
        snippets = [token.content for token in MarkdownIt().parse(source)
                    if token.type == "fence" and token.info.strip() == "python"
                    and "reference_beta" in token.content]
        self.assertEqual(len(snippets), 1)
        exec(compile(snippets[0], "group_lasso_example", "exec"), {})


if __name__ == "__main__":
    unittest.main()
