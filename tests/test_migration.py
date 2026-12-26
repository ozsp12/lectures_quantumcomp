import ast
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class MigrationTests(unittest.TestCase):
    def test_no_notebooks(self):
        self.assertFalse(list(ROOT.glob("cap_*/*.ipynb")))

    def test_chapters(self):
        self.assertEqual(len(list(ROOT.glob("cap_*/README.md"))), 24)

    def test_scripts_parse(self):
        scripts = list(ROOT.glob("cap_*/*.py"))
        self.assertGreaterEqual(len(scripts), 13)
        for script in scripts:
            ast.parse(script.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
