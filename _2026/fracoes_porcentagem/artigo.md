---
titulo: "Subiu 10% e caiu 10%: voltou ao mesmo preço? Frações, razão e porcentagem"
slug: subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem
descricao: "As regras das frações provadas pelos axiomas, a regra de três e por que um aumento de 10% seguido de um desconto de 10% não volta ao preço de antes."
serie: matematica-basica
ordem: 4
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes]
data: "2026-10-05"
status: pronto
---

Uma loja aumenta o preço de um tênis em $10\%$. Na semana seguinte, anuncia uma promoção: $10\%$ de desconto. O tênis voltou ao preço de antes?

Quase todo mundo responde que sim. Subiu dez, desceu dez, ficou igual. Mas faça a conta com um tênis de $200$ reais. Com o aumento, ele vai para $220$. O desconto é de $10\%$ de $220$, que dá $22$, e o preço cai para $198$. Você paga $2$ reais a menos do que pagava antes do aumento, ou seja, $1\%$ a menos.

Não é arredondamento nem truque da loja. Acontece com qualquer preço, e com qualquer porcentagem no lugar dos $10\%$. Para entender por quê, precisamos voltar às frações. Elas aparecem nesta série desde o [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), mas até agora nenhum artigo explicou como somá-las, multiplicá-las ou dividi-las. Na escola você aprendeu as regras, e provavelmente decorou "inverte e multiplica" sem saber de onde aquilo saía.

Neste artigo, as regras vão ser provadas pelos axiomas. Depois, com elas na mão, vêm a razão, a regra de três e a porcentagem, e no fim a resposta do tênis cabe numa linha.

Então pegue papel e caneta, e vamos lá.

## Os egípcios e os pães

No artigo de axiomas, vimos que o Papiro de Rhind, copiado pelo escriba Ahmes há uns 3.600 anos, trazia problemas de repartir pães entre dez homens. Ahmes conta que copiou um documento uns 200 anos mais velho. Os seis primeiros problemas do papiro são exatamente esses: dividir $1$, $2$, $6$, $7$, $8$ e $9$ pães entre $10$ homens.

Para nós, a resposta do último é imediata: cada um recebe $\frac{9}{10}$ de pão. Só que os egípcios não escreviam $\frac{9}{10}$. Eles quase só usavam frações de numerador $1$, como $\frac{1}{3}$, $\frac{1}{5}$ e $\frac{1}{30}$, que hoje se chamam **frações unitárias**. Qualquer outra quantidade era escrita como soma delas. A única exceção era o $\frac{2}{3}$, que tinha um hieróglifo só para ele.

A resposta do problema 6 é

$$\frac{9}{10} = \frac{2}{3} + \frac{1}{5} + \frac{1}{30}$$

Pode conferir, e daqui a pouco você vai saber fazer essa soma. O papiro também traz uma tabela para dobrar frações unitárias: o dobro de $\frac{1}{5}$, que para nós é $\frac{2}{5}$, aparece como $\frac{1}{3} + \frac{1}{15}$.

Esse jeito de escrever complica as contas. Mas, para quem reparte pão de verdade, tem vantagem. Corte cada um dos nove pães em $\frac{2}{3}$ e $\frac{1}{3}$: nove homens recebem um pedaço de $\frac{2}{3}$, o décimo recebe dois pedaços de $\frac{1}{3}$, e o que sobra é repartido em pedaços de $\frac{1}{5}$ e $\frac{1}{30}$. Ninguém precisa cortar um pão em dez.

Os gregos pensaram as frações de outro jeito, como comparação entre duas grandezas. No livro V dos *Elementos*, Euclides define a **razão** como "uma espécie de relação de tamanho entre duas grandezas do mesmo tipo", e chama de proporcionais as grandezas que têm a mesma razão. No livro VII, ele faz o mesmo com os números: um número é "parte" de outro quando cabe nele um número exato de vezes, como o $3$ no $12$. É o que hoje escrevemos $\frac{1}{4}$.

E a barra da fração? Várias fontes a atribuem aos árabes, ao matemático al-Hassar, por volta de 1200. Na Europa, o primeiro a usá-la como usamos hoje foi Fibonacci, na mesma época. Já o símbolo $\%$, de "por cento", é bem mais novo: acredita-se que ele tenha evoluído de um símbolo que aparece num manuscrito italiano anônimo de por volta de 1425.

## O que é uma fração

### Fração é divisão

No artigo de axiomas, a divisão apareceu como uma definição: para $b \neq 0$,

$$\frac{a}{b} = a \cdot \frac{1}{b}$$

