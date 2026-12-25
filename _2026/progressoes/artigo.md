---
titulo: "Como somar de 1 a 100 sem somar cem vezes? Progressões aritméticas e geométricas"
slug: como-somar-de-1-a-100-sem-somar-cem-vezes-progressoes-aritmeticas-e-geometricas
descricao: "Como Gauss somou de 1 a 100 em segundos: progressões aritméticas e geométricas, as fórmulas da soma com prova e a soma infinita que termina em um número."
serie: matematica-basica
ordem: 11
tags: [matemática]
requisitos: [por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, o-que-o-taximetro-calcula-funcoes-e-graficos, em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, o-que-o-velocimetro-mede-num-instante-limite-e-derivada]
data: "2027-01-04"
status: pronto
---

Aos sete anos, Carl Friedrich Gauss entrou na escola, e o talento dele foi notado quase de imediato. A biografia dele no MacTutor, o arquivo de história da matemática da Universidade de St Andrews, conta que o professor, Büttner, e o assistente dele, Martin Bartels, ficaram espantados quando o menino somou os inteiros de 1 a 100 quase na hora.

O truque foi perceber que a soma não tinha cem parcelas soltas. Tinha 50 pares de números, e cada par somava 101.

Você consegue fazer o mesmo? Antes de continuar, tente somar $1 + 2 + 3 + \dots + 10$ sem ir somando um a um. Dá para fazer em duas contas.

Neste artigo vamos ver de onde sai esse truque e por que ele sempre funciona. Depois vamos trocar a soma pela multiplicação: uma dívida que dobra todo mês, um depósito que rende juros, e uma soma com infinitos termos que termina num número finito. No fim, você vai ter duas fórmulas provadas e uma resposta para a pergunta "quanto vale $0{,}999\dots$?".

Então pegue papel e caneta, e vamos lá.

## Uma lista com ordem

Uma **sequência** é uma lista de números em ordem: o primeiro, o segundo, o terceiro, e assim por diante. Cada número da lista é um **termo**, e o que dá nome a ele é a posição. Escrevemos $a_1$ para o primeiro termo, $a_2$ para o segundo, $a_3$ para o terceiro, e $a_n$ para o de posição $n$.

O número escrito embaixo, o **índice**, só diz a posição. Então $a_3$ lê-se "a três" e é o terceiro termo, e não $a$ vezes $3$.

Se você leu o artigo sobre [funções e gráficos](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos), já conhece essa ideia com outro nome: uma sequência é uma função cujo domínio são os naturais positivos, $\mathbb{N}^* = \{1, 2, 3, \dots\}$. A entrada é a posição $n$, e a saída é o termo $a_n$.

A fórmula que dá qualquer termo a partir da posição se chama **termo geral**. Para a sequência dos números pares, $2, 4, 6, 8, \dots$, o termo geral é $a_n = 2n$.

Existem sequências de todo tipo. Neste artigo vamos olhar para duas, as mais comuns e as mais úteis: aquelas em que cada termo sai do anterior somando sempre o mesmo número, e aquelas em que cada termo sai do anterior multiplicando sempre pelo mesmo número.

## Progressão aritmética: somar sempre o mesmo

Pense numa escada com degraus de $18\ \text{cm}$. A altura de cada degrau, medida a partir do chão, forma a lista $18, 36, 54, 72, \dots$. Ou numa mensalidade de $300$ reais que sobe $50$ reais a cada mês: $300, 350, 400, 450, \dots$.

Nos dois casos, cada termo é o anterior mais um número fixo. Uma sequência assim é uma **progressão aritmética**, ou **PA**, e o número fixo é a **razão**, que chamamos de $r$:

$$a_{n+1} = a_n + r$$

Na escada, $r = 18$. Na mensalidade, $r = 50$. A razão pode ser negativa, como em $20, 17, 14, 11, \dots$, que tem $r = -3$, e pode ser zero, como em $7, 7, 7, \dots$.

### O termo geral da PA

Para chegar do primeiro termo ao de posição $n$, damos $n - 1$ passos, e cada passo soma $r$. Então:

$$a_n = a_1 + (n - 1) \cdot r$$

Na mensalidade, o 10º mês custa $a_{10} = 300 + 9 \cdot 50 = 750$ reais.

