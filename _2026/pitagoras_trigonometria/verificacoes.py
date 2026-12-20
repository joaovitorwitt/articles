"""Refaz as contas dos exemplos e das respostas do artigo de Pitágoras e trigonometria."""

import math
from fractions import Fraction as F


def perto(a, b, casas):
    return abs(a - b) < 0.5 * 10 ** -casas


def test_sombra_da_arvore():
    assert F("1.5") / 2 * 12 == 9


def test_escada():
    assert math.isqrt(5**2 - 3**2) == 4 and 3 + 4 == 7


def test_razoes_3_4_5():
    assert F(3, 5) ** 2 + F(4, 5) ** 2 == 1
    assert F(3, 4) == F("0.75")
    assert 1 - F(5, 13) ** 2 == F(12, 13) ** 2


def test_angulos_notaveis():
    tabela = {
        30: (0.5, math.sqrt(3) / 2, math.sqrt(3) / 3),
        45: (math.sqrt(2) / 2, math.sqrt(2) / 2, 1),
        60: (math.sqrt(3) / 2, 0.5, math.sqrt(3)),
    }
    for graus, (s, c, t) in tabela.items():
        x = math.radians(graus)
        assert math.isclose(math.sin(x), s)
        assert math.isclose(math.cos(x), c)
        assert math.isclose(math.tan(x), t)


def test_elevacao():
    t = math.tan(math.radians(35))
    assert perto(t, 0.700, 3)
    assert perto(20 * t, 14.0, 1)
    assert perto(20 * t + 1.6, 15.6, 1)


def test_aproximacao_babilonica():
    babilonica = 1 + F(24, 60) + F(51, 60**2) + F(10, 60**3)
    assert 1e-7 < abs(float(babilonica) - math.sqrt(2)) < 1e-6


def test_exercicios():
    assert F("1.8") / F("1.2") * 6 == 9
    assert 5**2 + 12**2 == 13**2
    assert 8**2 + 15**2 == 17**2 and 4**2 + 5**2 != 6**2
    assert 1 - F("0.28") ** 2 == F("0.96") ** 2
    assert perto(8 * math.sin(math.radians(30)), 4, 9)
    assert perto(30 * math.tan(math.radians(60)), 52, 0)
    assert 7**2 + 15**2 == 274 and perto(math.sqrt(274), 16.6, 1)