em que $\frac{1}{b}$ é o **inverso** de $b$, o número que multiplicado por $b$ dá $1$. Uma fração é exatamente isso: o número $a$ vezes o inverso de $b$. O de cima, $a$, é o **numerador**, e o de baixo, $b$, é o **denominador**.

As duas leituras que você conhece desde criança cabem nessa definição. "Três quartos de pizza" é pegar $3$ pedaços de tamanho $\frac{1}{4}$, ou seja, $3 \cdot \frac{1}{4}$. E "três pizzas divididas entre quatro pessoas" é $3$ dividido por $4$. A definição diz que as duas coisas são o mesmo número, $\frac{3}{4}$.

Antes de seguir, um detalhe que vamos usar o tempo todo: o inverso de um número é **um só**. Se $x \cdot y = 1$ e $x \cdot z = 1$, então

$$y = y \cdot 1 = y \cdot (x \cdot z) = (y \cdot x) \cdot z = 1 \cdot z = z$$

pelo elemento neutro, pela associatividade e pela comutatividade. Então, para provar que um número é o inverso de outro, basta mostrar que o produto dos dois dá $1$.

### O inverso de um produto

Esse detalhe já rende o primeiro resultado.

**Teorema.** Para $b, d \neq 0$, $\dfrac{1}{b} \cdot \dfrac{1}{d} = \dfrac{1}{b \cdot d}$.

**Prova.** Multiplique $b \cdot d$ por $\frac{1}{b} \cdot \frac{1}{d}$ e reorganize os fatores, o que a comutatividade e a associatividade permitem:

$$(b \cdot d) \cdot \left(\frac{1}{b} \cdot \frac{1}{d}\right) = \left(b \cdot \frac{1}{b}\right) \cdot \left(d \cdot \frac{1}{d}\right) = 1 \cdot 1 = 1$$

Como o produto dá $1$, o número $\frac{1}{b} \cdot \frac{1}{d}$ é o inverso de $b \cdot d$. E o inverso é um só. (Repare que $b \cdot d \neq 0$, pelo fato do [artigo de potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes): um produto só dá zero se um dos fatores for zero.)

Em palavras: o inverso de um produto é o produto dos inversos. Por exemplo, $\frac{1}{2} \cdot \frac{1}{3} = \frac{1}{6}$. Tudo o que vem a seguir sai daqui.

## Multiplicar e dividir

### Multiplicação

**Teorema.** Para $b, d \neq 0$, $\dfrac{a}{b} \cdot \dfrac{c}{d} = \dfrac{a \cdot c}{b \cdot d}$.

**Prova.** Pela definição de fração e pelo teorema anterior,

$$\frac{a}{b} \cdot \frac{c}{d} = a \cdot \frac{1}{b} \cdot c \cdot \frac{1}{d} = (a \cdot c) \cdot \left(\frac{1}{b} \cdot \frac{1}{d}\right) = (a \cdot c) \cdot \frac{1}{b \cdot d} = \frac{a \cdot c}{b \cdot d}$$

Numerador com numerador, denominador com denominador. Por exemplo, $\frac{2}{3} \cdot \frac{5}{7} = \frac{10}{21}$. A regra que todo mundo acha natural é, de fato, a mais simples de provar.

### Frações iguais

Você sabe que $\frac{1}{2} = \frac{2}{4} = \frac{3}{6}$. Agora dá para provar.

**Teorema.** Para $b \neq 0$ e $k \neq 0$, $\dfrac{a \cdot k}{b \cdot k} = \dfrac{a}{b}$.

**Prova.** Pela multiplicação que acabamos de provar, ao contrário:

$$\frac{a \cdot k}{b \cdot k} = \frac{a}{b} \cdot \frac{k}{k} = \frac{a}{b} \cdot \left(k \cdot \frac{1}{k}\right) = \frac{a}{b} \cdot 1 = \frac{a}{b}$$

Multiplicar (ou dividir) em cima e embaixo pelo mesmo número diferente de zero não muda a fração, porque é o mesmo que multiplicar por $\frac{k}{k} = 1$. É isso que justifica **simplificar** uma fração. No [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos), vimos que dividir os dois termos pelo mdc leva direto à fração irredutível: $\frac{18}{24} = \frac{3 \cdot 6}{4 \cdot 6} = \frac{3}{4}$.

O teorema também resolve o sinal. Com $k = -1$, temos $\frac{3}{-4} = \frac{-3}{4}$, e por isso daqui em diante vamos sempre escrever as frações com o denominador positivo.

Um jeito rápido de testar se duas frações são iguais:

