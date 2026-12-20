"""Gera o capa.png e uma folha única para conferir a capa e as figuras de um artigo.

Uso:
    python scripts/figuras.py _2026/limite_derivada

Precisa do Chrome (ou do caminho dele na variável CHROME). Grava imagens/capa.png a partir do
capa.svg, em 1920x1080, e uma folha na pasta temporária com cada figura a 360 px (celular) e a
900 px (computador), lado a lado. O caminho da folha sai na última linha: abra e olhe.
"""

import argparse
import html
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from xml.etree import ElementTree

CAPA = (1920, 1080)
LARGURAS = (360, 900)
MARGEM, TITULO = 16, 24
CAMINHOS_DO_CHROME = (
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)


def achar_chrome():
    candidatos = [os.environ.get("CHROME"), *CAMINHOS_DO_CHROME]
    candidatos += [shutil.which(nome) for nome in ("google-chrome", "chromium", "chrome")]
    for candidato in candidatos:
        if candidato and Path(candidato).is_file():
            return candidato
    raise SystemExit("Chrome não encontrado: aponte a variável CHROME para o executável")


def proporcao(svg):
    """Altura dividida pela largura, pelo viewBox."""
    _, _, largura, altura = ElementTree.parse(svg).getroot().get("viewBox", "").replace(",", " ").split()
    return float(altura) / float(largura)


def figuras(imagens):
    return sorted(svg for svg in imagens.glob("*.svg") if svg.stem != "capa")


def montar_folha(imagens):
    """(HTML, largura, altura) com todas as imagens, cada figura nas duas larguras."""
    blocos, altura = [], MARGEM
    capa = imagens / "capa.svg"
    itens = ([(capa, (LARGURAS[0],))] if capa.is_file() else []) + [(svg, LARGURAS) for svg in figuras(imagens)]
    for svg, larguras in itens:
        razao = proporcao(svg)
        imgs = "".join(
            f'<img src="{svg.resolve().as_uri()}" width="{w}" height="{round(w * razao)}">' for w in larguras
        )
        blocos.append(f"<h2>{html.escape(svg.name)}</h2><div>{imgs}</div>")
        altura += TITULO + round(max(larguras) * razao) + MARGEM
    largura = sum(LARGURAS) + 3 * MARGEM
    estilo = (
        f"body{{margin:0;padding:{MARGEM}px {MARGEM}px 0;background:#777;font:14px sans-serif}}"
        f"h2{{margin:0;height:{TITULO}px;font-size:14px;color:#fff}}"
        f"div{{display:flex;gap:{MARGEM}px;align-items:flex-start;margin-bottom:{MARGEM}px}}img{{display:block}}"
    )
    return f"<!doctype html><meta charset=utf-8><style>{estilo}</style>{''.join(blocos)}", largura, altura


def fotografar(chrome, pagina, largura, altura, saida):
    saida.unlink(missing_ok=True)
    subprocess.run(
        [
            chrome,
            "--headless=new",
            "--disable-gpu",
            "--hide-scrollbars",
            "--force-device-scale-factor=1",
            f"--window-size={largura},{altura}",
            f"--screenshot={saida.resolve()}",
            pagina.resolve().as_uri(),
        ],
        check=True,
        capture_output=True,
        timeout=60,
    )
    if not saida.is_file():
        raise SystemExit(f"o Chrome não gravou {saida}")


def main(argv=None):
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Gera a capa em PNG e a folha de conferência das figuras.")
    parser.add_argument("pasta", type=Path, help="pasta do artigo")
    args = parser.parse_args(argv)

    imagens = args.pasta / "imagens"
    if not list(imagens.glob("*.svg")):
        print(f"nenhum SVG em {imagens}")
        return 1
    chrome = achar_chrome()
    temporaria = Path(tempfile.gettempdir()) / "artigos_figuras" / args.pasta.resolve().name
    temporaria.mkdir(parents=True, exist_ok=True)

    capa = imagens / "capa.svg"
    if capa.is_file():
        pagina = temporaria / "capa.html"
        largura, altura = CAPA
        pagina.write_text(
            f'<!doctype html><body style="margin:0"><img src="{capa.resolve().as_uri()}" '
            f'width="{largura}" height="{altura}" style="display:block">',
            encoding="utf-8",
        )
        fotografar(chrome, pagina, largura, altura, imagens / "capa.png")
        print(f"capa: {imagens / 'capa.png'}")
    else:
        print("sem imagens/capa.svg: capa.png não gerada")

    conteudo, largura, altura = montar_folha(imagens)
    pagina = temporaria / "folha.html"
    pagina.write_text(conteudo, encoding="utf-8")
    folha = temporaria / "folha.png"
    fotografar(chrome, pagina, largura, altura, folha)
    print(f"folha ({largura}x{altura}): {folha}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
