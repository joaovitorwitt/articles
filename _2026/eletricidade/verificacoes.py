"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from fractions import Fraction as F
from math import isclose, pi

E = F("1.602176634e-19")


def paralelo(*rs):
    return 1 / sum(F(1) / F(r) for r in rs)


def test_eletrons_por_segundo():
    assert isclose(float(20 / E), 1.25e20, rel_tol=5e-3)
    assert isclose(float(1 / E), 6.24e18, rel_tol=1e-3)


def test_deriva_do_fio():
    n = 8.80e3 / 63.54e-3 * 6.02e23
    area = pi * (2.053e-3 / 2) ** 2
    vd = 20 / (n * 1.60e-19 * area)
    assert isclose(vd, 4.54e-4, rel_tol=5e-3)
    assert round(1 / vd / 60) == 37


def test_bateria_do_celular():
    carga = 4 * 3600
    energia = F(carga) * F("3.7")
    assert (carga, energia) == (14_400, 53_280)
    assert isclose(float(energia / (80 * F("9.8"))), 68, abs_tol=0.1)


def test_chuveiro():
    i = F(5500, 220)
    assert i == 25 and F(220) / i == F("8.8")
    energia = 5500 * 15 * 60
    assert energia == 4_950_000 and F(energia, 3_600_000) == F("1.375")
    assert F(220) ** 2 / 5500 == F("8.8")


def test_exercicio_1():
    q = 2 * 30
    assert q == 60 and isclose(float(q / E), 3.7e20, rel_tol=0.02)


def test_exercicio_2():
    r = F(12) / F("0.5")
    assert r == 24 and F(30) / r == F("1.25")


def test_exercicio_3():
    i = F(4400, 220)
    assert i == 20 and F(220) / i == 11 and i > 15


def test_exercicio_4_serie():
    r = 100 + 150
    i = F(12, r)
    assert i == F("0.048")
    assert (100 * i, 150 * i) == (F("4.8"), F("7.2")) and 100 * i + 150 * i == 12


def test_exercicio_5_paralelo():
    assert paralelo(6, 3) == 2
    assert paralelo(30, 60) == 20
    assert F(12) / paralelo(30, 60) == F("0.6")
    assert (F(12, 30), F(12, 60)) == (F("0.4"), F("0.2"))
    assert paralelo(10, 10, 10, 10) == F("2.5")


def test_exercicio_6():
    assert isclose(0.45 / 2, 0.225)


def test_grafico():
    assert F(8, 2) == 4
