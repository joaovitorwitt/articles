"""Refaz as contas do artigo 'Um mapa da ciência da computação'."""

import math
from fractions import Fraction


def graus(pontes):
    g = {}
    for x, y in pontes:
        g[x] = g.get(x, 0) + 1
        g[y] = g.get(y, 0) + 1
    return g


# Königsberg: quatro regiões de terra e sete pontes (MathWorld: multigrafo de 4 nós e 7 arestas)
PONTES = [("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"), ("A", "D"), ("B", "D"), ("C", "D")]


def impares(pontes):
    return sorted(v for v, g in graus(pontes).items() if g % 2)


def test_konigsberg_graus_e_quatro_impares():
    assert len(PONTES) == 7
    assert graus(PONTES) == {"A": 5, "B": 3, "C": 3, "D": 3}
    assert sum(g % 2 == 1 for g in graus(PONTES).values()) == 4
    # a soma dos graus é o dobro do número de arestas
    assert sum(graus(PONTES).values()) == 2 * len(PONTES)


def test_exercicio_2_oitava_ponte():
    novas = PONTES + [("B", "C")]
    assert graus(novas) == {"A": 5, "B": 4, "C": 4, "D": 3}
    assert impares(novas) == ["A", "D"]  # dois ímpares: percurso aberto, sem ciclo


def test_exercicio_3_busca_binaria():
    assert 2 ** 19 == 524_288 and 2 ** 20 == 1_048_576
    assert 2 ** 19 < 1_000_000 < 2 ** 20
    assert math.floor(math.log2(1_000_000)) + 1 == 20


def test_exercicio_4_generais_bizantinos():
    def menor_n(m):
        n = m + 1
        while not Fraction(n - m) > Fraction(2 * n, 3):
            n += 1
        return n

    assert menor_n(1) == 4
    assert menor_n(2) == 7
    assert not Fraction(3 - 1) > Fraction(2 * 3, 3)  # 3 generais e 1 traidor não bastam
