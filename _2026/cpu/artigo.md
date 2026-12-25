---
titulo: "O que uma CPU faz quando você escreve a = b + c? Instruções e o ciclo de busca"
slug: o-que-uma-cpu-faz-quando-voce-escreve-a-b-c-instrucoes-e-o-ciclo-de-busca
descricao: "Uma CPU só sabe buscar uma instrução, decodificar e executar, de novo e de novo. Montamos uma em Python e rodamos um programa em ARM que soma de 1 a 10."
serie: computacao
ordem: 10
tags: [ciência da computação]
requisitos: [existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma, como-o-computador-guarda-os-negativos, como-duas-portas-conseguem-lembrar-de-um-bit-latch-e-flip-flop]
data: "2027-02-22"
status: pronto
---

Você escreve `a = b + c` numa linha. O que acontece lá dentro?

Até aqui, montamos as peças. Um [somador](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma) feito de portas lógicas, que depois aprendeu a [subtrair](/articles/como-o-computador-guarda-os-negativos). E um [registrador](/articles/como-duas-portas-conseguem-lembrar-de-um-bit-latch-e-flip-flop), feito de flip-flops, que guarda um número e troca de valor a cada pulso do clock.

Mas nada disso é um computador. O somador soma o que chega nele, sempre, e o registrador guarda o que mandarem. Nenhuma das duas peças decide **o que fazer em seguida**. Um computador só sabe somar, comparar e mover bits, e mesmo assim roda jogos e navegadores. A diferença está em quem escolhe qual conta fazer, e com quais números.

Neste artigo vamos juntar as peças num processador mínimo. Vamos ver o que é uma instrução, como ela é guardada, e o laço de três passos que a CPU repete milhões ou bilhões de vezes por segundo. No fim, uma CPU de brinquedo escrita em Python vai executar um programa de verdade, em linguagem de máquina do ARM, que soma os números de $1$ a $10$.

Então pegue papel e caneta, e vamos lá.

## O programa vai para a memória

Os primeiros computadores eletrônicos tinham um problema: montar o programa dava trabalho. O Computer History Museum conta que esse processo trabalhoso ficou evidente já na construção do ENIAC. Um circuito feito só para um programa obriga a reconfigurar ou religar o hardware para trocá-lo.

A saída é tratar o programa como mais um dado: uma lista de números guardada na memória, ao lado dos números com que ele trabalha. Trocar de programa passa a ser **escrever outra lista na memória**, sem mexer em fio nenhum. É a ideia do **programa armazenado**.

Quem teve a ideia? Segundo o museu, ninguém sabe. Um dos primeiros textos que a descrevem é o *First Draft of a Report on the EDVAC*, de John von Neumann, datado de 30 de junho de 1945. Nele, as instruções de um problema complicado são um material que a máquina precisa guardar, e o autor acha tentador tratar a memória inteira como um único órgão, com as partes o mais intercambiáveis possível para as várias funções.

O Baby, de Manchester, foi o primeiro computador a executar um programa a partir da memória, segundo o Computer History Museum. Em 21 de junho de 1948, ele rodou o primeiro programa dele, escrito por Tom Kilburn: 17 instruções que achavam o maior fator de um número. São poucas instruções, mas o ciclo é o mesmo que o seu computador repete, só que milhões ou bilhões de vezes por segundo.

## As peças de uma CPU

A **CPU** (*central processing unit*, unidade central de processamento), ou simplesmente processador, é o circuito que executa as instruções. Para o nosso processador mínimo, bastam cinco peças, ligadas como na figura: a memória, os registradores, o contador de programa, a ULA e o controle.

![A memória, com instruções e dados, ligada à CPU. Dentro da CPU, o PC manda o endereço para a memória, a instrução volta ao controle, o controle manda ordens à ULA, e a ULA troca dados com os registradores, que trocam dados com a memória.](imagens/cpu.svg)

A **memória** é uma fila de caixas numeradas. Cada caixa guarda uma **palavra**, aqui um número de $32$ bits, e o número da caixa é o **endereço**. Como a memória é feita por dentro fica para outro dia: para nós, ela é a fila de caixas, e guarda instruções e dados do mesmo jeito, como números binários.

