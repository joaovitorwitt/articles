---
titulo: "Por que um número elevado a zero dá 1? Potências e raízes"
slug: por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes
descricao: "Do tabuleiro de xadrez às raízes: as propriedades das potências provadas a partir da definição, e por que a⁰ = 1 e a⁻¹ = 1/a não são regras para decorar."
serie: matematica-basica
ordem: 3
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos]
data: "2026-10-19"
status: pronto
---

Conta uma lenda que o inventor do xadrez foi chamado pelo rei para escolher a sua recompensa. O pedido parecia modesto: um grão de trigo na primeira casa do tabuleiro, dois na segunda, quatro na terceira, oito na quarta, e assim por diante, sempre dobrando, até a última casa.

O rei achou graça e mandou buscar um saco de trigo. Não deu. Nem o celeiro do reino inteiro deu.

Faça as contas. A casa 64 sozinha recebe $2^{63}$ grãos, e o tabuleiro inteiro soma

$$2^{64} - 1 = 18\,446\,744\,073\,709\,551\,615$$

grãos. São mais de 18 quintilhões. A origem dessa história é incerta, e ela aparece com nomes e finais diferentes em cada versão. Mas a matemática dela é verdadeira, e é o assunto deste artigo: o que acontece quando você multiplica um número por ele mesmo, de novo e de novo.

Você provavelmente já sabe que $2^3 = 8$. Também já ouviu que "todo número elevado a zero dá 1" (quase todo, como vamos ver) e que "expoente negativo inverte". Mas por quê? Quem decidiu? No [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), vimos que menos com menos dá mais porque as regras obrigam. Com as potências acontece a mesma coisa: $a^0 = 1$ tem um motivo, e ele é simples. É a única escolha que não quebra todo o resto.

Então pegue papel e caneta, e vamos lá.

## Uma breve história da notação

A ideia de multiplicar um número por ele mesmo é antiga. A notação que usamos hoje, com o expoente pequeno lá no alto, é bem mais nova, e foi montada aos poucos ao longo de uns três séculos.

No século XIV, o francês Nicole Oresme, num livro chamado *De proportionibus proportionum*, fez o primeiro uso conhecido de um **expoente fracionário**. Só que sem nada parecido com a notação de hoje, e a ideia passou despercebida por muito tempo.

Em 1484, em Lyon, Nicolas Chuquet terminou o *Triparty en la science des nombres*. Ele escrevia o expoente pequeno, no alto, ao lado do coeficiente, mas sem a letra: o que hoje escrevemos $12x^3$, ele escrevia $12^3$. E é no *Triparty* que aparecem, pela primeira vez, o **expoente zero** e os **expoentes negativos**. O azar de Chuquet foi que o livro ficou em manuscrito: só foi impresso em 1880, quase 400 anos depois.

Lembra de Michael Stifel, o alemão que chamava os negativos de "números absurdos"? Na mesma *Arithmetica integra*, de 1544, ele pôs lado a lado as sequências $1, 2, 3, 4, 5$ e $2, 4, 8, 16, 32$ e as estendeu para trás: ao $0$ corresponde o $1$, ao $-1$ corresponde $\frac{1}{2}$, ao $-2$ corresponde $\frac{1}{4}$. Guarde essa correspondência, porque ela já aponta para a resposta da pergunta do título.

Por fim, em 1637, René Descartes publicou *La Géométrie* usando $a^3$, $a^4$ e assim por diante, com o expoente elevado, como fazemos hoje. Curiosamente, ele quase nunca escrevia $a^2$: preferia $aa$, que ocupa o mesmo espaço. Os expoentes negativos e fracionários nessa notação só apareceram com Newton, numa carta de 1676.

## Potência de expoente natural

### A definição

Comecemos pelo caso mais simples: o expoente é um natural maior que zero. A ideia todo mundo conhece, $a^4 = a \cdot a \cdot a \cdot a$. Mas esses três pontinhos escondem um problema: o que exatamente quer dizer "e assim por diante"? Para provar alguma coisa, precisamos de uma definição sem reticências.

