"""Testes do links.py, com um servidor local no lugar dos sites."""

import socket
import tempfile
import threading
import time
import unittest
import urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest import mock

import links

PEDIDOS = []


class Servidor(BaseHTTPRequestHandler):
    def do_GET(self):
        PEDIDOS.append(self.path)
        if self.path == "/lento":
            time.sleep(0.6)
        codigo = {"/movido": 301, "/proibido": 403, "/sumiu": 404}.get(self.path, 200)
        try:
            self.send_response(codigo)
            if codigo == 301:
                self.send_header("Location", "/certo")
            self.end_headers()
        except OSError:  # quem pediu já desistiu
            pass

    def log_message(self, *args):
        pass


class TestPedidos(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.servidor = ThreadingHTTPServer(("127.0.0.1", 0), Servidor)
        threading.Thread(target=cls.servidor.serve_forever, daemon=True).start()
        cls.base = f"http://127.0.0.1:{cls.servidor.server_port}"

    @classmethod
    def tearDownClass(cls):
        cls.servidor.shutdown()
        cls.servidor.server_close()

    def setUp(self):
        PEDIDOS.clear()

    def pedir(self, caminho, tempo_limite=5):
        return links.testar(self.base + caminho, tempo_limite)

    def test_200(self):
        self.assertEqual(self.pedir("/certo"), ("ok", "200"))

    def test_301_segue_o_redirecionamento(self):
        self.assertEqual(self.pedir("/movido"), ("ok", "200"))
        self.assertEqual(PEDIDOS, ["/movido", "/certo"])

    def test_403_e_para_conferir_e_tenta_de_novo(self):
        self.assertEqual(self.pedir("/proibido"), ("conferir", "403"))
        self.assertEqual(len(PEDIDOS), 2)

    def test_404_e_quebrado(self):
        self.assertEqual(self.pedir("/sumiu"), ("quebrado", "404"))

    def test_tempo_esgotado_e_para_conferir(self):
        self.assertEqual(self.pedir("/lento", tempo_limite=0.1)[0], "conferir")

    def test_acento_no_caminho(self):
        self.assertEqual(self.pedir("/número")[0], "ok")
        self.assertEqual(PEDIDOS, ["/n%C3%BAmero"])

    def test_link_repetido_e_testado_uma_vez(self):
        with tempfile.TemporaryDirectory() as raiz:
            for nome in ("um", "dois"):
                pasta = Path(raiz) / "_2026" / nome
                pasta.mkdir(parents=True)
                texto = f"[a]({self.base}/certo) e [b]({self.base}/certo#parte)\n"
                (pasta / "artigo.md").write_text(texto, encoding="utf-8")
            juntos = links.juntar_links(Path(raiz))
        self.assertEqual(juntos, {f"{self.base}/certo": ["_2026/dois/artigo.md", "_2026/um/artigo.md"]})
        links.testar_todos(list(juntos))
        self.assertEqual(PEDIDOS, ["/certo"])


class TestSemRede(unittest.TestCase):
    def falhar_com(self, erro_dns):
        erro = urllib.error.URLError(socket.gaierror(erro_dns, "falha"))
        with mock.patch("urllib.request.urlopen", side_effect=erro):
            return links.testar("https://exemplo.invalid/")[0]

    def test_dominio_que_nao_existe_e_quebrado(self):
        self.assertEqual(self.falhar_com(socket.EAI_NONAME), "quebrado")

    def test_falha_passageira_de_dns_e_para_conferir(self):
        self.assertEqual(self.falhar_com(socket.EAI_AGAIN), "conferir")

    def test_so_links_externos_do_corpo(self):
        texto = (
            "---\ndescricao: [x](https://fora.org)\n---\n"
            "[a](https://a.org/x_(y)) ![f](https://img.org/f.png) [b](/articles/b) <https://c.org>\n"
            "`[d](https://codigo.org)`\n```\n[e](https://bloco.org)\n```\n"
        )
        self.assertEqual(links.links_do_artigo(texto), ["https://a.org/x_(y)", "https://c.org"])

    def test_relatorio_separa_os_estados(self):
        usos = {"https://a.org": ["_2026/a/artigo.md"], "https://b.org": ["x"], "https://c.org": ["y"]}
        estados = {
            "https://a.org": ("quebrado", "404"),
            "https://b.org": ("conferir", "403"),
            "https://c.org": ("ok", "200"),
        }
        texto = links.relatorio(usos, estados)
        self.assertIn("## Quebrados", texto)
        self.assertIn("- <https://a.org> (404), em `_2026/a/artigo.md`", texto)
        self.assertLess(texto.index("## Conferir à mão"), texto.index("<https://b.org>"))
        self.assertNotIn("c.org", texto)


if __name__ == "__main__":
    unittest.main()
