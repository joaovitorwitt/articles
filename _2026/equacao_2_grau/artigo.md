---
titulo: "Quando a bola volta ao chão? Equação do 2º grau"
slug: quando-a-bola-volta-ao-chao-equacao-do-2-grau
descricao: "Produtos notáveis, completar quadrados, a fórmula de Bhaskara provada passo a passo e a parábola, a partir de uma bola jogada para cima."
serie: matematica-basica
ordem: 7
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau, o-que-o-taximetro-calcula-funcoes-e-graficos]
data: "2026-12-19"
status: pronto
---

Jogue uma bola para cima a $20\ \text{m/s}$. Em quanto tempo ela volta para a sua mão?

O [artigo de cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao) já dá a altura da bola em cada instante: $y = y_0 + v_0 t - \frac{1}{2}gt^2$. Medindo a altura a partir da mão e arredondando $g$ para $10\ \text{m/s}^2$, como fazem os vestibulares, fica

$$y = 20t - 5t^2$$

Voltar para a mão é voltar para $y = 0$. Então precisamos resolver

$$20t - 5t^2 = 0$$

Essa não é uma [equação do 1º grau](/articles/por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau): a incógnita aparece ao quadrado. Só passar termos de um lado para o outro não isola o $t$.

Uma **equação do 2º grau** é uma equação que pode ser escrita como

$$ax^2 + bx + c = 0$$

em que $a$, $b$ e $c$ são números reais, os **coeficientes**, e $a \neq 0$ (se $a$ fosse zero, o quadrado sumia). Pessoas já resolviam problemas assim há uns 3800 anos, sem usar nenhuma letra. Neste artigo vamos refazer o caminho até chegar numa fórmula que resolve todas, e descobrir o desenho que está por trás dela.

Então pegue papel e caneta, e vamos lá.

## Receitas, desenhos e palavras

### Na Babilônia

Numa tábua de argila do período babilônico antigo há este problema: um retângulo tem área $60$, e o comprimento é $7$ a mais que a largura. Quais são os lados?

Chamando a largura de $x$, hoje escrevemos $x(x + 7) = 60$, ou seja, $x^2 + 7x - 60 = 0$. O escriba não escrevia equação nenhuma. Ele dava uma receita: pegue a metade de $7$, que é $3{,}5$, e eleve ao quadrado, $12{,}25$. Some os $60$, dando $72{,}25$. Tire a raiz, $8{,}5$. Subtraia os $3{,}5$. Sobra $5$.

(Na tábua as contas estão na base 60, a mesma dos minutos e segundos.)

Confira: um retângulo de lados $5$ e $12$ tem área $60$. A receita funciona. A pergunta é por quê.

### Em Bagdá

Por volta do século IX, al-Khwarizmi, que trabalhava na Casa da Sabedoria, em Bagdá, escreveu o livro que deu nome à álgebra. Já falamos dele no artigo de equações do 1º grau.

Um dos exemplos dele é "um quadrado e dez raízes são iguais a trinta e nove". Traduzindo, $x^2 + 10x = 39$. Não havia símbolos: tudo era dito em palavras. E ele foi além da receita, porque mostrou com um desenho por que ela dá certo. Vamos ver esse desenho daqui a pouco.

Antes dele, na Índia, Brahmagupta (598–665) já resolvia essas equações de um jeito quase moderno, aceitando quantidades negativas. Al-Khwarizmi não as usava.

### E o Bhaskara?

No Brasil, a gente chama a fórmula geral de **fórmula de Bhaskara**. Bhaskara II foi um matemático indiano que viveu de 1114 a 1185, quase três mil anos depois das primeiras receitas babilônicas. Ele não inventou o método. A regra para resolver equações do 2º grau que ele usa, ele mesmo atribui a outro matemático, Sridhara, que viveu por volta dos séculos IX e X.

Então trate o nome como uma homenagem, e não como certidão de autoria. Num livro em inglês, por exemplo, ela costuma ser só *quadratic formula*, a fórmula quadrática.

E nenhum desses três, Sridhara, Bhaskara ou al-Khwarizmi, escrevia a fórmula com as letras que usamos.

## Três produtos que vale decorar

Para resolver a equação, a ferramenta principal é saber multiplicar somas. Três casos aparecem tanto que ganharam o nome de **produtos notáveis**.

### O quadrado da soma