**Definição.** Para todo $a \in \mathbb{R}$ e todo $n \in \mathbb{N}^*$:

$$a^1 = a \qquad \text{e} \qquad a^{n+1} = a^n \cdot a$$

O número $a$ é a **base**, $n$ é o **expoente** e o resultado $a^n$ é a **potência**. Lemos $a^n$ como "$a$ elevado a $n$" ou "$a$ à $n$-ésima potência". Para os expoentes $2$ e $3$ há nomes especiais: $a^2$ é "$a$ ao quadrado" e $a^3$ é "$a$ ao cubo".

Esse tipo de definição se chama **definição por recorrência**: cada potência é definida a partir da anterior. Veja como ela funciona com $2^4$:

$$2^1 = 2, \quad 2^2 = 2^1 \cdot 2 = 4, \quad 2^3 = 2^2 \cdot 2 = 8, \quad 2^4 = 2^3 \cdot 2 = 16$$

Repare que a definição é uma escada: o primeiro degrau é $a^1 = a$, e a segunda parte diz como subir de qualquer degrau para o seguinte. Com isso dá para chegar a qualquer degrau, sem reticências.

### Por que as potências crescem tão rápido

Somar $2$ repetidamente faz um número crescer devagar: $2, 4, 6, 8, 10$. Multiplicar por $2$ repetidamente é outra história.

![Gráfico de barras de 2 elevado a n, com n de 0 a 10. As barras quase não aparecem até n = 5 e depois disparam até 1024.](imagens/potencias-de-2.svg)

*As potências de $2$, de $2^0 = 1$ até $2^{10} = 1024$. (Por que $2^0 = 1$, vamos ver logo adiante.)*

Até $n = 5$ as barras mal saem do chão. Depois, cada uma é do tamanho de todas as anteriores juntas, mais um. Com $n = 10$ já passamos de mil; com $n = 20$, de um milhão; com $n = 30$, de um bilhão. É por isso que o rei da lenda se enganou: a intuição da gente funciona bem com somas, mas é péssima com multiplicações repetidas.

## As propriedades, provadas

Agora as regras que você usa desde o ensino fundamental. A diferença é que aqui elas vão ser **teoremas**: vamos prová-las a partir da definição e dos axiomas, sem exemplo fazendo papel de prova.

Em todas elas, $a$ e $b$ são reais e $m$ e $n$ são naturais maiores que zero.

### Produto de potências de mesma base

**Teorema.** $a^m \cdot a^n = a^{m+n}$

Em palavras: multiplicando potências de mesma base, conserva-se a base e somam-se os expoentes. Por exemplo, $2^3 \cdot 2^2 = 8 \cdot 4 = 32 = 2^5$.

**Prova.** Fixe um $m$ qualquer. Vamos subir a escada no expoente $n$.

Para $n = 1$: pela definição, $a^m \cdot a^1 = a^m \cdot a = a^{m+1}$. A propriedade vale.

Agora suponha que ela vale para um certo $n$, ou seja, que $a^m \cdot a^n = a^{m+n}$. Vamos ver que então ela também vale para $n + 1$:

$$a^m \cdot a^{n+1} = a^m \cdot (a^n \cdot a) = (a^m \cdot a^n) \cdot a = a^{m+n} \cdot a = a^{m+n+1}$$

Usamos, nessa ordem, a definição, a associatividade da multiplicação, a suposição e a definição de novo.

Então a propriedade vale para $n = 1$; valendo para $1$, vale para $2$; valendo para $2$, vale para $3$; e assim por diante, como uma fila de dominós em que o primeiro cai e cada um derruba o seguinte. Esse jeito de provar se chama **princípio da indução**, e ele é o parceiro natural das definições por recorrência.

### Potência de potência

**Teorema.** $(a^m)^n = a^{m \cdot n}$

Por exemplo, $(2^3)^2 = 8^2 = 64 = 2^6$.

**Prova.** De novo pela escada em $n$. Para $n = 1$, $(a^m)^1 = a^m = a^{m \cdot 1}$. Se vale para $n$, então

