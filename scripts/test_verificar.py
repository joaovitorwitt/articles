"""Testes do verificar.py."""

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import verificar

EXERCICIO = "## Exercícios\n\n1. Quanto é 2 + 2?\n\n   ::: resposta\n   $4$.\n   :::\n"


class Verificar(unittest.TestCase):
    def setUp(self):
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        self.pasta = Path(temporaria.name) / "_2026" / "novo"
        self.pasta.mkdir(parents=True)

    def criar(self, corpo, verificacoes=None):
        artigo = self.pasta / "artigo.md"
        artigo.write_text(f"---\ntitulo: x\n---\n\n{corpo}\n", encoding="utf-8")
        if verificacoes is not None:
            (self.pasta / "verificacoes.py").write_text(verificacoes, encoding="utf-8")
        return artigo

    def erros(self, corpo, verificacoes=None):
        return verificar.verificar(self.criar(corpo, verificacoes))

    def um_erro(self, trecho, corpo, verificacoes=None):
        erros = self.erros(corpo, verificacoes)
        self.assertEqual(len(erros), 1, erros)
        self.assertIn(trecho, erros[0])

    def test_doctest_certo_com_variaveis_entre_blocos(self):
        corpo = "```python\n>>> a = 0.1\n```\n\n```python\nb = a + 0.2\n```\n\n```python\n>>> b\n0.30000000000000004\n```"
        self.assertEqual(self.erros(corpo), [])

    def test_doctest_que_falha(self):
        self.um_erro("linha 6: o código não dá", "```python\n>>> 1 + 1\n3\n```")

    def test_bloco_com_erro(self):
        self.um_erro("ZeroDivisionError", "```python\n1 / 0\n```")

    def test_cerca_sem_linguagem_tambem_roda(self):
        self.um_erro("NameError", "```\nnada\n```")

    def test_bloco_de_outra_linguagem_nao_roda(self):
        self.assertEqual(self.erros("```text\n1 / 0\n```"), [])

    def test_bloco_dentro_de_citacao(self):
        self.um_erro("ZeroDivisionError", "> **Para programadores.**\n>\n> ```python\n> 1 / 0\n> ```")

    def test_formulas_validas(self):
        self.assertEqual(self.erros("Um $\\frac{1}{2}$.\n\n$$\nx^2\n$$"), [])

    def test_formula_invalida(self):
        for corpo in ("Um $x^$.", "$$\n\\left( x\n$$", "| a |\n|---|\n| $x_$ |"):
            with self.subTest(corpo=corpo):
                self.um_erro("fórmula que o site não converte", corpo)

    def test_formula_em_codigo_nao_conta(self):
        self.assertEqual(self.erros("Escreva `$x^$` assim."), [])

    def test_resposta_certa(self):
        self.assertEqual(self.erros(EXERCICIO, "def test_soma():\n    assert 2 + 2 == 4\n"), [])

    def test_resposta_errada(self):
        self.um_erro("test_soma, linha 2: AssertionError", EXERCICIO, "def test_soma():\n    assert 2 + 2 == 5\n")

    def test_resposta_numerica_sem_verificacoes(self):
        self.um_erro("falta o verificacoes.py", EXERCICIO)
        self.um_erro("falta o verificacoes.py", "## Exercícios\n\n**Respostas.** 1: $4$.")

    def test_resposta_sem_numero_dispensa_verificacoes(self):
        self.assertEqual(self.erros("::: resposta\nSim.\n:::"), [])

    def test_verificacoes_sem_testes(self):
        self.um_erro("sem nenhuma função test_*", EXERCICIO, "x = 1\n")

    def test_laco_sem_fim(self):
        artigo = self.criar("```python\nwhile True:\n    pass\n```")
        with contextlib.redirect_stdout(io.StringIO()) as saida:
            self.assertEqual(verificar.executar(artigo, tempo_limite=3), 1)
        self.assertIn("passou de 3 s", saida.getvalue())


if __name__ == "__main__":
    unittest.main()