No [artigo de potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes) vimos que $(a + b)^2$ **não** é $a^2 + b^2$. Então o que é? Basta aplicar a distributividade duas vezes:

$$(a + b)^2 = (a + b)(a + b) = a^2 + ab + ba + b^2$$

Como $ab = ba$,

$$(a + b)^2 = a^2 + 2ab + b^2$$

O termo que faltava é o $2ab$. Num desenho, com $a$ e $b$ positivos, dá para ver onde ele mora:

![Um quadrado de lado a mais b dividido em quatro partes: um quadrado de lado a, um quadrado de lado b e dois retângulos de lados a e b.](imagens/quadrado-soma.svg)

*O quadrado grande é feito de $a^2$, $b^2$ e dois retângulos $ab$.*

Esse desenho é velho conhecido dos gregos: é a proposição 4 do livro II dos *Elementos*, de Euclides.

Com números: $103^2 = (100 + 3)^2 = 10\,000 + 600 + 9 = 10\,609$. De cabeça.

### O quadrado da diferença

Trocando $b$ por $-b$ na conta anterior:

$$(a - b)^2 = a^2 - 2ab + b^2$$

Só o termo do meio muda de sinal. O último continua positivo, porque $(-b)^2 = b^2$.

### A soma vezes a diferença

$$(a + b)(a - b) = a^2 - ab + ba - b^2 = a^2 - b^2$$

Os termos do meio se cancelam. Por exemplo, $31 \cdot 29 = (30 + 1)(30 - 1) = 900 - 1 = 899$.

## Os dois casos fáceis

Quando falta um dos termos, não precisa de fórmula nenhuma.

### Quando falta o termo sem x

A bola é este caso: $20t - 5t^2 = 0$. Os dois termos têm um $t$ e um $5$, e a distributividade, lida ao contrário, permite colocar $5t$ em evidência:

$$5t(4 - t) = 0$$

Agora usamos uma propriedade provada no artigo de potências: um produto de números reais só dá zero se um dos fatores for zero. Então $5t = 0$ ou $4 - t = 0$, ou seja,

$$t = 0 \quad \text{ou} \quad t = 4$$

As duas respostas fazem sentido. Em $t = 0$ a bola está saindo da mão. Em $t = 4$ ela volta. Está respondida a pergunta da abertura: **4 segundos**.

Em geral, $ax^2 + bx = x(ax + b) = 0$ tem as soluções $x = 0$ ou $x = -\frac{b}{a}$. (Cuidado para não "cortar o $x$" dos dois lados: isso é dividir por $x$, que pode ser zero, e você perde uma solução.)

### Quando falta o termo com x

Em $2x^2 = 18$, dividimos por $2$ e ficamos com $x^2 = 9$. Há dois números cujo quadrado é $9$:

$$x = \sqrt{9} = 3 \quad \text{ou} \quad x = -\sqrt{9} = -3$$

O símbolo $\sqrt{9}$ vale só $3$. O segundo valor precisa ser escrito à parte.

E se fosse $x^2 = -9$? Não há solução real, porque um quadrado nunca é negativo.

## Completar o quadrado

Agora o caso com os três termos, no exemplo de al-Khwarizmi: $x^2 + 10x = 39$.

### No desenho

Desenhe um quadrado de lado $x$. A área dele é $x^2$. Para os $10x$, faça quatro retângulos de lados $x$ e $\frac{10}{4} = \frac{5}{2}$ e encoste um em cada lado do quadrado.

A figura parece uma cruz, com área $x^2 + 10x$, que sabemos valer $39$. Faltam os quatro cantos.

![Um quadrado de lado x cercado por quatro retângulos de largura 5 sobre 2, formando uma cruz. Os quatro cantos, tracejados, são quadradinhos de área 25 sobre 4.](imagens/completar-quadrado.svg)

*Os cantos tracejados completam o quadrado.*

Cada canto é um quadradinho de lado $\frac{5}{2}$, com área $\frac{25}{4}$. Os quatro juntos valem $25$. Colocando os cantos, o quadrado grande tem área

$$39 + 25 = 64$$

Então o lado dele é $8$. Mas o lado também é $\frac{5}{2} + x + \frac{5}{2} = x + 5$. Logo $x + 5 = 8$, e $x = 3$.

É daí que vem o nome do método: **completar o quadrado**.

### Na álgebra

