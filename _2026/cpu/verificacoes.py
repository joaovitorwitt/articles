"""Refaz as contas dos exemplos e das respostas do artigo.

O montador e o simulador são escritos aqui do zero, a partir das tabelas de campos do ARM, e os
resultados são comparados com os exemplos do livro de Harris e Harris e com o que o artigo diz.
"""

CONDICOES = {"EQ": 0b0000, "NE": 0b0001, "LT": 0b1011, "AL": 0b1110}
OPERACOES = {"AND": 0b0000, "SUB": 0b0010, "ADD": 0b0100, "CMP": 0b1010, "MOV": 0b1101}


def campos(*pares):
    """Junta (valor, largura) da esquerda para a direita num número só."""
    palavra = 0
    for valor, largura in pares:
        assert 0 <= valor < 1 << largura
        palavra = (palavra << largura) | valor
    return palavra


def dados(op, rd, rn, src2, imediato, s=0, cond="AL"):
    return campos((CONDICOES[cond], 4), (0b00, 2), (imediato, 1), (OPERACOES[op], 4), (s, 1),
                  (rn, 4), (rd, 4), (src2, 12))


def memoria(carga, rd, rn, desloc):
    # I=0 (imediato), P=1, U=1 (soma), B=0, W=0, L
    return campos((CONDICOES["AL"], 4), (0b01, 2), (0b011000 | carga, 6), (rn, 4), (rd, 4),
                  (desloc, 12))


def desvio(cond, endereco, destino):
    # o deslocamento conta em instruções a partir de endereço + 8
    desloc = (destino - (endereco + 8)) // 4
    assert (destino - (endereco + 8)) % 4 == 0
    return campos((CONDICOES[cond], 4), (0b10, 2), (0b10, 2), (desloc % (1 << 24), 24))


PROGRAMA = [
    dados("MOV", 2, 0, 64, 1),
    memoria(1, 1, 2, 0),
    dados("MOV", 0, 0, 0, 1),
    dados("ADD", 0, 0, 1, 0),
    dados("SUB", 1, 1, 1, 1),
    dados("CMP", 0, 1, 0, 1, s=1),
    desvio("NE", 0x18, 0x0C),
    memoria(0, 0, 2, 4),
    desvio("AL", 0x20, 0x20),
]


def decodificar(palavra):
    """Devolve o texto em assembly de uma instrução de dados, de memória ou de desvio."""
    bits = f"{palavra:032b}"
    cond, op = int(bits[0:4], 2), int(bits[4:6], 2)
    nome_cond = {v: k for k, v in CONDICOES.items()}[cond]
    sufixo = "" if nome_cond == "AL" else nome_cond
    if op == 0b00:
        imediato, cmd = int(bits[6]), int(bits[7:11], 2)
        rn, rd, src2 = int(bits[12:16], 2), int(bits[16:20], 2), int(bits[20:], 2)
        nome = {v: k for k, v in OPERACOES.items()}[cmd]
        ultimo = f"#{src2}" if imediato else f"R{src2}"
        if nome == "MOV":
            return f"MOV{sufixo} R{rd}, {ultimo}"
        if nome == "CMP":
            return f"CMP{sufixo} R{rn}, {ultimo}"
        return f"{nome}{sufixo} R{rd}, R{rn}, {ultimo}"
    raise ValueError("formato fora do escopo da verificação")


