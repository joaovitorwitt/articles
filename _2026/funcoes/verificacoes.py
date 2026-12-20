"""Refaz as contas dos exemplos e das respostas do artigo de funções."""

from fractions import Fraction as F


def afim(a, b):
    return lambda x: a * x + b


def raiz(a, b):
    return F(-b, a)


def por_dois_pontos(p, q):
    a = F(q[1] - p[1], q[0] - p[0])
    return a, p[1] - a * p[0]


def test_taxi():
    f = afim(3, 6)
    assert [f(x) for x in range(5)] == [6, 9, 12, 15, 18]


def test_dois_valores():
    assert por_dois_pontos((2, 14), (5, 26)) == (4, 6)


def test_tanque_e_dois_taxis():
    assert raiz(-2, 50) == 25
    x = F(10 - 6, 3 - 2)
    assert x == 4 and afim(3, 6)(x) == afim(2, 10)(x) == 18
    assert afim(3, 6)(3) < afim(2, 10)(3)
    assert afim(3, 6)(5) > afim(2, 10)(5)
    assert raiz(3, 6) == -2


def test_exercicios():
    f = afim(5, -7)
    assert (f(0), f(3), f(-1)) == (-7, 8, -12)
    assert [d for d in range(1, 7) if 6 % d == 0] == [1, 2, 3, 6]
    assert raiz(-3, 12) == 4 and afim(-3, 12)(0) == 12
    assert por_dois_pontos((1, 5), (4, 14)) == (3, 2)
    assert F(45 - 6, 3) == 13
    celsius_fahrenheit = afim(F(9, 5), 32)
    assert celsius_fahrenheit(100) == 212
    assert celsius_fahrenheit(-40) == -40
    for y in (-3, 0, F(7, 2)):
        assert afim(2, 1)(F(y - 1) / 2) == y