O desenho só enxerga comprimentos, que são positivos. Na álgebra, o mesmo passo fica assim: somamos $25$ dos dois lados.

$$x^2 + 10x + 25 = 64$$

O lado esquerdo é um quadrado da soma, $(x + 5)^2$. Então $(x + 5)^2 = 64$, e agora há duas possibilidades:

$$x + 5 = 8 \quad \text{ou} \quad x + 5 = -8$$

A primeira dá $x = 3$, a de al-Khwarizmi. A segunda dá $x = -13$, que não serve como lado de quadrado, mas resolve a equação: $(-13)^2 + 10 \cdot (-13) = 169 - 130 = 39$.

O truque é sempre o mesmo: em $x^2 + px$, some o quadrado da **metade** de $p$.

## A fórmula

Vamos fazer com letras o que acabamos de fazer com números. O resultado serve para qualquer equação do 2º grau.

Partimos de $ax^2 + bx + c = 0$, com $a \neq 0$.

**1. Divida tudo por $a$** e passe o termo sem $x$ para o outro lado:

$$x^2 + \frac{b}{a}x = -\frac{c}{a}$$

**2. Complete o quadrado.** A metade de $\frac{b}{a}$ é $\frac{b}{2a}$. Somamos o quadrado dela dos dois lados:

$$x^2 + \frac{b}{a}x + \frac{b^2}{4a^2} = \frac{b^2}{4a^2} - \frac{c}{a}$$

**3. Arrume os dois lados.** O esquerdo é um quadrado da soma. No direito, colocamos tudo sobre o mesmo denominador, $4a^2$:

$$\left(x + \frac{b}{2a}\right)^2 = \frac{b^2 - 4ac}{4a^2}$$

A expressão $b^2 - 4ac$ tem nome e símbolo. É o **discriminante**, escrito com a letra grega delta maiúscula:

$$\Delta = b^2 - 4ac$$

(Na cinemática, $\Delta$ antes de uma letra queria dizer variação, como em $\Delta x$. Aqui, sozinho, é só o nome desse número.)

**4. Tire a raiz.** O denominador $4a^2$ é positivo, então o sinal do lado direito é o sinal de $\Delta$. Se $\Delta \geq 0$,

$$x + \frac{b}{2a} = \frac{\sqrt{\Delta}}{2a} \quad \text{ou} \quad x + \frac{b}{2a} = -\frac{\sqrt{\Delta}}{2a}$$

(A raiz de $4a^2$ é $2|a|$, mas, como já estamos pegando os dois sinais, tanto faz escrever $2|a|$ ou $2a$.)

**5. Isole o $x$.** Juntando as duas possibilidades com o símbolo $\pm$, que se lê "mais ou menos":

$$x = \frac{-b \pm \sqrt{\Delta}}{2a}$$

Pronto, está provada. O $\pm$ é uma abreviação para duas contas, uma com $+$ e outra com $-$. Chamamos os dois resultados, as **raízes** da equação, de $x_1$ e $x_2$.

### Um exemplo que não sai de cabeça

Em que instante a bola está a $10\ \text{m}$ de altura? Precisamos de $20t - 5t^2 = 10$. Passando tudo para um lado e dividindo por $-5$:

$$t^2 - 4t + 2 = 0$$

Aqui $a = 1$, $b = -4$ e $c = 2$. O discriminante é

$$\Delta = (-4)^2 - 4 \cdot 1 \cdot 2 = 8$$

e, como $\sqrt{8} = \sqrt{4 \cdot 2} = 2\sqrt{2}$,

$$t = \frac{4 \pm 2\sqrt{2}}{2} = 2 \pm \sqrt{2}$$

São cerca de $0{,}59\ \text{s}$ e $3{,}41\ \text{s}$. Duas respostas, e as duas valem: a bola passa pelos $10\ \text{m}$ subindo e depois descendo.

### O que o delta conta

Antes de calcular as raízes, o sinal de $\Delta$ já diz quantas existem:

- se $\Delta > 0$, há **duas** raízes reais diferentes;
- se $\Delta = 0$, há **uma** só, $x = -\frac{b}{2a}$ (alguns dizem "duas raízes iguais");
- se $\Delta < 0$, **nenhuma** raiz real, porque o lado esquerdo do passo 3 é um quadrado e o direito é negativo.

No último caso existem soluções entre os chamados **números complexos**, um conjunto maior que o dos reais. Eles ficam para outra hora.

