"""Entrega o branch atual: push, PR, espera do CI, merge e conferência da publicação.

Uso:
    python scripts/entregar.py --titulo "Artigo 23: assunto" --corpo corpo.md

O commit é feito antes, à mão. O corpo do PR vem de um arquivo (nos artigos, com "Closes #n" e o
resumo das revisões). Se o PR do branch já existe, ele é aproveitado, então dá para corrigir o que o
CI recusou e rodar de novo. No fim, acompanha a Action "Publicar no site" do commit de merge, mostra
a linha "prévia:" dos artigos agendados e testa a página dos que já saíram. Precisa do gh.
"""

import argparse
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import checagens
import links

RAIZ = Path(__file__).resolve().parent.parent
PUBLICACAO = "publicar.yml"
ESPERA, TENTATIVAS = 10, 30  # até 5 minutos para o GitHub registrar o CI e a Action


class Falha(Exception):
    pass


def rodar(*comando, conferir=True):
    """Roda um comando na raiz e devolve (código, saída)."""
    r = subprocess.run(comando, cwd=RAIZ, capture_output=True, text=True, encoding="utf-8", errors="replace")
    if conferir and r.returncode:
        raise Falha(f"{' '.join(comando)}\n{(r.stdout + r.stderr).strip()}")
    return r.returncode, r.stdout.strip()


def artigos_alterados(arquivos):
    """Pastas de artigo cujo artigo.md ou imagens/ mudaram: as mesmas que disparam a publicação."""
    pastas = []
    for arquivo in arquivos:
        partes = arquivo.split("/")
        if len(partes) >= 3 and partes[0].startswith("_") and partes[0] != "_templates":
            if partes[2] in ("artigo.md", "imagens"):
                pasta = "/".join(partes[:2])
                if pasta not in pastas:
                    pastas.append(pasta)
    return pastas


def esperar_ci(rodar=rodar, dormir=time.sleep):
    """Logo depois de abrir o PR o check ainda não existe: espera aparecer antes de acompanhar."""
    for _ in range(TENTATIVAS):
        _, saida = rodar("gh", "pr", "view", "--json", "statusCheckRollup", conferir=False)
        if saida and json.loads(saida).get("statusCheckRollup"):
            break
        dormir(ESPERA)
    else:
        raise Falha("o CI não começou")
    codigo, saida = rodar("gh", "pr", "checks", "--watch", "--fail-fast", conferir=False)
    if codigo:
        raise Falha(f"o CI falhou. Corrija no branch, faça o commit e rode de novo.\n{saida}")


def rodada_da_publicacao(commit, rodar=rodar, dormir=time.sleep):
    for _ in range(TENTATIVAS):
        _, saida = rodar("gh", "run", "list", "--workflow", PUBLICACAO, "--commit", commit, "--json", "databaseId")
        rodadas = json.loads(saida or "[]")
        if rodadas:
            return str(rodadas[0]["databaseId"])
        dormir(ESPERA)
    raise Falha(f"a Action de publicação não apareceu para o commit {commit}")


def testar_pagina(url):
    try:
        pedido = urllib.request.Request(url, headers={"User-Agent": links.AGENTE})
        with urllib.request.urlopen(pedido, timeout=links.TEMPO_LIMITE) as resposta:
            return str(resposta.status)
    except urllib.error.HTTPError as erro:
        erro.close()
        return str(erro.code)
    except Exception as erro:  # sem rede ou tempo esgotado: o merge já foi, só avisa
        return str(erro) or type(erro).__name__


def conferir_publicacao(pastas, rodar=rodar, dormir=time.sleep, testar=testar_pagina):
    _, commit = rodar("git", "rev-parse", "HEAD")
    rodada = rodada_da_publicacao(commit, rodar, dormir)
    codigo, saida = rodar("gh", "run", "watch", rodada, "--exit-status", conferir=False)
    if codigo:
        raise Falha(f"a publicação falhou (gh run view {rodada} --log-failed)\n{saida}")
    print(f"publicação: ok (rodada {rodada})")
    _, log = rodar("gh", "run", "view", rodada, "--log")
    for linha in log.splitlines():
        if "prévia:" in linha:
            print(linha[linha.index("prévia:") :])
    _, site = rodar("gh", "variable", "get", "PORTFOLIO_URL", conferir=False)
    if not site:
        return
    for pasta in pastas:
        artigo = RAIZ / pasta / "artigo.md"
        if not artigo.is_file():
            continue
        campos, _ = checagens.ler_frontmatter(artigo.read_text(encoding="utf-8").splitlines())
        campos = campos or {}
        if checagens.sem_aspas(campos.get("status", "")) != "pronto":
            continue
        url = f"{site.rstrip('/')}/articles/{checagens.sem_aspas(campos.get('slug', ''))}"
        print(f"página: {testar(url)} {url} (data {checagens.sem_aspas(campos.get('data', ''))})")
    print("404 é esperado em artigo agendado; 429 é o limite da Vercel, confira depois.")


def entregar(titulo, corpo, rodar=rodar, dormir=time.sleep, testar=testar_pagina):
    _, branch = rodar("git", "branch", "--show-current")
    if branch in ("", "main"):
        raise Falha("rode no branch da entrega, não na main")
    _, pendente = rodar("git", "status", "--porcelain")
    if pendente:
        raise Falha(f"há mudanças sem commit:\n{pendente}")
    rodar("git", "push", "--set-upstream", "origin", branch)
    codigo, url = rodar("gh", "pr", "view", "--json", "url,state", conferir=False)
    if codigo or json.loads(url)["state"] != "OPEN":
        _, url = rodar("gh", "pr", "create", "--base", "main", "--title", titulo, "--body-file", str(corpo))
        print(f"PR: {url}")
    else:
        print(f"PR já aberto: {json.loads(url)['url']}")
    _, arquivos = rodar("git", "diff", "--name-only", "origin/main...HEAD")
    pastas = artigos_alterados(arquivos.splitlines())
    esperar_ci(rodar, dormir)
    print("CI: ok")
    rodar("gh", "pr", "merge", "--merge", "--delete-branch")
    print("merge feito")
    rodar("git", "switch", "main")
    rodar("git", "pull", "--ff-only")
    if pastas:
        conferir_publicacao(pastas, rodar, dormir, testar)
    else:
        print("nenhum artigo mudou: nada a publicar")


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Abre o PR, espera o CI, faz o merge e confere a publicação.")
    parser.add_argument("--titulo", required=True)
    parser.add_argument("--corpo", required=True, type=Path, help="arquivo com a descrição do PR")
    args = parser.parse_args(argv)
    if not args.corpo.is_file():
        print(f"arquivo não encontrado: {args.corpo}")
        return 2
    try:
        entregar(args.titulo, args.corpo.resolve())
    except Falha as erro:
        print(f"parou: {erro}")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
