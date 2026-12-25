"""Refaz as contas dos exemplos e das respostas do artigo de progressões."""

from fractions import Fraction as F


def pa(a1, r, n):
    """Os n primeiros termos de uma PA, termo a termo (sem usar a fórmula do termo geral)."""
    termos = [a1]
    for _ in range(n - 1):
        termos.append(termos[-1] + r)
    return termos


def pg(a1, q, n):
    termos = [a1]
    for _ in range(n - 1):
        termos.append(termos[-1] * q)
    return termos


def test_gauss():
    assert sum(range(1, 101)) == 5050
    assert sum(range(1, 11)) == 55


def test_pares_de_gauss():
    # 50 pares, cada um somando 101
    assert all(k + (101 - k) == 101 for k in range(1, 101))


def test_pa_geral_e_soma():
    for a1, r, n in [(7, 4, 20), (300, 50, 10), (20, -3, 6), (1, 2, 50)]:
        termos = pa(a1, r, n)
        assert termos[-1] == a1 + (n - 1) * r
        assert sum(termos) == n * (termos[0] + termos[-1]) // 2


def test_mensalidade_e_escada():
    assert pa(300, 50, 10)[-1] == 750
    assert pa(18, 18, 4) == [18, 36, 54, 72]


def test_impares_sao_quadrados():
    for n in range(1, 40):
        assert sum(range(1, 2 * n, 2)) == n * n
    assert sum(range(1, 100, 2)) == 2500


def test_exercicio_1_multiplos_de_3():
    termos = list(range(3, 301, 3))
    assert len(termos) == 100
    assert sum(termos) == 15150


def test_exercicio_2_pa():
    termos = pa(7, 4, 20)
    assert termos[-1] == 83
    assert sum(termos) == 900


def test_exercicio_3_pa():
    # a3 = 11 e a7 = 23
    for r in range(-20, 21):
        for a1 in range(-20, 41):
            t = pa(a1, r, 7)
            if t[2] == 11 and t[6] == 23:
                assert (a1, r) == (5, 3)


def test_divida_que_dobra():
    assert pg(100, 2, 7)[-1] == 6400


def test_exercicio_5_pg():
    termos = pg(3, 2, 10)
    assert termos[-1] == 1536
    assert sum(termos) == 3069


def test_pg_soma_finita():
    for a1, q, n in [(1, 2, 8), (3, 2, 10), (5, F(1, 3), 12), (2, -2, 9)]:
        termos = pg(F(a1), F(q), n)
        assert sum(termos) == F(a1) * (F(q) ** n - 1) / (F(q) - 1)
    # xadrez e byte
    assert sum(pg(1, 2, 8)) == 255 == 2**8 - 1
    assert sum(pg(1, 2, 64)) == 2**64 - 1
    # q = 1
    assert sum(pg(7, 1, 12)) == 12 * 7


def test_poupanca_12_meses():
    q = F(101, 100)
    total = sum(100 * q**k for k in range(12))
    assert round(float(total), 2) == 1268.25
    assert round(float(total) - 1200, 2) == 68.25


def test_exercicio_6_poupanca_24_meses():
    q = F(1005, 1000)
    total = sum(200 * q**k for k in range(24))
    assert round(float(total), 2) == 5086.39


def test_quadrado_e_soma_infinita():
    # somas parciais de 1/2 + 1/4 + ... chegam a 1 com folga 2^-n
    for n in (10, 30, 60):
        parcial = sum(F(1, 2**k) for k in range(1, n + 1))
        assert 1 - parcial == F(1, 2**n)


def test_tabela_das_potencias():
    assert f"{0.5**10:.5f}" == "0.00098"
    assert abs(0.5**100 / 7.9e-31 - 1) < 0.01
    assert abs(0.5**200 / 6.2e-61 - 1) < 0.01
    assert f"{0.9**10:.3f}" == "0.349"
    assert f"{0.9**100:.7f}" == "0.0000266"
    assert abs(0.9**200 / 7.1e-10 - 1) < 0.01


def test_dizimas():
    def soma_infinita(a1, q):
        return a1 / (1 - q)

    assert soma_infinita(F(9, 10), F(1, 10)) == 1
    assert soma_infinita(F(3, 10), F(1, 10)) == F(1, 3)
    assert soma_infinita(F(27, 100), F(1, 100)) == F(3, 11)
    # conferência numérica independente
    aprox = sum(F(27, 100) * F(1, 100) ** k for k in range(30))
    assert abs(aprox - F(3, 11)) < F(1, 10**50)


def test_arquimedes_proposicao_23():
    for n in range(1, 12):
        areas = [F(4) ** (-k) for k in range(n)]  # A = 1, cada uma um quarto da anterior
        A, Z = areas[0], areas[-1]
        assert sum(areas) + Z / 3 == F(4, 3) * A
        # e a nossa fórmula, para q = 1/4
        assert sum(areas) == F(4, 3) * A - Z / 3


def test_exercicio_8_bola():
    # 10 m de descida; depois subidas de 60% cada vez, contadas duas vezes
    subidas = [F(6) * F(3, 5) ** k for k in range(200)]
    total = 10 + 2 * sum(subidas)
    assert abs(float(total) - 40) < 1e-9


def test_soma_float_da_metade():
    assert sum(0.5**k for k in range(60)) == 2.0
