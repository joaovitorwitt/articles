"""Mede os tokens equivalentes de uma sessão do Claude Code (conta da issue #71).

Uso:
    py scripts/tokens.py                 # a sessão mais recente deste projeto
    py scripts/tokens.py ID_OU_ARQUIVO   # uma sessão (prefixo do id serve)
    py scripts/tokens.py --listar        # as 15 mais recentes, com tokens e chamadas

Tokens equivalentes = entrada x 1 + escrita no cache de 5 min x 1,25 + escrita no cache de 1 h x 2
+ leitura do cache x 0,1 + saída x 5. Cada resposta conta uma vez, pelo message.id (o registro
repete linhas; vale a de maior saída). A sessão principal e os subagentes saem separados.
"""

import argparse
import json
import sys
from pathlib import Path

PASTA = Path.home() / ".claude" / "projects" / "c--dev-articles"
META = 450_000


def equivalentes(uso):
    cache = uso.get("cache_creation") or {}
    h1 = cache.get("ephemeral_1h_input_tokens", 0)
    m5 = cache.get("ephemeral_5m_input_tokens", 0)
    if not cache:  # registro sem o detalhamento: tudo como 5 min
        m5 = uso.get("cache_creation_input_tokens", 0)
    return (
        uso.get("input_tokens", 0)
        + 1.25 * m5
        + 2 * h1
        + 0.1 * uso.get("cache_read_input_tokens", 0)
        + 5 * uso.get("output_tokens", 0)
    )


def medir(linhas):
    """Recebe as linhas JSON da sessão e devolve {'principal': (chamadas, equiv), 'subagentes': ...}."""
    respostas = {}
    for linha in linhas:
        try:
            d = json.loads(linha)
        except ValueError:
            continue
        msg = d.get("message")
        if not isinstance(msg, dict) or not msg.get("usage") or not msg.get("id"):
            continue
        antigo = respostas.get(msg["id"])
        if antigo and antigo[1]["output_tokens"] >= msg["usage"].get("output_tokens", 0):
            continue
        respostas[msg["id"]] = (bool(d.get("isSidechain")), msg["usage"])
    saida = {"principal": [0, 0.0], "subagentes": [0, 0.0]}
    for lado, uso in respostas.values():
        chave = "subagentes" if lado else "principal"
        saida[chave][0] += 1
        saida[chave][1] += equivalentes(uso)
    return {k: (v[0], round(v[1])) for k, v in saida.items()}


def achar(arg):
    if arg is None:
        return max(PASTA.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    caminho = Path(arg)
    if caminho.is_file():
        return caminho
    achados = sorted(PASTA.glob(f"{arg}*.jsonl"))
    if not achados:
        sys.exit(f"sessão não encontrada: {arg}")
    return achados[0]


def mostrar(caminho):
    r = medir(caminho.read_text(encoding="utf-8").splitlines())
    chamadas, eq = r["principal"]
    print(f"{caminho.name}")
    print(f"  principal:  {chamadas:4d} chamadas  {eq:>10,} tokens equivalentes".replace(",", "."))
    sub_c, sub_eq = r["subagentes"]
    if sub_c:
        print(f"  subagentes: {sub_c:4d} chamadas  {sub_eq:>10,} tokens equivalentes".replace(",", "."))
    if chamadas:
        print(f"  por chamada (principal): {eq // chamadas:,}".replace(",", "."))
        print(f"  meta da #71: {META:,}; principal em {eq / META:.0%} da meta".replace(",", "."))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("sessao", nargs="?")
    p.add_argument("--listar", action="store_true")
    a = p.parse_args()
    if a.listar:
        for c in sorted(PASTA.glob("*.jsonl"), key=lambda x: x.stat().st_mtime, reverse=True)[:15]:
            r = medir(c.read_text(encoding="utf-8").splitlines())
            n, eq = r["principal"]
            print(f"{c.stem[:8]}  {n:4d} chamadas  {eq:>10,}".replace(",", "."))
        return
    mostrar(achar(a.sessao))


if __name__ == "__main__":
    main()