Pergunte para a bola se ela chega a $30\ \text{m}$: $20t - 5t^2 = 30$ vira $t^2 - 4t + 6 = 0$, com $\Delta = 16 - 24 = -8$. Não chega.

### Soma e produto

As duas raízes guardam uma relação simples com os coeficientes. Com $\Delta \geq 0$ (e $x_1 = x_2$ quando $\Delta = 0$):

$$x_1 + x_2 = -\frac{b}{a} \qquad x_1 \cdot x_2 = \frac{c}{a}$$

**Prova.** Na soma, os termos com $\sqrt{\Delta}$ se cancelam:

$$x_1 + x_2 = \frac{(-b + \sqrt{\Delta}) + (-b - \sqrt{\Delta})}{2a} = \frac{-2b}{2a} = -\frac{b}{a}$$

No produto, aparece uma soma vezes uma diferença:

$$x_1 \cdot x_2 = \frac{(-b + \sqrt{\Delta})(-b - \sqrt{\Delta})}{4a^2} = \frac{b^2 - \Delta}{4a^2} = \frac{4ac}{4a^2} = \frac{c}{a}$$

Isso dá um atalho quando $a = 1$. Em $x^2 - 5x + 6 = 0$, procuramos dois números com soma $5$ e produto $6$: são $2$ e $3$. E eles são mesmo as raízes, porque $(x - 2)(x - 3) = x^2 - 5x + 6$. A soma e o produto também servem para conferir qualquer resposta que você achar pela fórmula.

## A parábola

No [artigo de funções](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos), a função afim dava sempre uma reta. A **função quadrática** é $f(x) = ax^2 + bx + c$, com $a \neq 0$, e o gráfico dela é uma curva chamada **parábola**.

As raízes da equação são as raízes da função: os pontos em que a parábola cruza o eixo horizontal. O discriminante vira um desenho:

![Três parábolas voltadas para cima. A primeira corta o eixo horizontal em dois pontos, a segunda encosta nele em um ponto e a terceira fica toda acima, sem tocar.](imagens/discriminante.svg)

*Os três casos, com $a > 0$.*

### Para que lado ela abre

Completando o quadrado na própria função, do mesmo jeito que fizemos na fórmula, chegamos a

$$f(x) = a\left(x + \frac{b}{2a}\right)^2 - \frac{\Delta}{4a}$$

(Se quiser conferir, desenvolva o quadrado e multiplique por $a$.)

Só a primeira parcela depende de $x$, e o quadrado dentro dela nunca é negativo. Então:

- se $a > 0$, a parcela só pode somar. A função tem um valor **mínimo**, e a parábola abre para cima;
- se $a < 0$, a parcela só pode tirar. A função tem um valor **máximo**, e a parábola abre para baixo.

### O vértice

O ponto de mínimo ou de máximo se chama **vértice**, $(x_v, y_v)$. Ele aparece quando o quadrado vale zero:

$$x_v = -\frac{b}{2a} \qquad y_v = -\frac{\Delta}{4a}$$

(O índice $v$ é de vértice.)

A mesma expressão mostra que a parábola é simétrica. Andar uma distância $d$ para a direita ou para a esquerda de $x_v$ dá o mesmo quadrado, $d^2$, e portanto a mesma altura. Por isso, quando há duas raízes, o vértice fica bem no meio delas.

### De volta à bola

A altura da bola é $f(t) = -5t^2 + 20t$. Como $a = -5$ é negativo, a parábola abre para baixo e existe uma altura máxima. O instante dela é

$$t_v = -\frac{20}{2 \cdot (-5)} = 2$$

bem no meio entre $0$ e $4$, como a simetria prometia. E a altura é $f(2) = -5 \cdot 4 + 20 \cdot 2 = 20$ metros.

![Gráfico da altura da bola contra o tempo: parábola voltada para baixo, saindo de zero, com vértice em 2 segundos e 20 metros e voltando a zero em 4 segundos. Uma linha tracejada em 10 metros a corta duas vezes.](imagens/bola.svg)

*A altura da bola no tempo. A linha tracejada marca os $10\ \text{m}$.*

Esse desenho não é o caminho da bola no ar: ela subiu e desceu em linha reta. O eixo horizontal é o tempo.

