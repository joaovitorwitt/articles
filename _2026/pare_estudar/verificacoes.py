"""Refaz as contas do artigo 'Pare de estudar programação (e comece a construir)'."""

from itertools import product


def guloso(valor, moedas):
    usadas = []
    for moeda in moedas:
        while valor >= moeda:
            usadas.append(moeda)
            valor -= moeda
    return usadas


def minimo(valor, moedas):
    """Menor quantidade de moedas, por programação dinâmica simples."""
    melhor = [0] + [None] * valor
    for v in range(1, valor + 1):
        opcoes = [melhor[v - m] + 1 for m in moedas if m <= v and melhor[v - m] is not None]
        melhor[v] = min(opcoes) if opcoes else None
    return melhor[valor]


def test_troco_289():
    usadas = guloso(289, [100, 50, 25, 10, 5, 1])
    assert usadas == [100, 100, 50, 25, 10, 1, 1, 1, 1]
    assert sum(usadas) == 289
    assert len(usadas) == 9
    assert 200 + 50 + 25 + 10 + 4 == 289


def test_ordem_errada():
    assert len(guloso(289, [1, 5, 10, 25, 50, 100])) == 289


def test_um_laco():
    valor, moeda, usadas = 289, 100, []
    while valor >= moeda:
        usadas.append(moeda)
        valor -= moeda
    assert usadas == [100, 100] and valor == 89


def test_moedas_4_3_1():
    assert guloso(6, [4, 3, 1]) == [4, 1, 1]
    assert minimo(6, [4, 3, 1]) == 2
    erram = [v for v in range(1, 10) if len(guloso(v, [4, 3, 1])) != minimo(v, [4, 3, 1])]
    assert erram == [6]
    assert len(guloso(5, [4, 3, 1])) == 2
    assert len(guloso(9, [4, 3, 1])) == 3 == minimo(9, [4, 3, 1])


def test_guloso_certo_no_conjunto_do_texto():
    for v in range(1, 400):
        assert len(guloso(v, [100, 50, 25, 10, 5, 1])) == minimo(v, [100, 50, 25, 10, 5, 1])


def test_exercicio_1_passos():
    assert 289 - 2 * 100 == 89 and 89 - 50 == 39 and 39 - 25 == 14 and 14 - 10 == 4
    assert 2 + 1 + 1 + 1 + 4 == 9
