---
titulo: "Como derivar sem calcular o limite toda vez? Regras de derivação"
slug: como-derivar-sem-calcular-o-limite-toda-vez-regras-de-derivacao
descricao: "As regras da potência, do produto, do quociente e da cadeia, todas provadas, e o uso da derivada para achar a caixa de maior volume."
serie: matematica-basica
ordem: 12
tags: [matemática]
requisitos: [o-que-o-velocimetro-mede-num-instante-limite-e-derivada, como-somar-de-1-a-100-sem-somar-cem-vezes-progressoes-aritmeticas-e-geometricas]
data: "2027-01-25"
status: pronto
---

Quanto é a derivada de $x^{10}$?

Pela definição, você teria de abrir $(x + h)^{10}$, que tem onze termos, tirar $x^{10}$, dividir por $h$ e só então fazer $h$ tender a zero. É uma conta enorme para uma função que cabe numa linha.

Existe um atalho: a resposta é $10x^9$, e dá para provar por quê. No artigo sobre [limite e derivada](/articles/o-que-o-velocimetro-mede-num-instante-limite-e-derivada), derivamos só retas e parábolas, uma de cada vez, abrindo o limite em todas. Hoje vamos juntar as regras que dispensam essa conta: a da soma, a da potência, a do produto, a do quociente e a da cadeia. Cada uma vem com a prova, e no fim elas resolvem um problema de verdade, o da caixa de maior volume.

Você vai precisar do que vimos sobre derivada e, na prova da potência, da soma da progressão geométrica, do artigo sobre progressões. Então pegue papel e caneta, e vamos lá.

## As regras vieram antes das provas

Quando Leibniz publicou o cálculo diferencial, em 1684, o artigo trazia as regras para derivar potências, produtos e quocientes. Não trazia nenhuma demonstração, e Jacob Bernoulli disse que aquilo era mais um enigma do que uma explicação.

As regras já existiam havia tempo. Num manuscrito de 21 de novembro de 1675, Leibniz tinha escrito pela primeira vez o símbolo da integral e, no mesmo texto, a regra do produto. No outono de 1676, ele já tinha a regra da potência, na notação dele, para expoentes inteiros e fracionários.

Hoje o caminho é o inverso do de Leibniz: primeiro a definição, depois as regras, cada uma provada a partir dela. É esse o roteiro. Como usaremos limites sem abrir cada um, vale combinar três fatos, que aceitamos sem prova: o limite de uma soma é a soma dos limites, o de um produto é o produto dos limites, e o de um quociente é o quociente dos limites, desde que o limite de baixo não seja zero. Também seguimos aceitando, como na derivada de $x^2$, que numa expressão em $h$ sem divisão por $h$ o limite em zero é o que se obtém trocando $h$ por zero.

## Constante, soma e múltiplo

Duas regras simples abrem o caminho.

**Soma.** Se $f$ e $g$ têm derivada, então

$$(f + g)' = f' + g'$$

A prova é uma conta direta. O quociente de diferenças da soma é

$$\frac{f(x + h) + g(x + h) - f(x) - g(x)}{h} = \frac{f(x + h) - f(x)}{h} + \frac{g(x + h) - g(x)}{h}$$

e o limite da soma é a soma dos limites, que são $f'(x)$ e $g'(x)$.

**Múltiplo.** Para um número $c$ fixo, $(c \cdot f)' = c \cdot f'$. O $c$ sai do quociente de diferenças como fator comum, e sai também do limite.

Juntas, as duas dizem que a derivada é **linear**: derivar uma soma de termos multiplicados por números é derivar cada termo e refazer a soma. E a derivada de uma constante, vimos que é zero.

## A regra da potência

Agora o atalho do começo. Para qualquer número natural $n$ maior que zero,

$$(x^n)' = n \cdot x^{n-1}$$

Com $n = 2$, é o $2x$ que provamos pela definição. Com $n = 3$, é o $3x^2$ do exercício. A prova funciona para todo $n$ de uma vez, e é aqui que a progressão geométrica entra.

