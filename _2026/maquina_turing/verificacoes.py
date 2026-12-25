"""Refaz as contas dos exemplos e das respostas do artigo."""

import itertools


def rodar(tabela, entrada, max_passos=10_000):
    """Simulador escrito de novo, com a fita em lista, para conferir o do artigo."""
    fita = list(entrada)
    pos, estado, passos = 0, "q0", 0
    while estado not in ("aceita", "rejeita"):
        if passos == max_passos:
            return None
        while pos >= len(fita):
            fita.append("_")
        novo, direcao, estado = tabela[(estado, fita[pos])]
        fita[pos] = novo
        pos = pos + 1 if direcao == "D" else max(pos - 1, 0)
        passos += 1
    return estado, "".join(fita).strip("_"), passos


ZEROS_E_UNS = {
    ("q0", "0"): ("X", "D", "q1"), ("q0", "Y"): ("Y", "D", "q3"),
    ("q0", "_"): ("_", "D", "aceita"), ("q0", "1"): ("1", "D", "rejeita"),
    ("q1", "0"): ("0", "D", "q1"), ("q1", "Y"): ("Y", "D", "q1"),
    ("q1", "1"): ("Y", "E", "q2"), ("q1", "_"): ("_", "D", "rejeita"),
    ("q2", "0"): ("0", "E", "q2"), ("q2", "Y"): ("Y", "E", "q2"),
    ("q2", "X"): ("X", "D", "q0"),
    ("q3", "Y"): ("Y", "D", "q3"), ("q3", "_"): ("_", "D", "aceita"),
    ("q3", "0"): ("0", "D", "rejeita"), ("q3", "1"): ("1", "D", "rejeita"),
}
SOMA = {
    ("q0", "1"): ("1", "D", "q0"), ("q0", "+"): ("1", "D", "q1"),
    ("q1", "1"): ("1", "D", "q1"), ("q1", "_"): ("_", "E", "q2"),
    ("q2", "1"): ("_", "E", "aceita"),
}


def na_linguagem(palavra):
    """0^n 1^n, conferido pela definição: n zeros e depois n uns."""
    n = len(palavra) // 2
    return palavra == "0" * n + "1" * n


def test_zeros_e_uns_todas_as_palavras_ate_10_simbolos():
    for tamanho in range(11):
        for letras in itertools.product("01", repeat=tamanho):
            palavra = "".join(letras)
            estado, _, _ = rodar(ZEROS_E_UNS, palavra)
            assert (estado == "aceita") == na_linguagem(palavra), palavra


def test_passos_do_texto_e_do_exercicio_2():
    assert [rodar(ZEROS_E_UNS, "0" * n + "1" * n)[2] for n in (1, 2, 3, 4)] == [5, 13, 25, 41]
    assert rodar(ZEROS_E_UNS, "0011") == ("aceita", "XXYY", 13)
    assert rodar(ZEROS_E_UNS, "001") == ("rejeita", "XXY", 8)
    assert rodar(ZEROS_E_UNS, "01") == ("aceita", "XY", 5)
    for n in range(0, 40):
        assert rodar(ZEROS_E_UNS, "0" * n + "1" * n)[2] == 2 * n * n + 2 * n + 1
    assert rodar(ZEROS_E_UNS, "00001111") == ("aceita", "XXXXYYYY", 41)


def test_soma_em_unario():
    for a, b in itertools.product(range(8), repeat=2):
        estado, fita, _ = rodar(SOMA, "1" * a + "+" + "1" * b)
        assert estado == "aceita" and fita == "1" * (a + b)
    assert rodar(SOMA, "11+111") == ("aceita", "11111", 8)
    assert rodar(SOMA, "1+1") == ("aceita", "11", 5)


def carregar(descricao):
    tabela = {}
    for linha in descricao.strip().splitlines():
        q, s, novo, direcao, proximo = linha.split()
        tabela[(q, s)] = (novo, direcao, proximo)
    return tabela


def test_maquina_universal_do_texto():
    texto = """
    q0 1 1 D q0
    q0 + 1 D q1
    q1 1 1 D q1
    q1 _ _ E q2
    q2 1 _ E aceita
    """
    assert carregar(texto) == SOMA
    assert rodar(carregar(texto), "111+1") == ("aceita", "1111", 7)


def test_exercicio_3_mais_um():
    mais_um = {("q0", "1"): ("1", "D", "q0"), ("q0", "_"): ("1", "D", "aceita")}
    assert rodar(mais_um, "111") == ("aceita", "1111", 4)


def test_exercicio_5_laco():
    laco = {("q0", "_"): ("_", "D", "q0")}
    assert rodar(laco, "", max_passos=100) is None
    assert rodar(laco, "", max_passos=1_000_000) is None


def test_exercicio_4_automato_sempre_para():
    """Um autômato finito gasta um passo por símbolo: n passos para n símbolos."""
    delta = {("a", "0"): "b", ("a", "1"): "a", ("b", "0"): "a", ("b", "1"): "b"}
    for tamanho in range(8):
        for letras in itertools.product("01", repeat=tamanho):
            estado, passos = "a", 0
            for simbolo in letras:
                estado, passos = delta[(estado, simbolo)], passos + 1
            assert passos == tamanho


def eh_primo(n):
    return n > 1 and all(n % d for d in range(2, int(n**0.5) + 1))


def busca_goldbach(limite):
    """O programa do texto, com um teto para poder rodar: devolve o contraexemplo ou None."""
    n = 4
    while n <= limite:
        if not any(eh_primo(p) and eh_primo(n - p) for p in range(2, n // 2 + 1)):
            return n
        n += 2
    return None


def test_goldbach_sem_contraexemplo_ate_10_mil():
    assert busca_goldbach(10_000) is None


def test_diagonal_derrota_qualquer_verificador():
    """Para cada candidato a 'para', o programa contrário faz o oposto do que ele prevê."""
    candidatos = [
        lambda p, x: True,
        lambda p, x: False,
        lambda p, x: "while True" not in repr(p),
        lambda p, x: p is x,
    ]
    for para in candidatos:

        def contrario(p, para=para):
            """Devolve o que o programa faria: 'trava' se a previsão é que p(p) para."""
            return "trava" if para(p, p) else "para"

        previsao = para(contrario, contrario)
        real = contrario(contrario) == "para"
        assert previsao != real
