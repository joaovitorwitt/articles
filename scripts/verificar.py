"""Roda o código, converte as fórmulas e refaz as contas de um artigo.md.

Uso:
    python scripts/verificar.py _2026/ponto_flutuante/artigo.md

Precisa das dependências de requirements-dev.txt. Sai com código 1 se houver algum erro.

- Código: blocos Python (cerca com python, py ou sem linguagem) rodam na ordem do texto, com as
  mesmas variáveis. Com '>>>', como doctest; sem, só precisam rodar. Bloco que não deve rodar usa
  outra linguagem na cerca, como text.
- Fórmulas: toda $...$ e $$...$$ passa pelo latex2mathml, como no site.
- Respostas: as funções test_* do verificacoes.py da pasta do artigo.

O trabalho roda num processo à parte, para um laço sem fim não travar o CI.
"""

import contextlib
import doctest
import importlib.util
import io
import re
import subprocess
import sys
import tempfile
import traceback
from pathlib import Path

import latex2mathml.converter
from markdown_it import MarkdownIt
from mdit_py_plugins.container import container_plugin
from mdit_py_plugins.dollarmath import dollarmath_plugin
from mdit_py_plugins.front_matter import front_matter_plugin

TEMPO_LIMITE = 60  # segundos por artigo
PYTHON = {"", "python", "py"}
# Publicados antes da exigência do verificacoes.py (issue #22). Artigo novo não entra aqui.
SEM_VERIFICACOES = {
    "_2026/axiomas",
    "_2026/bases_binario",
    "_2026/divisibilidade_primos",
    "_2026/equacoes_1grau",
    "_2026/fracoes_porcentagem",
    "_2026/leis_newton",
    "_2026/logica",
    "_2026/portas_logicas",
    "_2026/potencias_raizes",
}
RESPOSTAS_EM_PARAGRAFO = "**Respostas.**"


def ler(texto):
    """Tokens do artigo, com o mesmo leitor de Markdown do site."""
    md = MarkdownIt("commonmark").enable(["table", "strikethrough"])
    md.use(front_matter_plugin)
    md.use(dollarmath_plugin, allow_digits=False, double_inline=False)
    md.use(container_plugin, name="resposta")
    return md.parse(texto)


def checar_codigo(tokens, erros):
    variaveis = {"__name__": "__main__"}
    for token in tokens:
        if token.type != "fence":
            continue
        linguagem = (token.info.split() or [""])[0].lower()
        if linguagem not in PYTHON:
            continue
        linha = token.map[0] + 2  # a primeira linha depois da cerca
        if re.search(r"^\s*>>>", token.content, re.MULTILINE):
            rodar_doctest(token.content, linha, variaveis, erros)
        else:
            rodar_bloco(token.content, linha, variaveis, erros)


def rodar_doctest(codigo, linha, variaveis, erros):
    teste = doctest.DocTestParser().get_doctest(codigo, variaveis, "bloco", None, 0)
    saida = []
    runner = doctest.DocTestRunner()
    runner.run(teste, out=saida.append, clear_globs=False)
    # get_doctest trabalha numa cópia; os próximos blocos precisam ver o que este criou.
    variaveis.update(teste.globs)
    if runner.failures:
        relatorio = "".join(saida).split("*" * 70)[1]
        relatorio = relatorio[relatorio.find("Failed example:") :].strip()
        erros.append(f"linha {linha}: o código não dá o que o texto mostra\n{relatorio}")


def rodar_bloco(codigo, linha, variaveis, erros):
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            exec(compile(codigo, "bloco", "exec"), variaveis)
    except (Exception, SystemExit) as erro:
        erros.append(f"linha {linha}: o código falha: {type(erro).__name__}: {erro}")


def formulas(tokens, linha=1):
    """(linha, TeX, modo) de cada fórmula. Numa fórmula inline, a linha é a do bloco de texto."""
    for token in tokens:
        if token.map:
            linha = token.map[0] + 1
        if token.type.startswith("math"):
            yield linha, token.content, "block" if token.type.startswith("math_block") else "inline"
        yield from formulas(token.children or [], linha)


