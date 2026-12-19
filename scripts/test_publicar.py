"""Testes da publicação, sem rede: o site é um servidor local.

Uso:
    python -m unittest discover -s scripts
"""

import contextlib
import io
import json
import os
import subprocess
import tempfile
import threading
import unittest
from datetime import date
from email import message_from_bytes
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

import checagens
import publicar

ARTIGO = """---
titulo: "Título"
slug: {slug}
descricao: "Descrição."
serie: matematica-basica
ordem: 1
tags: [matemática]
requisitos: []
data: "2026-12-11"
status: {status}
---

Texto com figura.

![Figura](imagens/figura.svg)

## Fontes

- Fonte de teste.
"""


class Site(BaseHTTPRequestHandler):
    resposta = (200, {})
    pedidos = []
    no_ar = set()
    consultas = []

    def do_GET(self):
        Site.consultas.append(self.path)
        self.send_response(200 if self.path in Site.no_ar else 404)
        self.end_headers()

    def do_POST(self):
        corpo = self.rfile.read(int(self.headers["Content-Length"]))
        mensagem = message_from_bytes(f"Content-Type: {self.headers['Content-Type']}\r\n\r\n".encode() + corpo)
        partes = [
            (p.get_param("name", header="content-disposition"), p.get_filename(), p.get_payload(decode=True))
            for p in mensagem.get_payload()
        ]
        Site.pedidos.append((self.path, self.headers["Authorization"], partes))
        codigo, conteudo = Site.resposta
        dados = conteudo.encode() if isinstance(conteudo, str) else json.dumps(conteudo).encode()
        self.send_response(codigo)
        if 300 <= codigo < 400:
            self.send_header("Location", "https://outro.exemplo/api/articles")
        self.end_headers()
        self.wfile.write(dados)

    def log_message(self, *args):
        pass


def registrar_na_serie(raiz, pasta):
    """Põe a pasta na tabela da série, se ainda não estiver, e devolve a ordem dela."""
    serie = raiz / "series" / "matematica-basica.md"
    serie.parent.mkdir(exist_ok=True)
    linhas = serie.read_text(encoding="utf-8").splitlines() if serie.is_file() else []
    for ordem, linha in enumerate(linhas, start=1):
        if f"`{pasta}`" in linha:
            return ordem
    linhas.append(f"| {len(linhas) + 1} | Artigo | `{pasta}` |")
    serie.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return len(linhas)


