"""Publica no site os artigos prontos, pelo endpoint POST /api/articles do portfolio.

Uso:
    python scripts/publicar.py _2026/axiomas                  publica a pasta
    python scripts/publicar.py --dry-run _2026/axiomas        só mostra o que seria enviado
    python scripts/publicar.py --desde <commit> --ate <commit>
                                                              publica as pastas alteradas entre os dois

Lê PORTFOLIO_URL e PORTFOLIO_PUBLISH_TOKEN do ambiente (o --dry-run não precisa do token).

Com --desde, também com --dry-run, artigo novo só passa com 'data' pelo menos 3 dias depois do dia em
que virou 'pronto', contado pelo commit. ANTECEDENCIA_DIAS no ambiente troca os 3 dias (0 desliga a trava). Artigo que já está no ar passa sempre, e é para saber isso que
a trava consulta PORTFOLIO_URL. Publicar uma pasta à mão não tem trava.
O site atualiza o artigo que já tem o mesmo slug, então publicar de novo não duplica nada.
Sai com código 1 se algum artigo não puder ser publicado.
"""

import argparse
import json
import mimetypes
import os
import re
import subprocess
import sys
import urllib.error
import urllib.request
import uuid
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import NamedTuple
from urllib.parse import unquote, urljoin, urlsplit

import checagens

RAIZ = Path(__file__).resolve().parent.parent
PASTA_ARTIGO = re.compile(r"_[^/]+/[^/]+")
ALTERACAO = re.compile(rf"({PASTA_ARTIGO.pattern})/(?:artigo\.md|imagens/.+)")
TEMPO_LIMITE = 120  # segundos; o site renderiza o artigo e sobe as imagens antes de responder
BRASILIA = timezone(timedelta(hours=-3))  # fixo: no Windows, o zoneinfo depende do pacote tzdata
ANTECEDENCIA_PADRAO = 3  # dias: dois dias inteiros para ler antes de o artigo ir ao ar


class ErroPublicacao(Exception):
    pass


class Arquivo(NamedTuple):
    campo: str
    nome: str
    dados: bytes


class Pacote(NamedTuple):
    slug: str
    arquivos: list


def registrar(nivel, mensagem):
    """Mostra um erro ou aviso; no GitHub Actions, ele também vira anotação do job."""
    if os.environ.get("GITHUB_ACTIONS") == "true":
        comando = {"ERRO": "error", "AVISO": "warning"}[nivel]
        escapada = mensagem.replace("%", "%25").replace("\r", "%0D").replace("\n", "%0A")
        print(f"::{comando}::{escapada}")
    else:
        print(f"[{nivel}] {mensagem}")


def pastas_alteradas(desde, ate, raiz=RAIZ):
    """Pastas de artigo com artigo.md ou imagens alterados entre dois commits."""
    resultado = subprocess.run(
        ["git", "diff", "--name-only", "--no-renames", "-z", desde, ate, "--"],
        cwd=raiz,
        capture_output=True,
        encoding="utf-8",
    )
    if resultado.returncode:
        raise ErroPublicacao(
            f"não deu para comparar {desde} com {ate}: {resultado.stderr.strip()}\n"
            "Publique as pastas à mão, pelo workflow_dispatch."
        )
    achados = (ALTERACAO.fullmatch(nome) for nome in resultado.stdout.split("\0"))
    return sorted({m.group(1) for m in achados if m})


def normalizar_pasta(texto):
    """'./_2026/axiomas/' ou '_2026/axiomas/artigo.md' -> '_2026/axiomas'."""
    pasta = texto.strip().replace("\\", "/").removeprefix("./").rstrip("/").removesuffix("/artigo.md")
    if not PASTA_ARTIGO.fullmatch(pasta) or ".." in pasta.split("/"):
        raise ErroPublicacao(f"'{texto}' não é uma pasta de artigo (use _<ano>/<nome_curto>)")
    return pasta


