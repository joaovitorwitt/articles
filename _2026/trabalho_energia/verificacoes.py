"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from fractions import Fraction
from math import sqrt

G = Fraction("9.8")


def test_tijolos():
    # massa e rapidez de chegada: a rapidez cresce com a raiz da altura
    tijolos = [(4, sqrt(1)), (1, sqrt(4))]
    assert [m * v for m, v in tijolos] == [4, 2]
    assert [m * v**2 for m, v in tijolos] == [4, 4]


def test_caixa_empurrada():
    assert (100 * 3, -60 * 3, 100 * 3 - 60 * 3, (100 - 60) * 3) == (300, -180, 120, 120)


def test_carro_e_freada():
    assert Fraction(1000 * 20**2, 2) == 200_000
    assert Fraction(72) / Fraction("3.6") == 20
    for v0, d in ((20, 40), (40, 160)):
        assert Fraction(1000 * v0**2, 2 * 5000) == d


def test_livro_e_queda():
    assert 1 * G * 2 == Fraction("19.6")
    assert 1 * G * (2 - 1) == Fraction("9.8")
    assert round(sqrt(2 * G * 5), 1) == 9.9
    assert round(sqrt(2 * G * 2), 1) == 6.3


def test_joule():
    # 772 libras-força descendo um pé aquecem 1 lb de água em 1 grau Fahrenheit
    libra, pe, g_padrao = 0.45359237, 0.3048, 9.80665
    joules = 772 * libra * g_padrao * pe
    por_kg_grau_c = joules / libra * 1.8
    assert round(por_kg_grau_c, -1) == 4150
    assert por_kg_grau_c / float(G) > 400


def test_escada():
    w = 60 * G * 3
    assert w == 1764
    assert round(w / 10) == 176
    assert w / 3 == 588


def test_simulacao():
    def energia_final(dt, t_final=2.0):
        y, v = 20.0, 0.0
        for _ in range(round(t_final / dt)):
            y, v = y + v * dt, v - 9.8 * dt
        return v**2 / 2 + 9.8 * y

    assert G * 20 == 196
    assert [round(energia_final(dt), 3) for dt in (0.1, 0.01, 0.001)] == [205.604, 196.96, 196.096]


def test_exercicios_1_a_4():
    assert (30 * 20, -25 * 20, (30 - 25) * 20) == (600, -500, 100)
    assert Fraction("0.4") * 25**2 / 2 == 125
    assert sqrt(2 * 20 * 4 / 10) == 4
    assert round(sqrt(2 * G * 20), 1) == 19.8


def test_exercicio_5():
    assert Fraction(14**2, 2) / G == 10
    v2 = 2 * (Fraction(14**2, 2) - G * 5)
    assert v2 == 98
    assert round(sqrt(v2), 1) == 9.9


def test_exercicios_6_a_8():
    assert 18 * Fraction(25, 15) ** 2 == 50
    w = 400 * G * 12
    assert (w, w / 16, w / 16 / Fraction(80, 100)) == (47_040, 2940, 3675)
    assert 30 * G * 5 == 1470
    assert Fraction(30 * 8**2, 2) == 960
    assert 1470 - 960 == 510
