"""Checagens automáticas (sem IA) de um artigo.md.

Uso:
    python scripts/checagens.py _2026/axiomas/artigo.md

Sai com código 1 se houver algum erro. Avisos não alteram o código de saída.
"""

import re
import sys
from datetime import date
from pathlib import Path
from urllib.parse import unquote
from xml.etree import ElementTree

CAMPOS = ["titulo", "slug", "descricao", "serie", "ordem", "tags", "requisitos", "data", "status"]
STATUS_VALIDOS = {"rascunho", "em-revisao", "pronto"}
# A tag é a área do artigo e aparece assim no site. Para aceitar outra área, basta acrescentá-la aqui.
TAGS_VALIDAS = ["física", "matemática", "ciência da computação"]
LIMITE_DESCRICAO = 160
SLUG = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
LEMBRETES = [
    "(exemplo)",
    "(adicionar exemplo aqui)",
    "(incluir ilustração)",
    "(colocar introdução aqui)",
    "TODO",
]
NO_QUAL = re.compile(r"\b(n[oa]s?)\s+qua(l|is)\b", re.IGNORECASE)
# Vícios de escrita de IA (ver "Voz do autor" no guia de estilo).
VICIOS = [
    "—",
    "vale ressaltar",
    "é importante destacar",
    "é importante notar",
    "mergulhar",
    "mergulhe",
    "jornada",
    "fascinante",
    "crucial",
    "em suma",
    "no fim das contas",
    "não é apenas",
    "não é só",
    "a mágica acontece",
    "spoiler",
]
IMAGEM_MD = re.compile(r"!\[[^\]]*\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
IMAGEM_HTML = re.compile(r"<img[^>]+src=[\"']([^\"']+)[\"']", re.IGNORECASE)
IMAGEM_SEM_TEXTO = re.compile(r"!\[\s*\]\(")
TAG_IMG = re.compile(r"<img\b[^>]*>", re.IGNORECASE)
ALT_PREENCHIDO = re.compile(r"""\balt\s*=\s*(["'])(?!\s*\1)""", re.IGNORECASE)
# [texto](destino "título"); o texto pode ter colchetes e o destino, parênteses (Wikipedia).
LINK_MD = re.compile(
    r"""(?<!!)\[(?:[^\[\]]|\[[^\[\]]*\])*\]\(\s*<?((?:[^()\s<>]|\([^()\s]*\))*)>?(?:\s+"[^"]*")?\s*\)"""
)
LINK_HTML = re.compile(r"""(?:<a\b[^>]*\bhref\s*=\s*["']([^"']*)["']|<(https?://[^>\s]+)>)""", re.IGNORECASE)
ARTIGO_NO_SITE = re.compile(r"/articles/([^/?#]*)/?(?:[?#].*)?")
FORMULA = re.compile(r"(?<!\\)\$\$.*?(?<!\\)\$\$|(?<!\\)\$(?:\\.|[^$\\\n])+\$", re.DOTALL)
MILHAR_COM_PONTO = re.compile(r"(?<![\d.,])[1-9]\d{0,2}(?:(?:\.|\{\.\})\d{3})+(?!\d)")
DATA = re.compile(r"(\d{4}-\d{2}-\d{2})(?:[T ]([01]\d|2[0-3]):[0-5]\d(?::[0-5]\d)?(?:Z|[+-]\d{2}:?\d{2})?)?")
LINHA_DA_SERIE = re.compile(r"^\|\s*(\d+)\s*\|.*\|\s*`(_[^`]+)`\s*\|\s*$")
VIZINHO = re.compile(r"\b(pr[óo]xim[oa]s? artigos?|artigos? (anterior(es)?|passados?))\b", re.IGNORECASE)
# Sites sem certificado válido: o link http é o único que abre. Conferido em 19/12/2026 (clarku) e 25/12/2026 (ncl: o https falha na verificação do certificado).
SEM_HTTPS = ("http://aleph0.clarku.edu/", "http://homepages.cs.ncl.ac.uk/")
MINIMO_PALAVRAS, MAXIMO_PALAVRAS = 2000, 3500
# No celular a figura fica com cerca de 360 px de largura, e letra menor que 11 px não se lê.
LARGURA_CELULAR, MINIMO_LETRA = 360, 11
TAMANHO_PADRAO = 16  # o do navegador, para texto sem font-size


def ler_frontmatter(linhas):
    """Devolve (campos, índice da primeira linha do corpo). campos é None se não houver frontmatter."""
    if not linhas or linhas[0].strip() != "---":
        return None, 0
    campos = {}
    for i, linha in enumerate(linhas[1:], start=1):
        if linha.strip() == "---":
            return campos, i + 1
        m = re.match(r"^([A-Za-z_]\w*)\s*:\s*(.*)$", linha)
        if m:
            campos[m.group(1)] = m.group(2).strip()
    return None, 0


def valor_vazio(valor):
    return valor in ("", '""', "''", "[]")


def sem_aspas(valor):
    if len(valor) >= 2 and valor[0] == valor[-1] and valor[0] in "\"'":
        return valor[1:-1]
    return valor


def checar_frontmatter(campos, erros, avisos):
    if campos is None:
        erros.append("frontmatter ausente ou não fechado com '---'")
        return
    for campo in CAMPOS:
        if campo not in campos:
            erros.append(f"frontmatter: campo '{campo}' ausente")

    status = sem_aspas(campos.get("status", ""))
    if status and status not in STATUS_VALIDOS:
        erros.append(f"frontmatter: status '{status}' inválido (use {', '.join(sorted(STATUS_VALIDOS))})")

    # Campos vazios são esperados em rascunho; só viram erro quando o artigo está pronto.
    # Tags e requisitos ficam de fora: têm checagem própria, e requisitos pode ser [].
    for campo in CAMPOS:
        if campo not in ("tags", "requisitos") and campo in campos and valor_vazio(campos[campo]):
            msg = f"frontmatter: campo '{campo}' vazio"
            (erros if status == "pronto" else avisos).append(msg)

    descricao = sem_aspas(campos.get("descricao", ""))
    if len(descricao) > LIMITE_DESCRICAO:
        erros.append(f"frontmatter: descricao com {len(descricao)} caracteres (máximo {LIMITE_DESCRICAO})")


def checar_tags(campos, erros):
    """Cada artigo tem exatamente uma tag, escrita como lista: tags: [física]."""
    if not campos or "tags" not in campos:
        return
    valor = campos["tags"]
    opcoes = ", ".join(TAGS_VALIDAS)
    if valor and not (valor.startswith("[") and valor.endswith("]")):
        erros.append(f"frontmatter: tags '{valor}' fora do formato de lista (ex.: tags: [{TAGS_VALIDAS[0]}])")
        return
    tags = [sem_aspas(t.strip()) for t in valor[1:-1].split(",") if t.strip()]
    if len(tags) != 1:
        erros.append(f"frontmatter: {len(tags)} tags (use exatamente uma, na mesma linha: {opcoes})")
    for tag in tags:
        if tag not in TAGS_VALIDAS:
            erros.append(f"frontmatter: tag '{tag}' inválida (use uma destas: {opcoes})")


def campos_dos_outros(caminho):
    """(caminho relativo, frontmatter) dos outros artigos do repositório."""
    caminho = caminho.resolve()
    raiz = caminho.parents[2]
    for outro in sorted(raiz.glob("_*/*/artigo.md")):
        if outro != caminho:
            campos, _ = ler_frontmatter(outro.read_text(encoding="utf-8").splitlines())
            yield outro.relative_to(raiz).as_posix(), campos or {}


def checar_slug(campos, caminho, erros):
    """O slug é o endereço do artigo no site: dois artigos com o mesmo slug se sobrescreveriam."""
    slug = sem_aspas((campos or {}).get("slug", ""))
    if not slug:
        return
    if not SLUG.fullmatch(slug):
        erros.append(f"frontmatter: slug '{slug}' inválido (só minúsculas sem acento, números e hífens)")
        return
    for outro, campos_outro in campos_dos_outros(caminho):
        if sem_aspas(campos_outro.get("slug", "")) == slug:
            erros.append(f"frontmatter: slug '{slug}' já usado em {outro}")


def checar_data(campos, erros):
    valor = sem_aspas((campos or {}).get("data", ""))
    if not valor:
        return
    m = DATA.fullmatch(valor)
    try:
        date.fromisoformat(m.group(1) if m else "")
    except ValueError:
        erros.append(f"frontmatter: data '{valor}' inválida (use AAAA-MM-DD, com hora opcional)")


def dia(campos):
    """O dia da 'data' do frontmatter, ou None se estiver vazia ou inválida."""
    m = DATA.fullmatch(sem_aspas(campos.get("data", "")))
    try:
        return date.fromisoformat(m.group(1) if m else "")
    except ValueError:
        return None


def checar_requisitos(campos, caminho, erros, avisos):
    """Os slugs do que ler antes: existem e vão ao ar antes deste artigo."""
    if not campos or "requisitos" not in campos:
        return
    valor = campos["requisitos"]
    if not (valor.startswith("[") and valor.endswith("]")):
        erros.append(f"frontmatter: requisitos '{valor}' fora do formato de lista na mesma linha (ou [])")
        return
    outros = {sem_aspas(c.get("slug", "")): c for _, c in campos_dos_outros(caminho)}
    data = dia(campos)
    for slug in (sem_aspas(s.strip()) for s in valor[1:-1].split(",") if s.strip()):
        if slug == sem_aspas(campos.get("slug", "")):
            erros.append(f"frontmatter: o artigo está nos próprios requisitos: {slug}")
        elif slug not in outros:
            erros.append(f"frontmatter: requisito que não existe no repositório: {slug}")
        elif data:
            antes = dia(outros[slug])
            if not antes:
                erros.append(f"frontmatter: requisito sem data de publicação: {slug}")
            elif antes > data:
                erros.append(f"frontmatter: requisito {slug} vai ao ar em {antes}, depois deste artigo ({data})")
            elif antes == data:
                # Aviso, e não erro: artigos que se dependem podem sair no mesmo dia.
                avisos.append(f"frontmatter: requisito {slug} vai ao ar no mesmo dia deste artigo ({data})")


def checar_serie(campos, caminho, erros):
    """A série e a ordem do frontmatter batem com a tabela de series/<serie>.md."""
    serie = sem_aspas((campos or {}).get("serie", ""))
    if not serie:
        return
    caminho = caminho.resolve()
    raiz = caminho.parents[2]
    arquivo = raiz / "series" / f"{serie}.md"
    if not arquivo.is_file():
        erros.append(f"frontmatter: serie '{serie}' sem arquivo series/{serie}.md")
        return
    ordem = sem_aspas(campos.get("ordem", ""))
    if not ordem:
        return
    if not ordem.isdecimal():
        erros.append(f"frontmatter: ordem '{ordem}' não é um número inteiro")
        return
    ordem = int(ordem)

    pasta = caminho.parent.relative_to(raiz).as_posix()
    linhas = arquivo.read_text(encoding="utf-8").splitlines()
    tabela = [(int(m.group(1)), m.group(2).rstrip("/")) for m in map(LINHA_DA_SERIE.match, linhas) if m]
    na_tabela = [o for o, p in tabela if p == pasta]
    if not na_tabela:
        erros.append(f"série: {pasta} não está na tabela de series/{serie}.md")
    elif na_tabela != [ordem]:
        erros.append(f"série: ordem {ordem} no frontmatter e {na_tabela[0]} na tabela de series/{serie}.md")
    for outra_ordem, outra_pasta in tabela:
        if outra_ordem == ordem and outra_pasta != pasta:
            erros.append(f"série: ordem {ordem} também é de {outra_pasta} na tabela de series/{serie}.md")

    for outro, campos_outro in campos_dos_outros(caminho):
        if sem_aspas(campos_outro.get("serie", "")) == serie and sem_aspas(campos_outro.get("ordem", "")) == str(ordem):
            erros.append(f"série: ordem {ordem} repetida em {outro}")


def mascarar_codigo(linhas):
    """Troca blocos de código e código inline por espaços, para não confundir as outras checagens."""
    resultado = []
    em_bloco = False
    for linha in linhas:
        if linha.lstrip().startswith(("```", "~~~")):
            em_bloco = not em_bloco
            resultado.append("")
            continue
        if em_bloco:
            resultado.append("")
            continue
        resultado.append(re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), linha))
    return resultado