**Teorema.** Para $b, d \neq 0$, $\dfrac{a}{b} = \dfrac{c}{d}$ se, e somente se, $a \cdot d = b \cdot c$.

**Prova.** Se as frações são iguais, multiplique os dois lados por $b \cdot d$. Do lado esquerdo, $\frac{a}{b} \cdot b \cdot d = a \cdot \left(\frac{1}{b} \cdot b\right) \cdot d = a \cdot d$, e do direito sobra $c \cdot b$ do mesmo jeito. Na volta, se $a \cdot d = b \cdot c$, multiplique os dois lados pelo inverso de $b \cdot d$, que é $\frac{1}{b} \cdot \frac{1}{d}$, e o mesmo cancelamento devolve $\frac{a}{b} = \frac{c}{d}$.

Por exemplo, $\frac{6}{8} = \frac{9}{12}$ porque $6 \cdot 12 = 72 = 8 \cdot 9$. É a famosa "multiplicação cruzada". Guarde esse teorema, porque ele volta na regra de três.

### Divisão: de onde vem o "inverte e multiplica"

Dividir por uma fração é multiplicar pelo inverso dela, como qualquer divisão. A pergunta é: qual é o inverso de $\frac{c}{d}$?

**Teorema.** Para $c, d \neq 0$, o inverso de $\dfrac{c}{d}$ é $\dfrac{d}{c}$.

**Prova.** Pela multiplicação, $\frac{c}{d} \cdot \frac{d}{c} = \frac{c \cdot d}{d \cdot c} = 1$, porque numerador e denominador são o mesmo número. E o inverso é um só.

Juntando com a definição de divisão:

$$\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \cdot \frac{d}{c} = \frac{a \cdot d}{b \cdot c}$$

Esse é o "inverte e multiplica". Não é uma regra a mais para decorar: é a definição de divisão aplicada a uma fração. Por exemplo,

$$\frac{3}{4} \div \frac{1}{2} = \frac{3}{4} \cdot \frac{2}{1} = \frac{6}{4} = \frac{3}{2}$$

E faz sentido: em $\frac{3}{4}$ de pizza cabem uma metade inteira e mais meia metade, ou seja, $1{,}5$ metades.

## Somar e subtrair

### Com o mesmo denominador

**Teorema.** Para $b \neq 0$, $\dfrac{a}{b} + \dfrac{c}{b} = \dfrac{a + c}{b}$.

**Prova.** É a distributividade, lida da direita para a esquerda:

$$\frac{a}{b} + \frac{c}{b} = a \cdot \frac{1}{b} + c \cdot \frac{1}{b} = (a + c) \cdot \frac{1}{b} = \frac{a + c}{b}$$

Dois sétimos mais três sétimos dão cinco sétimos, do mesmo jeito que dois metros mais três metros dão cinco metros. O denominador diz **o tamanho do pedaço**, e por isso não muda na soma.

### Com denominadores diferentes

Agora o caso interessante: $\frac{1}{2} + \frac{1}{3}$. Os pedaços têm tamanhos diferentes, e não dá para somar meios com terços diretamente. A saída é reescrever as duas frações com pedaços do mesmo tamanho, usando o teorema das frações iguais:

$$\frac{1}{2} + \frac{1}{3} = \frac{1 \cdot 3}{2 \cdot 3} + \frac{1 \cdot 2}{3 \cdot 2} = \frac{3}{6} + \frac{2}{6} = \frac{5}{6}$$

![Três barras divididas em seis partes iguais. Na primeira, três partes pintadas: um meio são três sextos. Na segunda, duas partes pintadas: um terço são dois sextos. Na terceira, cinco partes pintadas: a soma dá cinco sextos.](imagens/meio-mais-terco.svg)

*Um meio e um terço, cortados em sextos. Com pedaços do mesmo tamanho, a soma é só contar.*

Em geral, o produto dos denominadores sempre serve:

$$\frac{a}{b} + \frac{c}{d} = \frac{a \cdot d}{b \cdot d} + \frac{b \cdot c}{b \cdot d} = \frac{a \cdot d + b \cdot c}{b \cdot d}$$

Só que esse produto costuma ser maior que o necessário. Em $\frac{5}{12} + \frac{7}{18}$, ele daria o denominador $216$. O menor denominador que serve é o menor número que é múltiplo de $12$ e de $18$ ao mesmo tempo, e esse número tem nome desde o artigo de divisibilidade: o $\text{mmc}(12, 18) = 36$. Como $36 = 12 \cdot 3 = 18 \cdot 2$,