$$(a^m)^{n+1} = (a^m)^n \cdot a^m = a^{m \cdot n} \cdot a^m = a^{m \cdot n + m} = a^{m \cdot (n+1)}$$

usando a definição, a suposição, o produto de mesma base que acabamos de provar e a distributividade.

Cuidado para não confundir $(a^m)^n$ com $a^{m^n}$. Em $(2^3)^2$ o resultado é $2^6 = 64$, mas $2^{3^2} = 2^9 = 512$. Quando não há parênteses, a potência de cima é feita primeiro.

### Potência de um produto

**Teorema.** $(a \cdot b)^n = a^n \cdot b^n$

Por exemplo, $(2 \cdot 5)^3 = 10^3 = 1000$ e $2^3 \cdot 5^3 = 8 \cdot 125 = 1000$.

**Prova.** Para $n = 1$ é imediato. Se vale para $n$:

$$(a \cdot b)^{n+1} = (a \cdot b)^n \cdot (a \cdot b) = a^n \cdot b^n \cdot a \cdot b = (a^n \cdot a) \cdot (b^n \cdot b) = a^{n+1} \cdot b^{n+1}$$

Na passagem do meio, a comutatividade e a associatividade deixam reorganizar os fatores à vontade.

Atenção: isso vale para produto, **não** para soma. $(a + b)^2$ não é $a^2 + b^2$. Basta testar: $(1 + 1)^2 = 4$, mas $1^2 + 1^2 = 2$. Esse erro aparece muito, e um teste com números pequenos basta para desmontá-lo.

### Quociente de potências de mesma base

**Teorema.** Se $a \neq 0$ e $m > n$, então $\dfrac{a^m}{a^n} = a^{m-n}$.

Por exemplo, $\frac{2^5}{2^2} = \frac{32}{4} = 8 = 2^3$.

**Prova.** Primeiro, um detalhe: $a^n \neq 0$. Isso vem de um fato que vale a pena conhecer: se um produto de dois reais dá zero, um dos fatores é zero. (Se $x \cdot y = 0$ e $x \neq 0$, multiplique os dois lados pelo inverso de $x$ e sobra $y = 0$.) Como $a^n$ é um produto de fatores iguais a $a$, e nenhum deles é zero, $a^n$ não é zero, e a divisão faz sentido.

Agora, como $m - n$ é natural e maior que zero, o produto de mesma base dá

$$a^{m-n} \cdot a^n = a^{(m-n)+n} = a^m$$

Multiplicando os dois lados pelo inverso de $a^n$, ficamos com $a^{m-n} = \frac{a^m}{a^n}$.

## Expoente zero e expoente negativo

### Por que $a^0 = 1$

Até aqui, $a^0$ não quer dizer nada. Nossa definição começa em $a^1$, e "multiplicar $a$ por ele mesmo zero vezes" não é uma conta. Então temos liberdade para **definir** $a^0$. A pergunta é: qual valor escolher?

A resposta da matemática é: o valor que mantém as propriedades funcionando. Queremos que o produto de mesma base continue valendo com expoente zero:

$$a^m \cdot a^0 = a^{m+0} = a^m$$

Se $a \neq 0$, então $a^m \neq 0$, e podemos multiplicar os dois lados pelo inverso de $a^m$. Sobra

$$a^0 = 1$$

Não há outra escolha. Qualquer outro valor quebraria a propriedade mais básica das potências. Por isso a definição é:

**Definição.** Para todo $a \in \mathbb{R}$ com $a \neq 0$, $a^0 = 1$.

E a correspondência de Stifel mostra o mesmo de outro ângulo. Descendo a lista das potências de $2$, cada passo divide por $2$:

$$2^3 = 8, \quad 2^2 = 4, \quad 2^1 = 2, \quad 2^0 = \;?$$

O próximo da fila, dividindo $2$ por $2$, só pode ser $1$.

### Expoente negativo

