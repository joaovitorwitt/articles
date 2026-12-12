"""Checagens automáticas (sem IA) de um artigo.md.

Uso:
    python scripts/checagens.py _2026/axiomas/artigo.md

Sai com código 1 se houver algum erro. Avisos não alteram o código de saída.
"""

import re
import sys
from pathlib import Path

CAMPOS = ["titulo", "slug", "descricao", "serie", "ordem", "tags", "data", "status"]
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
    # As tags ficam de fora: checar_tags exige uma em qualquer status.
    for campo in CAMPOS:
        if campo != "tags" and campo in campos and valor_vazio(campos[campo]):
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


def checar_slug(campos, caminho, erros):
    """O slug é o endereço do artigo no site: dois artigos com o mesmo slug se sobrescreveriam."""
    slug = sem_aspas((campos or {}).get("slug", ""))
    if not slug:
        return
    if not SLUG.fullmatch(slug):
        erros.append(f"frontmatter: slug '{slug}' inválido (só minúsculas sem acento, números e hífens)")
        return
    caminho = caminho.resolve()
    raiz = caminho.parents[2]
    for outro in sorted(raiz.glob("_*/*/artigo.md")):
        if outro == caminho:
            continue
        campos_outro, _ = ler_frontmatter(outro.read_text(encoding="utf-8").splitlines())
        if sem_aspas((campos_outro or {}).get("slug", "")) == slug:
            erros.append(f"frontmatter: slug '{slug}' já usado em {outro.relative_to(raiz).as_posix()}")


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
    """Roda todas as checagens num artigo.md e devolve (erros, avisos, total de "no qual")."""
    linhas = caminho.read_text(encoding="utf-8").splitlines()
    erros, avisos = [], []

    campos, inicio = ler_frontmatter(linhas)
    checar_frontmatter(campos, erros, avisos)
    checar_tags(campos, erros)
    checar_slug(campos, caminho, erros)

    corpo = mascarar_codigo(linhas)
    checar_lembretes(corpo, inicio, erros)
    checar_delimitadores(corpo, inicio, erros)
    checar_imagens(corpo, inicio, caminho.parent, erros)
    total_no_qual = checar_no_qual(corpo, inicio, avisos)
    checar_vicios(corpo, inicio, avisos)
    return erros, avisos, total_no_qual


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

    erros, avisos, total_no_qual = checar(caminho)

    print(f"Checagens: {caminho}")
    print(f"  erros: {len(erros)} | avisos: {len(avisos)} | \"no qual\": {total_no_qual}")
    for e in erros:
        print(f"  [ERRO]  {e}")
    for a in avisos:
        print(f"  [AVISO] {a}")
    if not erros and not avisos:
        print("  tudo certo")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main())