Os **registradores** são as memórias de trabalho da CPU, os do [artigo anterior](/articles/como-duas-portas-conseguem-lembrar-de-um-bit-latch-e-flip-flop): grupos de flip-flops que mudam todos no mesmo pulso. O ARM tem $16$ registradores de $32$ bits, chamados $R0$ a $R15$. O $R15$ é especial: é o contador de programa, a peça seguinte, que a figura desenha à parte.

O **contador de programa** (em inglês, *program counter*, **PC**) é o registrador que guarda o endereço da instrução que vem a seguir. É ele que diz à CPU onde está no programa, e é a única coisa que a faz seguir uma sequência.

Por fim, a **ULA**, a unidade lógica e aritmética (em inglês, ALU). É o somador de que falamos, com um pouco mais de lógica. No [artigo dos negativos](/articles/como-o-computador-guarda-os-negativos) vimos que $a - b = a + \neg b + 1$: para subtrair, basta inverter os bits do segundo número e somar com o vai um inicial em $1$. A ULA do livro de Harris e Harris tem exatamente isso, um somador com inversores na entrada $B$, e portas AND e OR para as operações lógicas. Ela também avisa quando o resultado deu zero, e vamos precisar disso daqui a pouco.

Falta o **controle**, o circuito que lê a instrução e decide quais fios ligar: qual registrador vai para a ULA, se a ULA soma ou subtrai, onde guardar o resultado. No processador mais simples, é um circuito combinacional, feito das mesmas portas do artigo sobre portas lógicas. A palavra técnica para o arranjo de tudo isso (registradores, ULA, memórias e controle) é **microarquitetura**. Já a lista das instruções que a máquina entende, junto com os registradores, é a **arquitetura**. Muitas microarquiteturas diferentes podem rodar o mesmo programa, desde que cumpram a mesma arquitetura.

## Uma instrução é um número

O que a CPU entende? Cada processador tem seu conjunto de instruções. O nosso será um pedaço do **ARM**, e todo o código deste artigo segue as regras do livro *Digital Design and Computer Architecture: ARM Edition*, de Sarah Harris e David Harris. O livro usa, no processador do capítulo 7, só `ADD`, `SUB`, `AND`, `ORR`, `LDR`, `STR` e `B`, e diz que bastam para escrever muitos programas interessantes. Nós trocamos as duas lógicas por `MOV` e `CMP`, para poder fazer um laço. São sete instruções:

| instrução | o que faz |
|---|---|
| `MOV Rd, #n` | coloca o número $n$ no registrador $Rd$ |
| `ADD Rd, Rn, Rm` | $Rd = Rn + Rm$ |
| `SUB Rd, Rn, #n` | $Rd = Rn - n$ |
| `CMP Rn, #n` | subtrai $n$ de $Rn$, joga o resultado fora e guarda só se deu zero, na flag $Z$ |
| `LDR Rd, [Rn, #k]` | lê a palavra no endereço $Rn + k$ e guarda em $Rd$ |
| `STR Rd, [Rn, #k]` | escreve $Rd$ na palavra do endereço $Rn + k$ |
| `B destino` | pula para outra instrução |

Aqui, $Rd$ é o registrador de destino, $Rn$ o do primeiro **operando** (o dado que a instrução usa) e $Rm$ o do último, quando ele é um registrador. Uma **flag** é um bit de estado da CPU, que guarda um fato sobre o último resultado: a flag $Z$ vale $1$ quando o resultado deu zero. Os nomes das instruções vêm do inglês: *move*, *add*, *subtract*, *compare*, *load register*, *store register*, *branch*. `ADD` e `SUB` aceitam um registrador ou um número como último operando, e usamos as duas formas. O texto de cada instrução, escrito assim, é a **linguagem de montagem** (*assembly*): são as instruções com nomes que uma pessoa lê. Um programa chamado montador (*assembler*) as traduz para números.

