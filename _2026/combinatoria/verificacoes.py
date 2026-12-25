"""Refaz as contas dos exemplos e das respostas do artigo de análise combinatória."""

from itertools import combinations, permutations, product
from math import comb, factorial, perm


def test_senhas():
    assert len(list(product(range(10), repeat=4))) == 10**4
    assert 26**3 * 10**4 == 175_760_000
    assert 94**8 == 6_095_689_385_410_816
    dias = 94**8 / 10**9 / 86400
    assert round(dias, 1) == 70.6
    assert round(94**8 / 10**9 / 86400 / 365) == 0  # menos de um ano
    assert 10**4 / 10**9 * 1e6 == 10  # microssegundos


def test_jantar_e_arvore():
    assert len(list(product("BP", "123"))) == 6
    assert 2 * 3 * 2 == 12


def test_senhas_com_7_contagem_direta():
    comeca = {s for s in product(range(10), repeat=3) if s[0] == 7}
    termina = {s for s in product(range(10), repeat=3) if s[2] == 7}
    assert len(comeca) == len(termina) == 100
    assert len(comeca | termina) == 190
    assert (7, 0, 7) in comeca & termina
    nao_comeca = [s for s in termina if s[0] != 7]
    assert len(nao_comeca) == 90


def test_fatorial():
    assert factorial(5) == 120 == len(list(permutations(range(5))))
    assert factorial(10) == 3_628_800
    assert factorial(15) == 1_307_674_368_000
    assert factorial(20) == 2_432_902_008_176_640_000
    assert round(factorial(20) / 10**9 / 86400 / 365) == 77
    assert factorial(0) == 1
    # n! = n * (n-1)! e a lista vazia e a unica ordem de zero objetos
    assert all(factorial(n) == n * factorial(n - 1) for n in range(1, 30))
    assert len(list(permutations([]))) == 1


def test_arranjo_e_combinacao():
    assert perm(10, 3) == 720 == 10 * 9 * 8 == len(list(permutations(range(10), 3)))
    assert comb(10, 3) == 120 == len(list(combinations(range(10), 3)))
    assert perm(10, 3) // factorial(3) == 120
    assert comb(60, 6) == 50_063_860
    assert comb(10, 3) == comb(10, 7)
    for n in range(0, 15):
        assert comb(n, 0) == comb(n, n) == 1
        assert perm(n, n) == factorial(n)
        for k in range(n + 1):
            assert comb(n, k) * factorial(k) == perm(n, k)
            assert comb(n, k) == factorial(n) // (factorial(k) * factorial(n - k))


def test_stifel_e_soma_das_linhas():
    for n in range(1, 20):
        for k in range(1, n):
            assert comb(n, k) == comb(n - 1, k - 1) + comb(n - 1, k)
    for n in range(0, 20):
        assert sum(comb(n, k) for k in range(n + 1)) == 2**n
    assert [sum(comb(n, k) for k in range(n + 1)) for n in range(5)] == [1, 2, 4, 8, 16]
    assert [comb(6, k) for k in range(7)] == [1, 6, 15, 20, 15, 6, 1]


def test_subconjuntos_e_bits():
    n = 4
    por_bits = list(product((0, 1), repeat=n))
    assert len(por_bits) == 2**n
    assert [sum(1 for b in por_bits if sum(b) == k) for k in range(n + 1)] == [1, 4, 6, 4, 1]


def test_binomio():
    # (a+b)^4 por multiplicacao direta de polinomios (listas de coeficientes em b)
    p = [1]
    for _ in range(4):
        novo = [0] * (len(p) + 1)
        for i, c in enumerate(p):
            novo[i] += c  # escolhe a
            novo[i + 1] += c  # escolhe b
        p = novo
    assert p == [comb(4, k) for k in range(5)] == [1, 4, 6, 4, 1]
    p = [1, 0, 0, 0, 0, 0]
    # (x+3)^5, coeficiente de x^2
    poli = [1]  # coeficientes em potencias crescentes de x
    for _ in range(5):
        novo = [0] * (len(poli) + 1)
        for i, c in enumerate(poli):
            novo[i] += 3 * c
            novo[i + 1] += c
        poli = novo
    assert poli[2] == 270 == comb(5, 2) * 3**3


def test_exercicios():
    assert 4 * 5 * 3 == 60
    # 2: numeros de 3 algarismos distintos
    n2 = [n for n in range(100, 1000) if len(set(str(n))) == 3]
    assert len(n2) == 648 == 9 * 9 * 8
    # 3: numeros de 2 algarismos com algum 5
    n3 = [n for n in range(10, 100) if "5" in str(n)]
    assert len(n3) == 18 == 10 + 8
    # 4: presidente, vice e tesoureiro entre 12; comissao de 3
    assert perm(12, 3) == 1320 and comb(12, 3) == 220 == 1320 // 6
    # 5: jogos de ida entre 8 times e a soma 1 + ... + (n-1)
    assert comb(8, 2) == 28 == len(list(combinations(range(8), 2)))
    assert all(comb(n, 2) == sum(range(1, n)) == n * (n - 1) // 2 for n in range(2, 30))
    # 6: pizzas com 6 ingredientes
    assert 2**6 == 64 and comb(6, 2) == 15


def test_quadro_programadores():
    assert (factorial(5), perm(10, 3), comb(10, 3)) == (120, 720, 120)
    assert list(combinations("ABCD", 2)) == [("A", "B"), ("A", "C"), ("A", "D"), ("B", "C"), ("B", "D"), ("C", "D")]
    assert len(list(permutations("ABCD", 2))) == 12
