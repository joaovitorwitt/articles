"""Refaz as contas dos exemplos e das respostas do artigo."""


def nor(a, b):
    return 1 - (a | b)


def passo(s, r, q, nq):
    return nor(r, nq), nor(s, q)


def estabilizar(s, r, q, nq):
    for _ in range(8):
        novo = passo(s, r, q, nq)
        if novo == (q, nq):
            return novo
        q, nq = novo
    return None


def latch_d(e, d, q, nq):
    return estabilizar(d & e, (1 - d) & e, q, nq)


def flip_flop(clk, d, estado):
    mestre = latch_d(1 - clk, d, *estado[0])
    escravo = latch_d(clk, mestre[0], *estado[1])
    return mestre, escravo


def mais_um(bits):
    vai_um, saida = 1, []
    for b in bits:
        saida.append(b ^ vai_um)
        vai_um = b & vai_um
    return saida


def ciclo(estados):
    for clk in (0, 1, 1):
        d = mais_um([e[1][0] for e in estados])
        estados = [flip_flop(clk, x, e) for x, e in zip(d, estados)]
    return estados


def valor(estados):
    return sum(e[1][0] << i for i, e in enumerate(estados))


def sr(pares, q=0):
    saida, nq = [], 1 - q
    for s, r in pares:
        q, nq = estabilizar(s, r, q, nq)
        saida.append(q)
    return saida


def test_tabela_sr():
    # tabela do artigo, para os dois estados anteriores
    for q in (0, 1):
        assert estabilizar(0, 0, q, 1 - q) == (q, 1 - q)
        assert estabilizar(0, 1, q, 1 - q) == (0, 1)
        assert estabilizar(1, 0, q, 1 - q) == (1, 0)
        assert estabilizar(1, 1, q, 1 - q) == (0, 0)


def test_estado_proibido():
    assert estabilizar(0, 0, 0, 0) is None
    assert estabilizar(0, 0, 1, 1) is None


def test_tabela_latch_d():
    for q in (0, 1):
        for d in (0, 1):
            assert latch_d(0, d, q, 1 - q) == (q, 1 - q)
            assert latch_d(1, d, q, 1 - q) == (d, 1 - d)


def test_latch_d_no_laco_vira_sempre():
    q, nq, saidas = 0, 1, []
    for _ in range(4):
        q, nq = latch_d(1, nq, q, nq)
        saidas.append(q)
    assert saidas == [1, 0, 1, 0]


def test_flip_flop_so_olha_a_borda():
    estado, saidas = ((0, 1), (0, 1)), []
    for clk, d in [(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (0, 0), (1, 0), (0, 1), (0, 1), (1, 1)]:
        estado = flip_flop(clk, d, estado)
        saidas.append(estado[1][0])
    assert saidas == [0, 0, 1, 1, 1, 1, 0, 0, 0, 1]


def test_contador():
    estados, valores = [((0, 1), (0, 1))] * 4, []
    for _ in range(18):
        estados = ciclo(estados)
        valores.append(valor(estados))
    assert valores == list(range(1, 16)) + [0, 1, 2]


def test_exercicio_1():
    assert sr([(1, 0), (0, 0), (0, 1), (0, 0), (1, 0)]) == [1, 1, 0, 0, 1]


def test_exercicio_2():
    q, nq, saidas = 0, 1, []
    for e, d in [(1, 1), (0, 0), (1, 0), (0, 1), (1, 1)]:
        q, nq = latch_d(e, d, q, nq)
        saidas.append(q)
    assert saidas == [1, 1, 0, 0, 1]


def test_exercicio_3():
    # clock: baixo com D = 1, sobe; D cai a 0 com o clock em 1; baixo com D = 0; ...
    estado, apos_borda, entre = ((0, 1), (0, 1)), [], []
    fases = [
        [(0, 1), (1, 1), (1, 0), (0, 0)],   # primeira borda, D = 1, depois muda
        [(0, 1), (1, 1), (0, 1)],           # segunda borda, D = 1
        [(0, 0), (1, 0), (0, 0)],           # terceira borda, D = 0
    ]
    for fase in fases:
        for i, (clk, d) in enumerate(fase):
            estado = flip_flop(clk, d, estado)
            if i == 1:
                apos_borda.append(estado[1][0])
            elif i > 1:
                entre.append(estado[1][0])
    assert apos_borda == [1, 1, 0]
    assert entre == [1, 1, 1, 0]  # só muda nas bordas


def test_exercicio_4():
    estados = [((b, 1 - b), (b, 1 - b)) for b in (1, 1, 0, 1)]  # (1011) com o bit 0 primeiro
    assert valor(estados) == 0b1011 == 11
    for _ in range(6):
        estados = ciclo(estados)
    assert valor(estados) == (11 + 6) % 16 == 1
    assert 2**8 == 256
    assert (0 + 256) % 2**8 == 0 and all(n % 2**8 != 0 for n in range(1, 256))


def test_exercicio_5():
    n = 0
    while 2**n - 1 < 1000:
        n += 1
    assert n == 10 and 2**9 - 1 < 1000 <= 2**10 - 1