Repare numa coisa. Se arrumarmos a fórmula, ela vira $a_n = r \cdot n + (a_1 - r)$, que é uma função afim de $n$, com inclinação $r$ e valor inicial $a_1 - r$ (o termo que estaria na posição $0$). A PA é a função afim do artigo de funções, só que olhada apenas nos naturais: o gráfico é uma fila de pontos soltos em cima de uma reta. Somar sempre o mesmo é o mesmo que crescer a uma taxa constante.

## A soma de Gauss

Vamos à pergunta do começo. Como somar $1 + 2 + 3 + \dots + 100$ sem fazer cem somas?

Chame o resultado de $S$. A ideia é escrever a soma duas vezes, a segunda de trás para frente, e somar as duas coluna por coluna:

$$S = 1 + 2 + 3 + \dots + 98 + 99 + 100$$

$$S = 100 + 99 + 98 + \dots + 3 + 2 + 1$$

Lado a lado, cada coluna soma $101$: $1 + 100$, $2 + 99$, $3 + 98$, e assim até $100 + 1$. São $100$ colunas iguais, então $2S = 100 \cdot 101$ e

$$S = \frac{100 \cdot 101}{2} = 5050$$

Gauss não precisou escrever nada disso. Ele viu os pares de cabeça, e é por isso que a história é famosa. Mas o desenho abaixo mostra a mesma ideia com bolinhas, para a soma $1 + 2 + 3 + 4 + 5$.

![Cinco linhas de bolinhas. A linha de cima tem uma bolinha cheia e cinco vazias, a de baixo tem cinco cheias e uma vazia. As cheias formam uma escada, as vazias formam a escada de ponta-cabeça, e juntas preenchem um retângulo de 5 por 6.](imagens/gauss.svg)

As bolinhas cheias formam uma escada com $1 + 2 + 3 + 4 + 5$ bolinhas. As vazias formam a mesma escada de ponta-cabeça. Juntas, preenchem um retângulo de $5$ linhas por $6$ colunas, ou seja, $30$ bolinhas. Cada escada é metade disso: $S = 15$.

### Vale para qualquer PA

O truque não depende de os termos serem $1, 2, 3, \dots$. Funciona para qualquer PA, e dá para provar.

Numa PA com $n$ termos, some o termo de posição $k$, contado do começo, com o termo de posição $k$ contado do fim, que é o $a_{n+1-k}$. Pelo termo geral:

$$a_k = a_1 + (k - 1) \cdot r \qquad\text{e}\qquad a_{n+1-k} = a_1 + (n - k) \cdot r$$

Somando as duas:

$$a_k + a_{n+1-k} = 2a_1 + (n - 1) \cdot r = a_1 + \big(a_1 + (n - 1) \cdot r\big) = a_1 + a_n$$

Isso não depende de $k$. Todo par, o primeiro com o último, o segundo com o penúltimo, e assim por diante, soma $a_1 + a_n$. Escrevendo a soma duas vezes e juntando coluna por coluna, saem $n$ colunas iguais, cada uma valendo $a_1 + a_n$. Logo $2S_n = n \cdot (a_1 + a_n)$, e:

$$S_n = \frac{n \cdot (a_1 + a_n)}{2}$$

Em palavras: **a soma de uma PA é o número de termos vezes a média do primeiro com o último.** Para $1$ a $100$, a média de $1$ e $100$ é $50{,}5$, e $100 \cdot 50{,}5 = 5050$.

Para escrever essa soma de forma curta, usamos o mesmo $\sum$ do artigo sobre [bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), que quer dizer "some tudo isto, com $k$ indo de $1$ até $n$":

$$S_n = \sum_{k=1}^{n} a_k$$

### Um bônus: a soma dos ímpares

Os números ímpares $1, 3, 5, 7, \dots$ formam uma PA de razão $2$, com termo geral $a_n = 2n - 1$. Aplicando a fórmula à soma dos $n$ primeiros:

$$S_n = \frac{n \cdot (1 + (2n - 1))}{2} = \frac{n \cdot 2n}{2} = n^2$$

A soma dos $n$ primeiros ímpares é sempre um quadrado perfeito: $1$, $1 + 3 = 4$, $1 + 3 + 5 = 9$, $1 + 3 + 5 + 7 = 16$. Dá para ver assim: cada ímpar novo é uma quina em forma de L que completa o próximo quadrado.

## Progressão geométrica: multiplicar sempre pelo mesmo

