"""Refaz as contas do artigo 'A IA já congelou duas vezes'."""

import math
import statistics
from fractions import Fraction


def aprender_limite(exemplos):
    melhor = None
    for limite in sorted({x for x, _ in exemplos}):
        erros = sum((x >= limite) != passou for x, passou in exemplos)
        if melhor is None or erros < melhor[1]:
            melhor = (limite, erros)
    return melhor


def erros_do_limite(exemplos, limite):
    return [x for x, passou in exemplos if (x >= limite) != passou]


def test_explosao_combinatoria():
    assert [10 ** d for d in (2, 4, 8, 12)] == [100, 10_000, 100_000_000, 1_000_000_000_000]


def test_exercicio_1_mil_vezes_mais_rapido():
    # com 10 jogadas por passo, o custo de d passos é 10**d; mil vezes mais
    # velocidade permite o maior d' com 10**d' <= 1000 * 10**d
    d = 5
    orcamento = 1000 * 10 ** d
    d2 = max(k for k in range(0, 40) if 10 ** k <= orcamento)
    assert d2 - d == 3
    assert math.log10(1000) == 3


def test_exercicio_2_alexnet():
    dif = Fraction(262, 10) - Fraction(153, 10)
    assert dif == Fraction(109, 10)  # 10,9 pontos percentuais
    assert round(float(dif / Fraction(262, 10)), 3) == 0.416


def test_limite_do_texto():
    ex1 = [(1, False), (2, False), (3, False), (4, True), (5, True), (6, True)]
    assert aprender_limite(ex1) == (4, 0)
    ex2 = [(1, False), (2, False), (3, True), (4, False), (5, True), (6, True)]
    assert aprender_limite(ex2) == (3, 1)


def test_exercicio_3_limite():
    ex = [(1, False), (2, True), (3, False), (4, True), (5, True), (6, True)]
    contagem = {lim: len(erros_do_limite(ex, lim)) for lim in range(1, 7)}
    assert contagem == {1: 2, 2: 1, 3: 2, 4: 1, 5: 2, 6: 3}
    assert erros_do_limite(ex, 1) == [1, 3]
    assert erros_do_limite(ex, 2) == [3]
    assert erros_do_limite(ex, 3) == [2, 3]
    assert erros_do_limite(ex, 4) == [2]
    assert erros_do_limite(ex, 5) == [2, 4]
    assert erros_do_limite(ex, 6) == [2, 4, 5]
    assert aprender_limite(ex) == (2, 1)


def test_exercicio_4_metr():
    base = 100
    previsto = base * (1 - Fraction(24, 100))
    estimado = base * (1 - Fraction(20, 100))
    medido = base * (1 + Fraction(19, 100))
    assert (previsto, estimado, medido) == (76, 80, 119)
    assert medido - estimado == 39


def test_mediana_errada_do_texto():
    def mediana(valores):
        ordenados = sorted(valores)
        return ordenados[len(ordenados) // 2]

    assert mediana([3, 1, 2]) == statistics.median([3, 1, 2]) == 2
    assert mediana([1, 2, 3, 4]) == 3
    assert statistics.median([1, 2, 3, 4]) == 2.5


def test_bigrama_so_olha_a_ultima_palavra():
    from collections import Counter, defaultdict

    texto = ("a capital da França é Paris . a capital da Itália é Roma . "
             "a capital do Japão é Tóquio . a capital da França é Paris .")
    p = texto.split()
    seg = defaultdict(Counter)
    for a, b in zip(p, p[1:]):
        seg[a][b] += 1
    assert seg["é"] == Counter({"Paris": 2, "Roma": 1, "Tóquio": 1})