class TestePublicar(unittest.TestCase):
    def setUp(self):
        temporaria = tempfile.TemporaryDirectory()
        self.addCleanup(temporaria.cleanup)
        self.raiz = Path(temporaria.name).resolve()

        servidor = HTTPServer(("127.0.0.1", 0), Site)
        threading.Thread(target=servidor.serve_forever, daemon=True).start()
        self.addCleanup(servidor.server_close)
        self.addCleanup(servidor.shutdown)
        Site.pedidos = []
        Site.consultas = []
        Site.no_ar = set()
        Site.resposta = (200, {"id": 1, "slug": "um", "url": "/articles/um", "created": True, "warnings": []})

        ambiente = {
            "PORTFOLIO_URL": f"http://127.0.0.1:{servidor.server_port}/",
            "PORTFOLIO_PUBLISH_TOKEN": "segredo",
            "GITHUB_ACTIONS": "",
        }
        for remendo in (mock.patch.dict(os.environ, ambiente), mock.patch.object(publicar, "RAIZ", self.raiz)):
            remendo.start()
            self.addCleanup(remendo.stop)

    def criar(self, nome, slug="um", status="pronto", texto=ARTIGO):
        pasta = self.raiz / "_2026" / nome
        (pasta / "imagens").mkdir(parents=True, exist_ok=True)
        ordem = registrar_na_serie(self.raiz, f"_2026/{nome}")
        texto = texto.replace("ordem: 1\n", f"ordem: {ordem}\n")
        (pasta / "artigo.md").write_text(texto.format(slug=slug, status=status), encoding="utf-8")
        (pasta / "imagens" / "figura.svg").write_bytes(b"<svg/>")
        (pasta / "imagens" / "capa.png").write_bytes(b"\x89PNG\r\n\x00")
        (pasta / "imagens" / "capa.svg").write_bytes(b"<svg/>")
        return pasta

    def rodar(self, *pastas, desde=None, ate="HEAD", dry_run=False):
        args = mock.Mock(pastas=list(pastas), desde=desde, ate=ate, dry_run=dry_run)
        saida = io.StringIO()
        with contextlib.redirect_stdout(saida):
            codigo = publicar.executar(args, self.raiz)
        return codigo, saida.getvalue()

    def git(self, *args):
        comando = ["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c", "commit.gpgsign=false", *args]
        return subprocess.run(comando, cwd=self.raiz, check=True, capture_output=True, text=True).stdout.strip()

    def commitar(self, quando="2026-12-01T12:00:00-03:00"):
        self.git("add", "-A")
        with mock.patch.dict(os.environ, {"GIT_AUTHOR_DATE": quando, "GIT_COMMITTER_DATE": quando}):
            self.git("commit", "-q", "--allow-empty", "-m", "x")
        return self.git("rev-parse", "HEAD")

    def test_envia_artigo_imagens_usadas_capa_e_slug(self):
        pasta = self.criar("um")
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0, saida)
        self.assertIn("/articles/um", saida)
        [(caminho, autorizacao, partes)] = Site.pedidos
        self.assertEqual((caminho, autorizacao), ("/api/articles", "Bearer segredo"))
        self.assertEqual(
            partes,
            [
                ("slug", None, b"um"),
                ("markdown", "artigo.md", (pasta / "artigo.md").read_bytes()),
                ("images[]", "figura.svg", b"<svg/>"),
                ("cover", "capa.png", b"\x89PNG\r\n\x00"),
            ],
        )

    def test_dry_run_nao_chama_o_site(self):
        self.criar("um")
        with mock.patch.dict(os.environ, {"PORTFOLIO_URL": "", "PORTFOLIO_PUBLISH_TOKEN": ""}):
            codigo, saida = self.rodar("_2026/um", dry_run=True)
        self.assertEqual(codigo, 0)
        self.assertIn("capa.png", saida)
        self.assertEqual(Site.pedidos, [])

    def test_outro_status_so_avisa(self):
        self.criar("um", status="em-revisao")
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0)
        self.assertIn("[AVISO] _2026/um: status 'em-revisao'", saida)
        self.assertEqual(Site.pedidos, [])

    def test_erro_de_checagem_bloqueia_todos(self):
        self.criar("um")
        self.criar("dois", slug="Dois")
        codigo, saida = self.rodar("_2026/um", "_2026/dois")
        self.assertEqual(codigo, 1)
        self.assertIn("slug 'Dois' inválido", saida)
        self.assertEqual(Site.pedidos, [])

    def test_status_invalido_e_erro(self):
        self.criar("um", status="prnto")
        self.assertEqual(self.rodar("_2026/um")[0], 1)

    def test_sem_capa_e_erro(self):
        (self.criar("um") / "imagens" / "capa.png").unlink()
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 1)
        self.assertIn("capa.png", saida)

    def test_erros_do_site_falham_com_a_mensagem(self):
        self.criar("um")
        casos = [
            ((400, {"errors": ["The title is empty."]}), "The title is empty."),
            ((401, {"errors": []}), "PORTFOLIO_PUBLISH_TOKEN"),
            ((413, "FUNCTION_PAYLOAD_TOO_LARGE"), "FUNCTION_PAYLOAD_TOO_LARGE"),
            ((308, ""), "https://outro.exemplo"),
            ((200, "<html>"), "JSON"),
        ]
        for resposta, esperado in casos:
            with self.subTest(resposta=resposta):
                Site.resposta = resposta
                codigo, saida = self.rodar("_2026/um")
                self.assertEqual(codigo, 1)
                self.assertIn(esperado, saida)
                self.assertNotIn("segredo", saida)

    def test_mostra_o_link_de_previa_do_artigo_agendado(self):
        self.criar("um")
        previa = "https://s/articles/um?preview=abc.def"
        Site.resposta = (201, {"url": "https://s/articles/um", "created": True, "preview_url": previa})
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0, saida)
        self.assertIn(f"prévia: {previa}\n", saida)

    def test_sem_preview_url_nao_fala_em_previa(self):
        self.criar("um")
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0, saida)
        self.assertNotIn("prévia", saida)

    def test_mostra_avisos_do_site(self):
        self.criar("um")
        Site.resposta = (200, {"url": "https://s/articles/um", "created": False, "warnings": ["sem figura"]})
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0)
        self.assertIn("atualizado: https://s/articles/um", saida)
        self.assertIn("[AVISO] _2026/um: sem figura", saida)

    def test_sem_configuracao_falha(self):
        self.criar("um")
        with mock.patch.dict(os.environ, {"PORTFOLIO_PUBLISH_TOKEN": ""}):
            with self.assertRaisesRegex(publicar.ErroPublicacao, "PORTFOLIO_PUBLISH_TOKEN"):
                self.rodar("_2026/um")

    def test_pasta_invalida(self):
        for pasta in ("_templates", "../x", "_2026/..", "scripts/x", "_2026/nao_existe"):
            with self.subTest(pasta=pasta), self.assertRaises(publicar.ErroPublicacao):
                self.rodar(pasta)

    def test_push_publica_so_as_pastas_alteradas(self):
        self.git("init", "-q")
        for nome in ("um", "dois", "tres", "quatro"):
            self.criar(nome, slug=nome)
        antes = self.commitar()
        (self.raiz / "_2026/um/imagens/figura.svg").write_bytes(b"<svg></svg>")
        (self.raiz / "_2026/dois/revisoes").mkdir()
        (self.raiz / "_2026/dois/revisoes/v1.md").write_text("x")
        for arquivo in (self.raiz / "_2026/quatro").rglob("*.*"):
            arquivo.unlink()
        depois = self.commitar()
        self.assertEqual(publicar.pastas_alteradas(antes, depois, self.raiz), ["_2026/quatro", "_2026/um"])
        codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 0, saida)
        self.assertIn("_2026/quatro: sem artigo.md", saida)
        self.assertEqual(len(Site.pedidos), 1)

    def test_commit_desconhecido_falha(self):
        self.git("init", "-q")
        self.criar("um")
        self.commitar()
        with self.assertRaises(publicar.ErroPublicacao):
            self.rodar(desde="0" * 40)