> **Para programadores: a fórmula que perde casas**
>
> Passar a fórmula para Python é direto. A única precaução é olhar o discriminante antes, porque `math.sqrt` de um número negativo levanta um `ValueError`.
>
> ```python
> >>> import math
> >>> def raizes(a, b, c):
> ...     delta = b * b - 4 * a * c
> ...     if delta < 0:
> ...         return []
> ...     r = math.sqrt(delta)
> ...     return sorted({(-b - r) / (2 * a), (-b + r) / (2 * a)})
> >>> raizes(1, -5, 6)
> [2.0, 3.0]
> >>> raizes(1, 2, 5)
> []
> ```
>
> Agora teste $x^2 + 10^8 x + 1 = 0$. Uma das raízes fica muito perto de $-10^{-8}$:
>
> ```python
> >>> raizes(1, 1e8, 1)[1]
> -7.450580596923828e-09
> ```
>
> Erro de 25%. O motivo é que $b^2$ é muito maior que $4ac$, então $\sqrt{\Delta}$ fica quase igual a $b$. Os dois [números de ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula) já vêm arredondados, e ao subtrair um do outro os algarismos iguais somem e sobra quase só o erro do arredondamento. Isso se chama **cancelamento**.
>
> A saída é trocar a subtração por uma soma. Multiplicando em cima e embaixo por $-b \mp \sqrt{\Delta}$ (o sinal contrário), o numerador vira $b^2 - \Delta = 4ac$, e a fórmula fica
>
> $$x = \frac{2c}{-b \mp \sqrt{\Delta}}$$
>
> Com $b$ positivo, a raiz problemática é a do $+$, e na forma nova o denominador dela é $-b - \sqrt{\Delta}$, que soma dois negativos:
>
> ```python
> >>> b = 1e8
> >>> 2 * 1 / (-b - math.sqrt(b * b - 4))
> -1e-08
> ```

## Resumo

| Situação | Como resolver |
|---|---|
| $(a + b)^2$ | $a^2 + 2ab + b^2$ |
| $(a - b)^2$ | $a^2 - 2ab + b^2$ |
| $(a + b)(a - b)$ | $a^2 - b^2$ |
| $ax^2 + bx = 0$ | $x(ax + b) = 0$: $x = 0$ ou $x = -\frac{b}{a}$ |
| $ax^2 = c$ | $x^2 = \frac{c}{a}$, com os dois sinais; sem solução real se $\frac{c}{a} < 0$ |
| $ax^2 + bx + c = 0$ | $x = \frac{-b \pm \sqrt{\Delta}}{2a}$, com $\Delta = b^2 - 4ac$ |
| Número de raízes reais | duas, uma ou nenhuma, para $\Delta$ positivo, zero ou negativo |
| Soma e produto | $-\frac{b}{a}$ e $\frac{c}{a}$ |
| Vértice | $x_v = -\frac{b}{2a}$, $y_v = -\frac{\Delta}{4a}$ |

## Exercícios

1. Calcule $(x + 7)^2$, $(2x - 3)^2$ e $52 \cdot 48$.

   ::: resposta
   $(x + 7)^2 = x^2 + 14x + 49$. $(2x - 3)^2 = 4x^2 - 12x + 9$. $52 \cdot 48 = (50 + 2)(50 - 2) = 2500 - 4 = 2496$.
   :::

2. Resolva $3x^2 - 12x = 0$ e $5x^2 = 80$.

   ::: resposta
   Na primeira, $3x(x - 4) = 0$, então $x = 0$ ou $x = 4$. Na segunda, $x^2 = 16$, então $x = 4$ ou $x = -4$.
   :::

3. Resolva $x^2 + 6x = 16$ completando o quadrado.

   ::: resposta
   A metade de $6$ é $3$. Somando $9$: $(x + 3)^2 = 25$. Então $x + 3 = 5$ ou $x + 3 = -5$, e $x = 2$ ou $x = -8$.
   :::

4. Resolva $2x^2 - 3x - 2 = 0$ pela fórmula.

   ::: resposta
   $\Delta = (-3)^2 - 4 \cdot 2 \cdot (-2) = 25$. Então $x = \frac{3 \pm 5}{4}$: $x = 2$ ou $x = -\frac{1}{2}$.
   :::

5. Quantas raízes reais têm $x^2 - 6x + 9 = 0$ e $x^2 + x + 1 = 0$?

   ::: resposta
   Na primeira, $\Delta = 36 - 36 = 0$: uma só, $x = 3$. Na segunda, $\Delta = 1 - 4 = -3$: nenhuma.
   :::