def checar_lembretes(linhas, inicio, erros):
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        for lembrete in LEMBRETES:
            if lembrete in linha:
                erros.append(f"linha {n}: lembrete esquecido {lembrete}")


def checar_delimitadores(linhas, inicio, erros):
    texto = "\n".join(linhas[inicio:])
    texto = texto.replace("\\$", "")
    blocos = [m.start() for m in re.finditer(r"\$\$", texto)]
    if len(blocos) % 2:
        n = texto.count("\n", 0, blocos[-1]) + inicio + 1
        erros.append(f"'$$' desbalanceado (último '$$' sem par na linha {n})")
        return
    # Remove os blocos $$...$$ mantendo as quebras de linha, para a numeração continuar certa.
    sem_blocos = re.sub(r"\$\$.*?\$\$", lambda m: "\n" * m.group(0).count("\n"), texto, flags=re.DOTALL)
    for n, linha in enumerate(sem_blocos.split("\n"), start=inicio + 1):
        if linha.count("$") % 2:
            erros.append(f"'$' desbalanceado na linha {n}")


def checar_imagens(linhas, inicio, pasta, erros):
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        for caminho in IMAGEM_MD.findall(linha) + IMAGEM_HTML.findall(linha):
            if re.match(r"^[a-z]+://", caminho) or caminho.startswith("data:"):
                continue
            if not (pasta / caminho).exists():
                erros.append(f"linha {n}: imagem não encontrada: {caminho}")


