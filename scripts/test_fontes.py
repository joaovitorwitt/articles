import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import fontes


class Extracao(unittest.TestCase):
    def test_html_sem_script_nem_menu(self):
        html = b"<nav>Menu</nav><p>Newton</p><script>x()</script><p>escreveu em <b>1666</b>.</p>"
        self.assertEqual(fontes.extrair(html, "text/html"), "Newton escreveu em 1666.")

    def test_charset_do_cabecalho_e_do_meta(self):
        texto = "<p>Ação</p>".encode("latin-1")
        self.assertEqual(fontes.extrair(texto, "text/html; charset=ISO-8859-1"), "Ação")
        self.assertEqual(fontes.extrair(b'<meta charset="latin-1">' + texto, "text/html"), "Ação")

    def test_imagem_entra_pelo_texto_alternativo(self):
        self.assertEqual(fontes.extrair(b'<p>Valor <img alt="c = 1"></p>', "text/html"), "Valor c = 1")


class Trechos(unittest.TestCase):
    def test_ignora_maiusculas_e_acentos(self):
        partes, contagem = fontes.trechos("Os MÁXIMOS de Fermat", ["maximos"], contexto=3)
        self.assertEqual(partes, ["Os MÁXIMOS de"])
        self.assertEqual(contagem, {"maximos": 1})

    def test_junta_trechos_sobrepostos_e_limita(self):
        texto = "ab " + "x" * 100 + " ab ab ab"
        partes, contagem = fontes.trechos(texto, ["ab"], contexto=3, maximo=2)
        self.assertEqual(len(partes), 2)
        self.assertEqual(contagem["ab"], 4)

    def test_termo_ausente(self):
        self.assertEqual(fontes.trechos("texto", ["outro"]), ([], {"outro": 0}))


class Principal(unittest.TestCase):
    def rodar(self, *argumentos, baixar):
        saida = io.StringIO()
        with tempfile.TemporaryDirectory() as pasta, mock.patch.object(fontes, "GUARDADOS", Path(pasta) / "g"):
            with mock.patch.object(fontes, "baixar", baixar), contextlib.redirect_stdout(saida):
                codigo = fontes.main(list(argumentos))
        return codigo, saida.getvalue()

    def test_uma_pagina_que_falha_nao_para_as_outras(self):
        def baixar(url):
            if "ruim" in url:
                raise OSError("403")
            return b"<p>ano 1684</p>", "text/html"

        codigo, saida = self.rodar("https://ruim", "https://boa", "-t", "1684", baixar=baixar)
        self.assertEqual(codigo, 1)
        self.assertIn("falhou: 403", saida)
        self.assertIn("ano 1684", saida)

    def test_pagina_sem_texto(self):
        codigo, saida = self.rodar("https://vazia", "-t", "a", baixar=lambda url: (b"<div></div>", "text/html"))
        self.assertEqual(codigo, 1)
        self.assertIn("sem texto", saida)

    def test_so_http(self):
        with self.assertRaises(ValueError):
            fontes.baixar("file:///etc/passwd")


if __name__ == "__main__":
    unittest.main()