Fixe um ponto $a$ e chame de $x$ o ponto $a + h$, de modo que $x - a = h$. O quociente de diferenças de $x^n$ é

$$\frac{x^n - a^n}{x - a}$$

Pense na soma dos $n$ termos $x^{n-1} + x^{n-2} \cdot a + x^{n-3} \cdot a^2 + \dots + a^{n-1}$. Cada termo se obtém do anterior multiplicando por $\frac{a}{x}$: é uma progressão geométrica de primeiro termo $x^{n-1}$ e razão $q = \frac{a}{x}$ (com $x \neq 0$), e a razão é diferente de $1$ porque $h \neq 0$. Pela fórmula da soma,

$$x^{n-1} \cdot \frac{\left(\frac{a}{x}\right)^n - 1}{\frac{a}{x} - 1} = x^{n-1} \cdot \frac{\frac{a^n - x^n}{x^n}}{\frac{a - x}{x}} = \frac{a^n - x^n}{a - x} = \frac{x^n - a^n}{x - a}$$

Ou seja, o quociente de diferenças é essa soma de $n$ termos:

$$\frac{x^n - a^n}{x - a} = x^{n-1} + x^{n-2} \cdot a + \dots + x \cdot a^{n-2} + a^{n-1}$$

(Dá para conferir multiplicando os dois lados por $x - a$: quase tudo se cancela em pares e sobra $x^n - a^n$.)

Agora o limite. Com $x = a + h$, a soma é uma expressão só em $h$, sem divisão por $h$, e fazer $h$ tender a zero é trocar $x$ por $a$. Cada um dos $n$ termos vira $a^{n-1}$. Então, para $f(x) = x^n$,

$$f'(a) = \underbrace{a^{n-1} + a^{n-1} + \dots + a^{n-1}}_{n \text{ termos}} = n \cdot a^{n-1}$$

Está provado, e a conta de onze termos virou uma linha: $(x^{10})' = 10x^9$.

## Derivando polinômios

Com a soma, o múltiplo e a potência, qualquer polinômio se deriva termo a termo. Para

$$p(x) = 3x^4 - 5x^2 + 7x - 2$$

derivamos cada parcela: $3 \cdot 4x^3 = 12x^3$, depois $-5 \cdot 2x = -10x$, depois $7$ (a derivada de $7x$) e, por fim, $0$ (a da constante). Logo

$$p'(x) = 12x^3 - 10x + 7$$

As contas da derivada de $x^2$ e do vértice viram casos particulares. O polinômio do 2º grau $ax^2 + bx + c$ dá $2ax + b$ em uma linha, e o vértice, onde essa derivada zera, continua em $x = -\frac{b}{2a}$.

Antes, cada termo pedia o seu limite. Agora basta olhar o expoente e o número na frente. Só não confunda $7x$, que tem derivada $7$, com o $7$ sozinho, que tem derivada zero.

Também fica fácil escrever tangentes. Para $p(x) = 2x^3 - 5x + 1$, a derivada é $p'(x) = 6x^2 - 5$. Em $x = 2$, o ponto da curva é $(2, 7)$ e a inclinação é $19$. A tangente é

$$y = 7 + 19(x - 2) = 19x - 31$$

## A regra do produto

Tentação: se a derivada de uma soma é a soma das derivadas, a de um produto seria o produto das derivadas. Teste com $x^2 \cdot x^3 = x^5$. A derivada certa é $5x^4$, mas $2x \cdot 3x^2 = 6x^3$. Não é assim.

A regra correta é

$$(f \cdot g)' = f' \cdot g + f \cdot g'$$

Há um jeito de enxergá-la no desenho. Imagine um retângulo de lados $f$ e $g$, que crescem um pouco quando $x$ anda $h$: o lado $f$ ganha cerca de $f' \cdot h$ e o lado $g$, cerca de $g' \cdot h$.

![Um retângulo de lados f e g, com uma faixa a mais à direita de largura f′h, uma faixa a mais em cima de altura g′h e um pequeno canto onde as duas se encontram.](imagens/retangulo.svg)

*A área nova são as duas faixas e um cantinho.*

