import contextlib
import io
import json
import unittest

import entregar


class Comandos:
    """Responde pelos comandos git e gh e guarda o que foi chamado."""

    def __init__(self, **respostas):
        self.chamados = []
        self.respostas = {
            "git branch": (0, "artigo-x"),
            "git status": (0, ""),
            "git diff": (0, "_2026/x/artigo.md\nseries/computacao.md"),
            "git rev-parse": (0, "abc123"),
            "gh pr view --json url,state": (1, ""),
            "gh pr view --json statusCheckRollup": (0, json.dumps({"statusCheckRollup": [{}]})),
            "gh run list": (0, json.dumps([{"databaseId": 7}])),
            "gh run view": (0, "publicar\tPublicar\t prévia: https://site/previa"),
            "gh variable": (0, ""),
            **{chave.replace("_", " "): valor for chave, valor in respostas.items()},
        }

    def __call__(self, *comando, conferir=True):
        linha = " ".join(comando)
        self.chamados.append(linha)
        codigo, saida = next((r for chave, r in self.respostas.items() if linha.startswith(chave)), (0, ""))
        if conferir and codigo:
            raise entregar.Falha(linha)
        return codigo, saida

    def chamou(self, comeco):
        return any(linha.startswith(comeco) for linha in self.chamados)


def entregar_com(comandos):
    saida = io.StringIO()
    with contextlib.redirect_stdout(saida):
        entregar.entregar("t", "corpo.md", rodar=comandos, dormir=lambda s: None, testar=lambda url: "200")
    return saida.getvalue()


class Entrega(unittest.TestCase):
    def test_abre_pr_faz_merge_e_mostra_previa(self):
        comandos = Comandos()
        saida = entregar_com(comandos)
        self.assertTrue(comandos.chamou("gh pr create"))
        self.assertTrue(comandos.chamou("gh pr merge --merge --delete-branch"))
        self.assertIn("prévia: https://site/previa", saida)

    def test_na_main_ou_com_pendencia_nao_faz_nada(self):
        for comandos in (Comandos(git_branch=(0, "main")), Comandos(git_status=(0, " M artigo.md"))):
            with self.assertRaises(entregar.Falha):
                entregar_com(comandos)
            self.assertFalse(comandos.chamou("git push"))

    def test_ci_vermelho_nao_faz_merge(self):
        comandos = Comandos()
        comandos.respostas["gh pr checks"] = (1, "checagens fail")
        with self.assertRaises(entregar.Falha):
            entregar_com(comandos)
        self.assertFalse(comandos.chamou("gh pr merge"))

    def test_pr_ja_aberto_e_aproveitado(self):
        comandos = Comandos()
        comandos.respostas["gh pr view --json url,state"] = (0, json.dumps({"url": "u", "state": "OPEN"}))
        entregar_com(comandos)
        self.assertFalse(comandos.chamou("gh pr create"))

    def test_sem_artigo_nao_procura_publicacao(self):
        comandos = Comandos(git_diff=(0, "scripts/fontes.py"))
        entregar_com(comandos)
        self.assertFalse(comandos.chamou("gh run"))

    def test_so_artigo_e_imagens_contam(self):
        arquivos = ["_2026/a/imagens/capa.svg", "_2026/a/artigo.md", "_2026/b/revisoes/v1.md", "_templates/artigo.md"]
        self.assertEqual(entregar.artigos_alterados(arquivos), ["_2026/a"])


if __name__ == "__main__":
    unittest.main()
