---
titulo: "Existem 10 tipos de pessoas: bases numéricas e o sistema binário"
slug: existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario
descricao: "Por que 10 nem sempre quer dizer dez: bases numéricas, conversões, o binário de Leibniz, bits, bytes e as cores em hexadecimal do CSS."
serie: computacao
ordem: 1
tags: [ciência da computação]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes]
data: "2026-10-26"
status: pronto
---

> "Existem 10 tipos de pessoas: as que entendem binário e as que não entendem."
>
> Piada de programador

Se você riu da epígrafe, este artigo talvez seja só uma revisão. Se não riu, calma: no fim dele, você vai rir (ou pelo menos entender por que os outros riem).

A piada só funciona porque "10" não quer dizer dez. Quer dizer dois. E isso não é truque nem erro de digitação: é que o mesmo número pode ser escrito de jeitos diferentes, dependendo da **base** que você escolhe.

Você já esbarrou nisso sem perceber. As capas dos artigos deste site têm fundo preto, e no código do site esse preto se escreve `#000000`. O branco dos traços é `#FFFFFF`. Isso também é um número, só que escrito em base 16, com letras no meio dos algarismos.

No [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), vimos que os babilônios contavam em base 60 e que o relógio herdou isso. Neste artigo vamos levar essa ideia até o fim: a base é uma escolha, e o computador escolheu a 2. Vamos ver o que muda de uma base para outra, como converter, por que o computador fala em zeros e uns e como somar nessa língua.

Então pegue papel e caneta, e vamos lá.

## O que a posição quer dizer

Lembra do sistema posicional? O valor de um algarismo depende do lugar em que ele aparece. No número $222$, o primeiro $2$ vale duzentos, o segundo vale vinte e o último vale dois.

O sistema que usamos hoje, com dez algarismos e o zero, veio da Índia. Os indianos foram os primeiros a montar um sistema posicional em base 10, e a inscrição datada mais antiga com esse sistema que ninguém contesta, em Gwalior, é do ano 876. Dali ele passou para os árabes e depois para a Europa.

Agora repare no que cada posição vale. Pegue o número $4075$:

$$4075 = 4 \cdot 1000 + 0 \cdot 100 + 7 \cdot 10 + 5 \cdot 1$$

E $1$, $10$, $100$, $1000$ não são números quaisquer: são as potências de $10$. Da direita para a esquerda, $10^0 = 1$, $10^1 = 10$, $10^2 = 100$, $10^3 = 1000$. Então:

$$4075 = 4 \cdot 10^3 + 0 \cdot 10^2 + 7 \cdot 10^1 + 5 \cdot 10^0$$

Essa é a ideia inteira do sistema decimal. Cada algarismo diz **quantas vezes** a potência de 10 daquela posição entra no número. A posição mais à direita é a posição $0$ e vale $10^0 = 1$; a seguinte é a posição $1$ e vale $10^1$; e assim por diante.

Repare também no zero do $4075$. Ele não está ali para enfeitar: diz que não tem nenhuma centena. Sem ele, o número viraria $475$, que é outro número. Foi exatamente esse buraco que deu dor de cabeça aos babilônios, que por muito tempo não tinham um símbolo para a posição vazia.

## Uma base qualquer

Por que potências de 10? Costume. Nada na matemática obriga o 10. Dá para trocar o 10 por qualquer natural $b$ maior que $1$, e tudo continua funcionando.

Num sistema de **base $b$**:

- usamos $b$ algarismos, de $0$ até $b - 1$;
- a posição $i$, contada da direita para a esquerda a partir do zero, vale $b^i$.

Por que os algarismos vão só até $b - 1$? Porque quando chegamos a $b$, já completamos um grupo, e o grupo "sobe" para a posição seguinte. No decimal, não existe algarismo para o dez: ele se escreve $10$, um grupo de dez e nenhuma unidade. Em base 2, não existe algarismo para o dois, e ele se escreve $10$, um grupo de dois e nenhuma unidade. É a piada da epígrafe.

Para não confundir as bases, vamos indicar a base embaixo, entre parênteses: $(10)_2$ é o dez da base 2, que vale dois. Quando não houver base indicada, o número está em base 10, como sempre.

Em geral, um número de $k + 1$ algarismos $d_k d_{k-1} \dots d_1 d_0$ em base $b$ vale:

$$(d_k d_{k-1} \dots d_1 d_0)_b = d_k \cdot b^k + d_{k-1} \cdot b^{k-1} + \dots + d_1 \cdot b^1 + d_0 \cdot b^0$$

Cuidado com a notação: aqui $d_k d_{k-1}$ não é uma multiplicação. São algarismos lado a lado, como o $4$ e o $0$ de $4075$. O índice embaixo do $d$ só diz a posição de cada algarismo.

Essa soma comprida aparece tanto que existe um símbolo para ela, a letra grega sigma maiúscula, $\sum$:

$$(d_k d_{k-1} \dots d_1 d_0)_b = \sum_{i=0}^{k} d_i \cdot b^i$$

Lê-se "a soma de $d_i \cdot b^i$, com $i$ indo de $0$ até $k$". O $\sum$ não traz nada novo: é só um jeito curto de escrever a soma de cima, trocando $i$ por $0$, depois por $1$, e assim por diante até $k$, e somando tudo. Se você preferir a versão por extenso, ela diz exatamente a mesma coisa.

### A base 60 no seu pulso

Os babilônios usavam base 60, e o relógio ainda usa nos minutos e nos segundos. Quando o cronômetro marca 2 h 15 min 30 s, ele está escrevendo um número de três algarismos em base 60: o $2$ conta grupos de $60^2 = 3600$ segundos, o $15$ conta grupos de $60$ segundos e o $30$ conta segundos soltos. Em segundos:

$$2 \cdot 60^2 + 15 \cdot 60^1 + 30 \cdot 60^0 = 7200 + 900 + 30 = 8130$$

Repare que, na base 60, cada "algarismo" vai de $0$ a $59$. É por isso que o relógio nunca mostra 61 minutos: no 60 o grupo se completa e vira uma hora.

## Leibniz e a conta só com 0 e 1

Agora a menor base possível: a base 2. Só dois algarismos, $0$ e $1$.

Quem estudou essa ideia a fundo foi o alemão Gottfried Wilhelm Leibniz (1646–1716), um dos criadores do cálculo, ao lado de Newton. Segundo o MacTutor, Leibniz já tinha o sistema binário pronto por volta de 1679, mas só publicou mais de vinte anos depois.

O artigo dele, de 1703, saiu nas memórias da Academia Real de Ciências de Paris, com um título bem do século XVIII: *Explicação da aritmética binária, que usa só os caracteres 0 e 1, com algumas observações sobre a sua utilidade e sobre a luz que ela lança sobre as antigas figuras chinesas de Fuxi*.

O artigo começa explicando o que todo mundo já sabia, a contagem de dez em dez, e depois propõe a mais simples de todas, de dois em dois: "quando chego a dois, recomeço". O dois se escreve $(10)_2$, o quatro $(100)_2$, o oito $(1000)_2$. Os exemplos dele são justamente os que você vai ver a seguir: $(111)_2$ é sete, a soma de quatro, dois e um, e $(1101)_2$ é treze, a soma de oito, quatro e um.

E as figuras chinesas? Fuxi é um rei lendário a quem a tradição chinesa atribui uns diagramas feitos de linhas inteiras e partidas. Leibniz tinha mandado o sistema binário para Joachim Bouvet, um missionário jesuíta francês que vivia em Pequim, e, segundo Leibniz, Bouvet percebeu que, trocando a linha inteira por $1$ e a partida por $0$, as figuras de Fuxi viravam a tabela dos números em binário. Leibniz ficou encantado e contou isso no artigo.

O curioso é que Leibniz não queria que ninguém trocasse o decimal pelo binário. Ele escreveu que a conta de dez em dez é mais curta, que os números ficam menores e que já estamos acostumados com ela. E acrescentou que contar de doze em doze ou de dezesseis em dezesseis seria ainda mais vantajoso. Guarde o dezesseis, porque ele vai voltar.

O binário, para Leibniz, era uma ferramenta da ciência. Ele gostava da ordem que aparecia nas tabelas e do fato de as contas não exigirem nada decorado (nem tabuada, nem "seis mais sete dá treze"). Leibniz não estava pensando em computadores eletrônicos, claro, mas essa vantagem é exatamente a que eles iam aproveitar.

## Contando em binário

Em base 2, as posições valem as potências de $2$: da direita para a esquerda, $2^0 = 1$, $2^1 = 2$, $2^2 = 4$, $2^3 = 8$, $2^4 = 16$, e assim por diante. Cada posição vale o dobro da anterior.

