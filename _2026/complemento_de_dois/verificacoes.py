"""Refaz as contas dos exemplos e das respostas do artigo."""


def bits(v, n=4):
    return format(v % 2**n, f"0{n}b")


def sinal(s):
    return int(s, 2) - (2 ** len(s) if s[0] == "1" else 0)


def inverte(s):
    return "".join("1" if c == "0" else "0" for c in s)


def nove(v):
    return 9999 - v


def test_pascalina():
    assert nove(2015) == 7984
    assert nove(2015) + 373 == 8357
    assert nove(nove(2015) + 373) == 2015 - 373 == 1642


def test_restos():
    assert [divmod(v, 16) for v in (16, 19, -1)] == [(1, 0), (1, 3), (-1, 15)]


def test_sinal_e_magnitude():
    soma = bits(0b1010 + 0b0001)
    assert soma == "1011" and -int(soma[1:], 2) == -3


def test_opostos():
    assert [bits(-x) for x in (1, 3, 5)] == ["1111", "1101", "1011"]
    for x in range(16):
        assert bits(int(inverte(bits(x)), 2) + 1) == bits(-x)
    assert bits(-(-8)) == "1000"


def test_leitura_e_intervalo():
    assert sinal("1101") == -3 == -8 + 4 + 1
    for n in (8, 16, 32):
        assert sinal("1" + "0" * (n - 1)) == -(2 ** (n - 1))
        assert sinal("0" + "1" * (n - 1)) == 2 ** (n - 1) - 1


def test_somas():
    for a, b, esperado in ((-3, 5, 2), (-2, -3, -5), (7, 1, -8), (-7, -3, 6)):
        assert sinal(bits(a % 16 + b % 16)) == esperado
    assert bits(0b0101 + int(inverte("0111"), 2) + 1) == bits(5 - 7) == "1110"


def test_estouro_na_subtracao():
    for a in range(-8, 8):
        for b in range(-8, 8):
            x, y = bits(a), inverte(bits(b))
            r = bits(int(x, 2) + int(y, 2) + 1)
            assert (x[0] == y[0] != r[0]) == (not -8 <= a - b <= 7)


def test_exercicios():
    assert bits(-6) == "1010" and bits(-20, 8) == "11101100" and -20 % 256 == 236
    assert int("11110000", 2) == 240 and sinal("11110000") == -16
    assert bits(3 + int(inverte(bits(6)), 2) + 1) == "1101" and sinal("1101") == -3
    estoura = [not -8 <= a + b <= 7 for a, b in ((5, 4), (-4, -4), (6, -7))]
    assert estoura == [True, False, False] and sinal(bits(9)) == -7
    assert bits(int(inverte(bits(-128, 8)), 2) + 1, 8) == "10000000"
    assert ~10 == -11 and -10 & 0xFF == 246