Continuando a descida, depois do $1$ vêm $\frac{1}{2}$, $\frac{1}{4}$, $\frac{1}{8}$. Isso sugere que $2^{-1} = \frac{1}{2}$, $2^{-2} = \frac{1}{4}$, e assim por diante. Mas vamos chegar lá pelo mesmo caminho de antes, pedindo que o produto de mesma base continue valendo:

$$a^{-n} \cdot a^n = a^{-n+n} = a^0 = 1$$

Ou seja, $a^{-n}$ tem que ser um número que, multiplicado por $a^n$, dá $1$. Isso tem nome: é o **inverso** de $a^n$. Então:

**Definição.** Para todo $a \in \mathbb{R}$ com $a \neq 0$ e todo $n \in \mathbb{N}^*$,

$$a^{-n} = \frac{1}{a^n}$$

Por exemplo, $10^{-3} = \frac{1}{10^3} = \frac{1}{1000} = 0{,}001$ e $\left(\frac{2}{3}\right)^{-2} = \frac{1}{\frac{4}{9}} = \frac{9}{4}$.

Agora repare numa coisa. No artigo de axiomas, o inverso de $a$ apareceu com duas notações: $\frac{1}{a}$ e $a^{-1}$. Naquele momento, $a^{-1}$ era só um símbolo. Agora ele é uma potência de verdade, e as duas notações concordam: pela definição, com $n = 1$, $a^{-1} = \frac{1}{a^1} = \frac{1}{a}$. Não foi coincidência: a notação foi escolhida justamente para isso.

Com essas duas definições, todas as propriedades que provamos continuam valendo para quaisquer expoentes inteiros, positivos, negativos ou zero, desde que a base não seja zero. Inclusive a do quociente, que deixa de precisar de $m > n$: $\frac{2^2}{2^5} = 2^{-3} = \frac{1}{8}$. A prova é a mesma ideia, separada em casos conforme os sinais dos expoentes, e fica como desafio.

### E $0^0$?

As duas definições acima exigem $a \neq 0$. Faz sentido: $0^{-1}$ seria o inverso de zero, e no artigo de axiomas vimos que o zero não tem inverso. Mas e $0^0$?

Aqui a matemática não tem uma resposta só. Dois raciocínios puxam para lados opostos. Por um lado, $0^1 = 0$, $0^2 = 0$, $0^3 = 0$, e a sequência sugere $0^0 = 0$. Por outro, $1^0 = 1$, $5^0 = 1$, $100^0 = 1$, e a regra sugere $0^0 = 1$.

Em álgebra e em contagem, muitos autores definem $0^0 = 1$, porque isso deixa várias fórmulas valerem sem exceção. Python vai pelo mesmo caminho: `0 ** 0` dá `1`. Já no cálculo, quando se estudam valores que vão se aproximando da forma $0^0$, o resultado pode ser qualquer coisa, e por isso ela é chamada de **forma indeterminada**. Nesta série, quando $0^0$ aparecer, vamos dizer qual convenção está em uso.

## O sinal e os parênteses

Quanto vale $-2^2$?

Se você respondeu $4$, caiu no erro mais clássico das potências. A potência é feita **antes** do sinal de menos, a não ser que os parênteses digam o contrário. Então:

$$(-2)^2 = (-2) \cdot (-2) = 4 \qquad \text{mas} \qquad -2^2 = -(2^2) = -4$$

No primeiro caso, a base é $-2$. No segundo, a base é $2$, e o menos vem depois, tomando o oposto do resultado. Python segue a mesma convenção: `-2 ** 2` dá `-4`. Mas cuidado com planilhas: no Excel, a negação vem antes da potência, e `=-2^2` dá `4`. Na dúvida, use parênteses.

E o sinal de $(-a)^n$? Como $-a = (-1) \cdot a$, a potência de um produto dá $(-a)^n = (-1)^n \cdot a^n$. E $(-1)^2 = 1$, pelo que provamos no artigo de axiomas. Então os fatores $-1$ se cancelam aos pares:

- expoente par: $(-a)^n = a^n$, por exemplo $(-3)^4 = 81$;
- expoente ímpar: $(-a)^n = -a^n$, por exemplo $(-3)^3 = -27$.