Volte à linha do começo, `a = b + c`. Num processador assim, suponha que o registrador $R4$ guarde o endereço onde estão $b$, depois $c$, depois $a$, uma palavra após a outra. A linha vira quatro instruções:

```text
LDR R1, [R4, #0]    ; R1 = b
LDR R2, [R4, #4]    ; R2 = c
ADD R3, R1, R2      ; R3 = b + c
STR R3, [R4, #8]    ; a = R3
```

Primeiro as variáveis vão da memória para os registradores. Depois a ULA soma. Por último o resultado volta para a memória. Quem faz essa tradução, de uma linguagem como Python ou C para linguagem de montagem, é o compilador, e depois o montador a transforma em números; o livro de Harris e Harris descreve os passos, do compilador ao carregador. A CPU só enxerga o último passo.

Repare que os endereços andam de $4$ em $4$: $0$, $4$, $8$. A memória do ARM é endereçada por **byte**, e cada palavra tem $4$ bytes. A primeira palavra fica no endereço $0$, a segunda no $4$, e assim por diante.

## O código de máquina

A instrução que a CPU lê é um número de $32$ bits. O ARM divide esses bits em campos, e o primeiro passo para decodificar é olhar um deles, o $op$. A instrução de dados (`MOV`, `ADD`, `SUB`, `CMP`) tem este desenho:

| campo | bits | o que diz |
|:-:|:-:|---|
| $cond$ | $31$ a $28$ | quando executar: $1110$ é "sempre" |
| $op$ | $27$ e $26$ | o formato: $00$ dados, $01$ memória, $10$ desvio |
| $I$ | $25$ | $1$ se o último operando é um número, $0$ se é um registrador |
| $cmd$ | $24$ a $21$ | qual operação: $0100$ é `ADD`, $0010$ é `SUB`, $1010$ é `CMP`, $1101$ é `MOV` |
| $S$ | $20$ | $1$ se a instrução muda as flags (só no `CMP`, aqui) |
| $R_n$ | $19$ a $16$ | o primeiro operando (o $Rn$ de antes) |
| $R_d$ | $15$ a $12$ | o destino (o $Rd$) |
| $Src2$ | $11$ a $0$ | o segundo operando: um registrador ou um número de $8$ bits |

Vamos montar `ADD R0, R0, R1`. O $cond$ é $1110$ e o $op$ é $00$. O último operando é um registrador, então $I = 0$. O $cmd$ de `ADD` é $0100$ e $S = 0$. O $R_n$ é $0000$ e o $R_d$ também. Nos $12$ bits do $Src2$, o registrador $R1$ aparece nos quatro últimos, e o resto é zero:

$$\underbrace{1110}_{cond}\ \underbrace{00}_{op}\ \underbrace{0}_{I}\ \underbrace{0100}_{cmd}\ \underbrace{0}_{S}\ \underbrace{0000}_{R_n}\ \underbrace{0000}_{R_d}\ \underbrace{0000\,0000\,0001}_{Src2}$$

Agrupando de quatro em quatro, como no [artigo de bases](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), os $32$ bits são $1110\ 0000\ 1000\ 0000\ 0000\ 0000\ 0000\ 0001$, ou seja, `0xE0800001` em hexadecimal. É esse número que fica guardado na memória. O livro traz outro exemplo, o do `SUB R5, R7, R1`, que dá `0xE0475001`: os mesmos campos, com $cmd = 0010$, $R_n = 7$, $R_d = 5$ e $R_m = 1$.

As outras duas famílias usam o mesmo esqueleto, com os campos em outros lugares. A de **memória** ($op = 01$) tem os bits $L$ (carga ou escrita) e outros que escolhem como o deslocamento é somado. Para `LDR` com $L = 1$ e para `STR` com $L = 0$, o endereço é $R_n$ mais um deslocamento de $12$ bits, e o $R_d$ é o registrador lido ou escrito. A de **desvio** ($op = 10$) é a mais curta: depois do $cond$ e dos bits que dizem que é um desvio, vêm $24$ bits com o tamanho do salto, que veremos na hora de fazer um laço.