Agora troque a soma pela multiplicação. Suponha uma dívida de $100$ reais que dobra todo mês: $100, 200, 400, 800, \dots$. Cada termo é o anterior vezes $2$.

Uma sequência assim é uma **progressão geométrica**, ou **PG**, e o número fixo é a **razão**, que aqui chamamos de $q$:

$$a_{n+1} = q \cdot a_n$$

Na dívida, $q = 2$. Se a razão fosse $\frac{1}{2}$, teríamos $100, 50, 25, \dots$: uma PG que encolhe. E se fosse $-2$, os termos alternariam de sinal: $1, -2, 4, -8, \dots$.

O termo geral sai do mesmo raciocínio da PA, mas agora cada passo multiplica por $q$. Do primeiro termo ao de posição $n$ são $n - 1$ multiplicações:

$$a_n = a_1 \cdot q^{n-1}$$

Na dívida, depois de 6 meses o valor é $a_7 = 100 \cdot 2^6 = 6400$ reais (o sétimo termo vem depois de seis dobras).

A diferença para a PA é a mesma diferença entre a função afim e a [exponencial](/articles/em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo): a razão $q$ faz o papel da base. Para $q > 0$ e $q \neq 1$, rearrumando, $a_n = \frac{a_1}{q} \cdot q^n$, uma exponencial de base $q$ olhada só nos naturais. Com $q < 0$ os termos alternam de sinal, e já não há uma exponencial no sentido daquele artigo.

| | PA | PG |
|---|---|---|
| Cada termo vem do anterior | somando $r$ | multiplicando por $q$ |
| Termo geral | $a_1 + (n - 1) \cdot r$ | $a_1 \cdot q^{n-1}$ |
| Função correspondente | afim (reta) | exponencial (curva) |
| Crescimento | o mesmo valor a cada passo | a mesma porcentagem a cada passo |

## A soma da PG finita

Quando escrevemos $1 + 2 + 4 + 8 + \dots + 2^{n-1}$, estamos somando uma PG de razão $2$. No artigo de [potências e raízes](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes), o tabuleiro de xadrez trouxe exatamente essa soma, e o resultado foi $2^n - 1$. Vamos agora ver que isso é um caso particular de uma fórmula que vale para qualquer PG.

A soma dos $n$ primeiros termos é

$$S_n = a_1 + a_1 q + a_1 q^2 + \dots + a_1 q^{n-1}$$

Aqui entra um truque parecido com o de Gauss, mas com outra ferramenta: multiplicar tudo por $q$. Cada termo vira o termo seguinte:

$$q \cdot S_n = a_1 q + a_1 q^2 + a_1 q^3 + \dots + a_1 q^{n}$$

Agora subtraia a primeira linha da segunda. Quase todos os termos aparecem nas duas e se cancelam. Sobram só o último da segunda e o primeiro da primeira:

$$q \cdot S_n - S_n = a_1 q^n - a_1$$

Colocando $S_n$ em evidência, $S_n \cdot (q - 1) = a_1 \cdot (q^n - 1)$. Se $q \neq 1$, podemos dividir os dois lados por $q - 1$ (dividir por zero não pode, como vimos no artigo sobre os [axiomas da aritmética](/articles/os-axiomas-por-tras-da-aritmetica)):

$$S_n = a_1 \cdot \frac{q^n - 1}{q - 1} \qquad (q \neq 1)$$

E se $q = 1$? Aí todos os termos são iguais a $a_1$, e a soma é simplesmente $S_n = n \cdot a_1$. É por isso que a fórmula precisa do aviso $q \neq 1$.

Conferindo com o xadrez: $a_1 = 1$ e $q = 2$ dão $S_n = \frac{2^n - 1}{2 - 1} = 2^n - 1$. Era isso mesmo.

Esse resultado também aparece dentro do computador. Um número de $8$ bits, como vimos em bases numéricas, vale no máximo $128 + 64 + 32 + 16 + 8 + 4 + 2 + 1$, que é uma PG de razão $2$ com $8$ termos. A soma é $2^8 - 1 = 255$.

### Juros com depósito mensal

Uma aplicação do dia a dia: você deposita $100$ reais no fim de cada mês numa poupança que rende $1\%$ ao mês. Quanto tem depois de $12$ meses?

