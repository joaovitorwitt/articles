"""Refaz as contas dos exemplos e das respostas do artigo de probabilidade."""

from fractions import Fraction as Fr
from itertools import product
from math import comb, perm


def test_dados():
    S = list(product(range(1, 7), repeat=2))
    assert len(S) == 36
    assert Fr(sum(1 for a, b in S if a + b == 7), 36) == Fr(1, 6)
    assert Fr(sum(1 for a, b in S if a + b == 2), 36) == Fr(1, 36)
    assert Fr(sum(1 for a, b in S if a + b == 9), 36) == Fr(1, 9)  # exercicio 1
    # condicional: soma >= 10 dado primeiro dado 6
    dado6 = [(a, b) for a, b in S if a == 6]
    assert len(dado6) == 6
    assert Fr(sum(1 for a, b in dado6 if a + b >= 10), len(dado6)) == Fr(1, 2)
    assert Fr(sum(1 for a, b in S if a + b >= 10), 36) == Fr(1, 6)
    # independencia: 6 no primeiro e par no segundo
    fav = [(a, b) for a, b in S if a == 6 and b % 2 == 0]
    assert Fr(len(fav), 36) == Fr(1, 6) * Fr(1, 2) == Fr(1, 12)


def test_dado_unico():
    S = {1, 2, 3, 4, 5, 6}
    E, F = {2, 4, 6}, {5, 6}
    assert E | F == {2, 4, 5, 6} and E & F == {6} and S - E == {1, 3, 5}
    assert Fr(len(E), 6) == Fr(1, 2) and Fr(len(F), 6) == Fr(1, 3)


def baralho():
    return [(v, n) for v in range(13) for n in "copas ouros espadas paus".split()]


def test_cartas():
    B = baralho()
    assert len(B) == 52
    copas = {c for c in B if c[1] == "copas"}
    reis = {c for c in B if c[0] == 12}
    assert Fr(len(copas | reis), 52) == Fr(4, 13)
    assert len(copas | reis) == len(copas) + len(reis) - len(copas & reis)
    vermelha = {c for c in B if c[1] in ("copas", "ouros")}
    ases = {c for c in B if c[0] == 0}
    assert Fr(len(vermelha | ases), 52) == Fr(7, 13)  # exercicio 2
    # figuras (valete, dama, rei): 12 cartas, 4 reis
    figuras = {c for c in B if c[0] >= 10}
    assert len(figuras) == 12 and Fr(len(figuras & reis), len(figuras)) == Fr(1, 3)
    # dois ases sem reposicao
    pares = [(a, b) for a in B for b in B if a != b]
    fav = [(a, b) for a, b in pares if a[0] == 0 and b[0] == 0]
    assert Fr(len(fav), len(pares)) == Fr(1, 221) == Fr(4, 52) * Fr(3, 51)


def test_aniversario():
    def p(n, dias=365):
        return 1 - Fr(perm(dias, n), dias**n)

    assert round(float(p(22)), 4) == 0.4757
    assert round(float(p(23)), 4) == 0.5073
    assert round(float(p(50)), 4) == 0.9704
    assert p(22) < Fr(1, 2) < p(23)
    assert comb(23, 2) == 253
    # exercicio 3
    assert 1 - Fr(7 * 6 * 5 * 4 * 3, 7**5) == Fr(14287, 16807)
    assert round(float(p(5, 7)) * 100) == 85
    # contagem direta por forca bruta com 3 pessoas e 5 dias
    casos = list(product(range(5), repeat=3))
    iguais = sum(1 for c in casos if len(set(c)) < 3)
    assert Fr(iguais, len(casos)) == p(3, 5)


def test_monty_hall():
    ficar = trocar = 0
    for carro in range(3):  # escolha fixa na porta 0, cada carro com 1/3
        abertas = [q for q in range(3) if q != 0 and q != carro]
        for aberta in abertas:
            peso = Fr(1, 3) / len(abertas)
            outra = next(q for q in range(3) if q not in (0, aberta))
            ficar += peso * (carro == 0)
            trocar += peso * (carro == outra)
    assert ficar == Fr(1, 3) and trocar == Fr(2, 3)


def test_urna():
    bolas = ["v"] * 5 + ["a"] * 3
    pares = [(i, j) for i in range(8) for j in range(8) if i != j]
    fav = [(i, j) for i, j in pares if bolas[i] == "v" and bolas[j] == "v"]
    assert Fr(len(fav), len(pares)) == Fr(5, 14)  # exercicio 4


def test_moeda():
    assert Fr(1, 2) ** 11 == Fr(1, 2048)  # exercicio 5


def test_exame():
    # texto: 1%, 90% e 10%, em 10 000 pessoas
    doentes, saudaveis = 10_000 // 100, 10_000 - 10_000 // 100
    tp, fp = doentes * 90 // 100, saudaveis * 10 // 100
    assert (doentes, tp, saudaveis, fp) == (100, 90, 9900, 990)
    assert Fr(tp, tp + fp) == Fr(1, 12)
    assert round(float(Fr(tp, tp + fp)) * 100, 1) == 8.3
    # exercicio 6: 2%, 95% e 5%
    doentes = 10_000 * 2 // 100
    saudaveis = 10_000 - doentes
    tp, fp = doentes * 95 // 100, saudaveis * 5 // 100
    assert (doentes, tp, saudaveis, fp) == (200, 190, 9800, 490)
    assert Fr(tp, tp + fp) == Fr(19, 68)
    assert round(float(Fr(tp, tp + fp)) * 100, 1) == 27.9


def pontos(precisa_a, precisa_b):
    """Chance de A vencer se faltam precisa_a e precisa_b vitorias, rodadas 50%."""
    if precisa_a == 0:
        return Fr(1)
    if precisa_b == 0:
        return Fr(0)
    return (pontos(precisa_a - 1, precisa_b) + pontos(precisa_a, precisa_b - 1)) / 2


def test_problema_dos_pontos():
    # texto: primeiro a 3, A com 2 x 1 -> falta 1 para A e 2 para B
    assert pontos(1, 2) == Fr(3, 4)
    assert 200 * pontos(1, 2) == 150
    # exercicio 7: primeiro a 4, 3 x 1 -> falta 1 e 3
    assert pontos(1, 3) == Fr(7, 8)
    # por enumeracao das sequencias de 2 rodadas e de 3 rodadas
    assert Fr(sum(1 for s in product("AB", repeat=2) if "A" in s), 4) == Fr(3, 4)
    assert Fr(sum(1 for s in product("AB", repeat=3) if "A" in s), 8) == Fr(7, 8)


def test_complemento_e_uniao_gerais():
    S = set(range(1, 21))
    for a in range(0, 8):
        E = {x for x in S if x % 2 == 0 or x < a}
        F = {x for x in S if x % 3 == 0}
        assert Fr(len(E | F), 20) == Fr(len(E), 20) + Fr(len(F), 20) - Fr(len(E & F), 20)
        assert Fr(len(S - E), 20) == 1 - Fr(len(E), 20)
