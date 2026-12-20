"""Refaz as contas dos exemplos e das respostas do artigo de equação do 2º grau."""

import math
from fractions import Fraction as F


def delta(a, b, c):
    return b * b - 4 * a * c


def raizes(a, b, c):
    d = delta(a, b, c)
    if d < 0:
        return []
    r = math.isqrt(d)
    assert r * r == d
    return sorted({F(-b - r, 2 * a), F(-b + r, 2 * a)})


def vertice(a, b, c):
    return F(-b, 2 * a), F(-delta(a, b, c), 4 * a)


def test_babilonia():
    meio = F(7, 2)
    assert meio**2 == F(49, 4) and meio**2 + 60 == F(289, 4) and F(17, 2) ** 2 == F(289, 4)
    assert F(17, 2) - meio == 5 and 5 * 12 == 60
    assert 5 in raizes(1, 7, -60)


def test_produtos():
    assert 103**2 == 10_000 + 600 + 9 == 10_609
    assert 31 * 29 == 899


def test_al_khwarizmi():
    assert 4 * F(5, 2) == 10 and 4 * F(5, 2) ** 2 == 25 and 39 + 25 == 8**2
    assert raizes(1, 10, -39) == [-13, 3]


def test_bola():
    f = lambda t: 20 * t - 5 * t * t
    assert raizes(-5, 20, 0) == [0, 4]
    assert delta(1, -4, 2) == 8
    for t in (2 - math.sqrt(2), 2 + math.sqrt(2)):
        assert math.isclose(f(t), 10)
    assert round(2 - math.sqrt(2), 2) == 0.59 and round(2 + math.sqrt(2), 2) == 3.41
    assert delta(1, -4, 6) == -8
    assert vertice(-5, 20, 0) == (2, 20)


def test_soma_e_produto():
    assert raizes(1, -5, 6) == [2, 3]


def test_cancelamento():
    b = 1e8
    r = math.sqrt(b * b - 4)
    assert round(abs((-b + r) / 2 + 1e-8) / 1e-8, 2) == 0.25
    assert math.isclose(2 / (-b - r), -1e-8)


def test_exercicios():
    for x in range(-3, 4):
        assert (x + 7) ** 2 == x * x + 14 * x + 49
        assert (2 * x - 3) ** 2 == 4 * x * x - 12 * x + 9
    assert 52 * 48 == 2496
    assert raizes(3, -12, 0) == [0, 4] and raizes(5, 0, -80) == [-4, 4]
    assert raizes(1, 6, -16) == [-8, 2]
    assert delta(2, -3, -2) == 25 and raizes(2, -3, -2) == [F(-1, 2), 2]
    assert raizes(1, -6, 9) == [3] and delta(1, 1, 1) == -3
    assert raizes(1, -12, 35) == [5, 7]
    assert raizes(-5, 30, 0) == [0, 6] and vertice(-5, 30, 0) == (3, 45)
    assert vertice(-1, 10, 0) == (5, 25)
    assert raizes(1, -5, 0) == [0, 5]
