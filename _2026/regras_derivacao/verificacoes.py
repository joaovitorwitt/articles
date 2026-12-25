"""Refaz as contas do artigo de regras de derivação."""
from fractions import Fraction as F

H = F(1, 10**9)


def derivada(f, x):
    """Quociente de diferenças central, exato em Fraction (erro de ordem H^2)."""
    return (f(x + H) - f(x - H)) / (2 * H)


def perto(a, b, tol=F(1, 10**6)):
    return abs(F(a) - F(b)) < tol


def test_potencia_x10_e_n_termos():
    x = F(3)
    assert perto(derivada(lambda t: t**10, x), 10 * x**9)
    # soma de n termos do quociente de diferenças (PG de razão a/x)
    a, xx, n = F(2), F(5), 10
    soma = sum(xx ** (n - 1 - k) * a**k for k in range(n))
    assert soma == (xx**n - a**n) / (xx - a)
    q = a / xx
    assert soma == xx ** (n - 1) * (q**n - 1) / (q - 1)


def test_polinomio_3x4_menos_5x2_mais_7x_menos_2():
    f = lambda x: 3 * x**4 - 5 * x**2 + 7 * x - 2
    for x in (F(-2), F(1), F(3, 2)):
        assert perto(derivada(f, x), 12 * x**3 - 10 * x + 7)


def test_tangente_2x3_menos_5x_mais_1():
    f = lambda x: 2 * x**3 - 5 * x + 1
    assert f(2) == 7
    assert perto(derivada(f, F(2)), 19)
    # y = 19x - 31 passa por (2, 7)
    assert 19 * 2 - 31 == 7


def test_produto_x_mais_1_vezes_x_mais_2():
    f = lambda x: x + 1
    g = lambda x: x + 2
    assert f(3) == 4 and g(3) == 5
    assert 1 * g(3) + f(3) * 1 == 9
    assert perto(derivada(lambda x: f(x) * g(x), F(3)), 9)
    assert 2 * 3 + 3 == 9


def test_produto_x2_vezes_x3():
    x = F(2)
    assert perto(derivada(lambda t: t**5, x), 2 * x * x**3 + x**2 * 3 * x**2)
    assert 2 * x * 3 * x**2 != 5 * x**4


def test_quociente_e_potencia_negativa():
    f = lambda x: x / (x**2 + 1)
    for x in (F(2), F(-3), F(1, 2)):
        assert perto(derivada(f, x), (1 - x**2) / (x**2 + 1) ** 2)
    g = lambda x: 1 / x**3
    for x in (F(2), F(5, 3)):
        assert perto(derivada(g, x), -3 / x**4)


def test_cadeia():
    f = lambda x: (3 * x + 1) ** 5
    x = F(1, 2)
    assert perto(derivada(f, x), 15 * (3 * x + 1) ** 4, F(1, 10**4))
    f2 = lambda x: (2 * x - 5) ** 6
    assert perto(derivada(f2, F(4)), 12 * (2 * 4 - 5) ** 5, F(1, 10**3))
    f3 = lambda x: (x**2 + 3 * x) ** 4
    x = F(1)
    assert perto(derivada(f3, x), 4 * (x**2 + 3 * x) ** 3 * (2 * x + 3), F(1, 10**3))
    assert F(8, 100) * 90 == F(72, 10)
    assert F(6, 100) * 100 == 6


def test_p_x3_menos_12x():
    p = lambda x: x**3 - 12 * x
    assert p(-2) == 16 and p(2) == -16
    assert perto(derivada(p, F(2)), 0) and perto(derivada(p, F(-2)), 0)


def test_caixa_30():
    V = lambda x: x * (30 - 2 * x) ** 2
    assert V(5) == 2000
    assert perto(derivada(V, F(5)), 0)
    assert all(V(F(k, 10)) <= 2000 for k in range(1, 150))
    # V' = (30 - 2x)(30 - 6x) = 12 (x - 5)(x - 15) e V(x) = 4x^3 - 120x^2 + 900x
    for x in (F(2), F(7), F(1, 3)):
        assert perto(derivada(V, x), (30 - 2 * x) * (30 - 6 * x))
        assert (30 - 2 * x) * (30 - 6 * x) == 12 * (x - 5) * (x - 15)
        assert V(x) == 4 * x**3 - 120 * x**2 + 900 * x
    assert (30 - 4) * (30 - 12) == 468


def test_caixa_24():
    V = lambda x: x * (24 - 2 * x) ** 2
    assert V(4) == 1024
    assert perto(derivada(V, F(4)), 0)
    assert all(V(F(k, 10)) <= 1024 for k in range(1, 120))


def test_exercicios_simples():
    f = lambda x: 5 * x**3 - 4 * x**2 + x - 9
    assert perto(derivada(f, F(2)), 15 * 4 - 16 + 1)
    assert 8 + 12 * (2 - 2) == 8 and perto(derivada(lambda x: x**3, F(2)), 12)
    p = lambda x: (x**2 + 1) * (x**3 - x)
    for x in (F(2), F(-1, 3)):
        assert perto(derivada(p, x), 5 * x**4 - 1)
        assert p(x) == x**5 - x