$$\frac{5}{12} + \frac{7}{18} = \frac{15}{36} + \frac{14}{36} = \frac{29}{36}$$

Com o $216$, o resultado seria $\frac{174}{216}$, que simplificado pelo $6$ dá o mesmo $\frac{29}{36}$: o mmc só economiza trabalho. A subtração é igual, trocando o $+$ por $-$.

### O erro de somar os denominadores

O erro mais comum com frações é este:

$$\frac{a}{b} + \frac{c}{d} = \frac{a + c}{b + d} \qquad \text{(errado!)}$$

Um teste com números pequenos derruba a regra: $\frac{1}{2} + \frac{1}{2} = 1$, mas pela "regra" daria $\frac{1 + 1}{2 + 2} = \frac{2}{4} = \frac{1}{2}$. Somar meia pizza com meia pizza não pode dar meia pizza (a não ser que alguém tenha comido no caminho).

O erro vem de copiar a regra da multiplicação. Na soma, o denominador é o tamanho do pedaço, e somar pedaços não muda o tamanho deles.

## Comparar frações

Quem é maior, $\frac{5}{8}$ ou $\frac{3}{5}$? Com o mesmo denominador seria fácil, e dá para chegar lá como na soma: $\frac{25}{40}$ contra $\frac{24}{40}$, e $\frac{5}{8}$ ganha por pouco. Mas existe um atalho, irmão da multiplicação cruzada.

**Teorema.** Para $b, d > 0$, $\dfrac{a}{b} < \dfrac{c}{d}$ se, e somente se, $a \cdot d < b \cdot c$.

**Prova.** A ideia é multiplicar a desigualdade por $b \cdot d$, como fizemos com a igualdade. Só que agora há um cuidado: pelos axiomas de ordem, só podemos multiplicar os dois lados de uma desigualdade por um número **positivo** sem que ela vire. E $b \cdot d > 0$, porque é produto de dois positivos. Multiplicando, $\frac{a}{b} \cdot b \cdot d < \frac{c}{d} \cdot b \cdot d$, ou seja, $a \cdot d < c \cdot b$.

Na volta, multiplicamos $a \cdot d < b \cdot c$ pelo inverso de $b \cdot d$. Para isso, ele também precisa ser positivo. E é: se $\frac{1}{b \cdot d}$ fosse negativo, multiplicar $\frac{1}{b \cdot d} < 0$ pelo positivo $b \cdot d$ daria $1 < 0$. Mas $1 = 1^2 > 0$, porque um quadrado de número diferente de zero é positivo, como vimos no artigo de potências.

No exemplo, $5 \cdot 5 = 25$ e $8 \cdot 3 = 24$. Como $25 > 24$, $\frac{5}{8} > \frac{3}{5}$.

O cuidado com o denominador positivo não é enfeite. Compare $-\frac{1}{2}$ com $\frac{1}{3}$, mas escrevendo o primeiro como $\frac{1}{-2}$. A multiplicação cruzada compararia $1 \cdot 3 = 3$ com $(-2) \cdot 1 = -2$ e diria que $\frac{1}{-2}$ é o maior, o que é falso. É por isso que combinamos de deixar o sinal sempre no numerador.

## Razão e proporção

### Razão

Uma receita de bolo leva $3$ xícaras de farinha para $2$ de açúcar. Dizemos que a **razão** entre farinha e açúcar é $3$ para $2$, e escrevemos $\frac{3}{2}$. A razão é a fração usada para comparar duas grandezas: ela diz quantas vezes uma cabe na outra.

O que importa na razão não são os números em si, mas a relação entre eles. Se você dobrar a receita, vai usar $6$ xícaras de farinha e $4$ de açúcar, e o bolo continua o mesmo, porque $\frac{6}{4} = \frac{3}{2}$. É a definição de Euclides, de mais de 2 mil anos atrás, escrita com a notação de hoje.

Uma velocidade, como a do [artigo de cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), também: $\frac{\Delta x}{\Delta t}$ compara distância com tempo. A diferença é que aí as grandezas não são do mesmo tipo, e por isso a razão carrega uma unidade, como $\text{km/h}$.

### Proporção

Uma **proporção** é uma igualdade entre duas razões:

$$\frac{a}{b} = \frac{c}{d}$$

E a propriedade que todo livro chama de "propriedade fundamental das proporções", o produto dos extremos ($a$ e $d$) igual ao produto dos meios ($b$ e $c$), já está provada: é o teorema da multiplicação cruzada, $a \cdot d = b \cdot c$.

### Regra de três direta