O último depósito ainda não rendeu nada: vale $100$. O penúltimo rendeu um mês e vale $100 \cdot 1{,}01$. O anterior rendeu dois meses e vale $100 \cdot 1{,}01^2$, e assim até o primeiro, que rendeu onze meses. O total é uma PG de $12$ termos, com $a_1 = 100$ e $q = 1{,}01$:

$$S_{12} = 100 \cdot \frac{1{,}01^{12} - 1}{1{,}01 - 1} \approx 1268{,}25$$

São $1268{,}25$ reais, dos quais $1200$ foram depositados e $68{,}25$ vieram de juros. Fazer essa conta somando doze parcelas a mão é possível. Fazer com $360$ parcelas, num financiamento, já não é.

## E se a lista nunca acabar?

Agora, a parte que surpreende. Considere a soma

$$\frac{1}{2} + \frac{1}{4} + \frac{1}{8} + \frac{1}{16} + \dots$$

que continua para sempre, cada termo a metade do anterior. Será que ela passa de qualquer número? Olhe o desenho.

![Um quadrado dividido em pedaços: a metade da esquerda, depois um quarto no canto superior direito, um oitavo, um dezesseis avos, e assim por diante, cada pedaço a metade do anterior, até preencher o quadrado inteiro.](imagens/quadrado.svg)

Cada pedaço novo ocupa metade do que ainda faltava. Por mais pedaços que você acrescente, nunca passa do quadrado inteiro, e a cada passo chega mais perto dele. Então essa soma infinita vale $1$.

Para tratar isso com a fórmula, volte à soma finita e reescreva-a multiplicando em cima e embaixo por $-1$:

$$S_n = a_1 \cdot \frac{1 - q^n}{1 - q}$$

O que muda quando $n$ cresce é só o $q^n$. Veja o que acontece com ele quando $q$ está entre $-1$ e $1$:

| $n$ | $0{,}5^n$ | $0{,}9^n$ |
|---|---|---|
| $10$ | $0{,}000\,98$ | $0{,}349$ |
| $100$ | $7{,}9 \times 10^{-31}$ | $0{,}000\,026\,6$ |
| $200$ | $6{,}2 \times 10^{-61}$ | $7{,}1 \times 10^{-10}$ |

Quanto maior o $n$, mais perto de zero fica $q^n$. É a mesma ideia de **limite** do artigo sobre [limite e derivada](/articles/o-que-o-velocimetro-mede-num-instante-limite-e-derivada): olhar para onde os valores se aproximam, sem exigir que cheguem lá. Quando $q^n$ se aproxima de zero, a fórmula se aproxima de

$$S = \frac{a_1}{1 - q} \qquad (-1 < q < 1)$$

Para o quadrado, $a_1 = \frac{1}{2}$ e $q = \frac{1}{2}$: $S = \frac{1/2}{1 - 1/2} = 1$. Bate com o desenho.

Não vamos formalizar isso aqui: fica a ideia de aproximação, a mesma do artigo de limite. O que importa é o critério: **só dá para somar infinitos termos de uma PG (com $a_1 \neq 0$) quando $-1 < q < 1$**. Se $q \geq 1$, os termos não encolhem e as somas parciais não se aproximam de número nenhum: crescem sem parar, em módulo. Se $q \leq -1$, a soma fica oscilando e não se acalma em número nenhum: com $q = -1$, as somas parciais de $1 - 1 + 1 - 1 + \dots$ alternam entre $1$ e $0$.

### Quanto vale 0,999...?

No artigo de axiomas, vimos que as dízimas periódicas são racionais, mas não mostramos como achar a fração. Agora dá. O número $0{,}999\dots$ é a soma

$$\frac{9}{10} + \frac{9}{100} + \frac{9}{1000} + \dots$$

que é uma PG com $a_1 = \frac{9}{10}$ e $q = \frac{1}{10}$. Então

$$0{,}999\dots = \frac{9/10}{1 - 1/10} = \frac{9/10}{9/10} = 1$$

Sim, $0{,}999\dots$ é **exatamente** $1$. Não é "quase um": são duas formas de escrever o mesmo número. E o mesmo método dá $0{,}333\dots = \frac{3/10}{9/10} = \frac{1}{3}$, como já tínhamos dito.

### Arquimedes e o segmento de parábola

A soma de uma PG já aparece na Grécia antiga. No século III a.C., Arquimedes quis calcular a área de um segmento de parábola, a região entre a curva e uma corda. No prefácio da *Quadratura da parábola*, dirigido a Dositeu, ele anuncia que qualquer segmento assim vale quatro terços do triângulo que tem a mesma base e a mesma altura.

