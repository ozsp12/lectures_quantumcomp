import ast
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
MODULOS = ROOT / "modulos"

class TestEstrutura(unittest.TestCase):
    def test_modulos(self):
        esperados = {
            "computacao_classica", "fundamentos_matematicos",
            "mecanica_quantica", "informacao_quantica", "algoritmos_quanticos",
            "ruido_correcao_erros", "simulacao_otimizacao",
            "aprendizado_maquina_quantico", "criptografia", "hardware_arquiteturas",
        }
        self.assertEqual({p.name for p in MODULOS.iterdir() if p.is_dir()}, esperados)
        for nome in esperados:
            texto = (MODULOS / nome / "README.md").read_text(encoding="utf-8")
            self.assertIn("## Sugestões de aulas", texto)
            self.assertNotRegex(texto, r"(?m)^\s*\d+\.\s")

    def test_sem_notebooks(self):
        self.assertFalse(list(MODULOS.rglob("*.ipynb")))

    def test_aulas_sem_numeracao(self):
        for modulo in MODULOS.iterdir():
            if not modulo.is_dir():
                continue
            for aula in modulo.iterdir():
                if aula.is_dir():
                    self.assertIsNone(re.match(r"^(?:cap_|aula_)?\d", aula.name))
                    self.assertTrue((aula / "README.md").is_file())
                    self.assertTrue(any(p.name != "README.md" for p in aula.iterdir()))

    def test_scripts(self):
        scripts = list(MODULOS.rglob("*.py"))
        self.assertTrue(scripts)
        for script in scripts:
            ast.parse(script.read_text(encoding="utf-8"))

if __name__ == "__main__":
    unittest.main()
