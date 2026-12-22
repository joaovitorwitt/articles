---
titulo: "Como uma chave aprende a somar? Portas lógicas e o circuito que soma"
slug: como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma
descricao: "De Boole a Shannon: as portas lógicas, o meio somador, o somador completo e o circuito de 4 bits que soma em binário, porta por porta."
serie: computacao
ordem: 4
tags: [ciência da computação]
requisitos: [existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade]
data: "2026-09-28"
status: pronto
---

No [artigo sobre bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), somamos $(1011)_2 + (110)_2$ no papel, coluna por coluna, com o "vai um". Deu $(10001)_2$, que é $11 + 6 = 17$.

Agora pense em quem faz essa conta dentro do seu computador. O processador não sabe o que é um número, nem o que é uma coluna, nem o que é "vai um". Ele só tem chaves: peças que deixam a corrente passar ou não passar. Ligado ou desligado, $1$ ou $0$.

Como uma chave aprende a somar?

A resposta junta os dois últimos artigos da série. Do de bases vem a soma em binário; do [artigo sobre lógica](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade), as tabelas-verdade, as leis de De Morgan e o ou exclusivo. No fim deste, vamos ter montado, peça por peça, um circuito que soma dois números de 4 bits, e você vai poder conferir cada fio.

Então pegue papel e caneta, e vamos lá.

## Shannon e os relés

Nos anos 1930, as centrais telefônicas automáticas e os painéis de controle de motores industriais estavam cheios de **relés**: chaves elétricas que abrem ou fecham um contato quando uma corrente passa por uma bobina. Esses painéis exigiam ligações complicadas entre muitos contatos e chaves, e um problema prático era achar, para um serviço dado, o circuito com o menor número de contatos.

Claude Shannon nasceu em 1916, em Gaylord, no estado americano de Michigan. Formou-se em 1936 na Universidade de Michigan, em matemática e em engenharia elétrica ao mesmo tempo, e foi para o MIT. Lá, trabalhou no analisador diferencial de Vannevar Bush, um dos primeiros computadores, ainda mecânico, feito para resolver equações.

Shannon percebeu uma coisa sobre os relés. Um contato de relé está aberto ou fechado, uma das duas e não as duas ao mesmo tempo, exatamente como uma proposição é V ou F. E ligar dois contatos em série ou em paralelo se comporta como juntar duas proposições com "e" ou com "ou". A álgebra que Boole tinha criado para o raciocínio, mais de oitenta anos antes, servia para os circuitos.

Ele escreveu isso na sua tese de mestrado, *A Symbolic Analysis of Relay and Switching Circuits* (*Uma análise simbólica de circuitos de relés e de chaveamento*). A folha de rosto traz a data de 10 de agosto de 1937, e o repositório do MIT registra a tese em 1940, o ano em que Shannon recebeu o título de mestre e o doutorado. Uma versão mais curta saiu em 1938, na revista do Instituto Americano de Engenheiros Eletricistas. O artigo de 1938 diz, logo no começo, que o cálculo dos circuitos é "exatamente análogo" ao cálculo de proposições da lógica simbólica.

No fim da tese, como exemplos do método, Shannon projetou cinco circuitos. Entre eles, uma fechadura elétrica com segredo, um circuito para contar votos, uma máquina que imprimiria uma tabela de fatores e de primos usando o crivo de Eratóstenes (o mesmo do [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos)) e um "somador elétrico na base dois", feito só de relés e chaves. É esse somador que vamos reconstruir.

Em 1948, Shannon escreveria o artigo que fundou a teoria da informação e batizou o bit, que já apareceu no artigo de bases. Mas foi esta tese de mestrado que levou a álgebra de Boole para o projeto de circuitos.

## De V e F para 1 e 0

No artigo de lógica, as tabelas usavam V e F. Daqui em diante, trocamos para $1$ e $0$: $1$ quer dizer verdadeiro, ligado, passa corrente; $0$ quer dizer falso, desligado, não passa. É a mesma lógica, com outra roupa.

Imagine uma lâmpada, uma pilha e duas chaves, $a$ e $b$, com $a = 1$ quando a chave está fechada.

- Com as chaves **em série**, uma depois da outra no mesmo fio, a corrente só passa se as duas estiverem fechadas. A lâmpada acende quando $a = 1$ **e** $b = 1$: é $a \land b$.
- Com as chaves **em paralelo**, cada uma num caminho, basta uma fechada para a corrente passar. A lâmpada acende quando $a = 1$ **ou** $b = 1$, inclusive as duas: é $a \lor b$.

