"""Refaz as contas dos exemplos, da tabela e das respostas do artigo de radianos."""

import math
from fractions import Fraction


class approx:
    """Comparação com tolerância, no lugar do approx."""

    def __init__(self, valor, rel=1e-9, abs=1e-12):
        self.valor, self.rel, self.abs = valor, rel, abs

    def __eq__(self, outro):
        return math.isclose(outro, self.valor, rel_tol=self.rel, abs_tol=self.abs)


def test_divisores_de_360():
    divisores = [d for d in range(1, 361) if 360 % d == 0]
    assert len(divisores) == 24
    for d in (2, 3, 4, 5, 6, 8, 9, 10, 12):
        assert d in divisores
    assert 6 * 60 == 360


def test_volta_em_radianos():
    r = 7.0
    assert 2 * math.pi * r / r == approx(2 * math.pi)
    assert math.degrees(1) == approx(57.3, abs=0.05)
    assert math.radians(180) == math.pi


def test_tabela_de_conversao():
    esperado = {30: 6, 45: 4, 60: 3, 90: 2, 180: 1}
    for graus, divisor in esperado.items():
        assert math.radians(graus) == approx(math.pi / divisor)
    assert math.radians(270) == approx(3 * math.pi / 2)
    assert math.radians(360) == approx(2 * math.pi)


def test_roda():
    assert 30 * 2 == 60


def test_coordenadas_notaveis():
    assert math.cos(0) == 1 and math.sin(0) == 0
    assert math.sin(math.pi / 2) == 1
    assert math.cos(math.pi) == -1
    assert math.sin(3 * math.pi / 2) == -1


def test_reducao_ao_primeiro_quadrante():
    for graus in (10, 30, 45, 60, 80):
        t = math.radians(graus)
        assert math.sin(math.pi - t) == approx(math.sin(t))
        assert math.cos(math.pi - t) == approx(-math.cos(t))
        assert math.sin(math.pi + t) == approx(-math.sin(t))
        assert math.cos(math.pi + t) == approx(-math.cos(t))
        assert math.sin(-t) == approx(-math.sin(t))
        assert math.cos(-t) == approx(math.cos(t))
        assert math.cos(t) == approx(math.sin(t + math.pi / 2))
        assert math.cos(t) == approx(math.sin(math.pi / 2 - t))


def test_exemplos_do_texto():
    assert math.sin(math.radians(150)) == approx(0.5)
    assert math.cos(math.radians(210)) == approx(-math.sqrt(3) / 2)
    assert math.sin(-math.pi / 4) == approx(-math.sqrt(2) / 2)


def test_equacao_do_circulo():
    for graus in range(-720, 721, 15):
        t = math.radians(graus)
        assert math.cos(t) ** 2 + math.sin(t) ** 2 == approx(1)


def test_periodo_e_amplitude():
    for x in (0.3, 1.1, 2.5, -4.0):
        assert math.sin(x + 2 * math.pi) == approx(math.sin(x))
        assert math.cos(x + 2 * math.pi) == approx(math.cos(x))
        assert math.sin(2 * (x + math.pi)) == approx(math.sin(2 * x))
        assert math.sin((x + 4 * math.pi) / 2) == approx(math.sin(x / 2))
    assert max(3 * math.sin(k / 1000) for k in range(7000)) == approx(3, abs=1e-5)


def test_tabela_do_seno_pequeno():
    esperado = {1: (0.8415, 18.8), 0.5: (0.4794, 4.3), 0.1: (0.09983, 0.17), 0.01: (0.0099998, 0.0017)}
    for x, (seno, erro) in esperado.items():
        assert math.sin(x) == approx(seno, rel=1e-3)
        assert 100 * (x - math.sin(x)) / math.sin(x) == approx(erro, rel=0.03)
    assert math.sin(math.radians(1)) == approx(math.pi / 180, rel=1e-4)


def test_desigualdade_do_arco():
    for t in (0.05, 0.3, 0.9, 1.4):
        assert math.sin(t) < t < math.tan(t)
        assert math.cos(t) < math.sin(t) / t < 1
    assert math.sin(1e-6) / 1e-6 == approx(1)


def test_python():
    assert repr(math.sin(math.pi)) == "1.2246467991473532e-16"
    assert not math.isclose(math.sin(math.pi), 0)
    assert math.isclose(math.sin(math.pi), 0, abs_tol=1e-9)
    assert repr(math.degrees(1)) == "57.29577951308232"
    assert repr(math.sin(math.radians(1))) == "0.01745240643728351"


def test_exercicio_1():
    assert Fraction(45, 180) == Fraction(1, 4)
    assert Fraction(120, 180) == Fraction(2, 3)
    assert Fraction(300, 180) == Fraction(5, 3)
    assert Fraction(5, 6) * 180 == 150
    assert Fraction(3, 2) * 180 == 270
    assert 360 / math.pi == approx(114.6, abs=0.05)


def test_exercicio_2_e_3():
    assert 4 * 1.5 == 6
    assert 10 * (2 * math.pi / 3) == approx(20.9, abs=0.05)
    assert 10 * (2 * math.pi) * 20 / 60 == approx(20 * math.pi / 3)


def test_exercicio_4():
    assert math.sin(math.radians(150)) == approx(1 / 2)
    assert math.cos(math.radians(240)) == approx(-1 / 2)
    assert math.sin(-math.pi / 6) == approx(-1 / 2)
    assert math.cos(7 * math.pi / 4) == approx(math.sqrt(2) / 2)


def test_exercicio_5():
    assert math.pi < 4 < 3 * math.pi / 2
    assert math.sin(4) < 0 and math.cos(4) < 0


def test_exercicio_6():
    assert Fraction(16, 25) == 1 - Fraction(3, 5) ** 2
    assert math.sqrt(16 / 25) == 4 / 5
    t = math.pi - math.asin(3 / 5)
    assert math.pi / 2 < t < math.pi
    assert math.cos(t) == approx(-4 / 5)


def test_exercicio_8():
    x = math.radians(2)
    assert x == approx(0.034907, abs=1e-6)
    assert math.sin(x) == approx(0.0348995, abs=1e-7)
    assert x - math.sin(x) == approx(0.000007, abs=2e-7)
    assert 100 * (x - math.sin(x)) / math.sin(x) == approx(0.02, abs=0.005)