Daqui sai um fato que vai ser importante já na próxima seção: um quadrado nunca é negativo. Se $a > 0$, a compatibilidade com a multiplicação dá $a \cdot a > 0$; se $a < 0$, então $-a > 0$ e $a^2 = (-a)^2 > 0$; e $0^2 = 0$. Como $a^{2k} = (a^k)^2$, o mesmo vale para qualquer expoente par.

## Raízes

### A raiz quadrada

Potência responde à pergunta "quanto dá $3^2$?". A raiz responde à pergunta ao contrário: "que número elevado ao quadrado dá $9$?".

Só que essa pergunta tem duas respostas: $3^2 = 9$ e $(-3)^2 = 9$. Para que a raiz seja um número só, a definição escolhe a resposta que não é negativa:

**Definição.** Para $a \geq 0$, a **raiz quadrada** de $a$, indicada por $\sqrt{a}$, é o único número $b \geq 0$ tal que $b^2 = a$.

Então $\sqrt{9} = 3$, e não $\pm 3$. Quando uma equação como $x^2 = 9$ tem duas soluções, escrevemos $x = \sqrt{9}$ ou $x = -\sqrt{9}$, mas o símbolo $\sqrt{9}$ sozinho é sempre o $3$.

E a raiz quadrada de um negativo? Se $a < 0$, não existe nenhum real $b$ com $b^2 = a$, porque um quadrado nunca é negativo. Por isso $\sqrt{-4}$ não é um número real.

### A raiz $n$-ésima

A mesma ideia vale para qualquer índice $n \in \mathbb{N}$ com $n \geq 2$. Escrevemos $\sqrt[n]{a}$, em que $n$ é o **índice** e $a$ é o **radicando**. Quando o índice é $2$, ele não se escreve.

**Definição.** Seja $n \geq 2$ um natural.

- Se $n$ é **ímpar**, para todo $a \in \mathbb{R}$, $\sqrt[n]{a}$ é o único real $b$ tal que $b^n = a$.
- Se $n$ é **par**, para todo $a \geq 0$, $\sqrt[n]{a}$ é o único real $b \geq 0$ tal que $b^n = a$.

A diferença entre os dois casos vem da seção anterior. Com índice ímpar, o sinal se preserva: $\sqrt[3]{-8} = -2$, porque $(-2)^3 = -8$, e não há outro candidato. Com índice par, cai tudo no que vimos para a raiz quadrada: o radicando não pode ser negativo, e entre as duas respostas fica a positiva. Assim, $\sqrt[4]{16} = 2$, e $\sqrt[4]{-16}$ não existe nos reais.

Fica uma pergunta: por que sempre **existe** esse $b$? Por exemplo, por que existe um número que elevado ao quadrado dá $2$? Nos racionais não existe, como vimos no artigo de axiomas. A garantia vem do fato de a reta real não ter buracos. A prova disso é assunto de um curso de análise; aqui, vamos aceitar esse fato.

### $\sqrt{a^2}$ não é $a$

Quanto vale $\sqrt{(-5)^2}$? A tentação é cortar a raiz com o quadrado e responder $-5$. Mas $(-5)^2 = 25$, e $\sqrt{25} = 5$. A raiz nunca devolve um negativo.

Para escrever isso de forma geral, precisamos do **módulo**, ou valor absoluto, de um número real:

$$|a| = \begin{cases} a, & \text{se } a \geq 0 \\ -a, & \text{se } a < 0 \end{cases}$$

Na reta numérica, $|a|$ é a distância de $a$ até o zero: $|5| = 5$ e $|-5| = 5$. Com ele:

$$\sqrt{a^2} = |a| \quad \text{para todo } a \in \mathbb{R}$$

A prova é curta: $|a|$ não é negativo e $|a|^2 = a^2$ (nos dois casos da definição, porque $(-a)^2 = a^2$). Então $|a|$ é exatamente o número que a definição de raiz quadrada procura.

## Expoente fracionário