Um detalhe curioso: Shannon usou a convenção ao contrário. Ele olhava para o que **impede** a corrente: na tese, o $0$ é o circuito fechado e o $1$ é o aberto. Com isso, duas chaves em série formam um circuito aberto quando uma **ou** outra está aberta, e o "$+$" de Shannon quer dizer ligação em série. As duas convenções funcionam, porque as leis de De Morgan trocam uma pela outra: negar um "e" dá um "ou" das negações. A de hoje, com $1$ para ligado, é a que vamos usar.

Também mudamos a ordem das linhas. Na lógica, a tabela começava em VV e descia até FF. Com $0$ e $1$, o costume dos livros de circuitos é contar para cima: $00$, $01$, $10$, $11$. Cada linha é um número binário, como já vimos no artigo de lógica, só que agora em ordem crescente.

## As portas lógicas

Uma **porta lógica** é um circuito com uma ou mais entradas e uma saída, todas valendo $0$ ou $1$, em que a saída depende só das entradas, segundo uma tabela fixa. É um conectivo da lógica feito de hardware. Hoje as chaves de dentro das portas são transistores, e não relés, mas a lógica é a mesma, e a eletrônica fica fora deste artigo.

Cada porta tem um nome, que vem do inglês, e um símbolo que se usa nos desenhos de circuitos:

![As seis portas lógicas com seus símbolos: NOT, um triângulo com uma bolinha na ponta; AND, em forma de D; OR, em forma de escudo; XOR, o escudo com um traço curvo atrás; NAND e NOR, o AND e o OR com uma bolinha na saída.](imagens/portas.svg)

As três primeiras são velhas conhecidas. A porta **NOT** é a negação, $\neg a$: inverte a entrada. A **AND** é o "e", $a \land b$. A **OR** é o "ou" inclusivo, $a \lor b$. E a **XOR** é o ou exclusivo do artigo de lógica, $a \oplus b$: dá $1$ quando as entradas são diferentes.

As duas últimas são novas, mas só no nome. A **NAND** ("não e") é a negação do AND, $\neg(a \land b)$, e a **NOR** ("não ou") é a negação do OR, $\neg(a \lor b)$. Repare na bolinha na saída dos símbolos: no desenho de circuitos, ela quer dizer "e depois inverte".

A tabela das seis, com as entradas contando para cima:

| $a$ | $b$ | NOT $a$ | AND | OR | XOR | NAND | NOR |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 |

(A coluna do NOT só depende de $a$.)

Os livros de eletrônica costumam escrever essas operações de outro jeito, com $\overline{a}$ para a negação, $ab$ para o AND e $a + b$ para o OR, que lembram a álgebra de Boole (com o "ou" inclusivo de Jevons no lugar da soma). Aqui vamos manter os símbolos do artigo de lógica, para não trocar de notação no meio do caminho.

## Da tabela para o circuito

Saber montar as seis portas é bom. Melhor ainda é saber montar **qualquer** tabela. Suponha que alguém invente uma tabela de duas entradas e peça o circuito. Dá para fazer sempre, e com uma receita.

Vamos usar o XOR como cobaia, fingindo que não temos a porta pronta. A tabela dele tem saída $1$ em duas linhas: $a = 0, b = 1$ e $a = 1, b = 0$.

**Passo 1: um AND para cada linha com saída 1.** Queremos uma expressão que dê $1$ **só** na linha $a = 0, b = 1$. É $\neg a \land b$: o AND só dá $1$ quando as duas partes valem $1$, ou seja, quando $a = 0$ e $b = 1$, e em nenhuma outra linha. A regra é: a entrada que vale $1$ na linha entra como está, e a que vale $0$ entra negada. Para a linha $a = 1, b = 0$, a expressão é $a \land \neg b$.

**Passo 2: um OR junta as linhas.** A saída tem que ser $1$ quando estamos em uma das linhas, ou na outra. Então:

$$a \oplus b \;\equiv\; (\neg a \land b) \lor (a \land \neg b)$$

Confira linha por linha: em $00$ e $11$, as duas partes dão $0$, e o OR dá $0$; em $01$, a primeira parte dá $1$; em $10$, a segunda. É exatamente a tabela do XOR.

