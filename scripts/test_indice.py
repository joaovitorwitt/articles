"""Testes do indice.py, sobre o próprio repositório."""

import unittest

import indice


class Repositorio(unittest.TestCase):
    """Roda sobre o repositório: uma entrada fora do formato sumiria do índice sem ninguém ver."""

    def test_todo_artigo_pronto_tem_entrada_com_termos_e_notacao(self):
        todas = indice.entradas(indice.RAIZ)
        for slug, pasta in indice.slugs(indice.RAIZ).items():
            texto = (indice.RAIZ / pasta / "artigo.md").read_text(encoding="utf-8")
            if "\nstatus: pronto" not in texto:
                continue
            with self.subTest(slug):
                self.assertIn(pasta, todas)
                for marca in indice.NO_INDICE:
                    self.assertTrue(any(linha.startswith(marca) for linha in todas[pasta][1]), marca)

    def test_entrada_completa_e_slug_desconhecido(self):
        texto, faltam = indice.completas(
            indice.RAIZ, ["o-que-o-taximetro-calcula-funcoes-e-graficos", "nao-existe"]
        )
        self.assertIn("**Conceitos:**", texto)
        self.assertEqual(faltam, ["nao-existe"])


if __name__ == "__main__":
    unittest.main()
