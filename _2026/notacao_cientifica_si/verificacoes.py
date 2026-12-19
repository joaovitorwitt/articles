"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from decimal import Decimal as D
from math import floor, log10


def ordem_de_grandeza(valor):
    """Expoente da ordem de grandeza, pela regra do artigo: sobe 1 se o coeficiente passar de raiz de 10."""
    n = floor(log10(valor))
    return n + (valor / 10**n >= 10**0.5)


def test_conversoes_dos_exemplos():
    assert D("2.99792458e8") == 299_792_458
    assert D("5.2e-4") == D("0.00052") == D("52e-5") == D("0.52e-3")
    assert D("-4.1e3") == -4100


def test_ano_luz_e_luz_do_sol():
    assert 3.14e7 < 365 * 86_400 < 3.16e7
    assert D("3e8") * D("3.15e7") == D("9.45e15")
    assert D("1.50e11") / D("3.00e8") == 500
    assert 500 == 8 * 60 + 20
    assert D("3e5") + D("2e4") == D("3.2e5")


def test_brigadeiros():
    total = 2e8 * 5 * 5
    assert total == 5e9
    assert ordem_de_grandeza(total) == 10


def test_regua_de_tamanhos():
    tamanhos = {8.4e-16: -15, 5.3e-11: -10, 1.7: 0, 6.4e6: 7, 1.5e11: 11, 4.4e26: 27}
    assert [ordem_de_grandeza(v) for v in tamanhos] == list(tamanhos.values())
    assert max(tamanhos.values()) - min(tamanhos.values()) == 42


def test_prefixos_binarios():
    assert round(64e9 / 2**30, 1) == 59.6


def test_areas_volumes_e_velocidade():
    assert (10**3) ** 2 == 10**6
    assert D("1e-2") ** 3 == D("1e-6")
    assert D(72) * 1000 / 3600 == 20


def test_exercicio_1():
    assert D("4.5e7") == 45_000_000
    assert D("7.8e-5") == D("0.000078")
    assert D("6.02e23") == D("602e21")


def test_exercicio_2():
    assert D("4e5") * D("5e-2") == D("2e4")
    assert D("6e3") / D("2e-4") == D("3e7")


def test_exercicio_3():
    assert [ordem_de_grandeza(v) for v in (2.9e4, 3.5e-7, 203_080_756)] == [4, -6, 8]


def test_exercicio_4():
    significativos = [len(D(texto).as_tuple().digits) for texto in ("0.0205", "3.00e8", "1.2")]
    assert significativos == [3, 3, 2]


def test_exercicio_5_e_6():
    assert D("0.3") * 10**6 == D("3e5")
    assert D(25) * 3600 / 1000 == 90


def test_exercicio_7():
    assert round(70 * 60 * 24 * 365 / 1e7, 1) == 3.7
    assert ordem_de_grandeza(70 * 60 * 24 * 365) == 8
    assert ordem_de_grandeza(60 * 60 * 24 * 365) == 7