Por que isso funciona com qualquer tabela? Cada AND do passo 1 vale $1$ em uma única linha, a sua. O OR do passo 2 vale $1$ quando pelo menos um dos ANDs vale $1$, ou seja, exatamente nas linhas escolhidas, e $0$ em todas as outras. Com mais entradas, nada muda: cada AND ganha mais termos, um por entrada. (Se a tabela não tiver nenhuma linha com $1$, a saída é sempre $0$, e $a \land \neg a$ resolve.)

Isso prova um fato que vai ser importante daqui a pouco: **toda tabela-verdade pode ser montada só com portas NOT, AND e OR.** Os livros chamam essa expressão de **soma de produtos**, porque, naquela notação dos livros de eletrônica, o AND se escreve como produto e o OR, como soma.

A receita nem sempre dá o circuito mais econômico. Ela garante que o circuito existe, e simplificar fica para outra conversa.

## O meio somador

Agora, a soma. Comece pelo caso mais simples: somar dois bits, $a$ e $b$. São quatro casos, os mesmos do artigo de bases:

$$0 + 0 = 0 \qquad 0 + 1 = 1 \qquad 1 + 0 = 1 \qquad 1 + 1 = (10)_2$$

O resultado pode ter dois bits, então o circuito precisa de duas saídas: o bit da **soma**, $s$, que fica na coluna, e o bit do **vai um**, $c$, que vai para a coluna seguinte (o $c$ é do inglês *carry*, "levar"). Em forma de tabela:

| $a$ | $b$ | $c$ | $s$ |
|:---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 |
| 1 | 1 | 1 | 0 |

Olhe as duas colunas da direita, uma de cada vez. A coluna de $s$ é $1$ quando $a$ e $b$ são diferentes: é o XOR. A coluna de $c$ é $1$ só quando os dois são $1$: é o AND.

$$s = a \oplus b \qquad\qquad c = a \land b$$

É por isso que o artigo de lógica pediu para guardar o ou exclusivo: ele é a soma sem o "vai um". O circuito, chamado **meio somador**, é só isto:

![Meio somador: as entradas a e b vão, ao mesmo tempo, para uma porta XOR, cuja saída é a soma s, e para uma porta AND, cuja saída é o vai um c.](imagens/meio-somador.svg)

*Os pontos pretos marcam onde um fio se divide em dois. Fios que se cruzam sem ponto não estão ligados.*

Por que "meio"? Porque ele resolve só a primeira coluna da conta. Da segunda em diante, cada coluna tem que somar **três** bits: os dois da coluna e o "vai um" que chegou da anterior.

## O somador completo

O **somador completo** soma três bits: $a$, $b$ e o vai um que entra, $c_{\text{entra}}$. Ele também tem duas saídas: o bit da soma, $s$, e o vai um que sai, $c_{\text{sai}}$. A soma de três bits vai de $0$ a $3$, e $3 = (11)_2$ ainda cabe em dois bits.

Na tese, Shannon descreve as duas saídas em palavras. A soma "é um se exatamente uma das três variáveis é um, ou se as três são um"; o vai um "é um se duas ou se três dessas variáveis são um". Em tabela:

| $a$ | $b$ | $c_{\text{entra}}$ | $c_{\text{sai}}$ | $s$ |
|:---:|:---:|:---:|:---:|:---:|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 0 | 1 | 0 | 1 |
| 0 | 1 | 0 | 0 | 1 |
| 0 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 |
| 1 | 0 | 1 | 1 | 0 |
| 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 1 |

Daria para aplicar a receita da soma de produtos: $s$ tem quatro linhas com $1$, e $c_{\text{sai}}$ tem outras quatro. Funcionaria, mas há um caminho mais esperto, que reaproveita o que já temos.

**A soma.** O bit $s$ é $1$ quando há uma quantidade ímpar de $1$ entre as três entradas: um ou três. E o XOR conta exatamente isso. Fazer o XOR com $0$ não muda nada ($x \oplus 0 = x$), e fazer o XOR com $1$ inverte ($x \oplus 1 = \neg x$). Então, em $a \oplus b \oplus c_{\text{entra}}$, partindo do $0$, cada entrada que vale $1$ inverte o resultado uma vez. Com uma quantidade ímpar de inversões, termina em $1$. Logo:

$$s = (a \oplus b) \oplus c_{\text{entra}}$$