def checar_formulas(tokens, erros):
    for linha, tex, modo in formulas(tokens):
        try:
            latex2mathml.converter.convert(tex, display=modo)
        except Exception as erro:  # o latex2mathml não tem uma classe base de erro
            erros.append(f"linha {linha}: fórmula que o site não converte ({type(erro).__name__}): {tex.strip()}")


def tem_resposta_numerica(tokens):
    dentro = 0
    for token in tokens:
        if token.type == "container_resposta_open":
            dentro += 1
        elif token.type == "container_resposta_close":
            dentro -= 1
        texto = token.content
        antiga = token.type == "inline" and texto.startswith(RESPOSTAS_EM_PARAGRAFO)
        if (dentro or antiga) and re.search(r"\d", texto):
            return True
    return False


def checar_respostas(caminho, tokens, erros):
    pasta = caminho.parent
    arquivo = pasta / "verificacoes.py"
    if not arquivo.is_file():
        relativo = f"{pasta.parent.name}/{pasta.name}"
        if relativo not in SEM_VERIFICACOES and tem_resposta_numerica(tokens):
            erros.append("há resposta numérica e falta o verificacoes.py na pasta do artigo")
        return

    spec = importlib.util.spec_from_file_location("verificacoes", arquivo)
    modulo = importlib.util.module_from_spec(spec)
    try:
        spec.loader.exec_module(modulo)
    except (Exception, SystemExit) as erro:
        erros.append(f"verificacoes.py não carrega: {type(erro).__name__}: {erro}")
        return
    testes = [(nome, f) for nome, f in vars(modulo).items() if nome.startswith("test_") and callable(f)]
    if not testes:
        erros.append("verificacoes.py sem nenhuma função test_*")
    for nome, teste in testes:
        try:
            teste()
        except (Exception, SystemExit) as erro:
            quadro = traceback.extract_tb(erro.__traceback__)[-1]
            erros.append(
                f"verificacoes.py, {nome}, linha {quadro.lineno}: {type(erro).__name__}: {quadro.line} {erro}".strip()
            )


def verificar(caminho):
    """Roda as três verificações neste processo e devolve os erros."""
    caminho = caminho.resolve()
    tokens = ler(caminho.read_text(encoding="utf-8"))
    erros = []
    checar_formulas(tokens, erros)
    # O código do artigo roda numa pasta vazia, para não deixar arquivo no repositório.
    with tempfile.TemporaryDirectory() as temporaria, contextlib.chdir(temporaria):
        checar_codigo(tokens, erros)
    checar_respostas(caminho, tokens, erros)
    return erros


def executar(caminho, tempo_limite=TEMPO_LIMITE):
    """Roda a verificação num processo filho e devolve o código de saída."""
    comando = [sys.executable, "-B", str(Path(__file__).resolve()), "--filho", str(caminho)]
    try:
        return subprocess.run(comando, stdin=subprocess.DEVNULL, timeout=tempo_limite).returncode
    except subprocess.TimeoutExpired:
        print(f"  [ERRO]  {caminho}: passou de {tempo_limite} s (laço sem fim?)")
        return 1


def main(argv):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    filho = argv[:1] == ["--filho"]
    argv = argv[1:] if filho else argv
    if len(argv) != 1:
        print("uso: python scripts/verificar.py <caminho/do/artigo.md>")
        return 2
    caminho = Path(argv[0])
    if not caminho.is_file():
        print(f"arquivo não encontrado: {caminho}")
        return 2
    if not filho:
        print(f"Verificação: {caminho}", flush=True)
        return executar(caminho)

    erros = verificar(caminho)
    for erro in erros:
        print(f"  [ERRO]  {erro}")
    if not erros:
        print("  tudo certo")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