Para ler um número binário, some as potências de 2 das posições em que aparece o $1$. O exemplo de Leibniz:

$$(1101)_2 = 1 \cdot 2^3 + 1 \cdot 2^2 + 0 \cdot 2^1 + 1 \cdot 2^0 = 8 + 4 + 0 + 1 = 13$$

Em binário, cada potência de 2 entra uma vez ou não entra. Não existe "três oitos": ou o oito está no número, ou não está.

Esta tabela mostra os números de 0 a 15 em decimal, em binário e numa terceira base que ainda não apresentamos, a base 16. Por enquanto, olhe só as duas primeiras colunas.

| Decimal | Binário | Hexadecimal |
|---:|---:|---:|
| 0 | 0000 | 0 |
| 1 | 0001 | 1 |
| 2 | 0010 | 2 |
| 3 | 0011 | 3 |
| 4 | 0100 | 4 |
| 5 | 0101 | 5 |
| 6 | 0110 | 6 |
| 7 | 0111 | 7 |
| 8 | 1000 | 8 |
| 9 | 1001 | 9 |
| 10 | 1010 | A |
| 11 | 1011 | B |
| 12 | 1100 | C |
| 13 | 1101 | D |
| 14 | 1110 | E |
| 15 | 1111 | F |

Os zeros à esquerda não mudam nada, assim como $0042$ é o mesmo que $42$. Eles estão ali só para alinhar as colunas. Leibniz fazia o mesmo, e pelo mesmo motivo: com as colunas alinhadas, aparece um padrão. A coluna da direita alterna $0, 1, 0, 1$; a seguinte alterna de dois em dois, $0, 0, 1, 1$; a terceira de quatro em quatro; a quarta de oito em oito.

## Da base 10 para a base $b$

Ler um número em outra base é fácil: é só fazer a soma das potências. O caminho de volta pede uma ideia a mais. Como escrever $13$ em binário sem tentativa e erro?

A resposta está na divisão euclidiana. Dividindo um natural $n$ por $b$, encontramos um quociente $q$ e um resto $r$ tais que

$$n = b \cdot q + r, \quad 0 \leq r < b$$

e esse par $q$ e $r$ é único. Agora olhe o que isso diz sobre a escrita em base $b$. Se $n = (d_k \dots d_1 d_0)_b$, então todas as parcelas da soma, menos a última, têm pelo menos um fator $b$:

$$n = b \cdot (d_k \cdot b^{k-1} + \dots + d_1) + d_0$$

E $d_0$, sendo um algarismo da base $b$, está entre $0$ e $b - 1$. Isso é exatamente uma divisão euclidiana por $b$. Como o quociente e o resto são únicos, só sobra uma conclusão: **o último algarismo de $n$ em base $b$ é o resto da divisão de $n$ por $b$**, e o que sobra do número, tirando esse algarismo, é o quociente.

Daí sai o método. Divida $n$ por $b$ e anote o resto: é o algarismo das unidades. Divida o quociente por $b$ e anote o novo resto: é o algarismo seguinte. Repita até o quociente dar zero, o que sempre acontece: como $b$ é pelo menos $2$, cada quociente é menor que o número dividido, e uma sequência de naturais que só diminui tem que chegar ao zero. Os restos, lidos de baixo para cima, são o número em base $b$.

Com o $13$ em base 2:

$$13 = 2 \cdot 6 + 1$$

$$6 = 2 \cdot 3 + 0$$

$$3 = 2 \cdot 1 + 1$$

$$1 = 2 \cdot 0 + 1$$

Lendo os restos de baixo para cima: $13 = (1101)_2$. É o número de Leibniz de novo, como devia ser.

![Divisões sucessivas de 13 por 2: os restos 1, 0, 1, 1, lidos de baixo para cima, formam 1101.](imagens/divisoes-sucessivas.svg)

*As divisões sucessivas de 13 por 2. O primeiro resto é o último algarismo; por isso a leitura é de baixo para cima.*

Funciona com qualquer base. Os $8130$ segundos do cronômetro, divididos por $60$, dão quociente $135$ e resto $30$; dividindo $135$ por $60$, quociente $2$ e resto $15$; e $2$ dividido por $60$ dá quociente $0$ e resto $2$. De baixo para cima: $2$, $15$, $30$, ou seja, 2 h 15 min 30 s.