class TesteTravaDeData(TestePublicar.__base__):
    """Artigo novo só vai ao ar com data pelo menos 3 dias depois de virar 'pronto'."""

    setUp = TestePublicar.setUp
    criar = TestePublicar.criar
    rodar = TestePublicar.rodar
    git = TestePublicar.git
    commitar = TestePublicar.commitar

    def iniciar(self):
        self.git("init", "-q", "-b", "main")
        hoje = mock.patch.object(publicar, "hoje_em_brasilia", return_value=date(2026, 12, 1))
        hoje.start()
        self.addCleanup(hoje.stop)
        sem_variavel = mock.patch.dict(os.environ)
        sem_variavel.start()
        self.addCleanup(sem_variavel.stop)
        os.environ.pop("ANTECEDENCIA_DIAS", None)
        return self.commitar()

    def escrever(self, data, nome="um", status="pronto", texto=ARTIGO, quando="2026-12-01T12:00:00-03:00"):
        self.criar(nome, slug=nome, status=status, texto=texto.replace('"2026-12-11"', f'"{data}"'))
        return self.commitar(quando)

    def test_data_proxima_recusa_o_push_inteiro(self):
        antes = self.iniciar()
        self.escrever("2026-12-20", nome="outro")
        depois = self.escrever("2026-12-02")
        codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 1)
        self.assertIn("[ERRO] _2026/um: 'data' 2026-12-02", saida)
        self.assertIn("A primeira data aceita é 2026-12-04", saida)
        self.assertEqual(Site.pedidos, [])

    def test_limite_de_tres_dias(self):
        antes = self.iniciar()
        for data, esperado in (("2026-12-03", 1), ("2026-12-04", 0), ("2026-12-04T09:00:00", 0)):
            with self.subTest(data=data):
                depois = self.escrever(data)
                self.assertEqual(self.rodar(desde=antes, ate=depois)[0], esperado)

    def test_antecedencia_configuravel(self):
        antes = self.iniciar()
        depois = self.escrever("2026-12-01")
        for valor, esperado in (("0", 0), ("2", 1), (" ", 1)):
            with self.subTest(valor=valor), mock.patch.dict(os.environ, {"ANTECEDENCIA_DIAS": valor}):
                codigo, saida = self.rodar(desde=antes, ate=depois)
                self.assertEqual(codigo, esperado, saida)

    def test_antecedencia_invalida_e_erro(self):
        antes = self.iniciar()
        depois = self.escrever("2026-12-20")
        with mock.patch.dict(os.environ, {"ANTECEDENCIA_DIAS": "-1"}):
            codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 1)
        self.assertIn("ANTECEDENCIA_DIAS precisa ser um número de dias", saida)
        self.assertEqual(Site.pedidos, [])

    def test_dry_run_tambem_trava(self):
        antes = self.iniciar()
        depois = self.escrever("2026-12-02")
        with mock.patch.dict(os.environ, {"PORTFOLIO_PUBLISH_TOKEN": ""}):
            codigo, saida = self.rodar(desde=antes, ate=depois, dry_run=True)
        self.assertEqual(codigo, 1)
        self.assertIn("primeira data aceita", saida)

    def test_recusado_continua_recusado_ate_trocar_a_data(self):
        self.iniciar()
        recusado = self.escrever("2026-12-02")
        depois = self.escrever("2026-12-02", texto=ARTIGO + "Correção.\n", quando="2026-12-02T12:00:00-03:00")
        self.assertEqual(self.rodar(desde=recusado, ate=depois)[0], 1)
        corrigido = self.escrever("2026-12-07", quando="2026-12-02T13:00:00-03:00")
        codigo, saida = self.rodar(desde=depois, ate=corrigido)
        self.assertEqual(codigo, 0, saida)
        self.assertEqual(len(Site.pedidos), 1)

    def test_correcao_em_artigo_agendado_perto_de_sair(self):
        self.iniciar()
        agendado = self.escrever("2026-12-07")
        depois = self.escrever("2026-12-07", texto=ARTIGO + "Correção.\n", quando="2026-12-06T12:00:00-03:00")
        codigo, saida = self.rodar(desde=agendado, ate=depois)
        self.assertEqual(codigo, 0, saida)
        self.assertEqual(Site.consultas, [])

    def test_artigo_no_ar_passa_mesmo_com_a_data_trocada(self):
        antes = self.iniciar()
        depois = self.escrever("2026-11-20")
        Site.no_ar = {"/articles/um"}
        codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 0, saida)
        self.assertEqual((Site.consultas, len(Site.pedidos)), (["/articles/um"], 1))

    def test_sem_site_recusa_com_o_motivo(self):
        antes = self.iniciar()
        depois = self.escrever("2026-12-02")
        casos = [
            ("", "falta configurar PORTFOLIO_URL"),
            ("http://127.0.0.1:1", "não deu para falar com o site"),
            ("site-sem-https", "não deu para falar com o site"),
        ]
        for url, motivo in casos:
            with self.subTest(url=url), mock.patch.dict(os.environ, {"PORTFOLIO_URL": url}):
                codigo, saida = self.rodar(desde=antes, ate=depois)
                self.assertEqual(codigo, 1)
                self.assertIn("A primeira data aceita é 2026-12-04", saida)
                self.assertIn(motivo, saida)

    def test_publicacao_manual_nao_trava(self):
        self.iniciar()
        self.escrever("2026-12-02")
        codigo, saida = self.rodar("_2026/um")
        self.assertEqual(codigo, 0, saida)
        self.assertEqual(Site.consultas, [])

    def test_dia_do_commit_e_o_de_brasilia(self):
        antes = self.iniciar()
        # 01h UTC do dia 2 ainda é dia 1 em Brasília.
        depois = self.escrever("2026-12-04", quando="2026-12-02T01:00:00+00:00")
        codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 0, saida)

    def test_conta_o_dia_do_merge_e_nao_o_do_branch(self):
        antes = self.iniciar()
        self.git("checkout", "-q", "-b", "artigo")
        self.escrever("2026-12-05")
        self.git("checkout", "-q", "main")
        with mock.patch.dict(os.environ, {"GIT_COMMITTER_DATE": "2026-12-03T12:00:00-03:00"}):
            self.git("merge", "-q", "--no-ff", "-m", "merge", "artigo")
        depois = self.git("rev-parse", "HEAD")
        codigo, saida = self.rodar(desde=antes, ate=depois)
        self.assertEqual(codigo, 1)
        self.assertEqual(publicar.dia_de_entrada("_2026/um", date(2026, 12, 5), depois, self.raiz), date(2026, 12, 3))


