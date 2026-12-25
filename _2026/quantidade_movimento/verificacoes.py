"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from fractions import Fraction as F
from math import hypot, isclose


def inelastica(m1, v1, m2, v2):
    return F(m1 * v1 + m2 * v2, m1 + m2)


def elastica(m1, v1, m2, v2):
    soma = m1 + m2
    return F((m1 - m2) * v1 + 2 * m2 * v2, soma), F((m2 - m1) * v2 + 2 * m1 * v1, soma)


def ec(m, v):
    return F(m * v * v, 2)


def test_carro_e_caminhao():
    assert 1000 * 20 == 10_000 * 2 == 20_000
    assert (ec(1000, 20), ec(10_000, 2)) == (200_000, 20_000)


def test_airbag():
    dp = 80 * 0 - 80 * 20
    assert dp == -1600
    assert F(dp) / F("0.05") == -32_000
    assert F(dp) / F("0.5") == -3200
    peso = 80 * F("9.8")
    assert peso == F("784") and 32_000 / peso > 40 and round(3200 / peso) == 4


def test_gruda_carros():
    v = inelastica(1000, 20, 1000, 0)
    assert v == 10
    assert (ec(1000, 20), ec(2000, v)) == (200_000, 100_000)
    assert 1000 * 20 == 2000 * v


def test_elastica_massa_parada():
    for m1, m2, v1 in ((2, 1, 6), (5, 5, 3), (1, 1000, 7), (1000, 1, 7)):
        u1, u2 = elastica(m1, v1, m2, 0)
        assert u1 == F(m1 - m2, m1 + m2) * v1 and u2 == F(2 * m1, m1 + m2) * v1
        assert m1 * v1 == m1 * u1 + m2 * u2
        assert ec(m1, v1) == ec(m1, u1) + ec(m2, u2)
    assert elastica(5, 3, 5, 0) == (0, 3)
    u1, u2 = elastica(1000, 7, 1, 0)
    assert isclose(u1, 7, rel_tol=0.01) and isclose(u2, 14, rel_tol=0.01)
    u1, u2 = elastica(1, 7, 1000, 0)
    assert isclose(u1, -7, rel_tol=0.01) and abs(u2) < 0.02


def test_elastica_codigo():
    u1, u2 = elastica(3, 4, 1, -2)
    assert (u1, u2) == (1, 7)
    assert 3 * 4 + 1 * (-2) == 3 * u1 + 1 * u2 == 10
    assert ec(3, 4) + ec(1, -2) == ec(3, u1) + ec(1, u2) == 26
    assert 4 - (-2) == u2 - u1 == 6


def test_carros_de_frente_e_muro():
    v = F(50) / F("3.6")
    assert round(float(v), 1) == 13.9
    assert 1000 * v + 1000 * (-v) == 0
    assert inelastica(1000, v, 1000, -v) == 0
    # carro contra carro parado: velocidade final é a metade
    assert inelastica(1000, v, 1000, 0) == v / 2
    assert ec(1000, v) - 2 * ec(1000, v / 2) == ec(1000, v) / 2


def test_canhao_e_foguete():
    vc = F(-10 * 100, 1000)
    assert vc == -1
    assert (ec(10, 100), ec(1000, vc)) == (50_000, 500)
    v = F(10 * 2000, 990)
    assert round(float(v), 1) == 20.2
    assert 990 * v == 10 * 2000


def test_duas_dimensoes():
    vx, vy = F(1000 * 20, 3000), F(2000 * 10, 3000)
    assert vx == vy
    assert round(float(vx), 2) == 6.67
    assert round(hypot(vx, vy), 1) == 9.4


def test_exercicios():
    assert F(72) / F("3.6") == 20 and 1200 * 20 == 24_000 and F(24_000, 60) == 400
    j = F("0.06") * 30 - F("0.06") * (-40)
    assert j == F("4.2") and j / F("0.005") == 840
    assert F(-8 * 200, 800) == -2 and (ec(8, 200), ec(800, 2)) == (160_000, 1600)
    v = inelastica(20_000, 3, 10_000, 0)
    assert v == 2 and ec(20_000, 3) - ec(30_000, v) == 30_000
    assert elastica(2, 6, 1, 0) == (2, 8)
    assert ec(2, 6) == ec(2, 2) + ec(1, 8) == 36
    v = inelastica(1000, 20, 1500, -20)
    assert v == -4 and (20 - v, -20 - v) == (24, -16)
    assert 1000 * 24 == 1500 * 16 == 24_000