**O vai um.** Quando a soma das três entradas passa de $1$? Em dois casos, que não acontecem ao mesmo tempo. Ou $a$ e $b$ são os dois $1$, e já sobra um vai um só com eles; ou exatamente um dos dois é $1$, e o $c_{\text{entra}}$ também é. Em símbolos:

$$c_{\text{sai}} = (a \land b) \lor \big((a \oplus b) \land c_{\text{entra}}\big)$$

Agora olhe para as duas fórmulas juntas. O par $a \oplus b$ e $a \land b$ é um meio somador com $a$ e $b$. E o par $(a \oplus b) \oplus c_{\text{entra}}$ e $(a \oplus b) \land c_{\text{entra}}$ é um segundo meio somador, que soma o resultado do primeiro com o vai um que chegou. Um OR junta os dois vai um parciais:

![Somador completo: um primeiro meio somador soma a e b; um segundo meio somador soma o resultado com o vai um que entra, c entra, e dá a soma s; uma porta OR junta os dois vai um parciais no vai um que sai.](imagens/somador-completo.svg)

Dois meios somadores e uma porta OR: cinco portas ao todo. Teste uma linha para se convencer. Com $a = 1$, $b = 1$ e $c_{\text{entra}} = 1$: o primeiro XOR dá $0$ e o primeiro AND dá $1$; o segundo XOR dá $0 \oplus 1 = 1$, que é o $s$; o segundo AND dá $0 \land 1 = 0$; e o OR dá $1 \lor 0 = 1$, que é o $c_{\text{sai}}$. De fato, $1 + 1 + 1 = 3 = (11)_2$.

## O somador de 4 bits

Com o somador completo pronto, o resto é repetir o que fazemos no papel: uma coluna de cada vez, da direita para a esquerda, com o vai um passando de uma coluna para a seguinte.

Para somar dois números de 4 bits, $a_3 a_2 a_1 a_0$ e $b_3 b_2 b_1 b_0$ (os índices são a posição do bit, como no artigo de bases, com o $0$ na direita), usamos quatro somadores completos. O de cada coluna recebe os bits $a_i$ e $b_i$ e o vai um do somador anterior, e passa o seu vai um para o seguinte. O primeiro recebe $c = 0$, porque não há coluna antes dele. E o vai um do último vira o quinto bit da resposta, $s_4$.

Vamos refazer a conta do começo. Com zeros à esquerda para completar os 4 bits, $(110)_2 = (0110)_2$:

![Somador de 4 bits em pé: quatro somadores completos empilhados, do bit 0 em cima ao bit 3 embaixo. Cada um recebe um bit de cada número pela esquerda, solta o bit da soma pela direita e passa o vai um para o de baixo. Com 1011 mais 0110, as somas são 1, 0, 0, 0 e o último vai um, 1, vira o quinto bit: 10001.](imagens/somador-4-bits.svg)

*A cadeia está em pé para caber na tela: o bit $0$ fica em cima, e o vai um desce.*

Coluna por coluna, com as fórmulas do somador completo:

| Coluna $i$ | $a_i$ | $b_i$ | $c_{\text{entra}}$ | $s_i$ | $c_{\text{sai}}$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| 0 | 1 | 0 | 0 | 1 | 0 |
| 1 | 1 | 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 1 | 0 | 1 |
| 3 | 1 | 0 | 1 | 0 | 1 |

O último vai um é $s_4 = 1$, e o resultado, lido de baixo para cima, é $(10001)_2 = 17$. É a mesma conta do artigo de bases, linha por linha, com os mesmos três "vai um". A diferença é que agora ninguém está pensando: são vinte portas, cinco por somador, cada uma fazendo a sua tabela.

Esse arranjo se chama **somador com propagação do vai um** (em inglês, *ripple-carry adder*), porque o vai um se propaga de um somador para o seguinte. Para somar números de 8 bits, basta empilhar 8 somadores completos; para 64 bits, 64. (Ele tem um defeito: o último somador precisa esperar o vai um passar por todos os anteriores. Os processadores usam truques para não esperar, mas isso fica para outra vez.)

## NAND basta

Já vimos que NOT, AND e OR montam qualquer tabela. Agora vem uma surpresa: dá para montar essas três só com portas NAND. E, se dá para montar as três, dá para montar qualquer tabela, e portanto qualquer circuito deste artigo, com um só tipo de porta.