Duas grandezas são **diretamente proporcionais** quando a razão entre elas é sempre a mesma: se uma dobra, a outra dobra; se uma cai pela metade, a outra também cai.

O preço de um produto vendido por quilo é o exemplo clássico. Se $3\ \text{kg}$ de queijo custam $105$ reais, quanto custam $5\ \text{kg}$? A razão entre preço e quantidade é a mesma nas duas compras, então, chamando de $y$ o preço que queremos,

$$\frac{y}{5} = \frac{105}{3}$$

Multiplicando os dois lados por $5$, que é uma das propriedades da igualdade do artigo de axiomas,

$$y = 5 \cdot \frac{105}{3} = 5 \cdot 35 = 175$$

São $175$ reais. Isso é a **regra de três**: três valores conhecidos, um desconhecido, e uma proporção ligando os quatro. Montar a tabela com duas colunas e "multiplicar cruzado" é o mesmo cálculo, só que com outro nome.

### Regra de três inversa

Nem toda relação é assim. Uma obra que $4$ pedreiros terminam em $6$ dias leva quanto tempo com $3$ pedreiros? Com menos gente, a obra demora **mais**. Aqui, quando uma grandeza dobra, a outra cai pela metade. Elas são **inversamente proporcionais**, e o que fica constante é o produto: o total de trabalho, medido em "dias de pedreiro". Chamando de $x$ o número de dias,

$$3 \cdot x = 4 \cdot 6 = 24$$

Multiplicando os dois lados pelo inverso de $3$, temos $x = \frac{24}{3} = 8$ dias. Supondo, claro, que todos os pedreiros trabalham no mesmo ritmo.

Antes de montar qualquer regra de três, pergunte se as grandezas são mesmo proporcionais. Muitas não são. Se uma pessoa leva $9$ meses para ter um filho, $9$ pessoas não levam $1$ mês. E a altura de uma criança não dobra quando a idade dobra. A conta sai, mas a resposta é absurda, e a culpa é de quem montou a proporção.

## Porcentagem

### Fração de 100

**Porcentagem** é uma razão com denominador $100$. O símbolo $\%$ quer dizer exatamente isso, "por cento", ou seja, "dividido por cem":

$$p\% = \frac{p}{100}$$

Então $25\% = \frac{25}{100} = \frac{1}{4} = 0{,}25$, e $3\% = 0{,}03$. E "$p\%$ de um valor" é a multiplicação $\frac{p}{100} \cdot x$, como "três quartos de pizza" é $\frac{3}{4}$ vezes a pizza. Por exemplo, $15\%$ de $80$ é $0{,}15 \cdot 80 = 12$.

Por que $100$? Porque, com o mesmo denominador, comparar fica fácil: $13$ vitórias em $20$ jogos contra $16$ em $25$ não diz muito, mas $65\%$ contra $64\%$, sim.

### O fator de aumento e de desconto

Agora a ferramenta que resolve o tênis. Um preço $x$ que sobe $p\%$ vira $x$ mais $p\%$ de $x$. Pela distributividade,

$$x + \frac{p}{100} \cdot x = \left(1 + \frac{p}{100}\right) \cdot x$$

Ou seja, **aumentar $p\%$ é multiplicar por $1 + \frac{p}{100}$**. Um aumento de $10\%$ é multiplicar por $1{,}10$. Do mesmo jeito, **um desconto de $p\%$ é multiplicar por $1 - \frac{p}{100}$**: um desconto de $10\%$ é multiplicar por $0{,}90$, e um de $30\%$ é multiplicar por $0{,}70$.

Esse número que multiplica é o **fator**: em vez de calcular os $10\%$ e depois somar, multiplica-se uma vez só.

O caminho de volta também sai daqui. Se um preço passou de $x$ para $y$, a **variação percentual** é a diferença dividida pelo valor de **antes**:

$$\frac{y - x}{x}$$

Se a passagem de ônibus foi de $5{,}00$ para $5{,}50$ reais, a variação é $\frac{0{,}50}{5{,}00} = 0{,}10$, ou seja, $10\%$.

### Aumentos e descontos seguidos se multiplicam

Se um aumento é uma multiplicação, dois aumentos seguidos são duas multiplicações. O tênis de $200$ reais passou por

$$200 \cdot 1{,}10 \cdot 0{,}90 = 200 \cdot 0{,}99 = 198$$

E aí está a resposta da abertura: um aumento de $10\%$ seguido de um desconto de $10\%$ é o mesmo que multiplicar por $0{,}99$, que é um desconto de $1\%$. O motivo fica claro nas barras: os $10\%$ do desconto são calculados sobre o preço **já aumentado**, então tiram mais do que o aumento tinha posto.