As duas faixas somam $f' \cdot h \cdot g + f \cdot g' \cdot h$. O cantinho vale $f' \cdot g' \cdot h^2$ e, ao dividir tudo por $h$, ele ainda carrega um $h$ e some no limite. O que sobra é a regra.

A prova de verdade segue o mesmo caminho. Some e subtraia $f(x) \cdot g(x + h)$ na diferença do produto:

$$f(x + h) \cdot g(x + h) - f(x) \cdot g(x) = \big[f(x + h) - f(x)\big] \cdot g(x + h) + f(x) \cdot \big[g(x + h) - g(x)\big]$$

Dividindo por $h$ e fazendo $h$ tender a zero, o primeiro colchete dá $f'(x)$ e o segundo dá $g'(x)$. Falta só um detalhe: o fator $g(x + h)$ tem de tender a $g(x)$. E tende, porque

$$g(x + h) = g(x) + h \cdot \frac{g(x + h) - g(x)}{h}$$

e a fração tende a $g'(x)$ enquanto $h$ tende a zero, então a parcela com $h$ some. Fica

$$(f \cdot g)' = f' \cdot g + f \cdot g'$$

Outro teste, com números. Para $f(x) = x + 1$ e $g(x) = x + 2$, em $x = 3$, os valores são $f = 4$ e $g = 5$, e as derivadas valem $1$ e $1$. A regra dá $1 \cdot 5 + 4 \cdot 1 = 9$. Abrindo, $f \cdot g = x^2 + 3x + 2$, cuja derivada é $2x + 3$, que em $x = 3$ também vale $9$.

E o exemplo que falhou: $(x^2 \cdot x^3)' = 2x \cdot x^3 + x^2 \cdot 3x^2 = 5x^4$. Agora fecha.

## A regra do quociente

Para o quociente, começamos pelo caso mais simples, $\frac{1}{g}$, onde $g(x) \neq 0$. A diferença é

$$\frac{1}{g(x + h)} - \frac{1}{g(x)} = \frac{g(x) - g(x + h)}{g(x + h) \cdot g(x)}$$

Dividindo por $h$, aparece o quociente de diferenças de $g$, com o sinal trocado, sobre o produto de baixo:

$$-\frac{g(x + h) - g(x)}{h} \cdot \frac{1}{g(x + h) \cdot g(x)}$$

No limite, o primeiro fator dá $g'(x)$ e o segundo dá $\frac{1}{g(x)^2}$, porque $g(x + h)$ tende a $g(x)$, como vimos. Logo

$$\left(\frac{1}{g}\right)' = -\frac{g'}{g^2}$$

Agora basta escrever $\frac{f}{g}$ como $f \cdot \frac{1}{g}$ e usar a regra do produto:

