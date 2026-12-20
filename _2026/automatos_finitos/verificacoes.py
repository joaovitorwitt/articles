"""Refaz as contas dos exemplos e das respostas do artigo."""


def rodar(palavra, delta, inicial):
    """Devolve os estados visitados, um por símbolo lido."""
    estados, estado = [], inicial
    for simbolo in palavra:
        estado = delta(estado, simbolo)
        estados.append(estado)
    return estados


def resto(m):
    return lambda r, b: (2 * r + int(b)) % m


def catraca(estado, simbolo):
    return "D" if simbolo == "f" else "T"


def paridade(estado, bit):
    return estado if bit == "0" else {"P": "I", "I": "P"}[estado]


def test_catraca():
    assert rodar("fee", catraca, "T") == ["D", "T", "T"]
    assert rodar("effeef", catraca, "T") == ["T", "D", "D", "T", "T", "D"]


def test_paridade():
    assert rodar("1011", paridade, "P") == ["I", "I", "P", "I"]


def test_divisivel_por_tres():
    assert [int("10010"[:i], 2) for i in range(1, 6)] == [1, 2, 4, 9, 18]
    assert rodar("10010", resto(3), 0) == [1, 2, 1, 0, 0]
    assert rodar("11011", resto(3), 0) == [1, 0, 0, 1, 0]
    assert int("11011", 2) == 27 == 3 * 9
    assert int("1101", 2) % 3 != 0
    for n in range(2000):
        assert rodar(f"{n:b}", resto(3), 0)[-1] == n % 3


def test_exercicios():
    assert 5 * 3 == 15
    assert resto(5)(3, "1") == 2


def test_parenteses_ate_dois():
    def passo(q, s):
        if q == "X":
            return q
        novo = q + (1 if s == "(" else -1)
        return novo if 0 <= novo <= 2 else "X"

    def vale(w):
        nivel = 0
        for s in w:
            nivel += 1 if s == "(" else -1
            if not 0 <= nivel <= 2:
                return False
        return nivel == 0

    for tamanho in range(1, 11):
        for n in range(2**tamanho):
            w = f"{n:0{tamanho}b}".replace("0", "(").replace("1", ")")
            assert (rodar(w, passo, 0)[-1] == 0) == vale(w)


def test_casas_decimais_de_um_milhao_de_bits():
    import math

    assert 3.0e5 < 1_000_000 * math.log10(2) < 3.1e5