No caminho, ele precisou somar áreas em que cada uma é um quarto da anterior. Na Proposição 23 da *Quadratura da parábola*, na tradução de Thomas Heath, ele prova que, dadas áreas $A, B, C, \dots, Z$ em que cada uma é o quádruplo da seguinte,

$$A + B + C + \dots + Z + \frac{1}{3}Z = \frac{4}{3}A$$

Compare com a nossa fórmula, para $q = \frac{1}{4}$, com $A$ no papel de $a_1$ e $Z$ no de $a_n$. Ela dá $S_n = \frac{4}{3} A - \frac{1}{3} Z$, que é a mesma igualdade escrita de outro jeito.

Arquimedes não falava em limite: a igualdade vale para qualquer quantidade de termos. Na aplicação, $A$ é a área do triângulo inscrito no segmento, e o resto da prova, pelo método da exaustão, conclui que o segmento vale $\frac{4}{3}A$.

> **Para programadores: o laço e a fórmula**
>
> Somar de $1$ a $n$ com um laço faz $n$ somas. A fórmula faz uma conta só, por maior que seja $n$. É a mesma diferença de custo que vimos na [busca binária](/articles/como-achar-um-nome-entre-um-milhao-em-vinte-passos): um algoritmo cresce junto com o tamanho da entrada, o outro não.
>
> ```python
> >>> sum(range(1, 101))
> 5050
> >>> n = 100
> >>> n * (n + 1) // 2
> 5050
> >>> sum(2**k for k in range(8))
> 255
> >>> 2**8 - 1
> 255
> ```
>
> A divisão `//` aqui é exata, porque dentre dois naturais seguidos um deles é par. E a soma infinita de $\frac{1}{2}$ em $\frac{1}{2}$ também aparece no [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula): depois de algumas dezenas de termos, o que falta é menor que a distância entre dois doubles vizinhos de $2$, e o resultado arredonda para $2$.
>
> ```python
> >>> sum(0.5**k for k in range(60))
> 2.0
> ```

## Resumo

| | PA | PG |
|---|---|---|
| Definição | $a_{n+1} = a_n + r$ | $a_{n+1} = q \cdot a_n$ |
| Termo geral | $a_n = a_1 + (n - 1) \cdot r$ | $a_n = a_1 \cdot q^{n-1}$ |
| Soma dos $n$ primeiros | $S_n = \dfrac{n \cdot (a_1 + a_n)}{2}$ | $S_n = a_1 \cdot \dfrac{q^n - 1}{q - 1}$, com $q \neq 1$ |
| Soma infinita | não existe, a menos que todos os termos sejam $0$ | $S = \dfrac{a_1}{1 - q}$, só se $-1 < q < 1$ (com $a_1 \neq 0$) |

## Exercícios

1. Calcule a soma dos múltiplos de $3$ de $3$ até $300$.

   ::: resposta
   Os múltiplos de $3$ de $3$ a $300$ formam uma PA com $a_1 = 3$, $a_n = 300$ e $r = 3$. O número de termos é $n = \frac{300}{3} = 100$. Então $S = \frac{100 \cdot (3 + 300)}{2} = 15150$.
   :::

2. Uma PA tem $a_1 = 7$ e razão $4$. Qual é o $a_{20}$, e qual é a soma dos $20$ primeiros termos?

   ::: resposta
   $a_{20} = 7 + 19 \cdot 4 = 83$. A soma é $S_{20} = \frac{20 \cdot (7 + 83)}{2} = 900$.
   :::

3. Numa PA, $a_3 = 11$ e $a_7 = 23$. Ache a razão e o primeiro termo.

   ::: resposta
   Do $a_3$ ao $a_7$ são $4$ passos, e o valor sobe $23 - 11 = 12$. Logo $4r = 12$ e $r = 3$. Voltando dois passos a partir do $a_3$, $a_1 = 11 - 2 \cdot 3 = 5$.
   :::

4. Some os números ímpares de $1$ a $99$.

   ::: resposta
   Os ímpares de $1$ a $99$ são os $50$ primeiros ímpares ($a_{50} = 2 \cdot 50 - 1 = 99$). A soma dos $n$ primeiros ímpares é $n^2$, então o resultado é $50^2 = 2500$.
   :::