6. Ache dois números com soma $12$ e produto $35$.

   ::: resposta
   São as raízes de $x^2 - 12x + 35 = 0$. $\Delta = 144 - 140 = 4$, e $x = \frac{12 \pm 2}{2}$: os números são $5$ e $7$.
   :::

7. Uma bola é jogada para cima de modo que $y = 30t - 5t^2$, em metros. Quando ela volta à mão? Qual a altura máxima?

   ::: resposta
   $5t(6 - t) = 0$: volta em $t = 6\ \text{s}$. O vértice fica em $t = 3\ \text{s}$, e a altura é $30 \cdot 3 - 5 \cdot 9 = 45\ \text{m}$.
   :::

8. Um retângulo tem perímetro $20\ \text{m}$. Qual é a maior área que ele pode ter?

   ::: resposta
   Se um lado mede $x$, o outro mede $10 - x$, e a área é $A(x) = -x^2 + 10x$. A parábola abre para baixo, com vértice em $x = 5$. A maior área é $25\ \text{m}^2$, a de um quadrado.
   :::

9. O que há de errado em resolver $x^2 = 5x$ dividindo os dois lados por $x$?

   ::: resposta
   A divisão só vale para $x \neq 0$, e $x = 0$ é solução. O certo é $x(x - 5) = 0$: $x = 0$ ou $x = 5$.
   :::

## Concluindo

A bola volta em $4$ segundos, e para saber isso bastou colocar um $5t$ em evidência. O instante em que ela passa pelos $10\ \text{m}$ já pediu mais: completar o quadrado, que é a ideia inteira por trás da fórmula. Se um dia você esquecer o $\frac{-b \pm \sqrt{\Delta}}{2a}$, dá para reconstruir com o desenho da cruz e dos quatro cantos.

A parábola mostra o resto de uma vez: quantas vezes a curva toca o zero, para que lado abre e onde está o ponto mais alto. Esse ponto mais alto vai voltar quando a física falar de energia: no topo, a bola está parada por um instante, e alguma coisa que ela tinha na saída da mão foi parar na altura.

Até a próxima!

## Fontes

- [MacTutor, *An overview of Babylonian mathematics*](https://mathshistory.st-andrews.ac.uk/HistTopics/Babylonian_mathematics/): o problema do retângulo de área 60 e a receita da tábua.
- [MacTutor, *Quadratic, cubic and quartic equations*](https://mathshistory.st-andrews.ac.uk/HistTopics/Quadratic_etc_equations/): a data aproximada dos métodos babilônicos, Brahmagupta e os negativos, e al-Khwarizmi sem eles.
- [MacTutor, biografia de al-Khwarizmi](https://mathshistory.st-andrews.ac.uk/Biographies/Al-Khwarizmi/): a equação $x^2 + 10x = 39$ e a prova com o quadrado completado.
- [MacTutor, biografia de Sridhara](https://mathshistory.st-andrews.ac.uk/Biographies/Sridhara/): as datas e a regra que Bhaskara II cita com o nome dele.
- [MacTutor, biografia de Bhaskara II](https://mathshistory.st-andrews.ac.uk/Biographies/Bhaskara_II/): quando ele viveu.
- [Euclides, *Elementos*, II.4 (edição de D. E. Joyce)](https://mathcs.clarku.edu/~djoyce/java/elements/bookII/propII4.html): o quadrado da soma em forma geométrica.
- [OpenStax, *Intermediate Algebra 2e*, seção 9.3](https://openstax.org/books/intermediate-algebra-2e/pages/9-3-solve-quadratic-equations-using-the-quadratic-formula): o nome *quadratic formula*, a fórmula e os três casos do discriminante.
- [OpenStax, *Intermediate Algebra 2e*, seção 9.6](https://openstax.org/books/intermediate-algebra-2e/pages/9-6-graph-quadratic-functions-using-properties): a parábola, a concavidade, a simetria e o vértice.
- [Goldberg, *What Every Computer Scientist Should Know About Floating-Point Arithmetic*](https://docs.oracle.com/cd/E19957-01/806-3568/ncg_goldberg.html): o cancelamento na fórmula quadrática e a reescrita pelo conjugado.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, cap. VII (Funções quadráticas): forma canônica, zeros, vértice e sinal da função quadrática.
