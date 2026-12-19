"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from fractions import Fraction
from math import sqrt

G = 9.8
G_LUA = 1.62


def test_cachorro():
    inicio, meio, fim, tempo = 25, -15, 5, 20
    assert fim - inicio == -20
    assert abs(meio - inicio) + abs(fim - meio) == 60
    assert (fim - inicio) / tempo == -1
    assert 60 / tempo == 3


def test_bolt():
    v = 100 / 9.58
    assert round(v, 1) == 10.4
    assert round(v * 3.6, 1) == 37.6


def test_frenagem():
    for v0, distancia in ((20, 40), (40, 160)):
        assert (0 - v0**2) / (2 * -5) == distancia


def test_numeros_impares():
    posicoes = [t**2 for t in range(5)]
    assert [b - a for a, b in zip(posicoes, posicoes[1:])] == [1, 3, 5, 7]


def test_bola_para_cima():
    assert round(20**2 / (2 * G), 1) == 20.4
    assert round(20 / G, 2) == 2.04


def test_martelo_de_scott():
    t2 = 2 * 1.6 / G_LUA
    assert round(t2, 2) == 1.98
    assert round(sqrt(t2), 1) == 1.4
    assert round(sqrt(3.2 / G), 2) == 0.57
    assert 2.4 < sqrt(t2) / sqrt(3.2 / G) < 2.6


def test_simulacao_da_queda():
    def queda(dt, t_final=2.0):
        x, v = 0.0, 0.0
        for _ in range(round(t_final / dt)):
            x, v = x + v * dt, v + G * dt
        return x

    assert round(G * 2**2 / 2, 4) == 19.6
    assert [round(queda(dt), 4) for dt in (0.1, 0.01, 0.001)] == [18.62, 19.502, 19.5902]


def test_exercicio_1():
    assert 70 - 40 == 30
    assert abs(100 - 40) + abs(70 - 100) == 90
    assert Fraction(30, 10) == 3
    assert Fraction(90, 10) == 9


def test_exercicio_2():
    assert Fraction(30 - 10, 4) == 5
    assert Fraction(10 + 30, 2) * 4 == 80


def test_exercicio_3():
    v0 = Fraction(108) / Fraction("3.6")
    assert v0 == 30
    assert v0 / 6 == 5
    assert v0**2 / (2 * 6) == 75


def test_exercicio_4():
    assert round(G * 3.0**2 / 2) == 44
    assert round(G * 3.0) == 29


def test_exercicio_5():
    k = 2  # o que anda no primeiro segundo
    assert k * 3**2 - k * 2**2 == 10
    assert k * 3**2 == 18


def test_exercicio_7():
    terra, lua = 5**2 / (2 * G), 5**2 / (2 * G_LUA)
    assert round(terra, 1) == 1.3
    assert round(lua, 1) == 7.7
    assert round(lua / terra) == 6