**NOT.** Ligue as duas entradas de uma NAND no mesmo fio, $a$. A saída é $\neg(a \land a)$. Como $a \land a = a$ (o $x^2 = x$ de Boole), sobra $\neg a$:

$$\neg a \;\equiv\; \neg(a \land a)$$

**AND.** A NAND é um AND seguido de NOT. Para desfazer o NOT, basta pôr outro NOT na saída, e o NOT nós já sabemos fazer com uma NAND:

$$a \land b \;\equiv\; \neg\big(\neg(a \land b)\big)$$

**OR.** Aqui entra De Morgan. A primeira lei, do artigo de lógica, diz que $\neg(p \land q) \equiv \neg p \lor \neg q$. Usando-a com $p = \neg a$ e $q = \neg b$:

$$\neg(\neg a \land \neg b) \;\equiv\; \neg\neg a \lor \neg\neg b \;\equiv\; a \lor b$$

porque negar duas vezes devolve o valor original. Do lado esquerdo está uma NAND cujas entradas são $\neg a$ e $\neg b$, e cada uma delas é uma NAND com as entradas ligadas juntas. Três NANDs fazem um OR.

Pronto: NOT, AND e OR só com NAND. Juntando com a soma de produtos, **qualquer tabela-verdade pode ser montada só com portas NAND**. Por isso a NAND é chamada de **porta universal**. A NOR também é, e a prova, pela segunda lei de De Morgan, fica como exercício.

Esse fato tem história. O lógico americano Charles Sanders Peirce percebeu, num texto que não publicou, que o "não e" sozinho bastava para escrever qualquer tabela-verdade, e o "nem, nem", que é a NOR, também. Em 1913, o lógico Henry Sheffer redescobriu e publicou a mesma coisa.

E tem consequência prática. O curso *Nand to Tetris*, de Noam Nisan e Shimon Schocken, parte de uma única porta pronta, a NAND, e com ela o aluno monta todas as outras portas e, a partir delas, os circuitos que fazem as contas e os que guardam dados de um computador inteiro. Como eles escrevem, tendo um dispositivo físico que faz NAND, dá para usar muitas cópias dele, ligadas do jeito certo, para fazer qualquer função booleana.

## Somando bits no código

> **Para programadores: `&`, `|` e `^`**
>
> O Python tem operadores que fazem as portas lógicas com os bits de um inteiro: `&` é o AND, `|` é o OR e `^` é o XOR, bit a bit, coluna por coluna. Não confunda com `and`, `or` e `not` do artigo de lógica, que olham para o valor lógico do número inteiro de uma vez, e não para cada bit, e fazem curto-circuito. Para pegar um bit de um número, usamos o deslocamento `>>`: `x >> i` desliza os bits de `x` para a direita em `i` casas (é a divisão inteira por $2^i$), e `& 1` fica só com o último bit. O deslocamento `<<` faz o contrário, e `s << i` põe o bit `s` na casa `i`.
>
> Com isso, o somador completo e a cadeia de 4 bits ficam quase iguais às fórmulas:
>
> ```python
> >>> def somador_completo(a, b, c):
> ...     s = a ^ b ^ c
> ...     c_sai = (a & b) | ((a ^ b) & c)
> ...     return s, c_sai
> ...
> >>> def soma_4_bits(x, y):
> ...     c = 0
> ...     resultado = 0
> ...     for i in range(4):
> ...         s, c = somador_completo((x >> i) & 1, (y >> i) & 1, c)
> ...         resultado = resultado | (s << i)
> ...     return resultado | (c << 4)
> ...
> >>> bin(soma_4_bits(0b1011, 0b0110))
> '0b10001'
> ```
>
> Dá para conferir o circuito contra o `+` do Python em todas as $16 \cdot 16 = 256$ somas possíveis de dois números de 4 bits:
>
> ```python
> >>> all(soma_4_bits(x, y) == x + y for x in range(16) for y in range(16))
> True
> ```
>
> Como a tabela cobre todos os casos, isso não é um teste por amostragem: é uma prova, do mesmo jeito que a tabela de De Morgan era.
>
> Os operadores bit a bit aparecem muito no dia a dia, em permissões de arquivos, em máscaras de rede e em bandeiras guardadas nos bits de um inteiro. E `x & 1` é um jeito rápido de saber se um número é ímpar, porque o último bit é o resto da divisão por $2$.

## Resumo