class TesteSlug(unittest.TestCase):
    def test_slug_repetido(self):
        with tempfile.TemporaryDirectory() as temporaria:
            for nome in ("a", "b"):
                pasta = Path(temporaria) / "_2026" / nome
                pasta.mkdir(parents=True)
                (pasta / "artigo.md").write_text(ARTIGO.format(slug="igual", status="pronto"), encoding="utf-8")
            erros, _, _ = checagens.checar(pasta / "artigo.md")
        self.assertIn("frontmatter: slug 'igual' já usado em _2026/a/artigo.md", erros)


class TesteTags(unittest.TestCase):
    def erros(self, valor):
        erros = []
        checagens.checar_tags({"tags": valor}, erros)
        return erros

    def test_aceita_uma_tag_da_lista(self):
        for tag in checagens.TAGS_VALIDAS:
            for valor in (f"[{tag}]", f'["{tag}"]'):
                with self.subTest(valor=valor):
                    self.assertEqual(self.erros(valor), [])

    def test_recusa_o_resto(self):
        casos = [
            ("", "0 tags"),
            ("[]", "0 tags"),
            ("[física, matemática]", "2 tags"),
            ("[matematica]", "tag 'matematica' inválida"),
            ("física", "formato de lista"),
        ]
        for valor, esperado in casos:
            with self.subTest(valor=valor):
                [erro] = self.erros(valor)
                self.assertIn(esperado, erro)

    def test_rascunho_sem_tag_tambem_e_erro(self):
        with tempfile.TemporaryDirectory() as temporaria:
            pasta = Path(temporaria) / "_2026" / "a"
            (pasta / "imagens").mkdir(parents=True)
            (pasta / "imagens" / "figura.svg").write_bytes(b"<svg/>")
            texto = ARTIGO.format(slug="a", status="rascunho").replace("[matemática]", "[]")
            (pasta / "artigo.md").write_text(texto, encoding="utf-8")
            registrar_na_serie(Path(temporaria), "_2026/a")
            erros, avisos, _ = checagens.checar(pasta / "artigo.md")
        self.assertEqual((len(erros), avisos), (1, []))
        self.assertIn("0 tags", erros[0])


if __name__ == "__main__":
    unittest.main()