def menor_letra(elemento, herdado=TAMANHO_PADRAO):
    """Menor font-size (em unidades do viewBox) entre os textos do elemento, ou None sem texto."""
    estilo = re.search(r"(?:^|;)\s*font-size\s*:\s*([\d.]+)", elemento.get("style", ""))
    declarado = estilo.group(1) if estilo else elemento.get("font-size")
    tamanho = float(declarado.strip().removesuffix("px")) if declarado else herdado
    eh_texto = elemento.tag.rsplit("}", 1)[-1] in ("text", "tspan")
    tamanhos = [tamanho] if eh_texto and (elemento.text or "").strip() else []
    tamanhos += [t for t in (menor_letra(filho, tamanho) for filho in elemento) if t is not None]
    return min(tamanhos, default=None)


def checar_letras(linhas, inicio, pasta, erros):
    """Tamanho das letras dos SVG usados no texto, com a figura na largura do celular."""
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        for caminho in IMAGEM_MD.findall(linha) + IMAGEM_HTML.findall(linha):
            arquivo = pasta / unquote(caminho)
            if arquivo.suffix.lower() != ".svg" or arquivo.stem == "capa" or not arquivo.is_file():
                continue
            try:
                raiz = ElementTree.parse(arquivo).getroot()
                menor = menor_letra(raiz)
                if menor is None:
                    continue
                largura = float(raiz.get("viewBox", "").replace(",", " ").split()[2])
                no_celular = menor * LARGURA_CELULAR / largura
            except (ElementTree.ParseError, ValueError, IndexError, ZeroDivisionError):
                erros.append(f"linha {n}: não deu para medir as letras de {caminho} (XML, viewBox ou font-size)")
                continue
            if no_celular < MINIMO_LETRA:
                erros.append(
                    f"linha {n}: letra com {no_celular:.1f} px no celular em {caminho} (mínimo: {MINIMO_LETRA} px)"
                )


