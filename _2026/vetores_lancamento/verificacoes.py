"""Refaz as contas dos exemplos e das respostas do artigo de vetores e lançamento oblíquo."""

import math

G = 9.8


def perto(a, b, casas=1):
    return abs(a - b) <= 0.5 * 10 ** -casas


def alcance(v0, graus):
    a = math.radians(graus)
    return 2 * v0**2 * math.sin(a) * math.cos(a) / G


def altura(v0, graus):
    return (v0 * math.sin(math.radians(graus))) ** 2 / (2 * G)


def tempo(v0, graus):
    return 2 * v0 * math.sin(math.radians(graus)) / G


def test_somas_e_barco():
    assert math.hypot(40, 30) == 50 and 40 - 30 == 10
    assert math.hypot(4, 3) == 5
    assert 40 / 4 == 10 and 3 * 10 == 30
    assert (3 + 1, 1 + 4) == (4, 5) and (2 * 3, 2 * 1) == (6, 2)


def test_componentes_a_30_graus():
    a = math.radians(30)
    assert perto(20 * math.cos(a), 17.3) and perto(20 * math.sin(a), 10)


def test_mesa():
    t = math.sqrt(2 * 0.8 / G)
    assert perto(t, 0.40, 2) and perto(2 * t, 0.8)


def test_chute_de_20():
    assert perto(alcance(20, 45), 40.8)
    assert perto(alcance(20, 30), 35.3) and perto(alcance(20, 60), 35.3)
    assert perto(altura(20, 60) / altura(20, 30), 3, 9)
    assert 20 * 3.6 == 72
    assert max(range(1, 90), key=lambda g: alcance(20, g)) == 45


def test_exercicios_1_a_4():
    assert math.hypot(6, 8) == 10 and 6 + 8 == 14
    assert math.hypot(2 + 1, -3 + 7) == 5
    assert (50 * 0.8, 50 * 0.6) == (40, 30)
    t = math.sqrt(2 * 4.9 / G)
    assert perto(t, 1, 9) and perto(3 * t, 3, 9)


def test_exercicios_5_a_8():
    assert perto(alcance(14, 45), 20, 9) and perto(altura(14, 45), 5, 9)
    assert perto(tempo(14, 45), 2.0)
    assert perto(alcance(20, 25), alcance(20, 65), 9)
    v = math.sqrt(50 * G)
    assert perto(v, 22.1) and round(v * 3.6) == 80
    assert perto(alcance(17, 45), 4 * altura(17, 45), 9)