Voltemos à estratégia que deu certo com $a^0$ e $a^{-n}$: dar significado a uma potência nova de modo que as propriedades continuem valendo. Quanto deveria valer $a^{\frac{1}{2}}$?

Se a potência de potência continuar valendo, então

$$\left(a^{\frac{1}{2}}\right)^2 = a^{\frac{1}{2} \cdot 2} = a^1 = a$$

Ou seja, $a^{\frac{1}{2}}$ deve ser um número que, ao quadrado, dá $a$. É a raiz quadrada! Da mesma forma, $a^{\frac{1}{n}}$ deve ser $\sqrt[n]{a}$, e $a^{\frac{m}{n}} = \left(a^m\right)^{\frac{1}{n}}$ deve ser $\sqrt[n]{a^m}$.

**Definição.** Para $a > 0$, $m \in \mathbb{Z}$ e $n \in \mathbb{N}$ com $n \geq 2$,

$$a^{\frac{m}{n}} = \sqrt[n]{a^m}$$

Por exemplo, $8^{\frac{2}{3}} = \sqrt[3]{8^2} = \sqrt[3]{64} = 4$ e $9^{-\frac{1}{2}} = \sqrt{9^{-1}} = \sqrt{\frac{1}{9}} = \frac{1}{3}$.

E por que exigir $a > 0$, se $\sqrt[3]{-8}$ existe? Porque a mesma fração pode ser escrita de vários jeitos, e o resultado não pode depender do jeito. Veja o que acontece com $-8$:

$$(-8)^{\frac{1}{3}} = \sqrt[3]{-8} = -2 \qquad \text{mas} \qquad (-8)^{\frac{2}{6}} = \sqrt[6]{(-8)^2} = \sqrt[6]{64} = 2$$

Como $\frac{1}{3} = \frac{2}{6}$, a "mesma" potência daria dois valores diferentes. Com a base positiva isso nunca acontece, e todas as propriedades das potências continuam valendo para expoentes racionais (a prova é mais longa, e não vamos fazê-la aqui). É por isso que a definição fica restrita a $a > 0$.

## Simplificando raízes

### Raiz de um produto

Para simplificar raízes, a ferramenta é esta:

**Teorema.** Para $a, b \geq 0$, $\sqrt{a \cdot b} = \sqrt{a} \cdot \sqrt{b}$.

**Prova.** O número $\sqrt{a} \cdot \sqrt{b}$ não é negativo, e pela potência de um produto

$$\left(\sqrt{a} \cdot \sqrt{b}\right)^2 = \left(\sqrt{a}\right)^2 \cdot \left(\sqrt{b}\right)^2 = a \cdot b$$

Então ele é o único número não negativo cujo quadrado é $a \cdot b$, ou seja, é $\sqrt{a \cdot b}$.

O mesmo raciocínio vale para qualquer índice: $\sqrt[n]{a \cdot b} = \sqrt[n]{a} \cdot \sqrt[n]{b}$, com $a, b \geq 0$.

E aqui vale o mesmo aviso das potências: a raiz se dá bem com o produto, **não** com a soma. $\sqrt{9 + 16} = \sqrt{25} = 5$, mas $\sqrt{9} + \sqrt{16} = 3 + 4 = 7$.

### Usando a fatoração em primos

No [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos), vimos que todo natural maior que $1$ se decompõe em primos de um jeito só. Para simplificar uma raiz, fatoramos o radicando e procuramos grupos de fatores iguais do tamanho do índice. Cada grupo sai da raiz.

Veja $\sqrt{72}$. Como $72 = 2^3 \cdot 3^2 = 2^2 \cdot 3^2 \cdot 2$:

$$\sqrt{72} = \sqrt{2^2} \cdot \sqrt{3^2} \cdot \sqrt{2} = 2 \cdot 3 \cdot \sqrt{2} = 6\sqrt{2}$$

Com raiz cúbica, os grupos são de três. Como $54 = 2 \cdot 3^3$:

$$\sqrt[3]{54} = \sqrt[3]{3^3} \cdot \sqrt[3]{2} = 3\sqrt[3]{2}$$