![Três barras horizontais. A primeira, de 200 reais. A segunda, de 220 reais, com o aumento de 20 marcado na ponta. A terceira, de 198 reais, depois de tirar 22, que são 10 por cento de 220. As barras começam cortadas, e uma linha tracejada na altura de 200 mostra que a última ficou 2 reais abaixo.](imagens/aumento-desconto.svg)

*O aumento é $10\%$ de $200$, que dá $20$. O desconto é $10\%$ de $220$, que dá $22$. A diferença de $2$ reais é o $1\%$ que some. (As barras começam cortadas, para a diferença aparecer.)*

E isso vale para qualquer porcentagem. Escrevendo $t = \frac{p}{100}$ para encurtar, o fator total é $(1 + t) \cdot (1 - t)$. Pela distributividade,

$$(1 + t)(1 - t) = 1 - t + t - t^2 = 1 - t^2$$

Como $t^2 > 0$ para qualquer $t$ diferente de zero, o fator é sempre menor que $1$: subir e descer a mesma porcentagem sempre faz perder, e perde-se exatamente a fração $t^2$ do preço original. Com $10\%$, $t^2 = 0{,}01$, ou $1\%$. Com $50\%$, $t^2 = 0{,}25$: um preço que sobe $50\%$ e depois cai $50\%$ termina valendo $75\%$ do que valia.

Duas consequências práticas. Primeira: a ordem não importa. Como a multiplicação é comutativa, descontar $10\%$ e depois aumentar $10\%$ dá os mesmos $0{,}99$. Segunda: para desfazer um desconto, a porcentagem precisa ser maior. Depois de $20\%$ de desconto, o fator é $0{,}80$, e para voltar ao preço original é preciso multiplicar pelo inverso, $\frac{1}{0{,}80} = 1{,}25$. Ou seja, um aumento de $25\%$.

### Pontos percentuais

Uma taxa de juros de $8\%$ ao ano sobe para $10\%$. Ela subiu $2\%$?

Não. Ela subiu **$2$ pontos percentuais**, que é a diferença $10 - 8$. Em porcentagem, a variação é $\frac{10 - 8}{8} = 0{,}25$, ou seja, a taxa subiu $25\%$. "Subiu $2$ pontos percentuais" e "subiu $25\%$" são frases verdadeiras sobre a mesma taxa, e dizem coisas muito diferentes.

A regra é simples: quando a grandeza que muda já é uma porcentagem (juros, inflação, desemprego, intenção de voto), a diferença entre os dois valores se mede em **pontos percentuais**, e a variação relativa, em porcentagem. Confundir as duas é fácil, e a confusão aparece direto em manchete. Um candidato que passa de $4\%$ para $6\%$ nas pesquisas ganhou $2$ pontos percentuais, mas a intenção de voto dele cresceu $50\%$.

> **Para programadores: `fractions.Fraction`**
>
> No [artigo de ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), vimos que `0.1 + 0.2` não dá `0.3` no Python, porque $\frac{1}{10}$ não tem expansão finita em binário. O módulo `fractions` resolve isso de outro jeito: guarda o número como um par de inteiros, numerador e denominador, e faz as contas com as regras deste artigo.
>
> ```python
> >>> from fractions import Fraction
> >>> Fraction(1, 10) + Fraction(2, 10) == Fraction(3, 10)
> True
> >>> Fraction(1, 2) + Fraction(1, 3)
> Fraction(5, 6)
> >>> Fraction(18, 24)
> Fraction(3, 4)
> >>> Fraction(3, -4)
> Fraction(-3, 4)
> ```
>
> A soma dá exato porque não há arredondamento: inteiros no Python não têm limite de tamanho, e somar frações de inteiros dá outra fração de inteiros. Repare que a fração fica sempre irredutível e com o denominador positivo, as mesmas convenções deste artigo.
>
> O cuidado é criar a fração a partir de um texto ou de inteiros, e não de um `float`. `Fraction(0.1)` recebe o double que já está na memória e devolve o valor exato dele, que não é $\frac{1}{10}$:
>
> ```python
> >>> Fraction(0.1)
> Fraction(3602879701896397, 36028797018963968)
> >>> Fraction('0.1')
> Fraction(1, 10)
> ```
>
> E o tênis? Com `float`, aparece o erro de arredondamento; com `Fraction`, o fator exato:
>
> ```python
> >>> 1.1 * 0.9
> 0.9900000000000001
> >>> Fraction('1.1') * Fraction('0.9')
> Fraction(99, 100)
> ```
>
> O preço é a velocidade: cada operação simplifica pelo mdc, e os inteiros crescem em contas longas. Para dinheiro, o comum continua sendo centavos em inteiros ou `decimal.Decimal`.