$$\left(\frac{f}{g}\right)' = f' \cdot \frac{1}{g} + f \cdot \left(-\frac{g'}{g^2}\right) = \frac{f' \cdot g - f \cdot g'}{g^2}$$

A ordem importa: derivada de cima vezes o de baixo, menos o de cima vezes a derivada de baixo, tudo sobre o de baixo ao quadrado.

Um bônus. Com $f = 1$ e $g = x^n$, a regra dá

$$\left(\frac{1}{x^n}\right)' = -\frac{n x^{n-1}}{x^{2n}} = -n \cdot x^{-n-1}$$

Ou seja, a regra da potência $(x^n)' = n \cdot x^{n-1}$ continua valendo com expoente negativo, como as [potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes) com $x^{-n} = \frac{1}{x^n}$ pediam.

## A regra da cadeia

Falta o caso em que uma função está dentro da outra, como $(3x + 1)^5$: primeiro se calcula $3x + 1$ e depois se eleva o resultado a $5$. É uma **composição**, e escrevemos $f(g(x))$ para "$f$ aplicada ao resultado de $g$".

Comece por uma conta de velocidades. Suponha que um carro consome $0{,}08$ litro por quilômetro rodado e que está a $90\ \text{km/h}$. Quantos litros ele gasta por hora? Os litros dependem dos quilômetros, e os quilômetros dependem do tempo:

$$0{,}08\ \frac{\text{L}}{\text{km}} \cdot 90\ \frac{\text{km}}{\text{h}} = 7{,}2\ \frac{\text{L}}{\text{h}}$$

As taxas de mudança se multiplicam, e os quilômetros se cancelam como numa conta de unidades. Essa é a **regra da cadeia**: se $h(x) = f(g(x))$, então

$$h'(x) = f'(g(x)) \cdot g'(x)$$

Em palavras: a derivada de fora, calculada no que está dentro, vezes a derivada de dentro.

Uma prova no caso intuitivo segue a conta do carro. Chame $u = g(x)$. Quando $x$ muda um pouco, $u$ muda $\Delta u$ e $f(u)$ muda $\Delta y$. Se $\Delta u$ não for zero, vale

$$\frac{\Delta y}{\Delta x} = \frac{\Delta y}{\Delta u} \cdot \frac{\Delta u}{\Delta x}$$

e, no limite, o primeiro fator é $f'(u)$ e o segundo é $g'(x)$. O caso em que $\Delta u$ pode ser zero, com $u$ parado enquanto $x$ anda, pede um cuidado extra que fica para o curso de Cálculo.

Veja o primeiro exemplo. Em $(3x + 1)^5$, a função de fora é $u^5$, de derivada $5u^4$, e a de dentro é $3x + 1$, de derivada $3$:

$$\big((3x + 1)^5\big)' = 5 \cdot (3x + 1)^4 \cdot 3 = 15 \cdot (3x + 1)^4$$

Para conferir a regra, tente um caso que já sabemos. Em $(x^2)^3 = x^6$, a regra dá $3 \cdot (x^2)^2 \cdot 2x = 6x^5$, a mesma derivada da potência direta.

## Onde a derivada zera

Vimos que no máximo ou no mínimo de uma função a tangente fica deitada, isto é, a derivada vale zero. Com as regras, esse método passa a servir para funções bem mais complicadas do que a parábola.

Um exemplo curto. Em $p(x) = x^3 - 12x$, a derivada é $p'(x) = 3x^2 - 12 = 3 \cdot (x - 2) \cdot (x + 2)$, que zera em $x = -2$ e em $x = 2$. O sinal dela é positivo antes de $-2$, negativo entre os dois pontos e positivo depois de $2$. Então a curva sobe, desce e sobe de novo: $x = -2$ é um máximo local, com $p(-2) = 16$, e $x = 2$ é um mínimo local, com $p(2) = -16$. Lembre do cuidado que vimos: derivada zero não garante máximo nem mínimo, e é o sinal dos dois lados que decide.

### A caixa de maior volume

Agora um problema de engenharia de papelão. Você tem uma folha quadrada de $30\ \text{cm}$ de lado. Recorta um quadrado de lado $x$ em cada canto e dobra as abas para cima, formando uma caixa sem tampa. Qual $x$ dá a caixa de maior volume?

A base da caixa é um quadrado de lado $30 - 2x$, porque se perde $x$ de cada lado, e a altura é $x$. O volume, em centímetros cúbicos, é

$$V(x) = x \cdot (30 - 2x)^2 \qquad (0 < x < 15)$$

Derivamos com o produto e a cadeia:

$$V'(x) = 1 \cdot (30 - 2x)^2 + x \cdot 2 \cdot (30 - 2x) \cdot (-2) = (30 - 2x) \cdot (30 - 2x - 4x) = (30 - 2x)(30 - 6x)$$

O primeiro fator zera em $x = 15$, que não dá caixa nenhuma (a folha toda é recortada). O segundo zera em $x = 5$. Para $x$ menor que $5$, os dois fatores são positivos e o volume cresce. Entre $5$ e $15$, o primeiro é positivo e o segundo é negativo, e o volume cai. Logo $x = 5$ é o máximo:

$$V(5) = 5 \cdot 20^2 = 2000\ \text{cm}^3$$

![Gráfico do volume da caixa em função do corte x: uma curva que sobe de 0 até 5, onde chega a 2000 centímetros cúbicos com tangente horizontal, e desce até 15.](imagens/caixa.svg)

*No topo, a derivada é zero.*

Dá para conferir a conta de outro jeito. Abrindo $V(x) = 4x^3 - 120x^2 + 900x$, a regra da potência dá $V'(x) = 12x^2 - 240x + 900 = 12 \cdot (x - 5)(x - 15)$, que é o mesmo produto de antes. Dois caminhos, uma resposta.

## Conferir derivadas no computador

Depois de uma conta longa, como saber se a derivada está certa? Uma opção é comparar com um número calculado pelo quociente de diferenças, como fizemos quando a derivada ainda era novidade.

> **Para programadores: olhe para os dois lados.** O quociente de diferenças que já conhecemos usa só o ponto à frente, `(f(x + h) - f(x)) / h`. A **diferença central** usa um passo para cada lado: `(f(x + h) - f(x - h)) / (2 * h)`. Com o volume da caixa, em $x = 2$, a derivada exata é $V'(2) = 26 \cdot 18 = 468$.
>
> ```python
> >>> def frente(f, x, h):
> ...     return (f(x + h) - f(x)) / h
> ...
> >>> def central(f, x, h):
> ...     return (f(x + h) - f(x - h)) / (2 * h)
> ...
> >>> def volume(x):
> ...     return x * (30 - 2 * x) ** 2
> ...
> >>> for h in (0.1, 0.001, 1e-05, 1e-12):
> ...     print(h, frente(volume, 2.0, h), central(volume, 2.0, h))
> ...
> 0.1 458.4400000000005 468.0400000000009
> 0.001 467.9040040000473 468.0000040000323
> 1e-05 467.9990400290989 468.000000023494
> 1e-12 467.9350240621716 467.9350240621716
>
> ```
>
> Com `h = 0.1`, a conta da frente erra por quase $10$ e a central, por $0{,}04$. Diminuir o `h` em cem vezes melhora a da frente cem vezes e a central dez mil vezes. A central vale mais a pena porque o erro de um lado e o do outro se cancelam quase por completo.
>
> Só que, como já vimos no [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), encolher o `h` demais estraga tudo: com `1e-12`, as duas voltam a errar na terceira casa, por causa da subtração de números quase iguais. Serve para conferir uma conta, não para substituir a regra.

## Resumo

| Regra | Fórmula |
|---|---|
| Constante | $c' = 0$ |
| Soma | $(f + g)' = f' + g'$ |
| Múltiplo | $(c \cdot f)' = c \cdot f'$ |
| Potência | $(x^n)' = n \cdot x^{n-1}$ |
| Produto | $(f \cdot g)' = f' \cdot g + f \cdot g'$ |
| Quociente | $\left(\dfrac{f}{g}\right)' = \dfrac{f' \cdot g - f \cdot g'}{g^2}$ |
| Cadeia | $\big(f(g(x))\big)' = f'(g(x)) \cdot g'(x)$ |

## Exercícios

1. Derive $f(x) = 5x^3 - 4x^2 + x - 9$.

   ::: resposta
   Termo a termo: $f'(x) = 15x^2 - 8x + 1$.
   :::

2. Escreva a reta tangente a $f(x) = x^3$ no ponto de $x = 2$.

   ::: resposta
   O ponto é $(2, 8)$ e a inclinação é $f'(2) = 3 \cdot 2^2 = 12$. A reta é $y = 8 + 12(x - 2) = 12x - 16$.
   :::

3. Derive $(x^2 + 1)(x^3 - x)$ pela regra do produto e confira abrindo o produto antes.

   ::: resposta
   Pelo produto: $2x(x^3 - x) + (x^2 + 1)(3x^2 - 1) = 2x^4 - 2x^2 + 3x^4 + 2x^2 - 1 = 5x^4 - 1$. Abrindo, $x^5 - x$, cuja derivada é $5x^4 - 1$.
   :::

4. Derive $f(x) = \dfrac{x}{x^2 + 1}$ e diga onde a derivada zera.

   ::: resposta
   $f'(x) = \dfrac{1 \cdot (x^2 + 1) - x \cdot 2x}{(x^2 + 1)^2} = \dfrac{1 - x^2}{(x^2 + 1)^2}$. Zera quando $1 - x^2 = 0$, isto é, em $x = -1$ e em $x = 1$.
   :::

5. Derive $(2x - 5)^6$ e $(x^2 + 3x)^4$.

   ::: resposta
   $6 \cdot (2x - 5)^5 \cdot 2 = 12 \cdot (2x - 5)^5$ e $4 \cdot (x^2 + 3x)^3 \cdot (2x + 3)$.
   :::

6. Um carro gasta $0{,}06$ litro por quilômetro e anda a $100\ \text{km/h}$. Quantos litros por hora ele consome?

   ::: resposta
   As taxas se multiplicam: $0{,}06 \cdot 100 = 6\ \text{L/h}$.
   :::

7. Com uma folha quadrada de $24\ \text{cm}$ de lado, recortando um quadrado de lado $x$ de cada canto, qual $x$ dá a caixa de maior volume, e qual é esse volume?

   ::: resposta
   $V(x) = x \cdot (24 - 2x)^2$, e $V'(x) = (24 - 2x)^2 + x \cdot 2 \cdot (24 - 2x) \cdot (-2) = (24 - 2x)(24 - 6x)$. Dentro de $0 < x < 12$, só $x = 4$ zera, e o sinal passa de positivo para negativo. O volume é $V(4) = 4 \cdot 16^2 = 1024\ \text{cm}^3$.
   :::

8. Derive $\dfrac{1}{x^3}$ pela regra do quociente e confira com a regra da potência para $x^{-3}$.

   ::: resposta
   Pelo quociente, $\dfrac{0 \cdot x^3 - 1 \cdot 3x^2}{x^6} = -\dfrac{3}{x^4}$. Pela potência, $-3 \cdot x^{-4} = -\dfrac{3}{x^4}$. Dá igual.
   :::

9. Mostre com $f(x) = g(x) = x$ que a derivada do produto não é o produto das derivadas.

   ::: resposta
   $(x \cdot x)' = (x^2)' = 2x$, enquanto $f' \cdot g' = 1 \cdot 1 = 1$. Pela regra certa, $1 \cdot x + x \cdot 1 = 2x$.
   :::

## Concluindo

Começamos com uma conta de onze termos e terminamos com uma linha: $(x^{10})' = 10x^9$. A soma e o múltiplo deixam derivar polinômios termo a termo, o produto e o quociente cuidam do que se multiplica ou divide, e a cadeia, do que está dentro de outra coisa. Todas saíram da mesma definição, a do limite do quociente de diferenças.

Com elas, a ideia de Fermat, procurar onde a tangente deita, deixou de se limitar à parábola e achou a caixa de $2000\ \text{cm}^3$. Ficaram de fora as derivadas do seno, do cosseno e da exponencial, que precisam do número $e$ e dos ângulos em radianos. Vale lembrar que as regras servem para derivar, e não para decidir sozinhas: o máximo e o mínimo ainda pedem o olhar para o sinal da derivada.

Até a próxima!

## Fontes

- [MacTutor, Leibniz](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/): o manuscrito de 21 de novembro de 1675 com a regra do produto, a regra da potência de 1676, o artigo de 1684 sem demonstrações e a opinião de Bernoulli.
- [MacTutor, a ascensão do cálculo](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/): os máximos e mínimos de Fermat, onde a tangente fica deitada.
- [OpenStax, *Calculus*, vol. 1, seção 3.3](https://openstax.org/books/calculus-volume-1/pages/3-3-differentiation-rules): as regras da constante, do múltiplo, da soma, da potência, do produto e do quociente, com exemplos.
- [OpenStax, *Calculus*, vol. 1, seção 3.6](https://openstax.org/books/calculus-volume-1/pages/3-6-the-chain-rule): a regra da cadeia e a derivada da composição.
- James Stewart, *Cálculo*, vol. 1, Cengage, cap. 3 (Regras de derivação): as regras de derivação e a regra da cadeia.
