"""Confere se os links externos dos artigos ainda abrem.

Uso:
    python scripts/links.py
    python scripts/links.py --relatorio quebrados.md

Lê os links dos artigo.md (as revisões ficam de fora) e lista o estado de cada um. Com --relatorio,
grava o texto da issue se houver link quebrado; sem link quebrado, o arquivo não é criado.
Link quebrado não muda o código de saída: código diferente de 0 é falha do próprio script.
"""

import argparse
import socket
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import quote, urldefrag, urlsplit, urlunsplit

import checagens

RAIZ = Path(__file__).resolve().parent.parent
TEMPO_LIMITE = 20
TENTATIVAS = 2
SIMULTANEOS = 4
AGENTE = "Mozilla/5.0 (compatible; conferidor-de-links)"
OK, QUEBRADO, CONFERIR = "ok", "quebrado", "conferir"
# Só "o domínio não existe". Falha passageira de DNS (EAI_AGAIN) cai em conferir.
SEM_DOMINIO = {getattr(socket, nome) for nome in ("EAI_NONAME", "EAI_NODATA") if hasattr(socket, nome)}


def links_do_artigo(texto):
    """Endereços http(s) do corpo, fora de código e de fórmulas."""
    linhas = texto.splitlines()
    _, inicio = checagens.ler_frontmatter(linhas)
    corpo = "\n".join(checagens.mascarar_formulas(checagens.mascarar_codigo(linhas[inicio:])))
    destinos = checagens.LINK_MD.findall(corpo) + [a or b for a, b in checagens.LINK_HTML.findall(corpo)]
    return [d for d in destinos if d.lower().startswith(("http://", "https://"))]


def juntar_links(raiz):
    """{endereço sem o #trecho: [artigos que o usam]}, na ordem em que aparecem."""
    links = {}
    for artigo in sorted(raiz.glob("_*/*/artigo.md")):
        nome = artigo.relative_to(raiz).as_posix()
        for destino in links_do_artigo(artigo.read_text(encoding="utf-8")):
            usos = links.setdefault(urldefrag(destino).url, [])
            if nome not in usos:
                usos.append(nome)
    return links


def codificar(url):
    """O urllib só aceita ASCII: codifica os acentos do caminho e da consulta."""
    partes = urlsplit(url)
    seguros = "%/:=&?~+!$,;'@()*[]-._"
    return urlunsplit(partes._replace(path=quote(partes.path, seguros), query=quote(partes.query, seguros)))


def tentar(url, tempo_limite):
    """(estado, detalhe) de um pedido GET, seguindo redirecionamentos e sem baixar o corpo."""
    try:
        pedido = urllib.request.Request(codificar(url), headers={"User-Agent": AGENTE, "Accept": "*/*"})
        with urllib.request.urlopen(pedido, timeout=tempo_limite) as resposta:
            return OK, str(resposta.status)
    except urllib.error.HTTPError as erro:
        erro.close()
        return (QUEBRADO if erro.code in (404, 410) else CONFERIR), str(erro.code)
    except urllib.error.URLError as erro:
        if isinstance(erro.reason, socket.gaierror) and erro.reason.errno in SEM_DOMINIO:
            return QUEBRADO, "domínio não existe"
        return CONFERIR, str(erro.reason)
    except Exception as erro:  # tempo esgotado na leitura, conexão cortada, endereço malformado
        return CONFERIR, str(erro) or type(erro).__name__


def testar(url, tempo_limite=TEMPO_LIMITE):
    for _ in range(TENTATIVAS):
        estado, detalhe = tentar(url, tempo_limite)
        if estado == OK:
            break
    return estado, detalhe


def testar_todos(urls, tempo_limite=TEMPO_LIMITE):
    with ThreadPoolExecutor(SIMULTANEOS) as executor:
        return dict(zip(urls, executor.map(lambda url: testar(url, tempo_limite), urls)))


def relatorio(links, estados):
    """Texto da issue, em Markdown."""
    partes = [
        "Gerado pelo `scripts/links.py` (workflow [Conferir links](../actions/workflows/links.yml)). "
        "Cada rodada com link quebrado reescreve este texto. Feche a issue depois de corrigir."
    ]
    secoes = [
        (QUEBRADO, "Quebrados", "404, 410 ou domínio que não existe."),
        (CONFERIR, "Conferir à mão", "Muitos sites bloqueiam robôs: abra no navegador antes de trocar."),
    ]
    for estado, titulo, nota in secoes:
        itens = [
            f"- <{url}> ({detalhe}), em " + ", ".join(f"`{artigo}`" for artigo in links[url])
            for url, (e, detalhe) in estados.items()
            if e == estado
        ]
        if itens:
            partes.append(f"## {titulo}\n\n{nota}\n\n" + "\n".join(itens))
    return "\n\n".join(partes) + "\n"


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Confere os links externos dos artigos.")
    parser.add_argument("--relatorio", type=Path, help="grava o texto da issue se houver link quebrado")
    args = parser.parse_args(argv)

    links = juntar_links(RAIZ)
    if not links:
        print("nenhum link encontrado nos artigos")
        return 1
    estados = testar_todos(list(links))

    totais = {estado: 0 for estado in (QUEBRADO, CONFERIR, OK)}
    for estado in totais:
        for url, (e, detalhe) in estados.items():
            if e == estado:
                totais[estado] += 1
                print(f"[{estado}] {url} ({detalhe})")
    print(f"{len(links)} links: {totais[OK]} ok, {totais[QUEBRADO]} quebrados, {totais[CONFERIR]} para conferir à mão")

    if args.relatorio and totais[QUEBRADO]:
        args.relatorio.write_text(relatorio(links, estados), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
