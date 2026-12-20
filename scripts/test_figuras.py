import tempfile
import unittest
from pathlib import Path

import figuras


def svg(largura, altura):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largura} {altura}"/>'


class Folha(unittest.TestCase):
    def test_capa_uma_vez_e_figuras_nas_duas_larguras(self):
        with tempfile.TemporaryDirectory() as pasta:
            imagens = Path(pasta)
            (imagens / "capa.svg").write_text(svg(1920, 1080), encoding="utf-8")
            (imagens / "furo.svg").write_text(svg(360, 180), encoding="utf-8")
            conteudo, largura, altura = figuras.montar_folha(imagens)
        self.assertEqual(conteudo.count("<img "), 3)
        self.assertIn('width="900" height="450"', conteudo)
        self.assertEqual(largura, 360 + 900 + 3 * figuras.MARGEM)
        self.assertGreater(altura, 450 + 202)


if __name__ == "__main__":
    unittest.main()
