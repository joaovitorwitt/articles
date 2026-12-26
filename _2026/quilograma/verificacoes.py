"""Refaz as contas do artigo sobre a definição do quilograma, a partir dos dados do enunciado."""

from fractions import Fraction

H = 6.62607015e-34  # J s, exato
C = 299_792_458  # m/s, exato
DNU_CS = 9_192_631_770  # Hz, exato
E_CARGA = 1.602176634e-19  # C, exato


def massa_kibble(corrente, tensao, g, v):
    """m = I V / (g v), em quilogramas."""
    return corrente * tensao / (g * v)


def test_fracao_da_deriva():
    fracao = Fraction(25, 10**6) / 1000  # 25 microgramas em 1000 g
    assert float(fracao) == 2.5e-8
    assert round(1 / float(fracao)) == 40_000_000  # uma parte em quarenta milhoes


def test_unidade_de_h():
    # J s = N m s = (kg m/s^2) m s = kg m^2/s : expoentes de (kg, m, s)
    newton = (1, 1, -2)
    joule = (newton[0], newton[1] + 1, newton[2])
    joule_segundo = (joule[0], joule[1], joule[2] + 1)
    assert joule_segundo == (1, 2, -1)


def test_quilograma_em_h_dnu_c2():
    energia = H * DNU_CS
    assert round(energia / 1e-24, 4) == 6.0911
    massa = energia / C**2
    assert round(massa / 1e-41, 3) == 6.777
    assert f"{1 / massa:.7e}" == "1.4755214e+40"
    # a expressao exata da brochura: c^2 / (h dnu)
    assert f"{C**2 / (H * DNU_CS):.7e}" == "1.4755214e+40"


def test_exemplo_da_balanca():
    m = massa_kibble(corrente=0.0196, tensao=1.00, g=9.8, v=0.0020)
    assert round(m, 6) == 1.0
    # os dois lados: potencia eletrica e mecanica, em watts
    assert round(0.0196 * 1.00, 6) == round(1.0 * 9.8 * 0.0020, 6) == 0.0196


def test_cancelamento_de_BL():
    # escolhe B L qualquer; as duas leis dao o mesmo m
    BL = 123.4  # V s/m, arbitrario
    g, v, m_real = 9.8, 0.0020, 0.75
    corrente = m_real * g / BL  # modo forca: B L I = m g
    tensao = BL * v  # modo velocidade: V = B L v
    assert round(massa_kibble(corrente, tensao, g, v), 9) == m_real


def test_modelo_de_brinquedo():
    # P = V1 V2 / R, com V = f h / (2 e) e R = h / e^2, deve dar f1 f2 h / 4
    f1, f2 = 70e9, 90e9
    v1 = f1 * H / (2 * E_CARGA)
    v2 = f2 * H / (2 * E_CARGA)
    r = H / E_CARGA**2
    potencia = v1 * v2 / r
    assert abs(potencia / (f1 * f2 * H / 4) - 1) < 1e-12


def test_unidade_do_modelo():
    # expoentes de (kg, m, s): h = kg m^2 s^-1, frequencia = s^-1, watt = J/s = kg m^2 s^-3
    h = (1, 2, -1)
    freq = (0, 0, -1)
    produto = tuple(h[i] + 2 * freq[i] for i in range(3))
    watt = (1, 2, -3)
    assert produto == watt


def test_volt_vezes_ampere():
    # (J/C) * (C/s) = J/s ; expoentes de (J, C, s)
    volt = (1, -1, 0)
    ampere = (0, 1, -1)
    assert tuple(volt[i] + ampere[i] for i in range(3)) == (1, 0, -1)


def test_exercicio_2():
    assert float(Fraction(25, 10**6) / 1000) == 2.5e-8
    incerteza_ug = 1e-8 * 1000 * 1e6  # 1e-8 de 1000 g, em microgramas
    assert round(incerteza_ug, 6) == 10
    assert round(25 / incerteza_ug, 6) == 2.5


def test_exercicio_3():
    m = massa_kibble(corrente=0.0098, tensao=0.50, g=9.8, v=0.0010)
    assert round(m, 6) == 0.5
    assert round(0.0098 * 0.50 * 1000, 3) == 4.9  # mW
    assert round(0.50 * 9.8 * 0.0010 * 1000, 3) == 4.9  # mW


def test_exercicio_5():
    energia = H * DNU_CS
    assert round(energia / 1e-24, 4) == 6.0911
    massa = energia / C**2
    assert round(massa / 1e-41, 3) == 6.777
    assert round(1 / massa / 1e40, 4) == 1.4755
