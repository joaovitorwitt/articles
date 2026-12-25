"""Refaz as contas do artigo 'O mito do desenvolvedor 10x'."""

from math import exp, log, sqrt
from statistics import NormalDist, median

z = NormalDist().inv_cdf


def razao_extremos(n, sigma):
    """Razão típica entre o melhor e o pior de n pessoas numa lognormal de dispersão sigma."""
    return exp(sigma * (z(1 - 0.5 / n) - z(0.5 / n)))


def test_sigma_a_partir_do_percentil():
    sigma = log(3.98) / (2 * z(0.9))
    assert round(sigma, 2) == 0.54
    # o percentil 90 sobre o 10 volta a valer 3,98, qualquer que seja n
    assert abs(exp(sigma * (z(0.9) - z(0.1))) - 3.98) < 1e-9
    # coeficiente de variação da lognormal, perto do 0,55 medido
    assert abs(sqrt(exp(sigma**2) - 1) - 0.55) < 0.05


def test_razao_cresce_com_o_grupo():
    sigma = log(3.98) / (2 * z(0.9))
    esperado = {5: 4.0, 20: 8.3, 100: 16.1, 1000: 34.7}
    for n, valor in esperado.items():
        assert round(razao_extremos(n, sigma), 1) == valor


def test_exercicio_2_grupo_de_30():
    sigma = log(3.98) / (2 * z(0.9))
    r = razao_extremos(30, sigma)
    assert round(r, 1) == 9.9
    assert razao_extremos(20, sigma) < 10 <= razao_extremos(31, sigma)


def test_exercicio_1_mediana_e_extremos():
    tempos = [3, 4, 4, 6, 12]
    assert max(tempos) / min(tempos) == 4
    assert median(tempos) == 4
    tempos[-1] = 24
    assert max(tempos) / min(tempos) == 8
    assert median(tempos) == 4


def test_exercicio_3_ana_e_beto():
    ana_proprio, ana_correcao = 4, 4
    beto_proprio, beto_correcao = 8, 0
    assert beto_proprio / ana_proprio == 2
    assert ana_proprio + ana_correcao == beto_proprio + beto_correcao == 8
