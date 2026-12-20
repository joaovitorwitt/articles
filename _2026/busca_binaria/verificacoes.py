"""Refaz as contas dos exemplos e das respostas do artigo de busca binária."""

import math


def olhados(lista, alvo):
    baixo, alto, vistos = 0, len(lista) - 1, []
    while baixo <= alto:
        meio = (baixo + alto) // 2
        vistos.append(lista[meio])
        if lista[meio] == alvo:
            break
        if lista[meio] < alvo:
            baixo = meio + 1
        else:
            alto = meio - 1
    return vistos


def pior(n):
    lista = list(range(n))
    return max(len(olhados(lista, alvo)) for alvo in (*lista, -1, n))


def volta(x, bits):
    return (x + 2 ** (bits - 1)) % 2**bits - 2 ** (bits - 1)


def test_figura():
    numeros = [3, 7, 12, 18, 21, 29, 34, 40, 47, 55, 61]
    assert olhados(numeros, 40) == [29, 47, 34, 40]
    assert numeros.index(40) + 1 == 8


def test_teorema():
    for n in range(1, 600):
        assert pior(n) == math.floor(math.log2(n)) + 1 == n.bit_length()
        assert len(olhados(list(range(n)), n)) == pior(n)


def test_milhao_e_bilhao():
    assert [n.bit_length() for n in (10**6, 2 * 10**6, 10**9)] == [20, 21, 30]
    assert (2**19, 2**20) == (524_288, 1_048_576)
    assert round(math.log2(11), 2) == 3.46 and round(math.log2(10**6), 2) == 19.93


def test_tempos():
    segundos = 10**18 / 10**9
    assert segundos / (365 * 86_400) > 31
    assert segundos / 1000 / 86_400 > 11


def test_estouro_32_bits():
    baixo, alto = 1_200_000_000, 1_500_000_000
    assert volta(baixo + alto, 32) == -1_594_967_296
    assert baixo + (alto - baixo) // 2 == 1_350_000_000


def test_exercicios():
    assert olhados([2, 5, 8, 13, 21, 34, 55], 5) == [13, 5]
    assert ((1000).bit_length(), (5000).bit_length()) == (10, 13)
    assert max(n for n in range(1, 1000) if n.bit_length() <= 8) == 255
    assert pior(100) == 7 and olhados(list(range(1, 101)), 100)[0] == 50
    assert 2 * (10_000 / 1000) ** 2 == 200
    assert volta(60 + 100, 8) == -96 and 60 + (100 - 60) // 2 == 80