E o argumento acima prova mais do que o método: como cada algarismo é um resto, e o resto é único, **todo natural tem uma única escrita em base $b$** (sem contar zeros à esquerda). Não existe outro jeito de escrever o $13$ em binário além de $(1101)_2$.

## Por que o computador escolheu o 2

Se o decimal é mais curto, como dizia o próprio Leibniz, por que o computador usa binário?

Porque o computador não "pensa" em números: ele guarda e move sinais físicos. E a coisa mais simples que um circuito consegue fazer é distinguir duas situações. Ligado ou desligado, passa corrente ou não passa, tensão alta ou tensão baixa. Com dois estados, basta chamar um de $0$ e o outro de $1$.

Um circuito que só precisa responder "sim ou não" é bem mais simples de construir do que um que precisasse distinguir dez níveis diferentes, um para cada algarismo decimal. Não vamos entrar na eletrônica, mas a ideia é essa: a máquina escolheu a base que combina com o que ela consegue fazer de forma confiável.

Em 1948, o matemático e engenheiro americano Claude Shannon escreveu, no artigo que fundou a teoria da informação, que um dispositivo com duas posições estáveis, como um relé ou um circuito *flip-flop*, consegue guardar um **bit** de informação. Foi nesse artigo que a palavra apareceu pela primeira vez: Shannon conta que "bit" é a abreviação de *binary digit*, "algarismo binário", e que a palavra foi sugerida pelo estatístico John Tukey.

## Bits e bytes

Um **bit** é um algarismo binário: um $0$ ou um $1$. É a unidade de informação: cabe nele a resposta a uma pergunta de sim ou não.

Quantos valores diferentes cabem em $n$ bits? Com $1$ bit, dois: $0$ e $1$. Com $2$ bits, quatro: $00$, $01$, $10$, $11$. Com $3$ bits, oito.

Repare no padrão. Cada bit novo pode ser $0$ ou $1$, e para cada uma dessas duas escolhas os outros bits continuam podendo formar tudo o que formavam antes. Então cada bit a mais **dobra** a quantidade de valores. Começando com $2$ valores para $1$ bit e dobrando a cada bit, chegamos a

$$n \text{ bits} \longrightarrow 2^n \text{ valores}$$

É a própria definição de potência, $2^{n+1} = 2^n \cdot 2$, funcionando como contagem. O próprio Shannon diz isso no mesmo parágrafo: $N$ dispositivos de duas posições têm $2^N$ estados possíveis.

Contando a partir do zero, os $2^n$ valores vão de $0$ até $2^n - 1$. O maior número de $n$ bits é o que tem todos os bits iguais a $1$.

Bits sozinhos são pequenos demais para o dia a dia, então eles andam em grupos. Um grupo de $8$ bits se chama **byte**, e o NIST, o instituto nacional de padrões e tecnologia dos Estados Unidos, escreve isso de forma direta: $1$ B $= 8$ bit (o símbolo do byte é o B maiúsculo). Num byte cabem

$$2^8 = 256$$

valores, de $0$ a $255$. Guarde o $255$, porque ele vai aparecer nas cores.

## Somando em binário

A soma em binário funciona exatamente como a que você aprendeu na escola, com o "vai um". A diferença é que o grupo se completa no $2$, e não no $10$. Então só existem quatro casos para decorar (e Leibniz tinha razão: é bem menos que a tabuada):

$$0 + 0 = 0 \qquad 0 + 1 = 1 \qquad 1 + 0 = 1 \qquad 1 + 1 = (10)_2$$

O último é o único com novidade. Um mais um dá dois, e dois em binário é $(10)_2$: escreve $0$ e vai um. E se aparecer $1 + 1 + 1$, com o "vai um" da coluna anterior, dá três, que é $(11)_2$: escreve $1$ e vai um.

Vamos somar $(1011)_2 + (110)_2$, coluna por coluna, da direita para a esquerda:

$$
\begin{array}{cccccc}
 & {\scriptstyle 1} & {\scriptstyle 1} & {\scriptstyle 1} & & \\
 & & 1 & 0 & 1 & 1 \\
+ & & & 1 & 1 & 0 \\
\hline
 & 1 & 0 & 0 & 0 & 1
\end{array}
$$

- coluna 1: $1 + 0 = 1$, escreve $1$;
- coluna 2: $1 + 1 = (10)_2$, escreve $0$ e vai um;
- coluna 3: $0 + 1 + 1 = (10)_2$, escreve $0$ e vai um;
- coluna 4: $1 + 0 + 1 = (10)_2$, escreve $0$ e vai um, que desce sozinho para a coluna 5.

