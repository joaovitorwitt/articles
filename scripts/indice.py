"""Índice curto das séries: termos e notação que cada artigo apresentou.

Uso:
    python scripts/indice.py                  índice de todos os artigos
    python scripts/indice.py slug [slug ...]  entradas completas desses artigos (os requisitos)

O índice sai dos próprios series/<serie>.md, então não há um segundo arquivo para manter.
"""

import re
import sys
from pathlib import Path

import checagens

RAIZ = Path(__file__).resolve().parent.parent
TITULO = re.compile(r"^### +\d+\. .*?\(`(_[^`]+)`\)")
NO_INDICE = ("- **Termos:**", "- **Notação:**")


def entradas(raiz):
    """{pasta: (série, linhas da entrada)} de todas as seções "### N. Título (`pasta`)"."""
    achadas = {}
    for arquivo in sorted((raiz / "series").glob("*.md")):
        atual = None
        for linha in arquivo.read_text(encoding="utf-8").splitlines():
            titulo = TITULO.match(linha)
            if titulo:
                atual = achadas[titulo.group(1).rstrip("/")] = (arquivo.stem, [linha])
            elif linha.startswith("#"):
                atual = None
            elif atual and linha.strip():
                atual[1].append(linha)
    return achadas


def slugs(raiz):
    """{slug: pasta} dos artigos do repositório."""
    resultado = {}
    for artigo in sorted(raiz.glob("_*/*/artigo.md")):
        campos, _ = checagens.ler_frontmatter(artigo.read_text(encoding="utf-8").splitlines())
        slug = checagens.sem_aspas((campos or {}).get("slug", ""))
        if slug:
            resultado[slug] = artigo.parent.relative_to(raiz).as_posix()
    return resultado


def indice(raiz):
    por_pasta = {pasta: slug for slug, pasta in slugs(raiz).items()}
    partes, serie_atual = [], None
    for pasta, (serie, linhas) in entradas(raiz).items():
        if serie != serie_atual:
            partes.append(f"\n## {serie}")
            serie_atual = serie
        partes.append(f"\n{linhas[0]} slug: {por_pasta.get(pasta, '(sem artigo)')}")
        partes += [linha for linha in linhas[1:] if linha.startswith(NO_INDICE)]
    return "\n".join(partes).strip()


def completas(raiz, pedidos):
    """(texto das entradas pedidas, slugs sem entrada)."""
    de_slug, todas = slugs(raiz), entradas(raiz)
    partes, faltam = [], []
    for slug in pedidos:
        pasta = de_slug.get(slug)
        if pasta in todas:
            partes.append("\n".join(todas[pasta][1]))
        else:
            faltam.append(slug)
    return "\n\n".join(partes), faltam


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    pedidos = sys.argv[1:] if argv is None else argv
    if not pedidos:
        print(indice(RAIZ))
        return 0
    texto, faltam = completas(RAIZ, pedidos)
    if texto:
        print(texto)
    for slug in faltam:
        print(f"sem entrada nas séries: {slug}")
    return 1 if faltam else 0


if __name__ == "__main__":
    sys.exit(main())