def executar(mem):
    r, pc, z, n = [0] * 16, 0, False, 0
    while True:
        palavra = mem[pc // 4]
        cond = palavra >> 28
        vale = cond == 0b1110 or (cond == 0b0001 and not z) or (cond == 0b0000 and z)
        proximo = pc + 4
        if vale:
            op = (palavra >> 26) & 3
            rn, rd = (palavra >> 16) & 15, (palavra >> 12) & 15
            if op == 0:
                cmd = (palavra >> 21) & 15
                b = palavra & 0xFF if (palavra >> 25) & 1 else r[palavra & 15]
                a = r[rn]
                if cmd == OPERACOES["MOV"]:
                    r[rd] = b
                elif cmd == OPERACOES["ADD"]:
                    r[rd] = (a + b) % 2**32
                elif cmd == OPERACOES["SUB"]:
                    r[rd] = (a - b) % 2**32
                elif cmd == OPERACOES["CMP"]:
                    z = (a - b) % 2**32 == 0
                elif cmd == OPERACOES["AND"]:
                    r[rd] = a & b
            elif op == 1:
                endereco = r[rn] + (palavra & 0xFFF)
                if (palavra >> 20) & 1:
                    r[rd] = mem[endereco // 4]
                else:
                    mem[endereco // 4] = r[rd]
            else:
                desloc = palavra & 0xFFFFFF
                if desloc >= 1 << 23:
                    desloc -= 1 << 24
                proximo = pc + 8 + 4 * desloc
        n += 1
        if proximo == pc:
            return r, n
        pc = proximo


def rodar_soma(n):
    mem = [0] * 32
    mem[:len(PROGRAMA)] = PROGRAMA
    mem[16] = n
    r, instrucoes = executar(mem)
    return r, mem[17], instrucoes


def test_exemplos_do_livro():
    # exemplos do capítulo 6 de Harris e Harris, montados a partir dos campos
    assert dados("SUB", 5, 7, 1, 0) == 0xE0475001
    assert dados("MOV", 1, 0, 100, 1) == 0xE3A01064
    assert dados("CMP", 0, 1, 2, 0, s=1) == 0xE1510002
    assert memoria(1, 9, 4, 16) == 0xE5949010
    # BLT com destino 3 instruções além de PC + 8, no endereço 0x80A0 do livro
    assert desvio("LT", 0x80A0, 0x80B4) == 0xBA000003


def test_programa_em_hexadecimal():
    esperado = ["E3A02040", "E5921000", "E3A00000", "E0800001", "E2411001", "E3510000",
                "1AFFFFFB", "E5820004", "EAFFFFFE"]
    assert [f"{p:08X}" for p in PROGRAMA] == esperado


def test_desvios_do_programa():
    # BNE em 0x18 voltando a 0x0C: (0x0C - 0x20) / 4 = -5
    assert (0x0C - (0x18 + 8)) // 4 == -5
    # B em 0x20 para si mesma: (0x20 - 0x28) / 4 = -2
    assert (0x20 - (0x20 + 8)) // 4 == -2


def test_soma_de_1_a_10():
    r, guardado, instrucoes = rodar_soma(10)
    assert r[0] == guardado == sum(range(1, 11)) == 55
    assert r[1] == 0 and r[2] == 64
    assert instrucoes == 45
    assert instrucoes == 3 + 4 * 10 + 2


def test_formula_de_gauss():
    assert 10 * 11 // 2 == 55
    assert 100 * 101 // 2 == 5050


def test_estado_de_cada_volta():
    soma, contador, linhas = 0, 10, []
    while contador:
        soma += contador
        contador -= 1
        linhas.append((soma, contador))
    assert linhas == [(10, 9), (19, 8), (27, 7), (34, 6), (40, 5), (45, 4), (49, 3), (52, 2),
                      (54, 1), (55, 0)]


def test_exercicio_1_decodificar():
    assert decodificar(0xE2832005) == "ADD R2, R3, #5"
    bits = f"{0xE2832005:032b}"
    assert bits == "11100010100000110010000000000101"


def test_exercicio_2_montar():
    palavra = dados("SUB", 6, 2, 0, 0)
    assert palavra == 0xE0426000
    assert decodificar(palavra) == "SUB R6, R2, R0"


def test_exercicio_3_deslocamento():
    desloc = (0x0C - (0x20 + 8)) // 4
    assert desloc == -7
    assert desloc % (1 << 24) == 0xFFFFF9
    assert desvio("AL", 0x20, 0x0C) == 0xEAFFFFF9


def test_exercicio_4_cem():
    r, guardado, instrucoes = rodar_soma(100)
    assert r[0] == guardado == sum(range(1, 101)) == 5050
    assert instrucoes == 405


def test_exercicio_5_zero_e_condicao():
    # a palavra zerada decodifica como AND com condição EQ
    assert decodificar(0) == "ANDEQ R0, R0, R0"
    # com Z desligada ela nem executa; ligada, R0 AND R0 = R0 (nada muda)
    for r0 in (0, 7, 2**32 - 1):
        assert r0 & r0 == r0


def test_instrucao_lida_como_dado():
    mem = [0] * 32
    mem[:len(PROGRAMA)] = PROGRAMA
    mem[1] = memoria(1, 5, 0, 0)  # LDR R5, [R0, #0] no lugar da segunda instrução
    mem[2] = desvio("AL", 0x08, 0x08)  # para a CPU logo depois
    r, _ = executar(mem)
    assert r[5] == PROGRAMA[0] == 0xE3A02040