O resultado é $(10001)_2$. Para conferir, passe tudo para decimal: $(1011)_2 = 11$, $(110)_2 = 6$ e $(10001)_2 = 16 + 1 = 17$. De fato, $11 + 6 = 17$.

## Hexadecimal: o binário abreviado

Binário é ótimo para a máquina e péssimo para gente. O número $255$, que em decimal tem três algarismos, em binário vira $(11111111)_2$. Tente ditar isso por telefone.

A saída é a base 16, o **hexadecimal**, aquela que Leibniz dizia que seria ainda mais vantajosa. Ela precisa de dezesseis algarismos, e como só temos dez, entram as letras: $A = 10$, $B = 11$, $C = 12$, $D = 13$, $E = 14$ e $F = 15$. Volte na tabela de 0 a 15 e olhe a terceira coluna.

O motivo de o computador gostar da base 16 é que $16 = 2^4$. Com $4$ bits dá para escrever $2^4 = 16$ valores, de $(0000)_2$ a $(1111)_2$, que são justamente os dezesseis algarismos hexadecimais, de $0$ a $F$. Então **cada algarismo hexadecimal corresponde a exatamente 4 bits**, e a conversão entre as duas bases não precisa de conta nenhuma: separe o binário em grupos de 4, da direita para a esquerda, e troque cada grupo pelo algarismo da tabela.

$$(1101\,0110)_2 = (D6)_{16}$$

porque $(1101)_2 = 13 = D$ e $(0110)_2 = 6$. Para conferir em decimal: $(D6)_{16} = 13 \cdot 16 + 6 = 214$.

Um byte tem $8$ bits, ou seja, dois grupos de 4. Por isso **um byte é sempre escrito com dois algarismos hexadecimais**, de $00$ a $FF$. E $(FF)_{16} = 15 \cdot 16 + 15 = 255$, o maior valor que cabe num byte.

### As cores do CSS

Agora dá para ler o `#000000` das capas. Em CSS, a linguagem que define a aparência das páginas da web, uma cor pode ser escrita com `#` seguido de seis algarismos hexadecimais. A especificação do W3C diz como ler esses seis algarismos: o primeiro par é a quantidade de vermelho, o segundo a de verde e o terceiro a de azul, cada um indo de $00$, o mínimo, até $FF$, o máximo, que é $255$ em decimal. As letras podem ser maiúsculas ou minúsculas.

Ou seja, cada cor são três bytes, um por canal:

- `#000000`: nada de vermelho, nada de verde, nada de azul. É o preto.
- `#FFFFFF`: tudo no máximo. É o branco.
- `#00FF00`: só verde, no máximo. É o exemplo que a própria especificação usa.

Quantas cores dá para escrever assim? São $6$ algarismos hexadecimais, ou $24$ bits, então

$$16^6 = 2^{24} = 16\,777\,216$$

cores, os "cerca de 17 milhões" que a especificação menciona.

> **Para programadores: bases em Python**
>
> O Python já traz as conversões prontas. `bin` e `hex` escrevem um inteiro em binário e em hexadecimal, com os prefixos `0b` e `0x` para indicar a base. `int` com dois argumentos faz o caminho de volta, e aceita qualquer base de 2 a 36 (as letras de `a` a `z` fazem o papel dos algarismos de 10 a 35).
>
> ```python
> print(bin(13))           # 0b1101
> print(hex(255))          # 0xff
> print(int('1101', 2))    # 13
> print(int('ff', 16))     # 255
> print(bin(0b1011 + 0b110))  # 0b10001
> ```
>
> Os mesmos prefixos servem para escrever números direto no código: `0b1011` é o onze escrito em binário, e é por isso que a última linha funciona. Repare também que `hex` usa letras minúsculas. E se você quiser ver as divisões sucessivas funcionando, elas cabem em poucas linhas:
>
> ```python
> def para_base(n, b):
>     digitos = []
>     while n > 0:
>         n, r = divmod(n, b)
>         digitos.append(r)
>     return digitos[::-1]
>
> print(para_base(13, 2))     # [1, 1, 0, 1]
> print(para_base(8130, 60))  # [2, 15, 30]
> ```
>
> `divmod(n, b)` devolve o quociente e o resto da divisão de `n` por `b`. Os restos são guardados na ordem em que aparecem e, no fim, `[::-1]` inverte a lista: é o "ler de baixo para cima".

