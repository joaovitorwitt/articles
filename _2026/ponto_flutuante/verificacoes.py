"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py.

Os blocos '>>>' do texto já rodam como doctest; aqui ficam as contas feitas em fórmulas.
"""

import struct
from fractions import Fraction
from math import nextafter

DECIMO = Fraction(1, 10)


def binario(x, casas):
    """As primeiras casas binárias de x, com 0 <= x < 1, multiplicando por 2."""
    digitos = ""
    for _ in range(casas):
        x *= 2
        digitos += str(int(x))
        x -= int(x)
    return digitos


def termina(fracao, base):
    """Se a expansão da fração na base é finita."""
    return any(Fraction(fracao) * base**k % 1 == 0 for k in range(64))


def test_expansoes():
    assert binario(DECIMO, 13) == "0001100110011"
    assert binario(Fraction(3, 8), 3) == "011"
    assert [termina(f, 10) for f in ("1/8", "3/20", "1/3")] == [True, True, False]
    assert Fraction(3, 2) * 4 == 6


def test_bits_do_0_1():
    bits = format(struct.unpack(">Q", struct.pack(">d", 0.1))[0], "064b")
    assert bits[0] == "0"
    assert int(bits[1:12], 2) == 1019 == 1023 - 4
    assert bits[12:] == "1001" * 12 + "1010"
    assert Fraction(0.1) == Fraction(3602879701896397, 2**55)
    assert round(float(Fraction(0.1) - DECIMO) / 1e-18, 2) == 5.55


def test_soma_cai_no_meio():
    soma = Fraction(0.1) + Fraction(0.2)
    abaixo, acima = 0.3, nextafter(0.3, 1)
    assert Fraction(0.1) > DECIMO and Fraction(0.2) > 2 * DECIMO and Fraction(0.3) < 3 * DECIMO
    assert soma - Fraction(abaixo) == Fraction(acima) - soma
    assert round(float(soma - Fraction(abaixo)) / 1e-17, 2) == 2.78
    assert 0.1 + 0.2 == acima


def test_patriot():
    erro_por_decimo = DECIMO * Fraction(1, 2**20)
    horas = {1: 0.0034, 8: 0.0275, 100: 0.3433}
    assert 100 * 3600 * 10 == 3_600_000
    for h, segundos in horas.items():
        assert round(float(h * 36_000 * erro_por_decimo), 4) == segundos


def test_exercicio_1():
    fracoes = ("5/8", "1/5", "3/12", "7/20")
    assert [termina(f, 2) for f in fracoes] == [True, False, True, False]


def test_exercicio_2():
    assert binario(Fraction("0.375"), 8) == "01100000"
    assert binario(Fraction("0.6"), 12) == "100110011001"


def test_exercicio_3():
    assert termina("1/3", 3) and not termina("1/2", 3)


def test_exercicio_4():
    assert 10 == int("1010", 2) == Fraction(int("101", 2), 4) * 2**3


def test_exercicio_5():
    assert all(Fraction(x) == Fraction(str(x)) for x in (0.5, 0.25, 0.75))
    assert all(Fraction(x) != Fraction(str(x)) for x in (0.1, 0.2, 0.3))
