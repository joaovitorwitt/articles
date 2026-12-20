"""Baixa páginas de fontes (HTML ou PDF) e mostra só os trechos pedidos.

Uso:
    python scripts/fontes.py URL [URL ...] -t "1684" -t "máximos e mínimos"

A busca ignora maiúsculas e acentos. Cada trecho vem com o contexto em volta, para conferir o fato
sem ler a página inteira. O texto baixado fica guardado na pasta temporária, então uma segunda busca
na mesma página não baixa de novo. PDF precisa do pypdf (requirements-dev.txt).

Sai com código 1 se alguma página não abrir ou não tiver texto: aí vale um subagente ou outra fonte.
"""

import argparse
import gzip
import hashlib
import io
import re
import sys
import tempfile
import unicodedata
import urllib.request
from html.parser import HTMLParser
from pathlib import Path

import links

GUARDADOS = Path(tempfile.gettempdir()) / "artigos_fontes"
TEMPO_LIMITE = 40
TAMANHO_MAXIMO = 30 * 1024 * 1024
CONTEXTO, MAXIMO_POR_TERMO = 250, 3
FORA = {"script", "style", "noscript", "svg", "nav", "header", "footer"}


class Texto(HTMLParser):
    """Só o texto visível. O MathJax em <script type="math/tex"> também fica de fora."""

    def __init__(self):
        super().__init__()
        self.partes = []
        self.fora = []

    def handle_starttag(self, tag, atributos):
        if tag in FORA:
            self.fora.append(tag)
        elif tag == "img":
            self.partes.append(f" {dict(atributos).get('alt') or ''} ")
        elif tag in ("p", "br", "div", "li", "tr", "h1", "h2", "h3", "h4"):
            self.partes.append(" ")

    def handle_endtag(self, tag):
        if tag in self.fora:
            del self.fora[len(self.fora) - 1 - self.fora[::-1].index(tag)]

    def handle_data(self, dados):
        if not self.fora:
            self.partes.append(dados)


def texto_de_html(html):
    leitor = Texto()
    leitor.feed(html)
    leitor.close()
    return " ".join("".join(leitor.partes).split())


def texto_de_pdf(conteudo):
    from pypdf import PdfReader  # só quem lê PDF precisa dele

    return " ".join(" ".join(pagina.extract_text() or "" for pagina in PdfReader(io.BytesIO(conteudo)).pages).split())


def extrair(conteudo, tipo):
    """Texto corrido de uma resposta, pelo conteúdo ou pelo Content-Type."""
    if conteudo.startswith(b"%PDF"):
        return texto_de_pdf(conteudo)
    declarado = re.search(r"charset=([\w-]+)", tipo, re.IGNORECASE)
    declarado = declarado or re.search(rb"<meta[^>]+charset=[\"']?([\w-]+)", conteudo[:4096], re.IGNORECASE)
    charset = declarado.group(1) if declarado else "utf-8"
    charset = charset.decode() if isinstance(charset, bytes) else charset
    try:
        decodificado = conteudo.decode(charset, errors="replace")
    except LookupError:
        decodificado = conteudo.decode("utf-8", errors="replace")
    return decodificado if tipo.startswith("text/plain") else texto_de_html(decodificado)


def baixar(url):
    if not url.lower().startswith(("http://", "https://")):
        raise ValueError("só http e https")
    pedido = urllib.request.Request(links.codificar(url), headers={"User-Agent": links.AGENTE})
    with urllib.request.urlopen(pedido, timeout=TEMPO_LIMITE) as resposta:
        conteudo = resposta.read(TAMANHO_MAXIMO)
        if resposta.headers.get("Content-Encoding") == "gzip":
            conteudo = gzip.decompress(conteudo)
        return conteudo, resposta.headers.get("Content-Type", "")


def obter(url):
    guardado = GUARDADOS / (hashlib.sha256(url.encode()).hexdigest() + ".txt")
    if guardado.is_file():
        return guardado.read_text(encoding="utf-8")
    texto = extrair(*baixar(url))
    if texto:
        GUARDADOS.mkdir(exist_ok=True)
        guardado.write_text(texto, encoding="utf-8")
    return texto


def simplificar(texto):
    """Minúsculas sem acento, um caractere para cada um do original (as posições continuam valendo)."""
    return "".join(unicodedata.normalize("NFD", c)[0].lower()[0] for c in texto)


def trechos(texto, termos, contexto=CONTEXTO, maximo=MAXIMO_POR_TERMO):
    """(intervalos a mostrar, sem sobreposição; {termo: quantas vezes aparece})."""
    simples = simplificar(texto)
    intervalos, contagem = [], {}
    for termo in termos:
        achados = [m.span() for m in re.finditer(re.escape(simplificar(termo)), simples)]
        contagem[termo] = len(achados)
        intervalos += [(max(0, a - contexto), min(len(texto), b + contexto)) for a, b in achados[:maximo]]
    juntos = []
    for a, b in sorted(intervalos):
        if juntos and a <= juntos[-1][1]:
            juntos[-1][1] = max(juntos[-1][1], b)
        else:
            juntos.append([a, b])
    return [texto[a:b] for a, b in juntos], contagem


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Mostra os trechos pedidos de páginas e PDFs.")
    parser.add_argument("urls", nargs="+", metavar="url")
    parser.add_argument("-t", "--termo", action="append", required=True, help="palavra ou frase (pode repetir)")
    parser.add_argument("--contexto", type=int, default=CONTEXTO, help="caracteres de cada lado")
    parser.add_argument("--maximo", type=int, default=MAXIMO_POR_TERMO, help="trechos por termo")
    args = parser.parse_args(argv)

    codigo = 0
    for url in args.urls:
        print(f"== {url}")
        try:
            texto = obter(url)
        except Exception as erro:  # rede, PDF quebrado, pypdf ausente: o próximo endereço continua
            print(f"  falhou: {erro or type(erro).__name__}")
            codigo = 1
            continue
        if not texto:
            print("  falhou: página sem texto (imagem ou montada por JavaScript)")
            codigo = 1
            continue
        partes, contagem = trechos(texto, args.termo, args.contexto, args.maximo)
        print("  " + ", ".join(f'"{termo}": {n}x' for termo, n in contagem.items()) + f" (texto: {len(texto)} caracteres)")
        for parte in partes:
            print(f"  … {parte} …")
    return codigo


if __name__ == "__main__":
    sys.exit(main())
