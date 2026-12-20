"""Refaz as contas dos exemplos e das respostas do artigo de limite e derivada."""

from fractions import Fraction as F


def quociente(f, a, h):
    return (f(a + h) - f(a)) / h


def pedra(t):
    return F("4.9") * t**2


def quadrado(x):
    return x * x


PEQUENO = F(1, 10**9)


def derivada(f, a):
    """Quociente central com h minúsculo, em aritmética exata."""
    return (f(a + PEQUENO) - f(a - PEQUENO)) / (2 * PEQUENO)


def perto(a, b):
    return abs(a - b) < F(1, 10**6)


def test_tabela_da_pedra():
    esperado = {"1": "14.7", "0.1": "10.29", "0.01": "9.849", "0.001": "9.8049",
                "-0.001": "9.7951", "-0.01": "9.751", "-0.1": "9.31"}
    for h, v in esperado.items():
        assert quociente(pedra, 1, F(h)) == F(v)
        assert quociente(pedra, 1, F(h)) == F("9.8") + F("4.9") * F(h)


def test_secantes():
    assert [quociente(quadrado, 1, F(h)) for h in (2, 1, F(1, 2))] == [4, 3, F(5, 2)]
    for x in range(-5, 6):
        assert x**2 - (2 * x - 1) == (x - 1) ** 2


def test_derivadas():
    for x in range(-2, 3):
        assert perto(derivada(quadrado, F(x)), 2 * x)
        assert perto(derivada(lambda t: 3 * t**2 - 5 * t + 2, F(x)), 6 * x - 5)


def test_cercado():
    area = lambda x: x * (20 - x)
    assert max(range(0, 21), key=area) == 10 and area(10) == 100 and 2 * 10 + 2 * 10 == 40
    assert perto(derivada(area, F(10)), 0)


def test_exercicios_1_a_4():
    assert perto(6 + PEQUENO, 6) and perto((PEQUENO**2 + 3 * PEQUENO) / PEQUENO, 3)
    assert quociente(quadrado, F(3), F("0.1")) == F("6.1")
    assert perto(derivada(lambda x: -3 * x + 7, F(4)), -3)
    assert perto(derivada(quadrado, F(3)), 6) and 6 * 3 - 9 == quadrado(3)


def test_exercicios_5_a_8():
    assert perto(derivada(pedra, F(3)), F("29.4"))
    f = lambda x: 2 * x**2 - 8 * x + 1
    assert f(2) == -7 and perto(derivada(f, F(2)), 0)
    y = lambda t: 20 * t - 5 * t**2
    assert y(2) == 20 and perto(derivada(y, F(2)), 0)
    for x in range(-3, 4):
        assert perto(derivada(lambda t: t**3, F(x)), 3 * x**2)


def test_tabela_da_exponencial_e_previsoes():
    for h, v in {0.1: 0.7177, 0.01: 0.6956, 0.001: 0.6934, -0.001: 0.6929, -0.01: 0.6908}.items():
        assert round((2**h - 1) / h, 4) == v
    assert F("1.01") ** 2 == F("1.0201") and 1 + 2 * F("0.01") == F("1.02")
    assert round(80 / 60, 1) == 1.3