def montar_pacote(pasta):
    """Junta o que o site precisa: artigo.md, as imagens que o texto usa, a capa e o slug."""
    artigo = pasta / "artigo.md"
    linhas = artigo.read_text(encoding="utf-8").splitlines()
    campos, inicio = checagens.ler_frontmatter(linhas)
    corpo = "\n".join(checagens.mascarar_codigo(linhas)[inicio:])

    # O site só troca o endereço das imagens escritas em Markdown.
    for caminho in checagens.IMAGEM_HTML.findall(corpo):
        if not re.match(r"^([a-z]+:|/)", caminho):
            raise ErroPublicacao(f"imagem em <img>: {caminho}. Use ![descrição]({caminho})")

    arquivos = [Arquivo("markdown", "artigo.md", artigo.read_bytes())]
    for caminho in dict.fromkeys(checagens.IMAGEM_MD.findall(corpo)):
        if re.match(r"^([a-z]+:|/)", caminho):
            continue
        imagem = pasta / unquote(caminho)
        if imagem.resolve().parent != (pasta / "imagens").resolve():
            raise ErroPublicacao(f"imagem fora da pasta imagens/: {caminho}")
        arquivos.append(Arquivo("images[]", imagem.name, imagem.read_bytes()))

    capa = pasta / "imagens" / "capa.png"
    if not capa.is_file():
        raise ErroPublicacao("falta a capa, imagens/capa.png")
    arquivos.append(Arquivo("cover", "capa.png", capa.read_bytes()))
    return Pacote(checagens.sem_aspas(campos["slug"]), arquivos)


def montar_multipart(pacote):
    """Devolve (corpo, content-type) de um formulário multipart/form-data."""
    limite = uuid.uuid4().hex
    partes = [f'--{limite}\r\nContent-Disposition: form-data; name="slug"\r\n\r\n{pacote.slug}\r\n'.encode()]
    for arquivo in pacote.arquivos:
        nome = arquivo.nome.replace('"', "%22")
        tipo = mimetypes.guess_type(arquivo.nome)[0] or "application/octet-stream"
        partes.append(
            f"--{limite}\r\n"
            f'Content-Disposition: form-data; name="{arquivo.campo}"; filename="{nome}"\r\n'
            f"Content-Type: {tipo}\r\n\r\n".encode()
        )
        partes += [arquivo.dados, b"\r\n"]
    partes.append(f"--{limite}--\r\n".encode())
    return b"".join(partes), f"multipart/form-data; boundary={limite}"


class SemRedirecionar(urllib.request.HTTPRedirectHandler):
    """Seguir um redirecionamento trocaria o POST por GET e mandaria o token para outro endereço."""

    def redirect_request(self, *args, **kwargs):
        return None


def explicar_erro(erro):
    """Mensagem de uma resposta de erro do site: a lista 'errors' do JSON ou o começo do texto."""
    with erro:
        texto = erro.read().decode("utf-8", errors="replace").strip()
    try:
        detalhe = "\n".join(str(e) for e in json.loads(texto)["errors"])
    except (ValueError, KeyError, TypeError):
        detalhe = texto[:500]
    dica = {
        401: "Confira o secret PORTFOLIO_PUBLISH_TOKEN. ",
        404: "Confira a variable PORTFOLIO_URL e se o endpoint já está no ar. ",
        413: "O artigo passou do limite de tamanho do site (cerca de 4,5 MB). ",
    }.get(erro.code, "")
    if 300 <= erro.code < 400:
        dica = f"O site redirecionou para {erro.headers.get('Location')}; confira a variable PORTFOLIO_URL. "
        detalhe = ""
    return f"o site respondeu {erro.code}. {dica}{detalhe}".strip()


def enviar(pacote, url_site, token):
    corpo, tipo = montar_multipart(pacote)
    pedido = urllib.request.Request(
        f"{url_site}/api/articles",
        data=corpo,
        method="POST",
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": tipo,
            "Accept": "application/json",
            "User-Agent": "articles-publicar",
        },
    )
    try:
        with urllib.request.build_opener(SemRedirecionar).open(pedido, timeout=TEMPO_LIMITE) as resposta:
            texto = resposta.read()
    except urllib.error.HTTPError as erro:
        raise ErroPublicacao(explicar_erro(erro)) from erro
    except OSError as erro:  # inclui URLError e tempo esgotado
        raise ErroPublicacao(f"não deu para falar com o site: {erro}") from erro

    try:
        resultado = json.loads(texto)
        resultado["url"], resultado["created"]
    except (ValueError, KeyError, TypeError) as erro:
        raise ErroPublicacao("o site respondeu algo que não é o JSON esperado") from erro
    return resultado


def ler_configuracao():
    url_site = os.environ.get("PORTFOLIO_URL", "").strip().rstrip("/")
    token = os.environ.get("PORTFOLIO_PUBLISH_TOKEN", "").strip()
    faltando = [n for n, v in (("PORTFOLIO_URL", url_site), ("PORTFOLIO_PUBLISH_TOKEN", token)) if not v]
    if faltando:
        raise ErroPublicacao(f"falta configurar {' e '.join(faltando)} (Settings → Secrets and variables → Actions)")
    partes = urlsplit(url_site)
    if partes.scheme != "https" and partes.hostname not in ("localhost", "127.0.0.1"):
        raise ErroPublicacao("PORTFOLIO_URL precisa começar com https://")
    return url_site, token