A fatoração mostra na hora o que dá para tirar e o que tem que ficar. E se nenhum primo aparece um número de vezes que chegue ao índice, a raiz já está na forma mais simples: é o caso de $\sqrt{30} = \sqrt{2 \cdot 3 \cdot 5}$.

### Racionalização

Por tradição, uma resposta como $\frac{1}{\sqrt{2}}$ costuma ser reescrita sem a raiz no denominador. Uma boa razão, pelo menos antes das calculadoras: dividir $1$ por $1{,}41421\dots$ à mão é um sofrimento, enquanto dividir $1{,}41421\dots$ por $2$ é fácil.

O truque é multiplicar em cima e embaixo pela própria raiz, o que não muda o valor da fração (é multiplicar por $1$):

$$\frac{1}{\sqrt{2}} = \frac{1}{\sqrt{2}} \cdot \frac{\sqrt{2}}{\sqrt{2}} = \frac{\sqrt{2}}{2}$$

Outro exemplo: $\frac{6}{\sqrt{3}} = \frac{6\sqrt{3}}{3} = 2\sqrt{3}$. Esse processo se chama **racionalização**, porque o denominador, que era irracional, vira racional.

## Voltando ao tabuleiro

Falta conferir a conta da lenda. O total de grãos é

$$S = 1 + 2 + 2^2 + \dots + 2^{63}$$

Somar 64 parcelas enormes, uma por uma, não é uma boa ideia. Em vez disso, multiplique tudo por $2$. Pela distributividade, cada parcela sobe um degrau:

$$2S = 2 + 2^2 + 2^3 + \dots + 2^{64}$$

Agora compare as duas linhas. Quase tudo se repete: de $2$ até $2^{63}$, as parcelas aparecem nas duas somas. A única de $2S$ que não está em $S$ é $2^{64}$, e a única de $S$ que não está em $2S$ é o $1$. Subtraindo:

$$2S - S = 2^{64} - 1 \qquad \Rightarrow \qquad S = 2^{64} - 1$$

Repare também que a última casa sozinha, com $2^{63}$ grãos, tem um grão a mais do que todas as outras 63 juntas, que somam $2^{63} - 1$. É o que o gráfico já mostrava: cada barra é maior que todas as anteriores somadas.

## Resumo

Para $a, b \neq 0$ e expoentes inteiros $m$ e $n$ (ou racionais, se $a, b > 0$):

| Propriedade | Fórmula | Exemplo |
|---|---|---|
| Produto de mesma base | $a^m \cdot a^n = a^{m+n}$ | $2^3 \cdot 2^2 = 2^5$ |
| Quociente de mesma base | $\frac{a^m}{a^n} = a^{m-n}$ | $\frac{2^5}{2^2} = 2^3$ |
| Potência de potência | $(a^m)^n = a^{m \cdot n}$ | $(2^3)^2 = 2^6$ |
| Potência de produto | $(a \cdot b)^n = a^n \cdot b^n$ | $(2 \cdot 5)^3 = 2^3 \cdot 5^3$ |
| Expoente zero | $a^0 = 1$ | $7^0 = 1$ |
| Expoente negativo | $a^{-n} = \frac{1}{a^n}$ | $10^{-3} = \frac{1}{1000}$ |
| Expoente fracionário | $a^{\frac{m}{n}} = \sqrt[n]{a^m}$, com $a > 0$ | $8^{\frac{2}{3}} = 4$ |

E sobre as raízes: $\sqrt{a^2} = |a|$; raiz de índice par só existe nos reais para radicando maior que ou igual a zero; e $\sqrt[n]{a \cdot b} = \sqrt[n]{a} \cdot \sqrt[n]{b}$ para $a, b \geq 0$, mas a raiz de uma soma não é a soma das raízes.

## Exercícios