| Porta | Expressão | Saída $1$ quando |
|---|---|---|
| NOT | $\neg a$ | $a = 0$ |
| AND | $a \land b$ | as duas entradas são $1$ |
| OR | $a \lor b$ | pelo menos uma é $1$ |
| XOR | $a \oplus b$ | as entradas são diferentes |
| NAND | $\neg(a \land b)$ | pelo menos uma é $0$ |
| NOR | $\neg(a \lor b)$ | as duas são $0$ |

- Shannon, na tese de mestrado (1937), mostrou que circuitos de relés obedecem à álgebra de Boole. Na convenção de hoje, chaves em série fazem o "e", e em paralelo, o "ou".
- Nos circuitos, $1$ e $0$ no lugar de V e F, e as linhas da tabela contando para cima, de $00$ a $11$.
- **Soma de produtos:** um AND para cada linha com saída $1$ (entrada $0$ negada) e um OR juntando todos. Toda tabela se monta com NOT, AND e OR.
- **Meio somador:** $s = a \oplus b$ e $c = a \land b$.
- **Somador completo:** $s = a \oplus b \oplus c_{\text{entra}}$ e $c_{\text{sai}} = (a \land b) \lor \big((a \oplus b) \land c_{\text{entra}}\big)$, com dois meios somadores e um OR.
- **Somador com propagação do vai um:** $n$ somadores completos somam números de $n$ bits, com o vai um passando de um para o seguinte.
- **NAND é universal:** $\neg a \equiv \neg(a \land a)$, o AND é a NAND negada e o OR sai de De Morgan. A NOR também é.

## Exercícios

1. Monte a tabela da porta NOR e escreva a expressão dela pela soma de produtos. Confira que o resultado bate com a segunda lei de De Morgan.

   ::: resposta
   A NOR só dá $1$ na linha $a = 0, b = 0$. A soma de produtos tem um único AND, $\neg a \land \neg b$. Pela segunda lei de De Morgan, $\neg(a \lor b) \equiv \neg a \land \neg b$, que é a mesma expressão.
   :::

2. Uma porta tem saída $1$ quando as duas entradas são **iguais** (é a bicondicional do artigo de lógica). Escreva a expressão dela pela soma de produtos e diga qual porta deste artigo, seguida de um NOT, faz o mesmo.

   ::: resposta
   As linhas com saída $1$ são $00$ e $11$, então a expressão é $(\neg a \land \neg b) \lor (a \land b)$. É o oposto do XOR: um XOR seguido de NOT, $\neg(a \oplus b)$.
   :::

3. No somador completo, quanto valem $s$ e $c_{\text{sai}}$ com $a = 1$, $b = 0$ e $c_{\text{entra}} = 1$? Siga as cinco portas da figura.

   ::: resposta
   Primeiro XOR: $1 \oplus 0 = 1$; primeiro AND: $1 \land 0 = 0$. Segundo XOR: $1 \oplus 1 = 0$, que é o $s$; segundo AND: $1 \land 1 = 1$. OR: $0 \lor 1 = 1$, que é o $c_{\text{sai}}$. De fato, $1 + 0 + 1 = (10)_2$.
   :::

4. Some $(0111)_2 + (0101)_2$ no somador de 4 bits, montando a tabela coluna por coluna como a do artigo. Confira em decimal.

   ::: resposta
   Coluna 0: $1 + 1$, $s_0 = 0$, vai um. Coluna 1: $1 + 0 + 1$, $s_1 = 0$, vai um. Coluna 2: $1 + 1 + 1$, $s_2 = 1$, vai um. Coluna 3: $0 + 0 + 1$, $s_3 = 1$, sem vai um, então $s_4 = 0$. Resultado: $(01100)_2 = 12$, e de fato $7 + 5 = 12$.
   :::

5. Mostre que a NOR também é universal: monte NOT, OR e AND só com portas NOR.

   ::: resposta
   NOT: $\neg(a \lor a) \equiv \neg a$, ligando as duas entradas juntas. OR: uma NOR seguida de NOT, $\neg\big(\neg(a \lor b)\big) \equiv a \lor b$. AND: pela segunda lei de De Morgan com $\neg a$ e $\neg b$, $\neg(\neg a \lor \neg b) \equiv \neg\neg a \land \neg\neg b \equiv a \land b$, que é uma NOR cujas entradas são $\neg a$ e $\neg b$.
   :::