## Resumo

Para $b, d \neq 0$:

| Operação | Regra | Exemplo |
|---|---|---|
| Frações iguais | $\frac{a \cdot k}{b \cdot k} = \frac{a}{b}$, com $k \neq 0$ | $\frac{18}{24} = \frac{3}{4}$ |
| Teste de igualdade | $\frac{a}{b} = \frac{c}{d}$ se, e só se, $a \cdot d = b \cdot c$ | $\frac{6}{8} = \frac{9}{12}$ |
| Multiplicação | $\frac{a}{b} \cdot \frac{c}{d} = \frac{a \cdot c}{b \cdot d}$ | $\frac{2}{3} \cdot \frac{5}{7} = \frac{10}{21}$ |
| Divisão ($c \neq 0$) | $\frac{a}{b} \div \frac{c}{d} = \frac{a}{b} \cdot \frac{d}{c}$ | $\frac{3}{4} \div \frac{1}{2} = \frac{3}{2}$ |
| Soma | mesmo denominador, de preferência o mmc | $\frac{1}{2} + \frac{1}{3} = \frac{5}{6}$ |
| Comparação ($b, d > 0$) | $\frac{a}{b} < \frac{c}{d}$ se, e só se, $a \cdot d < b \cdot c$ | $\frac{3}{5} < \frac{5}{8}$ |
| Porcentagem | $p\% = \frac{p}{100}$ | $15\%$ de $80$ é $12$ |
| Aumento e desconto | fatores $1 + \frac{p}{100}$ e $1 - \frac{p}{100}$ | $1{,}10 \cdot 0{,}90 = 0{,}99$ |

Na regra de três direta, a razão entre as grandezas é constante; na inversa, o produto. A diferença entre duas porcentagens se mede em pontos percentuais.

## Exercícios

1. Calcule $\dfrac{3}{4} + \dfrac{5}{6}$ usando o mmc dos denominadores.

   ::: resposta
   $\text{mmc}(4, 6) = 12$. Então $\frac{3}{4} + \frac{5}{6} = \frac{9}{12} + \frac{10}{12} = \frac{19}{12}$.
   :::

2. Calcule $\dfrac{2}{3} \div \dfrac{4}{9}$ e simplifique.

   ::: resposta
   $\frac{2}{3} \cdot \frac{9}{4} = \frac{18}{12} = \frac{3}{2}$.
   :::

3. Quem é maior, $\dfrac{5}{8}$ ou $\dfrac{7}{11}$?

   ::: resposta
   $5 \cdot 11 = 55$ e $8 \cdot 7 = 56$. Como $55 < 56$, $\frac{5}{8} < \frac{7}{11}$.
   :::

4. Confira, somando, a resposta egípcia de outro problema do Papiro de Rhind: $\dfrac{7}{10} = \dfrac{2}{3} + \dfrac{1}{30}$.

   ::: resposta
   $\text{mmc}(3, 30) = 30$, então $\frac{2}{3} + \frac{1}{30} = \frac{20}{30} + \frac{1}{30} = \frac{21}{30} = \frac{7}{10}$, simplificando pelo $3$.
   :::

5. Seis metros de tecido custam $45$ reais. Quanto custam dez metros?

   ::: resposta
   Regra de três direta: $\frac{y}{10} = \frac{45}{6}$, então $y = 10 \cdot \frac{45}{6} = 75$ reais.
   :::

6. Uma viagem a $60\ \text{km/h}$ leva $3\ \text{h}$. Quanto tempo ela leva a $90\ \text{km/h}$?

   ::: resposta
   Velocidade e tempo são inversamente proporcionais (a distância, que é o produto dos dois, é a mesma): $90 \cdot x = 60 \cdot 3 = 180$, então $x = 2\ \text{h}$.
   :::

7. Um produto de $80$ reais sobe $25\%$ e depois tem $20\%$ de desconto. Qual é o preço final? Explique o resultado pelos fatores.

   ::: resposta
   $80 \cdot 1{,}25 \cdot 0{,}80 = 80 \cdot 1 = 80$ reais. Voltou ao preço original porque $1{,}25 = \frac{5}{4}$ e $0{,}80 = \frac{4}{5}$ são inversos: o aumento de $25\%$ desfaz exatamente o desconto de $20\%$.
   :::