5. Uma PG começa em $3$ e tem razão $2$. Qual é o $a_{10}$, e qual é a soma dos $10$ primeiros termos?

   ::: resposta
   $a_{10} = 3 \cdot 2^9 = 1536$. A soma é $S_{10} = 3 \cdot \frac{2^{10} - 1}{2 - 1} = 3 \cdot 1023 = 3069$.
   :::

6. Você deposita $200$ reais no fim de cada mês numa aplicação que rende $0{,}5\%$ ao mês. Quanto tem depois de $24$ meses? (Use uma calculadora para a potência.)

   ::: resposta
   É uma PG com $a_1 = 200$, $q = 1{,}005$ e $n = 24$. $S_{24} = 200 \cdot \frac{1{,}005^{24} - 1}{0{,}005} \approx 5086{,}39$ reais.
   :::

7. Escreva $0{,}2727\dots$ como fração.

   ::: resposta
   É $\frac{27}{100} + \frac{27}{10\,000} + \dots$, uma PG com $a_1 = \frac{27}{100}$ e $q = \frac{1}{100}$. A soma é $\frac{27/100}{1 - 1/100} = \frac{27/100}{99/100} = \frac{27}{99} = \frac{3}{11}$.
   :::

8. Uma bola é solta de $10\ \text{m}$ de altura. A cada quique, ela sobe $60\%$ da altura de onde caiu. Se ela quicasse infinitas vezes, qual seria a distância total percorrida?

   ::: resposta
   A primeira descida tem $10$ m. Depois, cada altura de subida (que se repete na descida seguinte) é $60\%$ da anterior: $6$, $3{,}6$, $2{,}16$, ... Cada uma conta duas vezes, subindo e descendo. As alturas formam uma PG com $a_1 = 6$ e $q = 0{,}6$, de soma $\frac{6}{1 - 0{,}6} = 15$. A distância total é $10 + 2 \cdot 15 = 40$ metros.
   :::

## Concluindo

Começamos com um menino que somou de 1 a 100 em segundos, e a explicação coube em uma ideia: escrever a soma duas vezes, de trás para frente, e perceber que todas as colunas dão o mesmo resultado. Essa ideia vale para qualquer PA, e provamos que vale.

Do outro lado, a PG pede um truque diferente, multiplicar por $q$ e subtrair, e entrega a soma de qualquer número de termos, inclusive o $2^n - 1$ do xadrez e do byte. Quando a razão está entre $-1$ e $1$, a soma pode ter infinitos termos e ainda assim terminar num número. É o que faz $0{,}999\dots$ ser igual a $1$, e foi o que levou Arquimedes à área da parábola.

Mais adiante na série, essas somas voltam sempre que algo cresce ou encolhe a uma taxa constante, e o $2^n$ reaparece na contagem de possibilidades.

Até a próxima!

## Fontes

- [OpenStax, *Precalculus 2e*, 11.2 Arithmetic Sequences](https://openstax.org/books/precalculus-2e/pages/11-2-arithmetic-sequences): definição de PA, razão e termo geral, e a PA como função linear sobre os naturais.
- [OpenStax, *Precalculus 2e*, 11.3 Geometric Sequences](https://openstax.org/books/precalculus-2e/pages/11-3-geometric-sequences): definição de PG, razão e termo geral, e a PG como função exponencial sobre os naturais.
- [OpenStax, *Precalculus 2e*, 11.4 Series and Their Notations](https://openstax.org/books/precalculus-2e/pages/11-4-series-and-their-notations): soma de PA (escrevendo a soma de trás para frente), soma de PG finita e soma infinita quando $|r| < 1$.
- [MacTutor, Carl Friedrich Gauss](https://mathshistory.st-andrews.ac.uk/Biographies/Gauss/): a soma de 1 a 100, com 50 pares de soma 101, e a idade de sete anos.
- [Heath, *The Works of Archimedes* (1897), no Internet Archive](https://archive.org/details/worksofarchimede029517mbp): a carta a Dositeu (o segmento de parábola vale quatro terços do triângulo) e o enunciado da Proposição 23 da *Quadratura da parábola*.
- Iezzi e outros, *Fundamentos de Matemática Elementar*, volume 4 (Atual), capítulos II e III (Progressão aritmética; Progressão geométrica): termo geral, soma dos termos da PA e da PG finita, soma da PG infinita.