def mascarar_formulas(linhas):
    """Troca as fórmulas por um 'F', mantendo as quebras de linha e a numeração."""
    texto = FORMULA.sub(lambda m: "F" + "\n" * m.group(0).count("\n"), "\n".join(linhas))
    return texto.split("\n")


def checar_texto_alternativo(linhas, inicio, erros):
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        sem_texto = len(IMAGEM_SEM_TEXTO.findall(linha))
        sem_texto += sum(not ALT_PREENCHIDO.search(tag) for tag in TAG_IMG.findall(linha))
        erros.extend([f"linha {n}: imagem sem texto alternativo"] * sem_texto)


def checar_links(linhas, inicio, caminho, erros):
    """Só o formato dos links externos; dos internos, se o destino existe."""
    slugs = {sem_aspas(campos.get("slug", "")) for _, campos in campos_dos_outros(caminho)}
    campos, _ = ler_frontmatter(caminho.read_text(encoding="utf-8").splitlines())
    slugs.add(sem_aspas((campos or {}).get("slug", "")))
    for n, linha in enumerate(mascarar_formulas(linhas)[inicio:], start=inicio + 1):
        destinos = LINK_MD.findall(linha) + [a or b for a, b in LINK_HTML.findall(linha)]
        for destino in destinos:
            no_site = ARTIGO_NO_SITE.fullmatch(destino)
            if destino in ("", "#"):
                erros.append(f"linha {n}: link vazio")
            elif destino.lower().startswith("http://") and not destino.startswith(SEM_HTTPS):
                erros.append(f"linha {n}: link sem https: {destino}")
            elif no_site:
                if not no_site.group(1) or no_site.group(1) not in slugs:
                    erros.append(f"linha {n}: artigo que não existe no repositório: {destino}")
            elif destino.startswith("#") or re.match(r"^(https?://[^/]|mailto:)", destino, re.IGNORECASE):
                continue
            else:
                relativo = unquote(re.split(r"[?#]", destino)[0])
                if destino.startswith("/") or ":" in destino or not (caminho.parent / relativo).exists():
                    erros.append(f"linha {n}: link quebrado: {destino}")


