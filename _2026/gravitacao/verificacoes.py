"""Refaz as contas dos exemplos e das respostas do artigo. Rodado pelo scripts/verificar.py."""

from math import isclose, pi, sqrt

G = 6.6743e-11
GM_T = 3.986e14  # NASA, m^3/s^2
R_T = 6.371e6  # raio médio da Terra, m
R_EQ = 6.378137e6  # raio equatorial, m
DIA_SIDERAL = 23.9345 * 3600  # s
R_LUA_ORB = 3.844e8  # m
T_LUA = 27.3217 * 86400  # s
GM_LUA = 4.90e12


def orbita(r, gm=GM_T):
    v = sqrt(gm / r)
    return v, 2 * pi * r / v


def test_lua_velocidade_angular_e_rapidez():
    omega = 2 * pi / T_LUA
    assert isclose(omega, 2.66e-6, rel_tol=0.01)
    assert isclose(omega * R_LUA_ORB, 1.02e3, rel_tol=0.01)


def test_carro_do_texto():
    a = 20**2 / 100
    assert a == 4 and 1000 * a == 4000


def test_aceleracao_da_lua_e_razao_com_g():
    a = 4 * pi**2 * R_LUA_ORB / T_LUA**2
    assert isclose(a, 2.7e-3, rel_tol=0.02)
    razao = 9.8 / a
    assert isclose(razao, 3600, rel_tol=0.03)
    assert isclose(R_LUA_ORB / R_T, 60, rel_tol=0.01)
    assert isclose(0.5 * a * 1**2, 1.4e-3, rel_tol=0.03)  # queda em 1 s
    assert isclose(sqrt(GM_T / R_LUA_ORB) / 1000, 1.02, rel_tol=0.01)


def test_duas_pessoas():
    f = G * 70 * 60 / 1**2
    assert isclose(f, 2.8e-7, rel_tol=0.01)
    assert isclose(70 * 9.8 / f, 2.4e9, rel_tol=0.03)


def test_g_e_massa_da_terra():
    g = GM_T / R_T**2
    assert isclose(g, 9.82, rel_tol=0.001)
    m = 9.82 * R_T**2 / G
    assert isclose(m, 5.97e24, rel_tol=0.005)
    assert isclose(GM_T, G * 5.9722e24, rel_tol=0.001)


def test_estacao_espacial():
    v, T = orbita(R_T + 4.0e5)
    assert round(v) == 7673
    assert round(T / 60, 1) == 92.4
    assert isclose(GM_T / (R_T + 4.0e5) ** 2, 8.7, rel_tol=0.01)
    assert isclose(8.694 / 9.82, 0.89, abs_tol=0.01)
    assert isclose(sqrt(GM_T / R_T), 7.9e3, rel_tol=0.01)


def test_lua_pela_formula():
    v, T = orbita(R_LUA_ORB)
    assert round(v) == 1018
    assert round(T / 86400, 1) == 27.5


def test_exercicio_1_rotacao_da_terra():
    omega = 2 * pi / DIA_SIDERAL
    assert isclose(omega, 7.29e-5, rel_tol=0.005)
    v = omega * R_EQ
    assert isclose(v, 465, rel_tol=0.005)
    assert isclose(v * 3.6, 1670, rel_tol=0.01)
    a = omega**2 * R_EQ
    assert isclose(a, 0.034, rel_tol=0.01)
    assert isclose(100 * a / 9.8, 0.35, abs_tol=0.01)


def test_exercicios_2_e_3_curva():
    v = 54 / 3.6
    a = v**2 / 50
    assert v == 15 and a == 4.5 and 1200 * a == 5400
    a2 = (2 * v) ** 2 / 50
    assert isclose(a2, 4 * a) and isclose(a2, 18) and isclose(1200 * a2, 21600)


def test_exercicio_5_gravidade_da_lua():
    g = GM_LUA / (1.7374e6) ** 2
    assert round(g, 2) == 1.62


def test_exercicio_6_geoestacionario():
    r = (GM_T * DIA_SIDERAL**2 / (4 * pi**2)) ** (1 / 3)
    assert isclose(r, 4.216e7, rel_tol=0.001)
    assert isclose((r - R_T) / 1000, 35800, rel_tol=0.002)
    assert isclose(sqrt(GM_T / r) / 1000, 3.07, rel_tol=0.005)


def test_exercicio_7_kepler():
    _, T_est = orbita(R_T + 4.0e5)
    T_est_min = T_est / 60
    t_lua = T_est_min * (384400 / 6771) ** 1.5
    assert isclose(384400 / 6771, 56.8, rel_tol=0.001)
    assert isclose((384400 / 6771) ** 1.5, 427.7, rel_tol=0.002)
    assert isclose(t_lua, 39500, rel_tol=0.002)
    assert isclose(t_lua / 1440, 27.4, rel_tol=0.005)


def test_terceira_lei_para_o_circulo():
    for r in (7.0e6, 4.2e7, 3.844e8):
        _, T = orbita(r)
        assert isclose(T**2, 4 * pi**2 / GM_T * r**3, rel_tol=1e-9)