## Resumo

| Base | Algarismos | A posição $i$ vale | Onde aparece |
|---|---|---|---|
| 2 (binário) | $0$ e $1$ | $2^i$ | memória e circuitos do computador |
| 10 (decimal) | $0$ a $9$ | $10^i$ | no dia a dia |
| 16 (hexadecimal) | $0$ a $9$ e $A$ a $F$ | $16^i$ | cores do CSS e bytes |
| 60 (sexagesimal) | $0$ a $59$ | $60^i$ | minutos e segundos do relógio |

- Em base $b$: $(d_k \dots d_1 d_0)_b = \sum_{i=0}^{k} d_i \cdot b^i$.
- Da base 10 para a base $b$: divisões sucessivas por $b$, restos lidos de baixo para cima. Funciona porque o último algarismo é o resto da divisão euclidiana por $b$.
- $n$ bits guardam $2^n$ valores, de $0$ a $2^n - 1$. Um byte são $8$ bits: $256$ valores.
- Um algarismo hexadecimal são $4$ bits; um byte são dois algarismos hexadecimais.

## Exercícios

1. Escreva $(101101)_2$ em decimal.
2. Escreva $100$ em binário, por divisões sucessivas.
3. Quantos segundos tem 1 h 1 min 1 s? Que base você usou?
4. Some $(1101)_2 + (111)_2$ em binário e confira o resultado em decimal.
5. Escreva $(11111111)_2$ em hexadecimal. Que cor é `#FF0000`?
6. Quantos valores cabem em $16$ bits? Qual é o maior deles?
7. Explique, usando a divisão euclidiana, por que um número é par exatamente quando termina em $0$ na escrita binária.

**Respostas.** 1: $32 + 8 + 4 + 1 = 45$. 2: $(1100100)_2$. 3: $1 \cdot 60^2 + 1 \cdot 60 + 1 = 3661$ segundos, em base 60. 4: $(10100)_2$; em decimal, $13 + 7 = 20$. 5: $(FF)_{16}$; vermelho no máximo, sem verde e sem azul, ou seja, vermelho puro. 6: $2^{16} = 65\,536$ valores; o maior é $65\,535$. 7: o último algarismo binário é o resto da divisão por $2$, e um número é par exatamente quando esse resto é $0$.

## Concluindo

Começamos com uma piada, e agora ela tem graça: em base 2, $10$ é dois, então existem mesmo dois tipos de pessoas. Mas a ideia por trás dela vai bem além da piada. Um número não é a sua escrita. O treze é o mesmo treze em $13$, em $(1101)_2$ e em $(D)_{16}$; só muda a base, e a base é uma escolha.

Os babilônios escolheram 60, os indianos escolheram 10 e o computador escolheu 2, porque é o que um circuito sabe fazer bem. Leibniz enxergou a beleza do 0 e do 1 muito antes de existir uma máquina para aproveitá-la, e ainda disse que contar de dezesseis em dezesseis seria mais vantajoso que de dez em dez. As capas deste site, em `#000000` e `#FFFFFF`, estão escritas justamente nessa base.

Ficou faltando uma coisa: até aqui, só escrevemos números inteiros em binário. E as frações? Como se escreve $0{,}1$ só com zeros e uns? A resposta é mais estranha do que parece, e é por causa dela que, no Python, `0.1 + 0.2` dá `0.30000000000000004`. Esse é o assunto do artigo sobre [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula).

Até a próxima!

## Fontes

- [Leibniz, *Explication de l'Arithmétique Binaire* (1703), tradução de L. Strickland](https://www.leibniz-translations.com/binary): o artigo de 1703, os exemplos em binário e as figuras de Fuxi.
- [MacTutor: Gottfried Leibniz](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/): o sistema binário pronto por volta de 1679 e publicado só depois.
- [MacTutor: Zero](https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/): o numeral decimal posicional com zero da inscrição de Gwalior (876).
- [Shannon, *A Mathematical Theory of Communication* (1948)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf): a palavra "bit" e a sugestão de Tukey, na nota de rodapé da introdução.
- [NIST: Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html): $1\ \text{B} = 8\ \text{bit}$.
- [W3C, CSS Color Module Level 4](https://www.w3.org/TR/css-color-4/): as cores em `#RRGGBB`.