6. Quantos somadores completos são necessários para somar dois números de 8 bits? Qual é o maior resultado possível, e quantos bits ele tem?

   ::: resposta
   Oito somadores. O maior resultado é $255 + 255 = 510 = (111111110)_2$, com $9$ bits: os $8$ bits das somas mais o último vai um.
   :::

7. Quanto o Python devolve para `5 & 3`, `5 | 3` e `5 ^ 3`? Faça a conta em binário, bit a bit.

   ::: resposta
   $5 = (101)_2$ e $3 = (011)_2$. AND: $(001)_2 = 1$. OR: $(111)_2 = 7$. XOR: $(110)_2 = 6$.
   :::

8. Por que `x & 1` dá `1` quando `x` é ímpar e `0` quando é par?

   ::: resposta
   O $1$ em binário só tem o último bit ligado, então o AND bit a bit apaga todos os outros bits de `x` e mantém o último. E o último bit de um número em binário é o resto da divisão por $2$, como vimos no artigo de bases: é $1$ nos ímpares e $0$ nos pares.
   :::

## Concluindo

A pergunta do começo era como uma chave aprende a somar. A resposta é que ela não aprende. Uma chave só sabe passar ou não passar, e uma porta só sabe a sua tabela. O que soma é o jeito de ligar as portas: o XOR dá o bit da coluna, o AND dá o vai um, dois meios somadores e um OR fazem uma coluna inteira, e uma fila de colunas faz a conta que fizemos no papel no artigo de bases.

Por trás de tudo está a ideia de Shannon, de que o "e" e o "ou" de Boole são a mesma coisa que chaves em série e em paralelo. E, por De Morgan, basta um tipo de porta, a NAND, para fazer todo o resto.

O nosso somador ainda tem uma limitação séria: só conhece números naturais. Como o computador guarda o $-5$, e como o mesmo circuito faz subtração sem nenhuma peça nova, é o assunto do [artigo sobre o complemento de dois](/articles/o-numero-que-da-a-volta-como-o-computador-guarda-os-negativos).

Até a próxima!

## Fontes

- [Shannon, *A Symbolic Analysis of Relay and Switching Circuits*, tese de mestrado no MIT](https://dspace.mit.edu/handle/1721.1/11173): a folha de rosto com a data de 10 de agosto de 1937 e o registro de 1940, a convenção com $0$ para o circuito fechado e o "$+$" para a ligação em série, o somador elétrico na base dois com a descrição da soma e do vai um, e a máquina de fatores com o crivo de Eratóstenes.
- [Shannon (1938), a versão publicada nas *Transactions of the AIEE*, vol. 57](https://home.engineering.iastate.edu/alexs/classes/2022_Fall_281/readings/Shannon_1938.pdf), cópia da Iowa State University: as centrais telefônicas e os controles de motores como exemplos e a analogia exata com o cálculo de proposições.
- [MacTutor, biografia de Claude Shannon](https://mathshistory.st-andrews.ac.uk/Biographies/Shannon/): nascimento em Gaylord (1916), a graduação em Michigan (1936), o analisador diferencial de Vannevar Bush, a tese sobre a álgebra de Boole em circuitos de relés e os títulos de 1940.
- [Stanford Encyclopedia of Philosophy, lógica proposicional](https://plato.stanford.edu/entries/logic-propositional/): a forma normal de soma de produtos, a observação de Peirce, a redescoberta de Sheffer em 1913 e a realização da lógica em circuitos, com série para o "e" e paralelo para o "ou".
- [Cornell, CS 3410, *Gates & Logic*](https://www.cs.cornell.edu/courses/cs3410/2026fa/notes/logic.html): as portas, a receita da soma de produtos, o meio somador com XOR e AND, o somador completo com dois meios somadores e a cadeia de somadores.
- [Nisan e Schocken, *The Elements of Computing Systems*, capítulo 1](https://www.nand2tetris.org/_files/ugd/44046b_f2c9e41f0b204a34ab78be0ae4953128.pdf): a NAND como porta de partida, a construção de NOT, AND e OR a partir dela e a consequência prática para o hardware.
- [Documentação do Python, operações bit a bit](https://docs.python.org/pt-br/3/library/stdtypes.html#bitwise-operations-on-integer-types): os operadores `&`, `|`, `^`, `<<` e `>>` e o deslocamento como divisão e multiplicação por potências de 2.