Para não montar os bits à mão, vamos escrever funções que fazem isso. Elas só juntam os campos, deslocando cada um para sua posição com `<<`, como no artigo de portas lógicas:

```python
>>> SEMPRE, DIF = 0b1110, 0b0001
>>> MOV, ADD, SUB, CMP = 0b1101, 0b0100, 0b0010, 0b1010
>>> LDR, STR = 1, 0
>>> def dados(cmd, rd, rn, src2, imediato, s=0):
...     return SEMPRE << 28 | imediato << 25 | cmd << 21 | s << 20 | rn << 16 | rd << 12 | src2
>>> def memoria(l, rd, rn, desloc):
...     return SEMPRE << 28 | 0b01 << 26 | (0b011000 | l) << 20 | rn << 16 | rd << 12 | desloc
>>> def desvio(cond, desloc):
...     return cond << 28 | 0b1010 << 24 | desloc & 0xFFFFFF
>>> hex(dados(ADD, 0, 0, 1, imediato=0))
'0xe0800001'
>>> hex(dados(SUB, 5, 7, 1, imediato=0))
'0xe0475001'
```

As duas contas dão os números que fizemos à mão. Em `desvio`, o `& 0xFFFFFF` guarda só os $24$ bits de baixo: é a mesma ideia de largura fixa do artigo sobre complemento de dois, e é assim que um deslocamento negativo cabe nos $24$ bits.

## O ciclo de busca

Agora a CPU. O que ela faz é repetir três passos, um depois do outro, para sempre.

1. **Busca** (*fetch*): lê da memória a palavra no endereço que está no PC e soma $4$ ao PC, para apontar para a instrução seguinte.
2. **Decodificação**: olha os campos da instrução e descobre qual é a operação e quais são os operandos.
3. **Execução**: faz a operação (a ULA calcula, a memória é lida ou escrita, o PC é trocado) e guarda o resultado.

Em seguida, volta ao passo 1. Isso é tudo. O que um programa faz depende só de quais números estão na memória.

No livro, a descrição é a mesma: o processador busca as instruções na memória em sequência, as instruções são decodificadas e executadas pelo circuito digital, e o endereço da instrução atual fica no registrador chamado PC, que no ARM é o $R15$.

Vamos escrever o ciclo. A memória é uma lista de palavras, e a palavra de endereço $e$ fica na posição `e // 4`. A CPU é um dicionário com o PC, os registradores e a flag $Z$, que diz se a última comparação deu zero:

```python
>>> MASCARA = 0xFFFFFFFF
>>> def passo(mem, cpu):
...     pc, r = cpu["pc"], cpu["r"]
...     instr = mem[pc // 4]                             # busca
...     cpu["pc"] = pc + 4
...     cond, op = instr >> 28, (instr >> 26) & 0b11     # decodificação
...     executa = cond == SEMPRE or (cond == DIF and not cpu["z"])
...     if not executa:
...         return
...     if op == 0b00:                                   # dados
...         cmd, rn, rd = (instr >> 21) & 0xF, (instr >> 16) & 0xF, (instr >> 12) & 0xF
...         src2 = instr & 0xFF if (instr >> 25) & 1 else r[instr & 0xF]
...         if cmd == MOV:
...             r[rd] = src2
...         elif cmd == ADD:
...             r[rd] = (r[rn] + src2) & MASCARA
...         elif cmd == SUB:
...             r[rd] = (r[rn] - src2) & MASCARA
...         elif cmd == CMP:
...             cpu["z"] = (r[rn] - src2) & MASCARA == 0
...     elif op == 0b01:                                 # memória
...         rn, rd = (instr >> 16) & 0xF, (instr >> 12) & 0xF
...         endereco = r[rn] + (instr & 0xFFF)
...         if (instr >> 20) & 1:
...             r[rd] = mem[endereco // 4]
...         else:
...             mem[endereco // 4] = r[rd]
...     else:                                            # desvio
...         desloc = instr & 0xFFFFFF
...         if desloc >> 23:
...             desloc -= 1 << 24
...         cpu["pc"] = pc + 8 + 4 * desloc
```

