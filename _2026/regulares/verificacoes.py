"""Refaz as contas, expressões e exemplos do artigo."""
import datetime
import itertools
import re
import time


def concatena(L, M):
    return {u + v for u in L for v in M}


def estrela(L, tamanho_max):
    """Palavras de L* com até tamanho_max símbolos."""
    todas, nova = {""}, {""}
    while nova:
        nova = {u + v for u in nova for v in L if v} - todas
        nova = {w for w in nova if len(w) <= tamanho_max}
        todas |= nova
    return todas


def test_operacoes():
    L, M = {"0", "11"}, {"1", "00"}
    assert L | M == {"0", "11", "1", "00"}
    assert concatena(L, M) == {"01", "000", "111", "1100"}
    assert concatena(M, L) == {"10", "111", "000", "0011"}
    assert {"", "0", "11", "00", "011", "110", "1111", "000"} <= estrela(L, 4)


def test_exercicios_1_e_2():
    assert concatena({"a", "bb"}, {"c"}) == {"ac", "bbc"}
    assert concatena({"c"}, {"a", "bb"}) == {"ca", "cbb"}
    L = {"a", "b", "cc", "ddd"}
    M = {"x", "yy", "zzz"}
    assert len(concatena(L, M)) == 4 * 3


def palavras(n):
    for k in range(n + 1):
        for t in itertools.product("01", repeat=k):
            yield "".join(t)


def test_tabela_de_expressoes():
    for w in palavras(10):
        assert bool(re.fullmatch(r"(0|1)*1", w)) == w.endswith("1")
        assert bool(re.fullmatch(r"0*10*", w)) == (w.count("1") == 1)
        assert bool(re.fullmatch(r"0*(10*10*)*", w)) == (w.count("1") % 2 == 0)
        assert bool(re.fullmatch(r"1(0|1)*0", w)) == (w.startswith("1") and w.endswith("0") and len(w) >= 2)
        assert bool(re.fullmatch(r"(0|1)*00", w)) == w.endswith("00")
        assert bool(re.fullmatch(r"1*(0|)1*(0|)1*", w)) == (w.count("0") <= 2)


def test_multiplo3():
    p = r"(0|1(01*0)*1)*"
    for n in range(20_000):
        assert bool(re.fullmatch(p, bin(n)[2:])) == (n % 3 == 0)
    assert re.fullmatch(p, "10010") and not re.fullmatch(p, "1101")
    assert 0b10010 == 18 and 0b1101 == 13


def test_autômato_termina_em_1():
    delta = {("A", "0"): "A", ("A", "1"): "B", ("B", "0"): "A", ("B", "1"): "B"}
    for w in palavras(10):
        e = "A"
        for s in w:
            e = delta[e, s]
        assert (e == "B") == w.endswith("1")


def test_abreviacoes():
    for w in palavras(8):
        assert bool(re.fullmatch(r"(01*)+", w)) == bool(re.fullmatch(r"01*(01*)*", w))
        assert bool(re.fullmatch(r"01?", w)) == (w in {"0", "01"})
    assert re.fullmatch(r"ab+c?", "abbc") and re.fullmatch(r"ab+c?", "ab")
    assert not re.fullmatch(r"ab+c?", "ac")
    assert re.fullmatch(r"abb*(c|)", "abbc") and re.fullmatch(r"abb*(c|)", "ab")


def test_email_e_data():
    email = r"[^@\s]+@[^@\s]+\.[^@\s]+"
    assert [bool(re.fullmatch(email, s)) for s in ("ana@site.com.br", "ana@site", "ana@@site.com")] == [True, False, False]
    data = r"[0-9]{2}/[0-9]{2}/[0-9]{4}"
    assert re.fullmatch(data, "25/01/2027") and re.fullmatch(data, "31/02/2027")
    try:
        datetime.date(2027, 2, 31)
    except ValueError:
        pass
    else:
        raise AssertionError


def test_telefone():
    tel = r"[0-9]{3}-[0-9]{4}"
    assert re.fullmatch(tel, "555-0123") and not re.fullmatch(tel, "5550-123")


def test_alfabeto():
    assert re.fullmatch(r"(0|1)*", "1011") and not re.fullmatch(r"(0|1)*", "102")


def test_backtracking_cresce():
    tempos = []
    for n in (16, 22):
        p = re.compile("a?" * n + "a" * n)
        t = time.perf_counter()
        assert p.fullmatch("a" * n)
        tempos.append(time.perf_counter() - t)
    assert tempos[1] > 8 * tempos[0]


def test_zero_n_um_n():
    def na_linguagem(w):
        n = len(w) // 2
        return w == "0" * n + "1" * n
    assert [w for w in ("", "01", "0011", "000111") if na_linguagem(w)] == ["", "01", "0011", "000111"]
    assert not any(na_linguagem(w) for w in ("0", "011", "0101"))


def test_binario_sem_zero_a_esquerda():
    p = r"(0|1[01]*)"
    assert re.fullmatch(p, "1011") and not re.fullmatch(p, "0110")
    for n in range(2000):
        assert re.fullmatch(p, bin(n)[2:])