def checar_milhar(linhas, inicio, erros):
    """Milhar em fórmula é com espaço fino (16\\,777\\,216). Ponto em código é saída de programa."""
    texto = "\n".join(linhas[inicio:])
    for formula in FORMULA.finditer(texto):
        for m in MILHAR_COM_PONTO.finditer(formula.group(0)):
            n = texto.count("\n", 0, formula.start() + m.start()) + inicio + 1
            erros.append(f"linha {n}: milhar com ponto em fórmula: {m.group(0)}")


def checar_fontes(campos, linhas, inicio, erros):
    if sem_aspas((campos or {}).get("status", "")) != "pronto":
        return
    corpo = [linha.strip() for linha in linhas[inicio:]]
    if "## Fontes" not in corpo:
        erros.append("artigo pronto sem a seção '## Fontes'")
        return
    for linha in corpo[corpo.index("## Fontes") + 1 :]:
        if linha.startswith("## "):
            break
        if linha:
            return
    erros.append("seção '## Fontes' vazia")


def contar_palavras(linhas, inicio):
    """Palavras de prosa, como o guia conta: sem fórmulas em bloco, código, tabelas, Exercícios e Fontes.

    Recebe as linhas já sem código. Cada fórmula inline vale uma palavra.
    """
    texto = "\n".join(linhas[inicio:])
    texto = re.sub(r"<!--.*?-->", "", texto, flags=re.DOTALL)
    texto = re.sub(r"(?<!\\)\$\$.*?(?<!\\)\$\$", "\n", texto, flags=re.DOTALL)
    total, fora = 0, False
    for linha in mascarar_formulas(texto.split("\n")):
        linha = linha.strip()
        titulo = re.match(r"^##? +(.*)$", linha)
        if titulo:
            fora = titulo.group(1).strip() in ("Exercícios", "Fontes")
        if fora or linha.lstrip("> ").startswith(("|", ":::")):
            continue
        linha = re.sub(r"!\[[^\]]*\]\([^)]*\)|<[^>]+>", " ", linha)
        linha = LINK_MD.sub(lambda m: m.group(0)[1 : m.group(0).rindex("](")], linha)
        total += sum(1 for palavra in linha.split() if any(c.isalnum() for c in palavra))
    return total