São pouco mais de $30$ linhas, e é tudo que a CPU de brinquedo tem. O `& MASCARA` mantém os resultados em $32$ bits, como a largura fixa do artigo sobre complemento de dois. Cada `if` é uma decisão do controle: no hardware, em vez de `if`, as mesmas condições ligam e desligam fios.

Duas coisas merecem uma explicação. A primeira é o `cond`. Ele deixa uma instrução rodar só se uma condição estiver certa: com $1110$ ela roda sempre, e com $0001$, o código `NE` (*not equal*, diferente), ela só roda se a flag $Z$ estiver apagada, isto é, se a última comparação **não** deu zero. A segunda é o `pc + 8` no desvio, que é uma esquisitice histórica do ARM: quando uma instrução lê o PC, ela vê o endereço dela mais $8$, e o deslocamento do desvio conta a partir dali. O deslocamento, além disso, é em **instruções** e não em bytes, por isso o `4 *`.

## Desvios e laços

Sem o desvio, a CPU só andaria para frente: cada instrução rodaria uma vez, e o programa acabaria junto com a lista. O `B` é o que muda isso, porque ele **troca o valor do PC**. Se o PC passa a apontar para uma instrução que já rodou, ela roda de novo. Um laço é um salto para trás.

Para decidir quando voltar, precisamos do `CMP` e do `cond`. O `CMP R1, #0` subtrai $0$ de $R1$, descarta o resultado e guarda só se deu zero, na flag $Z$. Depois, um `BNE` (um `B` com $cond = 0001$) só salta se a comparação **não** deu zero. O ARM de verdade guarda mais três flags, $N$, $C$ e $V$ (negativo, vai um e estouro), que a nossa CPU deixa de fora.

Vamos ao programa. Queremos $10 + 9 + 8 + \dots + 1$. O $10$ fica guardado na memória, no endereço $64$, e o resultado vai para o endereço $68$. Contar de $10$ para baixo até zero permite comparar com $0$ sem precisar de um segundo registrador para o limite:

```text
endereço  assembly
0x00      MOV R2, #64         ; R2 = endereço dos dados
0x04      LDR R1, [R2, #0]    ; R1 = n (o 10 da memória)
0x08      MOV R0, #0          ; R0 = soma
0x0C      ADD R0, R0, R1      ; (início do laço) soma += R1
0x10      SUB R1, R1, #1      ; R1 -= 1
0x14      CMP R1, #0          ; R1 chegou a zero?
0x18      BNE 0x0C            ; se não, volta para o início do laço
0x1C      STR R0, [R2, #4]    ; guarda a soma no endereço 68
0x20      B 0x20              ; fim: salta para si mesma
```

O último `B` pula para ele mesmo, e é a forma de "parar" uma CPU que não tem instrução de parada: ela fica rodando a mesma instrução para sempre. Na simulação, vamos parar quando o PC não mudar de uma instrução para a outra.

Como calcular o deslocamento do `BNE`? Ele está no endereço $\text{0x18}$, e o PC que ele enxerga vale $\text{0x18} + 8 = \text{0x20}$. O destino é $\text{0x0C}$. A diferença é $\text{0x0C} - \text{0x20} = -20$ bytes, ou $-5$ instruções. Em complemento de dois, com $24$ bits, o $-5$ é $\text{0xFFFFFB}$, e daí vem `desvio(DIF, -5)`. Pelo mesmo caminho, o `B` do fim, que está em $\text{0x20}$ e volta para $\text{0x20}$, tem deslocamento $(\text{0x20} - \text{0x28}) / 4 = -2$.

Agora montamos o programa, com os números de cada instrução, e rodamos:

```python
>>> programa = [
...     dados(MOV, 2, 0, 64, imediato=1),        # MOV R2, #64
...     memoria(LDR, 1, 2, 0),                   # LDR R1, [R2, #0]
...     dados(MOV, 0, 0, 0, imediato=1),         # MOV R0, #0
...     dados(ADD, 0, 0, 1, imediato=0),         # ADD R0, R0, R1
...     dados(SUB, 1, 1, 1, imediato=1),         # SUB R1, R1, #1
...     dados(CMP, 0, 1, 0, imediato=1, s=1),    # CMP R1, #0
...     desvio(DIF, -5),                         # BNE 0x0C
...     memoria(STR, 0, 2, 4),                   # STR R0, [R2, #4]
...     desvio(SEMPRE, -2),                      # B 0x20
... ]
>>> [f"{palavra:08X}" for palavra in programa]
['E3A02040', 'E5921000', 'E3A00000', 'E0800001', 'E2411001', 'E3510000', '1AFFFFFB', 'E5820004', 'EAFFFFFE']
```

Esses nove números são o programa em código de máquina. Para o `BNE`, repare no primeiro dígito: é o $cond = 0001$. Nas outras, é o `E` de "sempre".

Falta pôr os números na memória e rodar. A memória tem $32$ palavras; o programa vai do endereço $0$ em diante e o dado $10$ fica no endereço $64$, que é a palavra de índice $16$:

```python
>>> def rodar(mem):
...     cpu = {"pc": 0, "z": False, "r": [0] * 16}
...     instrucoes = 0
...     while True:
...         antes = cpu["pc"]
...         passo(mem, cpu)
...         instrucoes += 1
...         if cpu["pc"] == antes:
...             return cpu, instrucoes
>>> mem = [0] * 32
>>> mem[:len(programa)] = programa
>>> mem[16] = 10
>>> cpu, n = rodar(mem)
>>> cpu["r"][:3], mem[17], n
([55, 0, 64], 55, 45)
```

Funcionou. O $R0$ terminou com $55$, o mesmo valor foi parar na memória (palavra de índice $17$, endereço $68$), e a CPU executou $45$ instruções: $3$ de preparação, $4$ em cada uma das $10$ voltas do laço, o `STR` e o `B` final.

O $55$ é a soma de Gauss do [artigo sobre progressões](/articles/como-somar-de-1-a-100-sem-somar-cem-vezes-progressoes-aritmeticas-e-geometricas): $\frac{10 \cdot 11}{2} = 55$. A fórmula faz a conta de uma vez, e a CPU a faz em $45$ passos, sem saber nada de progressões. Se o $10$ fosse $100$, a fórmula daria $5050$ do mesmo jeito, e a CPU levaria $405$ instruções.

Veja o estado depois de cada volta do laço:

| volta | $R0$ (soma) | $R1$ (contador) | a comparação deu zero? |
|:-:|:-:|:-:|:-:|
| $1$ | $10$ | $9$ | não, volta |
| $2$ | $19$ | $8$ | não, volta |
| $3$ | $27$ | $7$ | não, volta |
| $4$ | $34$ | $6$ | não, volta |
| $5$ | $40$ | $5$ | não, volta |
| $6$ | $45$ | $4$ | não, volta |
| $7$ | $49$ | $3$ | não, volta |
| $8$ | $52$ | $2$ | não, volta |
| $9$ | $54$ | $1$ | não, volta |
| $10$ | $55$ | $0$ | sim, segue para o `STR` |

Compare com o `for` de uma linguagem de alto nível. O que escrevemos como `for i in range(10, 0, -1): soma += i` virou: uma inicialização (`MOV`), um corpo (`ADD`), uma atualização do contador (`SUB`), um teste (`CMP`) e um salto condicional para trás (`BNE`). Os `for` e `while` que você usa todo dia são, para a CPU, isso.

## Instrução e dado moram na mesma memória

Uma pergunta honesta: como a CPU sabe que `0xE0800001` é uma instrução, e que o `10` no endereço $64$ é um dado? Ela não sabe. Os dois são números na mesma memória. O que faz um número ser instrução é o PC apontar para ele.

Dá para ver isso no nosso programa. Um `LDR` lê o endereço que mandarem, inclusive o endereço $0$, onde está a primeira instrução:

```python
>>> mem = [0] * 32
>>> mem[:len(programa)] = programa
>>> cpu = {"pc": 0, "z": False, "r": [0] * 16}
>>> mem[1] = memoria(LDR, 5, 0, 0)    # troca a segunda instrução por LDR R5, [R0, #0]
>>> passo(mem, cpu); passo(mem, cpu)
>>> hex(cpu["r"][5])
'0xe3a02040'
```

A primeira instrução rodou (`MOV R2, #64`), a segunda leu o endereço $0$ (o $R0$ vale zero) e trouxe para o $R5$ o código da primeira, como se fosse um número qualquer. O mesmo vale ao contrário: um `STR` pode escrever dentro da área das instruções e mudar o programa que está rodando. É o preço e o poder do programa armazenado. É assim que o sistema operacional carrega um programa: lê o arquivo do disco para a memória e manda o PC para o começo dele.

Uma palavra zerada também é uma instrução, e tem decodificação: $cond = 0000$ (`EQ`, executa se $Z$ estiver ligada), $op = 00$ e $cmd = 0000$, que é `AND`. Então uma memória zerada, que o PC encontre por engano, é uma fila de `ANDEQ R0, R0, R0`. Como $R0 \land R0 = R0$, elas não mudam nada, estejam ou não ligadas à flag $Z$.

## O que fica de fora

Nossa CPU é simples de propósito. Há muito mais no processador do seu computador: ele divide o ciclo em estágios e executa várias instruções ao mesmo tempo, uma em cada estágio (**pipeline**), e guarda as instruções e os dados mais usados numa memória menor e mais rápida (**cache**). Interrupções e vários núcleos também ficam de fora. Tudo isso é engenharia para fazer o mesmo ciclo render mais, e o ciclo continua sendo busca, decodificação e execução.

## Resumo

| conceito | o que é |
|---|---|
| programa armazenado | instruções e dados são números na mesma memória |
| instrução | número de $32$ bits com campos: $cond$, $op$, operação, operandos |
| PC | registrador com o endereço da próxima instrução |
| ULA | somador com lógica extra, que também subtrai e testa se deu zero |
| ciclo de busca | busca, decodificação e execução, repetidas |
| desvio | instrução que troca o PC; o laço é um salto para trás |
| `CMP` e flag $Z$ | comparar é subtrair e guardar só se deu zero |

## Exercícios

1. Decodifique a instrução `0xE2832005`.

   ::: resposta
   Em binário, $\text{E2832005} = 1110\ 0010\ 1000\ 0011\ 0010\ 0000\ 0000\ 0101$. O $cond$ é $1110$ (sempre) e o $op$ é $00$ (dados). O bit $I$ é $1$, então o último operando é um número. O $cmd$ é $0100$, que é `ADD`, e $S = 0$. O $R_n$ é $0011$ ($3$), o $R_d$ é $0010$ ($2$) e o número é $5$. A instrução é `ADD R2, R3, #5`.
   :::

2. Escreva em código de máquina a instrução `SUB R6, R2, R0`.

   ::: resposta
   É uma instrução de dados com registrador no último operando: $cond = 1110$, $op = 00$, $I = 0$, $cmd = 0010$, $S = 0$, $R_n = 2$, $R_d = 6$ e $R_m = 0$. Em bits: $1110\ 0000\ 0100\ 0010\ 0110\ 0000\ 0000\ 0000$, que é `0xE0426000`.
   :::

3. No programa do artigo, suponha que o `BNE` fosse trocado por um `B` incondicional no endereço $\text{0x20}$, voltando para $\text{0x0C}$. Qual é o deslocamento e o código de máquina?

   ::: resposta
   O PC que a instrução enxerga é $\text{0x20} + 8 = \text{0x28}$. A diferença até o destino é $\text{0x0C} - \text{0x28} = -28$ bytes, ou $-7$ instruções. Em $24$ bits, $-7$ é $\text{0xFFFFF9}$. Com $cond = 1110$ e os bits de desvio $1010$, o código é `0xEAFFFFF9`.
   :::