def hoje_em_brasilia():
    return datetime.now(BRASILIA).date()


def ler_dia(valor):
    """O dia de um campo 'data', com ou sem hora; None se não for uma data."""
    try:
        return date.fromisoformat(checagens.sem_aspas(valor)[:10])
    except ValueError:
        return None


def rodar_git(raiz, *args):
    resultado = subprocess.run(["git", *args], cwd=raiz, capture_output=True, encoding="utf-8", errors="replace")
    if resultado.returncode:
        raise ErroPublicacao(f"git {args[0]} falhou: {resultado.stderr.strip()}")
    return resultado.stdout


def dia_de_entrada(pasta, dia, ate, raiz=RAIZ):
    """Dia, em Brasília, do commit em que o artigo passou a estar 'pronto' com essa data.

    Segue o primeiro pai a partir de 'ate', então conta o merge na main, e não os commits do branch.
    Devolve None se a versão em 'ate' não for essa.
    """
    caminho = f"{pasta}/artigo.md"
    entrada = None
    for linha in rodar_git(raiz, "log", "--first-parent", "--format=%H %ct", ate, "--", caminho).splitlines():
        commit, instante = linha.split()
        try:
            texto = rodar_git(raiz, "show", f"{commit}:{caminho}")
        except ErroPublicacao:  # o commit apagou o artigo
            break
        campos = checagens.ler_frontmatter(texto.splitlines())[0] or {}
        if checagens.sem_aspas(campos.get("status", "")) != "pronto" or ler_dia(campos.get("data", "")) != dia:
            break
        entrada = datetime.fromtimestamp(int(instante), BRASILIA).date()
    return entrada


def motivo_fora_do_ar(slug):
    """None se o site já mostra o artigo; senão, por que não deu para confirmar isso."""
    url_site = os.environ.get("PORTFOLIO_URL", "").strip().rstrip("/")
    if not url_site:
        return "falta configurar PORTFOLIO_URL"
    try:
        pedido = urllib.request.Request(f"{url_site}/articles/{slug}", headers={"User-Agent": "articles-publicar"})
        with urllib.request.build_opener(SemRedirecionar).open(pedido, timeout=TEMPO_LIMITE) as resposta:
            codigo = resposta.status
    except urllib.error.HTTPError as erro:
        with erro:
            codigo = erro.code
    except (OSError, ValueError) as erro:  # ValueError: PORTFOLIO_URL sem https://
        return f"não deu para falar com o site: {erro}"
    return None if codigo == 200 else f"o site respondeu {codigo} para /articles/{slug}"


def antecedencia():
    """Dias entre virar 'pronto' e ir ao ar. A variable ANTECEDENCIA_DIAS do repositório troca o padrão."""
    valor = os.environ.get("ANTECEDENCIA_DIAS", "").strip()
    if not valor:
        return timedelta(days=ANTECEDENCIA_PADRAO)
    if not valor.isdigit():
        raise ErroPublicacao(f"ANTECEDENCIA_DIAS precisa ser um número de dias, não {valor!r}")
    return timedelta(days=int(valor))


def travar_data(pasta, slug, ate, raiz=RAIZ):
    """Mensagem de recusa para um artigo novo com data próxima demais; None se ele pode ser enviado."""
    minimo = antecedencia()
    campos, _ = checagens.ler_frontmatter((raiz / pasta / "artigo.md").read_text(encoding="utf-8").splitlines())
    dia = ler_dia(campos["data"])
    entrada = dia and dia_de_entrada(pasta, dia, ate, raiz)
    if entrada and dia >= entrada + minimo:
        return None
    motivo = motivo_fora_do_ar(slug)
    if motivo is None:
        return None
    # Trocar a data exige um commit novo, então a conta nunca começa antes de hoje.
    primeira = max(entrada or date.min, hoje_em_brasilia()) + minimo
    problema = f"'data' {dia} está perto demais para um artigo novo" if dia else "'data' precisa ser AAAA-MM-DD"
    return (
        f"{problema}. A primeira data aceita é {primeira}. "
        f"Se o artigo já está no ar, não deu para confirmar: {motivo}."
    )