8. A inflação de um ano foi de $4\%$ e a do ano seguinte, de $5\%$. Quanto ela subiu em pontos percentuais? E em porcentagem?

   ::: resposta
   Subiu $5 - 4 = 1$ ponto percentual. Em porcentagem, $\frac{5 - 4}{4} = 0{,}25$, ou seja, $25\%$.
   :::

9. O que o Python devolve para `Fraction(6, -8) + Fraction(1, 4)`?

   ::: resposta
   `Fraction(-1, 2)`. A primeira fração é guardada como $\frac{-3}{4}$, com o sinal no numerador, e $-\frac{3}{4} + \frac{1}{4} = -\frac{2}{4} = -\frac{1}{2}$.
   :::

## Concluindo

O tênis da abertura ficou $1\%$ mais barato porque um aumento e um desconto são multiplicações, e $1{,}10 \cdot 0{,}90$ não é $1$. Em geral, subir e descer a mesma porcentagem multiplica o preço por $1 - t^2$, sempre menor que $1$. Não tem nada de misterioso, depois que a porcentagem vira fração.

E as frações deixaram de ser uma lista de regras. Todas saíram de uma definição, $\frac{a}{b} = a \cdot \frac{1}{b}$, e de um fato sobre o inverso: ele é um só. O "inverte e multiplica" é a definição de divisão; a soma com o mmc é a distributividade com pedaços do mesmo tamanho; a multiplicação cruzada é a propriedade de operar dos dois lados de uma igualdade. Os egípcios faziam as mesmas contas com outra escrita, e chegavam aos mesmos pães.

Na regra de três, resolvemos sem perceber as primeiras equações da série: achar o número que falta numa igualdade, operando dos dois lados. É o assunto do próximo artigo da série, sobre equações e inequações do 1º grau, em que essa ideia vira método.

Até a próxima!

## Fontes

- [MacTutor, *Egyptian Papyri*](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_papyri/): as frações unitárias, o $\frac{2}{3}$ como exceção aceita e a tabela de dobros do Papiro de Rhind, com o dobro de $\frac{1}{5}$ escrito como $\frac{1}{3} + \frac{1}{15}$.
- [MacTutor, *An overview of Egyptian mathematics*](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_mathematics/): o Papiro de Rhind escrito por Ahmes por volta de 1650 a.C., copiado de um documento uns 200 anos mais velho, e os seis primeiros problemas, de repartir pães entre 10 homens.
- [Gardner, notas de *Egypt: Arithmetic and Algebra*, East Tennessee State University](https://faculty.etsu.edu/gardnerr/3040/Notes-Eves6/Eves6-2-8.pdf): as respostas dos problemas dos pães, entre elas $\frac{9}{10} = \frac{2}{3} + \frac{1}{5} + \frac{1}{30}$ e $\frac{7}{10} = \frac{2}{3} + \frac{1}{30}$, e o hieróglifo próprio do $\frac{2}{3}$.
- [Euclides, *Elementos*, livro V, edição de D. E. Joyce (Clark University)](https://mathcs.clarku.edu/~djoyce/elements/bookV/bookV.html): a definição 3, de razão, e a 6, de grandezas proporcionais.
- [Euclides, *Elementos*, livro VII, edição de D. E. Joyce (Clark University)](https://mathcs.clarku.edu/~djoyce/elements/bookVII/bookVII.html): as definições 3 e 4, de "parte" e "partes", e a 20, de números proporcionais.
- [Jeff Miller, *Earliest Uses of Symbols for Fractions*, no MacTutor](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/fractions/): a barra de fração atribuída a al-Hassar, por volta de 1200, Fibonacci como o primeiro europeu a usá-la como hoje e o símbolo de porcentagem num manuscrito italiano anônimo de por volta de 1425.
- [OpenStax, *Prealgebra 2e*, seção 4.5](https://openstax.org/books/prealgebra-2e/pages/4-5-add-and-subtract-fractions-with-different-denominators): a soma de frações com denominadores diferentes pelo mmc dos denominadores.
- [OpenStax, *Prealgebra 2e*, seções 6.1](https://openstax.org/books/prealgebra-2e/pages/6-1-understand-percent) e [6.5](https://openstax.org/books/prealgebra-2e/pages/6-5-solve-proportions-and-their-applications): porcentagem como razão de denominador 100, proporção e a igualdade dos produtos cruzados.
- [Documentação do Python, módulo `fractions`](https://docs.python.org/3/library/fractions.html): a classe `Fraction`, a forma irredutível com denominador positivo e a diferença entre criar a fração de um `float` e de um texto.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, cap. III (Conjuntos numéricos), seção sobre o conjunto dos números racionais.
