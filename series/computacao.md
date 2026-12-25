# Série: Computação

Fundamentos de computação que saem direto da matemática básica. Os artigos se intercalam com `matematica-basica` e `fisica-basica` numa trilha linear (ver `series/matematica-basica.md`), e cada um pode usar o que os anteriores da trilha apresentaram.

O revisor usa este arquivo para apontar conceito usado antes de ser apresentado e notação ou termo que mudou entre artigos. Atualize a seção do artigo quando ele for para `pronto`. O status de cada artigo fica só no frontmatter dele.

## Artigos planejados

| Ordem | Artigo | Pasta |
|-------|--------|-------|
| 1 | Existem 10 tipos de pessoas: bases numéricas e o sistema binário ([#3](https://github.com/joaovitorwitt/articles/issues/3)) | `_2026/bases_binario` |
| 2 | Por que 0,1 + 0,2 não dá 0,3? Ponto flutuante ([#5](https://github.com/joaovitorwitt/articles/issues/5)) | `_2026/ponto_flutuante` |
| 3 | Quais cartas você precisa virar? Lógica e tabelas-verdade ([#27](https://github.com/joaovitorwitt/articles/issues/27)) | `_2026/logica` |
| 4 | Como uma chave aprende a somar? Portas lógicas e o circuito que soma ([#28](https://github.com/joaovitorwitt/articles/issues/28)) | `_2026/portas_logicas` |
| 5 | O número que dá a volta: como o computador guarda os negativos ([#39](https://github.com/joaovitorwitt/articles/issues/39)) | `_2026/complemento_de_dois` |
| 6 | Como achar um nome entre um milhão em 20 passos? Busca binária ([#57](https://github.com/joaovitorwitt/articles/issues/57)) | `_2026/busca_binaria` |
| 7 | O que uma catraca consegue lembrar? Autômatos finitos ([#59](https://github.com/joaovitorwitt/articles/issues/59)) | `_2026/automatos_finitos` |
| 8 | Como duas portas conseguem lembrar de um bit? Latch e flip-flop ([#87](https://github.com/joaovitorwitt/articles/issues/87)) | `_2026/latch_flipflop` |
| 9 | Como o site sabe que isso parece um e-mail? Linguagens regulares e expressões regulares ([#90](https://github.com/joaovitorwitt/articles/issues/90)) | `_2026/regulares` |
| 10 | O que uma CPU faz quando você escreve a = b + c? Instruções e o ciclo de busca ([#93](https://github.com/joaovitorwitt/articles/issues/93)) | `_2026/cpu` |
| 11 | Existe um programa que descobre se outro programa trava? A máquina de Turing e o que nenhum programa resolve ([#97](https://github.com/joaovitorwitt/articles/issues/97)) | `_2026/maquina_turing` |
| 12 | Pare de estudar programação (e comece a construir) ([#76](https://github.com/joaovitorwitt/articles/issues/76)), avulso | `_2026/pare_estudar` |
| 13 | O mito do desenvolvedor 10x: de onde vem o número ([#77](https://github.com/joaovitorwitt/articles/issues/77)), avulso | `_2026/mito_10x` |
| 14 | Código que se explica sozinho: nomes, comentários, commits e documentação ([#78](https://github.com/joaovitorwitt/articles/issues/78)), avulso | `_2026/codigo_legivel` |
| 15 | O verdadeiro motivo para aprender padrões de projeto ([#79](https://github.com/joaovitorwitt/articles/issues/79)), avulso | `_2026/padroes_projeto` |
| 16 | A IA já congelou duas vezes: o que a história ensina sobre o hype de hoje ([#80](https://github.com/joaovitorwitt/articles/issues/80)), avulso | `_2026/ia_inverno` |
| 17 | Um mapa da ciência da computação: teoria, sistemas e aplicações ([#81](https://github.com/joaovitorwitt/articles/issues/81)), avulso | `_2026/mapa_cc` |

## O que cada artigo apresentou

### 1. Existem 10 tipos de pessoas: bases numéricas e o sistema binário (`_2026/bases_binario`)

- **Conceitos:** sistema posicional em base $b$ qualquer (algarismos de $0$ a $b - 1$, posição $i$ vale $b^i$); base 10, base 60 (minutos e segundos do relógio), base 2 (binário) e base 16 (hexadecimal, com $A$ a $F$ valendo 10 a 15); conversão de base $b$ para base 10 pela soma das potências; conversão de base 10 para base $b$ por divisões sucessivas; zeros à esquerda; por que o computador usa dois estados; bit e byte ($8$ bits); soma em binário com "vai um"; conversão direta entre binário e hexadecimal em grupos de 4 bits; cores do CSS em `#RRGGBB`.
- **Resultados justificados:** o último algarismo em base $b$ é o resto da divisão euclidiana por $b$; as divisões sucessivas sempre terminam; todo natural tem uma única escrita em base $b$ (sem zeros à esquerda); $n$ bits guardam $2^n$ valores, de $0$ a $2^n - 1$; um algarismo hexadecimal equivale a 4 bits, e um byte a dois algarismos hexadecimais; um número é par exatamente quando termina em $0$ em binário (exercício).
- **História:** sistema decimal posicional da Índia (inscrição de Gwalior, 876); Leibniz (1646–1716) e o artigo de 1703 sobre aritmética binária, com Fuxi e Bouvet; Shannon (1948) e a palavra "bit", sugerida por Tukey.
- **Notação:** base indicada por índice entre parênteses, $(1101)_2$ e $(D6)_{16}$, sem índice quando está em base 10; algarismos indexados $d_k d_{k-1} \dots d_0$ (lado a lado, não multiplicação); somatório $\sum_{i=0}^{k}$, apresentado primeiro por extenso; algarismos hexadecimais em maiúsculas no texto; B para byte.
- **Termos:** base, algarismo, binário, hexadecimal, sexagesimal, bit, byte, divisões sucessivas, "vai um".
- **Python:** `bin`, `hex`, `int(x, base)`, os prefixos `0b` e `0x` nos literais, `divmod` e uma função `para_base` com as divisões sucessivas.
- **Fora do escopo, deixado para depois:** negativos em binário (complemento de dois), frações em binário (gancho para o ponto flutuante, #5: `0.1 + 0.2` dá `0.30000000000000004` no Python), portas lógicas.

### 2. Por que 0,1 + 0,2 não dá 0,3? Como o computador guarda números com vírgula (`_2026/ponto_flutuante`)

- **Conceitos:** frações em binário (casas valendo $2^{-1}, 2^{-2}, \dots$); conversão da parte fracionária por multiplicações sucessivas por 2; dízima em binário ($0{,}1 = (0{,}0\overline{0011})_2$); notação científica em base 2, $(1{,}m)_2 \times 2^e$; ponto flutuante; o formato double do IEEE 754 (1 bit de sinal, 11 de expoente com viés $1023$, 52 de mantissa e o $1$ da frente subentendido); arredondamento para o mais próximo com desempate para o par; espaçamento entre doubles dobrando a cada potência de 2; épsilon da máquina; erro absoluto e erro relativo; vírgula fixa; registrador.
- **Resultados justificados:** uma fração irredutível $\frac{p}{q}$ tem expansão finita na base $b$ se, e somente se, todo primo de $q$ divide $b$ (prova nos dois sentidos, pela fatoração única); em base 2, só os denominadores que são potências de 2; há $2^{52}$ doubles em cada intervalo $[2^e, 2^{e+1})$; longe dos extremos do formato, o erro relativo de cada operação é no máximo $2^{-53}$, metade do épsilon; $0{,}1 + 0{,}2$ cai exatamente entre dois doubles e o desempate leva a `0.30000000000000004`; $2^{53} + 1$ não é representável.
- **História:** Z3 de Zuse (1941), com formato de 1 + 7 + 14 bits e primeiro dígito subentendido; formatos incompatíveis nos anos 1960 e 1970; Kahan, o Intel 8087 (a partir de 1976), o IEEE 754-1985 e as revisões de 2008 e 2019; Prêmio Turing de Kahan (1989); o Patriot em Dhahran (25 fev. 1991, 28 mortos), com o $\frac{1}{10}$ em vírgula fixa de 24 bits, segundo o GAO e Skeel.
- **Notação:** base por índice entre parênteses, como no artigo 1, inclusive para frações, $(0{,}011)_2$; vírgula no texto e ponto no código (`0.1`); $\varepsilon = 2^{-52}$.
- **Termos:** ponto flutuante, mantissa, expoente, viés, bit oculto, double (precisão dupla), épsilon da máquina, erro absoluto, erro relativo, vírgula fixa, registrador.
- **Python:** `float` como double, `repr` mais curto, `0.1 + 0.2`, `sys.float_info.epsilon`, `math.isclose` (com `rel_tol` e `abs_tol`), `decimal.Decimal` (`Decimal('0.1')` diferente de `Decimal(0.1)`), dinheiro em centavos inteiros, `sum` com precisão extra desde o 3.12.
- **Fora do escopo, deixado para depois:** valores especiais (infinito, NaN e subnormais, só citados pelo nome), precisão simples e outros formatos, soma compensada de Kahan, análise de erro acumulado.

### 3. Quais cartas você precisa virar? Lógica e tabelas-verdade (`_2026/logica`)

- **Conceitos:** proposição e valor lógico (V ou F); o que não é proposição (pergunta, ordem, frase com variável sem valor); negação, conjunção, disjunção (inclusiva), ou exclusivo, implicação, bicondicional; tabela-verdade, montada de dentro para fora; equivalência; recíproca e contrapositiva; contradição; prova pela contrapositiva e prova por absurdo; tarefa de seleção de Wason (as cartas A, D, 4 e 7).
- **Resultados justificados:** $n$ proposições dão $2^n$ linhas (cada linha é um número binário de $n$ bits); $p \to q \equiv \neg q \to \neg p$, e a recíproca não é equivalente; $p \to q \equiv \neg p \lor q$; leis de De Morgan (a primeira provada por tabela, a segunda como exercício); $\neg(p \to q) \equiv p \land \neg q$; provar $p \leftrightarrow q$ é provar as duas implicações; se $a^2$ é par, $a$ é par (pela contrapositiva); a prova de $\sqrt{2}$ do artigo de axiomas relida como prova por absurdo.
- **História:** Boole (1815–1864), autodidata, o livro de 1847 motivado pela briga entre De Morgan e Hamilton, Cork (1849), *The Laws of Thought* (1854), $x^2 = x$, soma só entre classes disjuntas; De Morgan e o *Formal Logic* (1847); Jevons propõe o "ou" inclusivo (1863) e Boole recusa; Wason (1966) e Wason e Shapiro (1971): 5 acertos em 128, 2 de 16 no abstrato contra 10 de 16 com Manchester.
- **Notação:** $\neg$, $\land$, $\lor$, $\oplus$, $\to$, $\leftrightarrow$, $\equiv$; V e F nas tabelas, na ordem VV, VF, FV, FF.
- **Termos:** proposição, valor lógico, conectivo, tabela-verdade, negação, conjunção, disjunção, ou exclusivo, implicação, hipótese, conclusão, bicondicional, equivalência, recíproca, contrapositiva, contradição, prova por absurdo, leis de De Morgan, curto-circuito.
- **Python:** `and`, `or`, `not`; `itertools.product` para gerar tabelas; `p != q` como ou exclusivo; `not p or q` como implicação; curto-circuito (`x != 0 and 10 / x > 1`); `and` e `or` devolvem um dos operandos; valores tratados como falsos; negar condição com De Morgan.
- **Fora do escopo, deixado para depois:** quantificadores em detalhe, dedução natural, simplificação de expressões; circuitos e portas lógicas (o próximo da série, com o ou exclusivo e o "e" somando dois bits).

### 4. Como uma chave aprende a somar? Portas lógicas e o circuito que soma (`_2026/portas_logicas`)

- **Conceitos:** relé; contatos em série ($\land$) e em paralelo ($\lor$); $1$ e $0$ no lugar de V e F; porta lógica; as portas NOT, AND, OR, XOR, NAND e NOR, com símbolo e tabela (a bolinha na saída inverte); soma de produtos (um AND por linha com saída $1$, um OR juntando); meio somador ($s = a \oplus b$, $c = a \land b$); somador completo (dois meios somadores e um OR); somador com propagação do vai um (*ripple-carry*), com $n$ somadores completos para $n$ bits; porta universal.
- **Resultados justificados:** toda tabela-verdade se monta com NOT, AND e OR; $a \oplus b \oplus c$ vale $1$ quando há uma quantidade ímpar de $1$; $c_{\text{sai}} = (a \land b) \lor \big((a \oplus b) \land c_{\text{entra}}\big)$; NOT, AND e OR só com NAND (o OR por De Morgan), logo a NAND é universal; a NOR também (exercício); o somador de 4 bits refaz $(1011)_2 + (0110)_2 = (10001)_2$.
- **História:** relés em centrais telefônicas e controles de motores; Shannon (1916, Gaylord; Michigan, 1936; MIT e o analisador diferencial de Bush); a tese de mestrado (folha de rosto de 10 ago. 1937, registrada em 1940; versão de 1938 nas *Transactions of the AIEE*), com a convenção invertida ($0$ para fechado, "$+$" para série) e os exemplos do fim (fechadura, contagem de votos, tabela de fatores com o crivo, somador na base dois); Peirce (observação não publicada) e Sheffer (1913); o curso *Nand to Tetris*.
- **Notação:** $\neg$, $\land$, $\lor$, $\oplus$ mantidos nos circuitos ($\overline{a}$, $ab$, $a + b$ só citados); tabelas de circuitos com $0$ e $1$, linhas contando para cima ($00$ a $11$); $s$ e $c$ no meio somador; $c_{\text{entra}}$ e $c_{\text{sai}}$ no completo; bits $a_3 a_2 a_1 a_0$ com $s_4$ para o último vai um; nomes das portas em inglês e maiúsculas.
- **Termos:** relé, série, paralelo, porta lógica, NOT, AND, OR, XOR, NAND, NOR, soma de produtos, meio somador, somador completo, vai um (*carry*), somador com propagação do vai um, porta universal.
- **Python:** `&`, `|`, `^` bit a bit (diferentes de `and`, `or`, `not`); `>>` e `<<` como divisão pelo piso e multiplicação por $2^i$; `(x >> i) & 1` para ler um bit; somador completo e somador de 4 bits conferidos nas 256 somas; `x & 1` para paridade.
- **Fora do escopo, deixado para depois:** transistores e eletrônica, simplificação (mapas de Karnaugh), memória e flip-flops, atraso do vai um e somadores mais rápidos (só citados), números negativos (gancho para o complemento de dois).

### 5. O número que dá a volta: como o computador guarda os negativos (`_2026/complemento_de_dois`)

- **Conceitos:** largura fixa de bits; descarte dos bits que sobram como resto da divisão por $2^n$ (imagem do relógio); sinal e magnitude; complemento de dois ($-x$ guardado como $2^n - x$); inverter e somar $1$; complemento de um e complemento de nove (só citados); leitura com e sem sinal; peso negativo do bit da esquerda; intervalo de $-2^{n-1}$ a $2^{n-1} - 1$; subtração com o mesmo somador e portas XOR; estouro (*overflow*).
- **Resultados justificados:** $x + \neg x = 2^n - 1$, logo $\neg x + 1 = 2^n - x$; a soma sem sinal dá o desenho certo com sinal; $a - b = a + \neg b + 1$; há estouro quando os operandos têm o mesmo sinal e o resultado o contrário, e nunca com sinais diferentes.
- **História:** Pascalina (1642–1645) e o complemento de nove; o rascunho de von Neumann sobre o EDVAC (30 jun. 1945), com o bit de sinal e a subtração por $2^i - x$.
- **Notação:** $\neg x$ para a inversão de todos os bits de $x$; $m$ para o fio que escolhe entre somar e subtrair.
- **Termos:** largura, sinal e magnitude, complemento de dois, complemento de um, sem sinal, com sinal, estouro.
- **Python:** `~x` $= -(x+1)$; inteiros de precisão ilimitada; `x & 0xFF`; função `com_sinal`.
- **Fora do escopo, deixado para depois:** multiplicação e divisão em binário, representação em excesso, tipos inteiros de outras linguagens.

### 6. Como achar um nome entre um milhão em 20 passos? Busca binária (`_2026/busca_binaria`)

- **Conceitos:** algoritmo; busca linear; busca binária em lista ordenada; passo (olhar o item do meio e decidir); pior caso; piso $\lfloor x \rfloor$; notação $O$ como teto do crescimento, sem definição formal; $O(\log n)$, $O(n)$ e $O(n^2)$; estouro na conta do meio.
- **Resultados provados:** cada passo deixa no máximo $\lfloor m/2 \rfloor$ itens; o pior caso é $\lfloor \log_2 n \rfloor + 1$ passos, a quantidade de bits de $n$.
- **História:** $O$ em Bachmann (1894); busca binária publicada em 1946 e correta para todo tamanho em 1962; o erro do Java e de *Programming Pearls* (Bloch, 2006).
- **Notação:** $\lfloor x \rfloor$; $O(\dots)$.
- **Termos:** algoritmo, busca linear (sequencial), busca binária, pior caso, piso, notação O.
- **Python:** listas e posição a partir de zero, `enumerate`, `bisect_left`, `insort`, custo de `insert` e de `x in lista`.
- **Fora do escopo, deixado para depois:** algoritmos de ordenação, definição formal de $O$, árvores de busca, análise de caso médio.

### 7. O que uma catraca consegue lembrar? Autômatos finitos (`_2026/automatos_finitos`)

- **Conceitos:** estado e transição; tabela de transição e diagrama de estados; alfabeto, palavra, palavra vazia; produto cartesiano e par ordenado; autômato finito determinístico (cinco componentes); estado inicial e de aceitação; palavra aceita; linguagem reconhecida; linguagem regular.
- **Resultados provados:** a máquina de três estados aceita exatamente os binários múltiplos de $3$ (indução no tamanho, com o resto de $2n + b$); nenhum autômato finito reconhece os parênteses balanceados (princípio da casa dos pombos e absurdo).
- **História:** Turing (1936); McCulloch e Pitts (1943); Kleene (RAND, 1951, eventos regulares); Rabin e Scott (1959).
- **Notação:** $\Sigma$, $\varepsilon$, $A \times B$, $Q$, $\delta: Q \times \Sigma \to Q$, $q_0$, $F$, $E(w)$ para o estado depois de ler $w$.
- **Termos:** estado, transição, alfabeto, palavra, palavra vazia, produto cartesiano, autômato finito determinístico, estado inicial, estado de aceitação, linguagem, linguagem regular, princípio da casa dos pombos.
- **Python:** dicionário com tuplas como chaves, `all`, `%`, fatiar `bin(n)[2:]`.
- **Fora do escopo, deixado para depois:** não determinismo (só citado), expressões regulares, gramáticas, lema do bombeamento, máquina de Turing (só citada).

### 8. Como duas portas conseguem lembrar de um bit? Latch e flip-flop (`_2026/latch_flipflop`)

- **Conceitos:** circuito combinacional e sequencial; estado; realimentação; elemento biestável (dois NOT em laço, sem entrada); latch SR com duas portas NOR (tabela dos quatro casos, o estado proibido $S = R = 1$ e a soltura simultânea que não estabiliza no modelo); latch D (D diz o quê, E diz quando; transparente e opaco); problema do latch no laço (o bit que vira sem parar); clock e borda de subida; flip-flop D mestre-escravo (dois latches D, o mestre com o clock invertido); registrador de $n$ bits; contador binário (registrador mais uma fila de meios somadores somando $1$).
- **Resultados justificados:** a tabela do latch SR, caso a caso; $S = D \land E$ e $R = \neg D \land E$ nunca dão $S = R = 1$; o flip-flop copia $D$ na borda e guarda nos outros instantes, porque nunca há um caminho aberto de $D$ a $Q$; $n$ bits dão um contador que volta a $0$ a cada $2^n$ pulsos.
- **História:** Eccles e Jordan, patente GB 148.582 (pedida em 21 jun. 1918, publicada em 1920), um relé com um par de válvulas e uma ligação de volta, pensado para telegrafia e telefonia; a nota de setembro de 1919 na *The Electrician*; o "circuito de disparo" de Eccles-Jordan.
- **Notação:** $S$, $R$, $D$, $E$, $Q$ e $\neg Q$; $Q$ e $Q'$ (antes e depois) nas tabelas; $\text{CLK}$; $N$ para o fio entre mestre e escravo; $0$ e $1$ como nos circuitos anteriores.
- **Termos:** circuito combinacional, circuito sequencial, estado, realimentação, elemento biestável, latch (trinco), $S$ de *set* e $R$ de *reset*, estado proibido, latch D, habilitação (*enable*), transparente, opaco, clock, borda de subida, flip-flop D, mestre e escravo, registrador, contador, circuito de disparo (*trigger*).
- **Python:** simulação por passos de um circuito com realimentação (`passo`, `estabilizar`, que devolve `None` quando não estabiliza); `latch_d`, `flip_flop` e um contador de 4 bits; `^`, `&` e `<<` como nos artigos anteriores.
- **Fora do escopo, deixado para depois:** metaestabilidade, tempo de preparação e de retenção (*setup* e *hold*), memória RAM e cache, máquinas de estados completas, flip-flops JK e T.

### 9. Como o site sabe que isso parece um e-mail? Linguagens regulares e expressões regulares (`_2026/regulares`)

- **Conceitos:** linguagem como conjunto de palavras; as três operações (união, concatenação, estrela); expressão regular e sua precedência; equivalência entre autômato finito e expressão regular, vista por exemplos nos dois sentidos; abreviações (`+`, `?`, `[ ]`, `.`, `{n}`); linguagens que não são regulares ($0^n 1^n$); ideia do lema do bombeamento por contagem de estados; backtracking e o caso exponencial; referência anterior como recurso além da teoria.
- **Resultados justificados:** a expressão $(0 \cup 1(0 1^* 0)^* 1)^*$ descreve os binários múltiplos de $3$ (lida a partir do autômato de restos); $\{0^n 1^n\}$ não é regular (bombeamento, em ideia).
- **História:** Kleene (RAND, 1951); Thompson (CACM, 1968) e o editor QED; ferramentas do Unix no fim dos anos 1970.
- **Notação:** $L \cup M$, $L \cdot M$, $L^*$ (e $\Sigma^*$); expressões regulares com $\cup$ no texto e `|` no código; $0^n 1^n$ com o expoente como repetição.
- **Termos:** linguagem, união, concatenação, estrela (de Kleene), expressão regular, teorema de Kleene (só citado), lema do bombeamento, backtracking, referência anterior.
- **Python:** módulo `re` (`fullmatch`, `search`, classes `[ ]`, `+`, `?`, `{n}`, `|`), `datetime.date`, `time.perf_counter`.
- **Fora do escopo, deixado para depois:** gramáticas livres de contexto, autômato de pilha, prova formal do lema do bombeamento, prova geral do teorema de Kleene.

### 10. O que uma CPU faz quando você escreve a = b + c? Instruções e o ciclo de busca (`_2026/cpu`)

- **Conceitos:** programa armazenado (instruções e dados são números na mesma memória); memória como fila de palavras de 32 bits com endereço, e endereçamento por byte (palavras de 4 em 4); registradores $R0$ a $R15$; contador de programa (PC, o $R15$); ULA (somador com inversor na entrada $B$, mais AND e OR, e aviso de resultado zero); controle (lógica combinacional no processador mais simples); arquitetura e microarquitetura; linguagem de montagem, montador e compilador (só citados); instrução de 32 bits com campos $cond$, $op$, $I$, $cmd$, $S$, $R_n$, $R_d$, $Src2$; três formatos (dados, memória, desvio); instruções `MOV`, `ADD`, `SUB`, `CMP`, `LDR`, `STR` e `B` (ARM); flag $Z$ (as outras só citadas); execução condicional com $cond$ (`NE`, `EQ`); ciclo de busca, decodificação e execução; desvio como troca do PC e laço como salto para trás; simulador de CPU em Python; instrução e dado na mesma memória.
- **Resultados justificados:** a codificação de `ADD R0, R0, R1` (`0xE0800001`) e de `SUB R5, R7, R1` (`0xE0475001`) campo a campo; deslocamento do desvio em instruções a partir de endereço + 8 ($-5$ no `BNE`, $-2$ no `B` final); o programa de soma de $1$ a $10$ termina com $55$ em $R0$ e na memória, em $45$ instruções ($3 + 4 \cdot 10 + 2$), e com $n = 100$ dá $5050$ em $405$ instruções; uma palavra zerada decodifica como `ANDEQ R0, R0, R0`.
- **História:** o ENIAC e a montagem trabalhosa do programa (Computer History Museum); o rascunho de von Neumann sobre o EDVAC (30 jun. 1945), com a memória tratada como um só órgão; o Baby de Manchester e o programa de Kilburn, de 17 instruções, em 21 jun. 1948.
- **Notação:** $R0$ a $R15$ em itálico; $Rd$, $Rn$, $Rm$ nas instruções e $R_d$, $R_n$ nos campos; campos em itálico ($cond$, $op$, $cmd$, $Src2$); hexadecimal de máquina com `0x` em código e `\text{0x..}` em fórmulas; instruções em `código`; $Z$ para a flag.
- **Termos:** CPU, palavra, endereço, registrador, contador de programa (PC), ULA, controle, arquitetura, microarquitetura, instrução, operando, flag, linguagem de montagem, código de máquina, programa armazenado, busca, decodificação, execução, desvio, laço.
- **Python:** deslocamentos `<<` e `>>` e máscaras `&` para montar e decodificar campos; funções `dados`, `memoria` e `desvio` (montador); `passo` e `rodar` (a CPU de brinquedo); `hex` e formatação `:08X`.
- **Fora do escopo, deixado para depois:** pipeline, cache, memória virtual, interrupções e vários núcleos (só citados); flags $N$, $C$ e $V$; imediato com rotação, deslocamentos de bits, `BL` e funções; o montador com rótulos.

### 11. Existe um programa que descobre se outro programa trava? A máquina de Turing e o que nenhum programa resolve (`_2026/maquina_turing`)

- **Conceitos:** a pergunta de Hilbert (o *Entscheidungsproblem*) e a necessidade de definir "método"; máquina de Turing (estados, fita infinita, cabeça que lê, escreve e anda, tabela de transição, estados aceita e rejeita, branco); versão dos livros de hoje contra a de 1936; reconhecer $0^n 1^n$ com marcas `X` e `Y`; somar em unário; simulador em Python com freio de passos; tese de Church-Turing (cálculo lambda e funções recursivas só citados, variantes da máquina, tese e não teorema, memória finita do computador real); máquina universal e programa armazenado; problema da parada e a prova por absurdo com o programa `contrario`; diagonalização; o que "não computável" não quer dizer (falta de potência, ninguém ter achado, não saber de nenhum programa; esperar não resolve); Goldbach como exemplo do poder de uma `para` hipotética.
- **Resultados justificados:** o problema da parada não é decidível (prova por absurdo, com a diagonal numa tabela); a máquina de $0^n 1^n$ confere $n = 1$ a $4$ em $5$, $13$, $25$ e $41$ passos; a soma em unário.
- **História:** Hilbert e Ackermann (1928) e o *Entscheidungsproblem*; Church e Turing em 1936, independentes; o artigo de Turing (recebido em 28 mai. 1936, lido em 12 nov. 1936) e o apoio de Newman; Turing em Princeton sob Church; o nome "máquina de Turing", dado por Church (1937); a máquina universal e a diagonal na seção 8 do artigo; Gödel só aceita a tese depois de Turing (Kleene); Strachey (1965) e a prova em forma de programa; décimo problema de Hilbert (1900) resolvido por Matijasevič em 1970.
- **Notação:** $\delta(q, s) = (s', M, q')$ com $M$ igual a $E$ ou $D$; $q_0$ a $q_3$; `_` para o branco; `X` e `Y` como marcas; $0^n 1^n$.
- **Termos:** máquina de Turing, fita, cabeça, branco, tabela de transição, aceita, rejeita, unário, tese de Church-Turing, máquina universal, número de descrição, programa armazenado, problema da parada, decidir, parar e travar, diagonalização, Entscheidungsproblem.
- **Python:** `rodar` (simulador com `max_passos` e `mostrar`), dicionário de transições, `carregar` (tabela a partir de texto).
- **Fora do escopo, deixado para depois:** classes P e NP, redução em geral, teorema de Rice, linguagens livres de contexto, complexidade.

### 12. Pare de estudar programação (e comece a construir) (`_2026/pare_estudar`)

- **Conceitos:** a diferença entre entender um código e saber escrevê-lo; tutorial hell; sensação de aprender contra aprendizado real (Deslauriers et al., 2019); autoteste e prática distribuída (Dunlosky); aprendizagem ativa (Freeman et al., 2014); ensino guiado e exemplo resolvido (Kirschner, Sweller e Clark, 2006); IA como muleta (Bastani et al., 2025); o ciclo tentar, travar, pesquisar, pedir pista; primeiro projeto (troco) com variável, condição, laço e função; estratégia gulosa e um caso em que ela falha (moedas 4, 3 e 1).
- **Resultados justificados:** o troco de 289 com moedas 100, 50, 25, 10, 5 e 1 usa 9 moedas; com a lista em ordem crescente usa 289; com moedas 4, 3 e 1 o valor 6 sai com 3 moedas e o mínimo é 2, o único valor de 1 a 9 em que isso acontece.
- **Notação:** nada novo de matemática; $0{,}47$ desvio padrão, porcentagens.
- **Termos:** tutorial hell, aula ativa, aula expositiva, desvio padrão, autoteste, prática distribuída, aprendizagem ativa, exemplo resolvido, muleta, estratégia gulosa.
- **Python:** `while`, `for`, `def`, `return`, listas e `append`, `len`; função `troco`.
- **Fora do escopo, deixado para depois:** como achar o mínimo de moedas para qualquer conjunto de moedas; algoritmos gulosos em geral.

### 13. O mito do desenvolvedor 10x: de onde vem o número (`_2026/mito_10x`)

- **Conceitos:** a origem do "10x" (Sackman, Erikson e Grant, 1968, um estudo sobre online contra offline; Brooks, 1975); razão entre o melhor e o pior e por que ela cresce com o tamanho do grupo; medidas por percentil (P90 sobre P10), metade de cima sobre metade de baixo e coeficiente de variação (Jørgensen); distribuição assimétrica à direita e lognormal; oscilação do mesmo desenvolvedor (cerca de 30% da variação) e regressão à média; fator de equipe do COCOMO II; linhas de código como "linhas gastas" (Dijkstra); atividade contra produtividade (SPACE); três leituras da frase "10x".
- **Resultados justificados:** num modelo lognormal com P90/P10 igual a $3{,}98$ ($\sigma \approx 0{,}54$), a razão típica entre o melhor e o pior é $4{,}0$, $8{,}3$, $16{,}1$ e $34{,}7$ para $n = 5, 20, 100, 1000$, e chega a $9{,}9$ com $n = 30$; no exemplo de Ana e Beto, as duas gastam $8$ horas do time por tarefa pronta.
- **História:** o estudo de 1968 (CACM 11(1), System Development Corporation) e o capítulo 3 de *The Mythical Man-Month* (1975); Dijkstra, EWD 1036 (2 dez. 1988).
- **Notação:** $\sigma$ (`sigma` no código) para a dispersão da lognormal; razões escritas "20 para 1".
- **Termos:** desenvolvedor 10x, online e offline, razão entre extremos, percentil, mediana, coeficiente de variação, desvio padrão, assimétrica à direita, lognormal, regressão à média.
- **Python:** `NormalDist().inv_cdf`, `exp` e `log` de `math`.
- **Fora do escopo, deixado para depois:** outras métricas de produtividade (DORA, SPACE em detalhe), efeito de IA na produtividade, teste de habilidade em recrutamento.

### 14. Código que se explica sozinho: nomes, comentários, commits e documentação (`_2026/codigo_legivel`)

- **Conceitos:** o leitor do código (SICP: programas escritos para pessoas lerem); nomes que dizem o que a coisa é, com unidade e no padrão da linguagem (PEP 8); comentário que explica o porquê e não o quê, número mágico e constante nomeada; docstring (PEP 257); mensagem de commit (assunto de até 50 caracteres, linha em branco, corpo com o quê e o porquê); Conventional Commits 1.0.0 (`tipo(escopo): descrição`, `feat`, `fix`, `!` e `BREAKING CHANGE`, tipos do Angular como `perf` e `refactor`, relação com o versionamento semântico); README mínimo; testes e doctest como documentação.
- **Resultados justificados:** a função renomeada `total_do_pedido([(50, 2), (20, 1)], 10)` dá $108{,}0$ (soma $120$, desconto de $10\%$); `desconto(200, 25)` dá $150{,}0$.
- **História:** só a frase do prefácio da primeira edição de SICP; nenhuma data histórica.
- **Notação:** nenhuma nova; nomes e código em `monoespaçado`.
- **Termos:** docstring, número mágico, commit, assunto e corpo da mensagem, Conventional Commits, escopo, versionamento semântico, README, doctest, teste de regressão.
- **Python:** `def`, `for` com desempacotamento de par, `sum` com expressão geradora, `__doc__`, `doctest`, `assert`.
- **Fora do escopo, deixado para depois:** padrões de projeto, revisão de código, documentação de API gerada por ferramentas, ADRs.

### 15. O verdadeiro motivo para aprender padrões de projeto (`_2026/padroes_projeto`)

- **Conceitos:** padrão de projeto (nome, problema, solução e consequências); origem em Alexander (1977), Beck e Cunningham (1987) e o livro dos quatro autores (1994); os 23 padrões em criação (5), estruturais (7) e de comportamento (11); Strategy (frete, versão com classes e versão com funções); Observer (assinantes de uma entrega, e o custo de um assinante que falha); Norvig e os padrões que desaparecem em linguagens com funções de primeira classe; as críticas aos padrões; roteiro para achar o padrão pelo problema.
- **Resultados justificados:** `frete("expresso", 2)` dá $25 + 3 \cdot 2 = 31$; o frete econômico de $4\ \text{kg}$ dá $5 + 1 \cdot 4 = 9$; num Observer sem tratamento de erro, o assinante que falha impede os seguintes de serem avisados.
- **História:** Alexander, *A Pattern Language* (Oxford University Press, 1977); Beck e Cunningham, relatório de 17 set. 1987 para o workshop do OOPSLA-87, com cinco padrões para janelas em Smalltalk; Gamma, Helm, Johnson e Vlissides, 1994 (o "livro da gangue dos quatro", GoF); Norvig, Object World, 5 maio 1996.
- **Notação:** nada novo de matemática; nomes dos padrões em inglês e com maiúscula (Strategy, Observer).
- **Termos:** padrão de projeto, GoF, padrão de criação, estrutural, de comportamento, Strategy, Observer, assinante, trade-off.
- **Python:** classes simples, funções como valores, lista de funções, `sorted` com `key`, `str.lower`, exceção que interrompe o laço.
- **Fora do escopo, deixado para depois:** os outros 21 padrões; Singleton e Factory em detalhe; padrões de arquitetura (MVC e semelhantes).

### 16. A IA já congelou duas vezes: o que a história ensina sobre o hype de hoje (`_2026/ia_inverno`)

- **Conceitos:** hype; IA simbólica (conhecimento como símbolos e regras escritas por pessoas; o robô Shakey); primeiro inverno (ALPAC 1966, Lighthill 1972, explosão combinatória, emenda de 1969); segundo inverno (sistemas especialistas, o XCON na DEC, o painel de 1984, queda de verbas e de empresas no fim dos anos 1980); aprendizado de máquina como aprender com exemplos; parâmetros; dados (ImageNet), GPUs (AlexNet, 2012) e transformer (2017); modelo de linguagem como previsão do que vem a seguir (GPT-3, ChatGPT em 30 nov. 2022); alucinação ("plausível, mas incorreta"); gerar e testar (Codex); casos de uso e de falha (Mata v. Avianca, estudo da METR); tutor contra muleta (Bastani et al. 2025, Kestin et al. 2025); protocolo de estudo com IA (tentar antes, pedir dica, autoteste, verificar, refazer sem a IA).
- **Resultados justificados:** com 10 jogadas por passo há $10^d$ planos, e um computador 1000 vezes mais rápido olha só 3 passos a mais; o erro da AlexNet caiu 10,9 pontos percentuais (cerca de 41,6%) em relação ao segundo colocado; no estudo da METR, a tarefa de 100 minutos previa 76, parecia 80 e levou 119; um modelo que só olha a última palavra responde "Paris" para qualquer capital depois de "é"; uma mediana que devolve o elemento do meio erra com quantidade par.
- **História:** proposta de Dartmouth (31 ago. 1955; verão de 1956); ALPAC (comitê de abril de 1964, relatório de 1966, 20 milhões de dólares em dez anos); Lighthill (julho de 1972); XCON na DEC (1980; 17.500 regras e mais de 40 milhões de dólares por ano em 1989, segundo a DEC); painel de 1984 na AAAI; DARPA de 47 para 31 milhões entre 1987 e 1989; AlexNet (2012), transformer (2017), GPT-3 (2020), ChatGPT (2022), Codex (2021); Mata v. Avianca (22 jun. 2023).
- **Notação:** nada novo de matemática; $10^d$; porcentagens e pontos percentuais.
- **Termos:** inverno da IA, hype, IA simbólica, explosão combinatória, sistema especialista, aprendizado de máquina, parâmetro, GPU, transformer, modelo de linguagem, token, alucinação, erro top-5, tutor, muleta.
- **Python:** laço `for` com `print`, lista de pares com `lambda`, `Counter` e `defaultdict`, `most_common`, `sorted` com conjunto, `statistics.median`.
- **Fora do escopo, deixado para depois:** como se treina uma rede neural (retropropagação), como funciona a atenção do transformer, RLHF, segurança e riscos da IA, impacto no emprego, IA fora da linguagem.

### 17. Um mapa da ciência da computação: teoria, sistemas e aplicações (`_2026/mapa_cc`)

- **Conceitos:** ciência da computação em três partes (teoria, sistemas, aplicações) como mapa, divisão didática e não oficial; 18 áreas, cada uma com um problema clássico: computabilidade (Entscheidungsproblem, Turing 1936, problema da parada), algoritmos e estruturas de dados (caminho mais curto, Dijkstra 1959), complexidade (P versus NP, Cook e Levin 1971), grafos (pontes de Königsberg, Euler, critério dos graus), linguagens formais e autômatos (e-mail, regex, Thompson e o QED), teoria da informação (Shannon 1948, bit), criptografia (Diffie e Hellman 1976, RSA 1977), arquitetura (gargalo de von Neumann, Backus), sistemas operacionais (jantar dos filósofos, deadlock), linguagens e compiladores (Fortran, 1957), redes e sistemas distribuídos (generais bizantinos, 1982), bancos de dados (Codd 1970), engenharia de software (OTAN, Garmisch 1968), IA (Dartmouth 1955), visão computacional (AlexNet, 2012), linguagem natural (ALPAC 1966, Transformer 2017), computação científica (Patriot, 1991) e interação humano-computador (Engelbart, 1968).
- **Resultados justificados:** as pontes de Königsberg (graus $5, 3, 3, 3$, quatro vértices ímpares, sem percurso); com uma oitava ponte entre $B$ e $C$ sobram dois ímpares (percurso aberto, sem ciclo); $2^{19} < 10^6 < 2^{20}$; com $m$ traidores, $n > 3m$ generais ($4$ para $m = 1$, $7$ para $m = 2$).
- **História:** Turing (1936); Dijkstra (1959, *Numerische Mathematik*); Euler (escrito em 1735, publicado em 1741); Shannon (1948); Diffie e Hellman (1976); Rivest, Shamir e Adleman (1977); Backus (palestra do Prêmio Turing de 1977) e Fortran (1957); Lamport, Shostak e Pease (1982); Codd (1970); conferência da OTAN em Garmisch (outubro de 1968); Dartmouth (31 ago. 1955); Engelbart (9 dez. 1968).
- **Notação:** nada novo de matemática; graus dos vértices, $A$, $B$, $C$, $D$ para as regiões.
- **Termos:** ciência da computação, problema clássico, problema da parada, algoritmo, estrutura de dados, complexidade, P versus NP, grafo, vértice, aresta, grau, grafo conexo, autômato finito, expressão regular, bit, sistema operacional, deadlock, compilador, banco de dados, engenharia de software, erro top-5.
- **Python:** dicionário com `get` para contar graus, `sum` com expressão booleana.
- **Fora do escopo, deixado para depois:** o desenvolvimento de cada área (só o mapa); prova do problema da parada; classes P e NP em detalhe.