def preparar(pastas, raiz=RAIZ, ate=None):
    """Checa todas as pastas antes de enviar qualquer uma. Devolve ([(pasta, pacote)], houve erro).

    Com 'ate', o último commit do push, vale a trava de data dos artigos novos.
    """
    prontos, falhou = [], False
    for pasta in pastas:
        artigo = raiz / pasta / "artigo.md"
        if not artigo.is_file():
            registrar("AVISO", f"{pasta}: sem artigo.md, nada a publicar. Para tirar um artigo do site, use o /admin.")
            continue

        campos, _ = checagens.ler_frontmatter(artigo.read_text(encoding="utf-8").splitlines())
        status = checagens.sem_aspas((campos or {}).get("status", ""))
        if campos is not None and status in checagens.STATUS_VALIDOS - {"pronto"}:
            registrar("AVISO", f"{pasta}: status '{status}', não publicado.")
            continue

        erros, avisos, _ = checagens.checar(artigo)
        for aviso in avisos:
            registrar("AVISO", f"{pasta}: {aviso}")
        if not erros:
            try:
                pacote = montar_pacote(raiz / pasta)
                recusa = ate and travar_data(pasta, pacote.slug, ate, raiz)
                if recusa:
                    erros = [recusa]
                else:
                    prontos.append((pasta, pacote))
            except ErroPublicacao as erro:
                erros = [str(erro)]
        for erro in erros:
            registrar("ERRO", f"{pasta}: {erro}")
        falhou = falhou or bool(erros)
    return prontos, falhou


def mostrar(pasta, pacote):
    total = sum(len(a.dados) for a in pacote.arquivos)
    print(f"{pasta} -> /articles/{pacote.slug} ({total / 1024:.0f} KB)")
    for arquivo in pacote.arquivos:
        print(f"  {arquivo.campo}: {arquivo.nome} ({len(arquivo.dados) / 1024:.1f} KB)")


def executar(args, raiz=RAIZ):
    if args.desde:
        pastas = pastas_alteradas(args.desde, args.ate, raiz)
    else:
        pastas = list(dict.fromkeys(normalizar_pasta(p) for p in args.pastas))
        for pasta in pastas:
            if not (raiz / pasta / "artigo.md").is_file():
                raise ErroPublicacao(f"{pasta}/artigo.md não existe")
    if not pastas:
        print("Nenhum artigo alterado.")
        return 0

    prontos, falhou = preparar(pastas, raiz, args.ate if args.desde else None)
    if args.dry_run:
        for pasta, pacote in prontos:
            mostrar(pasta, pacote)
        print("Simulação: nada foi enviado.")
        return 1 if falhou else 0
    if falhou:
        print("Nada foi enviado: corrija os erros acima primeiro.")
        return 1
    if not prontos:
        print("Nada a publicar.")
        return 0

    url_site, token = ler_configuracao()
    for pasta, pacote in prontos:
        mostrar(pasta, pacote)
        try:
            resultado = enviar(pacote, url_site, token)
        except ErroPublicacao as erro:
            registrar("ERRO", f"{pasta}: {erro}")
            falhou = True
            continue
        acao = "publicado" if resultado["created"] else "atualizado"
        print(f"  {acao}: {urljoin(url_site + '/', resultado['url'])}")
        if resultado.get("preview_url"):  # só vem para artigo agendado
            print(f"  prévia: {urljoin(url_site + '/', resultado['preview_url'])}")
        for aviso in resultado.get("warnings") or []:
            registrar("AVISO", f"{pasta}: {aviso}")
    return 1 if falhou else 0


def main(argv=None):
    for saida in (sys.stdout, sys.stderr):
        if hasattr(saida, "reconfigure"):
            saida.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(description="Publica no site os artigos com status 'pronto'.")
    parser.add_argument("pastas", nargs="*", help="pastas dos artigos, ex.: _2026/axiomas")
    parser.add_argument("--desde", help="commit anterior; publica as pastas alteradas até --ate")
    parser.add_argument("--ate", default="HEAD", help="commit final da comparação (padrão: HEAD)")
    parser.add_argument("--dry-run", action="store_true", help="mostra o que seria enviado, sem enviar")
    args = parser.parse_args(argv)
    if bool(args.pastas) == bool(args.desde):
        parser.error("informe as pastas ou --desde, um dos dois")
    try:
        return executar(args)
    except ErroPublicacao as erro:
        registrar("ERRO", str(erro))
        return 1


if __name__ == "__main__":
    sys.exit(main())
