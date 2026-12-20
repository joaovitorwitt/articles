"""Refaz as contas dos exemplos e das respostas do artigo de exponencial e logaritmo."""

import math
from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction as F


def reais(valor):
    return valor.quantize(Decimal("0.01"), ROUND_HALF_UP)


def perto(a, b, casas):
    return abs(a - b) < 0.5 * 10 ** -casas


def primeiro_n(cond):
    n = 0
    while not cond(n):
        n += 1
    return n


def test_tabela_da_divida():
    fator = Decimal("1.15")
    valores = [reais(1000 * fator**n) for n in range(6)]
    assert valores == [Decimal(v) for v in
                       ("1000", "1150", "1322.50", "1520.88", "1749.01", "2011.36")]
    assert primeiro_n(lambda n: fator**n >= 2) == 5


def test_simples_e_compostos():
    assert 1000 + 150 * 12 == 2800
    assert 1000 * Decimal("1.15") ** 12 > 5350
    assert perto(F(1000, 150), 6.67, 2)


def test_carro():
    assert F(8, 10) ** 3 == F(512, 1000)
    assert perto(math.log(0.5) / math.log(0.8), 3.1, 1)


def test_logaritmos_exatos():
    assert 2**5 == 32 and 10**3 == 1000 and F(10) ** -2 == F("0.01")
    assert math.isqrt(4) ** 3 == 8 and 8 * 32 == 2**8


def test_base_10():
    assert perto(math.log10(2), 0.30103, 5)
    assert perto(math.log10(3), 0.47712, 5)
    assert perto(math.log10(6), 0.77815, 5)
    assert perto(math.log10(5), 0.69897, 5)
    assert perto(math.log10(20), 1.3, 1)
    assert perto(64 * math.log10(2), 19.27, 2)
    assert len(str(2**64)) == 20


def test_tempo_de_dobrar():
    assert perto(math.log10(1.15), 0.06070, 5)
    assert perto(math.log10(2) / math.log10(1.15), 4.96, 2)
    assert perto(1.15**10, 4, 0) and perto(1.15**15, 8, 0)


def test_ph():
    assert F(10) ** -4 / F(10) ** -5 == 10
    assert F(10) ** -4 / F(10) ** -6 == 100


def test_bits():
    assert primeiro_n(lambda n: 2**n >= 1000) == 10 and perto(math.log2(1000), 9.97, 2)
    assert primeiro_n(lambda n: 2**n >= 10**6) == 20
    assert primeiro_n(lambda n: 2**n >= 10**9) == 30
    assert primeiro_n(lambda n: 2**n >= 52) == 6


def test_exercicios():
    assert 3**4 == 81 and F(5) ** -2 == F(1, 25) and math.isqrt(9) == 3
    assert reais(2000 * Decimal("1.01") ** 3) == Decimal("2060.60")
    assert perto(math.log10(12), 1.07918, 5)
    assert perto(math.log10(50), 1.69897, 5)
    assert perto(math.log2(9), 3.17, 2)
    assert perto(40 * math.log10(3), 19.08, 2) and len(str(3**40)) == 20
    assert perto(math.log10(0.8), -0.09691, 5)
    assert F(10) ** -3 / F(10) ** -5 == 100