4. Se o dado na memória fosse $100$, qual seria o resultado do programa, e quantas instruções a CPU executaria?

   ::: resposta
   O resultado é $100 + 99 + \dots + 1 = \frac{100 \cdot 101}{2} = 5050$. A conta de instruções é a mesma do artigo, com $100$ voltas: $3$ de preparação, $4 \cdot 100 = 400$ do laço, mais o `STR` e o `B` final, $3 + 400 + 2 = 405$.
   :::

5. Por que o programa do artigo conta de $10$ até $0$, em vez de contar de $1$ até $10$? O que precisaria mudar para contar para cima?

   ::: resposta
   Contando para baixo, o teste de fim é comparar o contador com $0$, um número que cabe direto na instrução. Como o $n$ vem da memória e pode ser qualquer valor, contar para cima obrigaria a comparar com um registrador que guardasse $n + 1$: um registrador a mais e uma instrução para somar $1$ ao $n$ lido. O laço então repetiria enquanto $R1$ fosse diferente desse limite, com `CMP R1, R3` no lugar do `CMP R1, #0`.
   :::

## Concluindo

Começamos com uma linha, `a = b + c`, e a pergunta de como uma máquina que só soma e compara chega a rodar jogos. A resposta cabe em três verbos: buscar, decodificar, executar. Uma CPU é um somador, alguns registradores e um circuito de controle, ligados a uma memória que guarda tanto os dados quanto o programa que os manipula. O programa é uma lista de números, o PC é o dedo que anda por essa lista, e o desvio é a instrução que muda o dedo de lugar. O laço, o `if`, a chamada de função: tudo isso, por baixo, é o PC sendo trocado.

O que vimos é uma CPU didática, mas o ciclo é o mesmo de um processador de verdade. A diferença está na engenharia para fazê-lo rápido, e em bem mais instruções.

Mais adiante na série, a pergunta muda: se um programa é só uma lista de números que a CPU lê, existe alguma coisa que nenhum programa consegue calcular? No artigo sobre a máquina de Turing, a resposta é sim.

Até a próxima!

## Fontes

- [Computer History Museum, "The Stored Program"](https://www.computerhistory.org/revolution/birth-of-the-computer/4/87): o ENIAC e a montagem trabalhosa do programa, o fato de ninguém saber quem teve a ideia de guardar as instruções na memória, e o Baby como primeiro computador a executar um programa da memória.
- [Science and Industry Museum, "'Baby' and the birth of modern computing"](https://www.scienceandindustrymuseum.org.uk/objects-and-stories/baby-and-modern-computing): o programa de Kilburn, de 17 instruções, rodado em 21 de junho de 1948 no Baby, para achar o maior fator de um número.
- [Von Neumann, *First Draft of a Report on the EDVAC*](https://fab.cba.mit.edu/classes/862.16/notes/computation/vonNeumann-1945.pdf), cópia do MIT: a data de 30 de junho de 1945, as instruções como material que a máquina precisa guardar e a ideia de tratar a memória inteira como um só órgão.
- [Arm, *ARM Architecture Reference Manual* (DDI 0100I), cópia hospedada em Stanford](https://www.scs.stanford.edu/~zyedidia/docs/arm/armv6.pdf): a tabela de condições (`NE` e `EQ`), os códigos das operações de dados, o desenho do formato de dados e do desvio, o PC lido com $+8$ e o deslocamento do desvio em instruções.
- Harris e Harris, *Digital Design and Computer Architecture: ARM Edition*, Morgan Kaufmann, capítulo 6 (Architecture), seções 6.3 a 6.5: as instruções, as flags e o `CMP`, os três formatos de instrução em código de máquina, os exemplos `0xE0475001`, `0xE3A01064`, `0xBA000003`, o programa armazenado e o PC, e o caminho do compilador ao carregador.
- Harris e Harris, mesmo livro, capítulos 5, 7 e 8 (Digital Building Blocks, Microarchitecture e Memory Systems), seções 5.2.4, 7.1, 7.3 e 7.5 e a introdução da 8.3: a ULA com somador e inversor da entrada $B$, a definição de microarquitetura, o controle combinacional, o conjunto de instruções do processador do capítulo 7, o pipeline e a cache.