1. Calcule: a) $(-3)^2$; b) $-3^2$; c) $(-2)^5$; d) $5^{-2}$; e) $\left(\frac{1}{2}\right)^{-3}$.
2. Simplifique $\dfrac{2^7 \cdot 2^{-3}}{2^2}$, escrevendo o resultado como uma potência de $2$ e como um número.
3. Calcule $27^{\frac{2}{3}}$ e $16^{-\frac{3}{4}}$.
4. Simplifique: a) $\sqrt{50}$; b) $\sqrt{180}$; c) $\sqrt[3]{40}$.
5. Racionalize $\dfrac{10}{\sqrt{5}}$.
6. Um colega escreveu $\sqrt{x^2} = x$ para todo $x$ real. Mostre com um contraexemplo que ele errou e escreva a forma correta.
7. Usando a mesma ideia do tabuleiro, mostre que $1 + 3 + 3^2 + \dots + 3^{10} = \dfrac{3^{11} - 1}{2}$.

**Respostas.** 1: a) $9$; b) $-9$; c) $-32$; d) $\frac{1}{25}$; e) $8$. 2: $2^{7-3-2} = 2^2 = 4$. 3: $27^{\frac{2}{3}} = \sqrt[3]{27^2} = \sqrt[3]{729} = 9$; $16^{-\frac{3}{4}} = \frac{1}{\sqrt[4]{16^3}} = \frac{1}{8}$. 4: a) $5\sqrt{2}$; b) $6\sqrt{5}$; c) $2\sqrt[3]{5}$. 5: $2\sqrt{5}$. 6: com $x = -5$, $\sqrt{(-5)^2} = 5 \neq -5$; o certo é $\sqrt{x^2} = |x|$. 7: chame a soma de $S$ e calcule $3S - S = 3^{11} - 1$, então $2S = 3^{11} - 1$.

## Concluindo

Começamos com um rei que não sabia multiplicar por $2$ sessenta e três vezes seguidas, e terminamos somando o tabuleiro inteiro em três linhas. No caminho, a pergunta do título ganhou resposta: $a^0 = 1$ porque, com qualquer outro valor, $a^m \cdot a^n = a^{m+n}$ deixaria de valer. O mesmo argumento deu $a^{-n} = \frac{1}{a^n}$, e depois $a^{\frac{1}{n}} = \sqrt[n]{a}$. Nada disso foi decreto. Toda vez que a matemática estendeu as potências, escolheu o único significado que não quebrava as regras antigas.

Chuquet, Stifel e Descartes levaram uns 150 anos para chegar à notação que hoje cabe numa linha. Agora que você sabe de onde ela vem, dá para reconstruir qualquer uma dessas regras na hora da prova, em vez de torcer para lembrar.

No próximo artigo, sobre [bases numéricas e o sistema binário](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), as potências vão ser a chave de outra coisa que você usa todo dia sem perceber: o sistema decimal. No número $345$, o $3$ vale $3 \cdot 10^2$, o $4$ vale $4 \cdot 10^1$ e o $5$ vale $5 \cdot 10^0$. E se trocarmos o $10$ por um $2$, chegamos à linguagem dos computadores.

Até a próxima!

## Fontes

- [MacTutor: Nicole Oresme](https://mathshistory.st-andrews.ac.uk/Biographies/Oresme/): o primeiro uso de expoente fracionário, no *De proportionibus proportionum*.
- [MacTutor: Nicolas Chuquet](https://mathshistory.st-andrews.ac.uk/Biographies/Chuquet/): o *Triparty* (1484), com $a^0 = 1$ e expoentes negativos.
- [MacTutor: Michael Stifel](https://mathshistory.st-andrews.ac.uk/Biographies/Stifel/): a *Arithmetica integra* (1544) e as progressões estendidas para trás.
- [MacTutor: René Descartes](https://mathshistory.st-andrews.ac.uk/Biographies/Descartes/): *La Géométrie* (1637).
- [MacTutor: Earliest Uses of Symbols of Operation](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/operation/): a história da notação de expoentes, de Chuquet e Descartes até a carta de Newton de 1676.
- Gelson Iezzi, Osvaldo Dolce e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 2 (Logaritmos), Atual, cap. I (Potências e raízes): os capítulos de potências e de raízes, que o artigo percorre.
