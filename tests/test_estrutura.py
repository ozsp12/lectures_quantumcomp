import ast
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULOS = ROOT / "modulos"

class TestEstrutura(unittest.TestCase):
    def test_sem_notebooks(self):
        self.assertFalse(list(MODULOS.rglob("*.ipynb")))

    def test_aulas_sem_numeracao(self):
        for modulo in MODULOS.iterdir():
            if modulo.is_dir():
                self.assertTrue((modulo / "README.md").is_file())
                for aula in modulo.iterdir():
                    if aula.is_dir():
                        self.assertIsNone(re.match(r"^(?:cap_|aula_)?\d", aula.name))
                        self.assertTrue((aula / "README.md").is_file())

    def test_scripts(self):
        scripts = list(MODULOS.rglob("*.py"))
        self.assertTrue(scripts)
        for script in scripts:
            ast.parse(script.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