def checar_tamanho(campos, total, avisos):
    # Rascunho ainda está sendo escrito: o aviso de texto curto só atrapalharia.
    if sem_aspas((campos or {}).get("status", "")) == "rascunho":
        return
    if not MINIMO_PALAVRAS <= total <= MAXIMO_PALAVRAS:
        avisos.append(f"{total} palavras de prosa (o guia pede de {MINIMO_PALAVRAS} a {MAXIMO_PALAVRAS})")


def paragrafos(linhas, inicio):
    """(número da primeira linha, texto) de cada parágrafo, título ou item de lista."""
    numero, partes = 0, []
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        linha = re.sub(r"^\s*(>\s?)*", "", linha).strip()
        novo = re.match(r"(#|[-*+] |\d+\. |\||:::)", linha)
        if partes and (not linha or novo):
            yield numero, " ".join(partes)
            partes = []
        if linha:
            numero = numero if partes else n
            partes.append(linha)
    if partes:
        yield numero, " ".join(partes)


def checar_vizinhos(linhas, inicio, avisos):
    """'próximo artigo' e 'artigo anterior' pedem link; o artigo ainda não publicado fica sem."""
    for n, paragrafo in paragrafos(linhas, inicio):
        for frase in re.split(r"(?<=[.!?])\s+", paragrafo):
            m = VIZINHO.search(frase)
            if m and not LINK_MD.search(frase):
                avisos.append(f'linha {n}: "{m.group(0)}" sem link na mesma frase')


def checar_no_qual(linhas, inicio, avisos):
    ocorrencias = []
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        for m in NO_QUAL.finditer(linha):
            ocorrencias.append(f"{m.group(0)} (linha {n})")
    if ocorrencias:
        avisos.append(f'"no qual" e variações: {len(ocorrencias)}x: ' + "; ".join(ocorrencias))
    return len(ocorrencias)


def checar_vicios(linhas, inicio, avisos):
    for n, linha in enumerate(linhas[inicio:], start=inicio + 1):
        baixa = linha.lower()
        for vicio in VICIOS:
            if vicio in baixa:
                avisos.append(f'linha {n}: vício de escrita "{vicio}"')


def checar(caminho):
    """Roda todas as checagens num artigo.md e devolve (erros, avisos, totais).

    totais tem as contagens do relatório: "no qual" e palavras de prosa.
    """
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    erros, avisos = [], []

    campos, inicio = ler_frontmatter(linhas)
    checar_frontmatter(campos, erros, avisos)
    checar_tags(campos, erros)
    checar_slug(campos, caminho, erros)
    checar_data(campos, erros)
    checar_serie(campos, caminho, erros)
    checar_requisitos(campos, caminho, erros, avisos)

    corpo = mascarar_codigo(linhas)
    checar_lembretes(corpo, inicio, erros)
    checar_delimitadores(corpo, inicio, erros)
    checar_imagens(corpo, inicio, caminho.parent, erros)
    checar_letras(corpo, inicio, caminho.parent, erros)
    checar_texto_alternativo(corpo, inicio, erros)
    checar_links(corpo, inicio, caminho, erros)
    checar_milhar(corpo, inicio, erros)
    checar_fontes(campos, corpo, inicio, erros)
    totais = {"no qual": checar_no_qual(corpo, inicio, avisos), "palavras": contar_palavras(corpo, inicio)}
    checar_vicios(corpo, inicio, avisos)
    checar_vizinhos(corpo, inicio, avisos)
    checar_tamanho(campos, totais["palavras"], avisos)
    return erros, avisos, totais


def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    if len(sys.argv) != 2:
        print("uso: python scripts/checagens.py <caminho/do/artigo.md>")
        return 2
    caminho = Path(sys.argv[1])
    if not caminho.is_file():
        print(f"arquivo não encontrado: {caminho}")
        return 2

    erros, avisos, totais = checar(caminho)

    print(f"Checagens: {caminho}")
    print(f"  erros: {len(erros)} | avisos: {len(avisos)} | \"no qual\": {totais['no qual']} | palavras de prosa: {totais['palavras']}")
    for e in erros:
        print(f"  [ERRO]  {e}")
    for a in avisos:
        print(f"  [AVISO] {a}")
    if not erros and not avisos:
        print("  tudo certo")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
