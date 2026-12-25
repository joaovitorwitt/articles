"""Refaz as contas do artigo sobre a escala de Kardashev, a partir dos dados do enunciado."""

import math

C = 299_792_458  # m/s, exato
ANO = 365 * 86_400  # NIST: 3,1536e7 s
ANO_LUZ = 9.46073e15  # m, NIST
PARSEC = 3.085677581e16  # m, IAU 2015
EJ_2025 = 600.3e18  # J
LUZ_SOL_TERRA = 1361  # W/m2
RAIO_TERRA = 6.3781e6  # m
L_SOL = 3.828e26  # W
V_VOYAGER = 17.0e3  # m/s
MILHA = 1609.344
MASSA_ISS = 419_725  # kg
V_STARSHOT = 100e6 * MILHA / 3600  # 100 milhoes de mph em m/s


def kardashev(potencia):
    return (math.log10(potencia) - 6) / 10


def potencia_2025():
    return EJ_2025 / ANO


def test_dia_luz():
    km = C * 86_400 / 1000
    assert round(km / 1e9, 3) == 25.902
    assert round(km / 1e10, 2) == 2.59


def test_proxima():
    d = 1.3008 * PARSEC
    assert round(d / ANO_LUZ, 2) == 4.24
    dias_luz = d / (C * 86_400)
    assert 1540 < dias_luz < 1560
    anos = d / V_VOYAGER / ANO
    assert 74_000 < anos < 76_000  # mais de 70 mil anos
    assert round(ANO_LUZ / (C * 86_400)) == 365


def test_potencia_humana():
    p = potencia_2025()
    assert round(p / 1e12, 1) == 19.0
    assert round(p / 1e13, 2) == 1.90
    assert round(math.log10(p), 2) == 13.28
    assert round(kardashev(p), 2) == 0.73
    assert round(p / 4e12, 1) == 4.8


def test_tabela():
    assert kardashev(1e16) == 1
    assert kardashev(1e26) == 2
    assert kardashev(1e36) == 3
    assert round(kardashev(4e12), 2) == 0.66
    area = math.pi * RAIO_TERRA**2
    p_terra = LUZ_SOL_TERRA * area
    assert round(p_terra / 1e17, 2) == 1.74
    assert round(kardashev(p_terra), 2) == 1.12
    assert round(kardashev(L_SOL), 2) == 2.06
    assert round(kardashev(4e37), 2) == 3.16
    assert round(1e11 * L_SOL / 1e37, 1) == 3.8  # 100 bilhoes de sois ~ 4e37


def test_razoes():
    p = potencia_2025()
    p_terra = LUZ_SOL_TERRA * math.pi * RAIO_TERRA**2
    assert 9000 < p_terra / p < 10_000  # "cerca de 9 mil vezes"
    assert round(100 * p / p_terra, 2) == 0.01  # pouco mais de 0,01%
    assert round(100 * 1e16 / p_terra) == 6
    fracao = p / L_SOL
    assert 19e12 < 1 / fracao < 21e12  # uma parte em ~20 trilhoes
    assert round(1e16 / p) == 525
    assert round(math.log10(1e16 / p), 2) == 2.72


def test_anos_ate_tipo_1():
    p = potencia_2025()
    alvo = 1e16

    def anos(r):
        return math.log10(alvo / p) / math.log10(1 + r)

    assert round(anos(0.01), -1) == 630
    assert round(anos(0.017), -1) == 370
    assert round(anos(0.02)) == 316
    assert 3 < anos(0.017) / 100 < 6


def test_energia_da_nave():
    assert round(V_STARSHOT / 1e7, 2) == 4.47
    assert round(V_STARSHOT / C, 2) == 0.15
    e = 0.5 * MASSA_ISS * V_STARSHOT**2
    assert round(e / 1e20, 1) == 4.2
    assert 0.69 < e / EJ_2025 < 0.71
    horas = e / 1e16 / 3600
    assert round(horas, 1) == 11.6
    # correcao relativistica
    b = V_STARSHOT / C
    g = 1 / math.sqrt(1 - b * b)
    assert round((g - 1) * C**2 / (0.5 * V_STARSHOT**2), 3) == 1.017


def test_sonda_de_um_grama():
    e = 0.5 * 0.001 * V_STARSHOT**2
    assert round(e / 1e12, 1) == 1.0
    assert round(MASSA_ISS / 0.001 / 1e8, 1) == 4.2
    gwh = 3.6e12  # 1 GWh = 1e9 W * 3600 s
    assert gwh == 1e9 * 3600
    assert 0.5 < 1e13 / potencia_2025() < 0.6  # pouco mais de meio segundo
    assert round(e / 6e20 * 1e9, 1) == 1.7  # 1,7e-9 do consumo anual


def test_exercicio_1():
    p = potencia_2025() * 100
    assert round(math.log10(p), 2) == 15.28
    assert round(kardashev(p), 2) == 0.93


def test_exercicio_2():
    assert round(math.log10(2), 2) == 0.30
    assert round(kardashev(2 * potencia_2025()), 2) == 0.76


def test_exercicio_3():
    razao = V_VOYAGER / C
    assert round(razao / 1e-5, 1) == 5.7
    anos = 100_000 / razao
    assert round(anos / 1e9, 1) == 1.8


def test_codigo_do_artigo():
    energia = 600.3e18
    segundos = 365 * 24 * 3600
    assert segundos == 31_536_000
    potencia = energia / segundos
    assert round(potencia / 1e12, 1) == 19.0
    assert round(kardashev(potencia), 2) == 0.73


def test_salto_entre_tipos():
    assert round(math.log10(4e37 / 4e26)) == 11
    assert round(math.log10(1e26 / 1e16)) == 10  # de K = 1 para K = 2
