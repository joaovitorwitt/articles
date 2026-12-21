---
titulo: "O que o taxímetro calcula? Funções e gráficos"
slug: o-que-o-taximetro-calcula-funcoes-e-graficos
descricao: "O que é uma função, o que f(x) quer dizer e como um gráfico de reta mostra o preço de uma corrida de táxi sem você fazer nenhuma conta."
serie: matematica-basica
ordem: 6
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau]
data: "2026-12-19"
status: pronto
---

Você entra num táxi e o taxímetro já começa marcando um valor, antes de o carro andar um metro. É a **bandeirada**. Depois, o número sobe conforme os quilômetros passam.

Suponha uma cidade em que a bandeirada custa $6$ reais e cada quilômetro, $3$ reais (um taxímetro de verdade também cobra pelo tempo parado, mas vamos deixar o trânsito de lado). Uma corrida de $1$ km sai por $9$ reais, uma de $2$ km por $12$, uma de $4$ km por $18$.

Repare no que está acontecendo: você diz uma distância e recebe de volta um preço. Um número entra, outro sai, e a mesma distância dá sempre o mesmo preço.

Essa máquina de transformar números é o que a matemática chama de **função**. Neste artigo vamos ver o que ela é exatamente, como se escreve e como um desenho dela, o **gráfico**, conta um monte de coisa sem nenhuma conta.

Então pegue papel e caneta, e vamos lá.

## Uma ideia que demorou para ganhar nome

### Desenhar antes de dar nome

No século XIV, o francês Nicole Oresme (1323–1382) propôs usar um desenho para representar uma grandeza que depende de outra. Ele percebeu que montar uma tabela de valores e desenhar esses valores são dois jeitos de dizer a mesma coisa. Essa história já apareceu no [artigo de cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao).

Quase três séculos depois, em 1637, René Descartes publicou *La Géométrie*, um apêndice do seu *Discurso do método*. Ali a álgebra é aplicada à geometria: um problema sobre curvas pode virar um problema sobre equações, e o contrário também. É a origem da geometria cartesiana, e o plano cartesiano leva o nome dele.

Os desenhos e as contas já estavam ligados, mas ainda faltava um nome para a tal "coisa que depende de outra".

### A palavra

Quem colocou a palavra na matemática foi Gottfried Leibniz. Em agosto de 1673, ele escreveu sobre linhas que cumprem uma certa "função" numa figura, ainda no sentido comum do termo, o de uma tarefa.

Em 1694, numa carta a Leibniz, Johann Bernoulli já usava a palavra com outro sentido: uma quantidade formada, de algum modo, a partir de quantidades indeterminadas e constantes. Anos depois, Leibniz escreveu a ele dizendo que gostava desse uso.

Quem levou a ideia adiante foi o suíço Leonhard Euler, que quando jovem tirava dúvidas com Bernoulli aos domingos. Em 1734, ele escreveu pela primeira vez o símbolo $f(x)$, que usamos até hoje. E em 1748, num livro chamado *Introductio in analysin infinitorum*, definiu função como uma **expressão analítica**, ou seja, uma fórmula montada com a variável e alguns números.

### A fórmula sai de cena

A definição por fórmula é confortável, mas estreita. Será que toda dependência entre duas grandezas precisa caber numa expressão?

Em 1755, o próprio Euler já falava de um jeito mais solto: se uma quantidade muda quando a outra muda, ela é função da outra. Em 1822, Joseph Fourier, estudando o calor, escreveu que uma função representa uma sucessão de valores, cada um deles arbitrário, sem precisar seguir uma lei comum.

Em 1837, Peter Dirichlet propôs a definição moderna: a cada valor de uma variável corresponde um único valor da outra. É dele também um exemplo famoso, a regra que devolve $0$ quando o número é racional e $1$ quando é irracional. Não há conta nenhuma ali, e não dá nem para desenhar o gráfico direito: em qualquer trecho da reta, por menor que seja, há racionais e irracionais, e a resposta fica pulando entre $0$ e $1$. Mesmo assim, para cada número há uma resposta, e uma só.

É essa a definição que ficou.

## O que é uma função

Sejam $A$ e $B$ dois conjuntos. Uma **função** de $A$ em $B$ é uma regra que associa a **cada** elemento de $A$ **exatamente um** elemento de $B$.

As duas partes em destaque são a definição inteira:

- **cada** elemento de $A$ tem resposta, nenhum fica de fora;
- a resposta é **uma só**.

Escrevemos $f: A \to B$, que se lê "$f$ de $A$ em $B$". A letra $f$ é o nome da função. O conjunto $A$, das entradas, é o **domínio**, e o conjunto $B$, onde as respostas moram, é o **contradomínio**. Também escrevemos o domínio como $D(f)$.

Se $x$ é um elemento do domínio, a resposta que a função dá para ele se escreve $f(x)$, que se lê "$f$ de $x$". Cuidado: $f(x)$ **não** é $f$ vezes $x$. Os parênteses aqui querem dizer "a função $f$ aplicada em $x$".

No táxi, $x$ é a distância em quilômetros e $f(x)$ é o preço em reais:

$$f(x) = 3x + 6$$

Para saber o preço de $4$ km, trocamos $x$ por $4$:

$$f(4) = 3 \cdot 4 + 6 = 18$$

O domínio são as distâncias possíveis, os reais maiores ou iguais a zero, $[0, +\infty)$. Corrida de $-2$ km não existe.

### O que não é função

Um diagrama de flechas ajuda. Cada conjunto é um balão, e a regra é uma flecha saindo da entrada até a resposta.

![Três diagramas de flechas entre os conjuntos A e B. No primeiro, cada elemento de A tem exatamente uma flecha. No segundo, um elemento de A não tem flecha. No terceiro, um elemento de A tem duas flechas.](imagens/flechas.svg)

*Só o primeiro desenho é uma função de $A$ em $B$.*

No segundo diagrama, um elemento de $A$ ficou sem resposta. No terceiro, um elemento recebeu duas. Os dois casos quebram a definição.

Repare no que é **permitido**, no primeiro: duas entradas podem dar a mesma resposta, e um elemento de $B$ pode sobrar sem nenhuma flecha chegando. A exigência é toda sobre o lado de quem sai.

Um exemplo do dia a dia: a regra "a cada pessoa, o dia do aniversário dela" é uma função, mesmo que muita gente faça aniversário no mesmo dia. Já a regra "a cada pessoa, o irmão dela" não é função do conjunto de todas as pessoas: tem gente sem irmão nenhum e gente com três.

Um exemplo com números: "a cada $x$ positivo, o número cujo quadrado é $x$" não é função, porque há dois. Para $x = 9$, tanto $3$ quanto $-3$ servem. É por isso que o símbolo $\sqrt{x}$ foi definido como só o valor não negativo, lá no [artigo de potências e raízes](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes). Com essa escolha, $g(x) = \sqrt{x}$ é uma função.

### Imagem

Nem todo elemento do contradomínio precisa ser resposta de alguém. O conjunto dos que são se chama **imagem** da função, escrito $\text{Im}(f)$.

Pegue $h: \mathbb{N} \to \mathbb{N}$, com $h(n) = 2n$. O contradomínio são todos os naturais, mas a imagem são só os pares: $0, 2, 4, 6$ e assim por diante. O $7$ está em $\mathbb{N}$, mas nenhuma entrada chega nele.

No táxi, a imagem é $[6, +\infty)$. Nenhuma corrida custa menos que a bandeirada.

### Quando ninguém diz o domínio

Muitas vezes aparece só a fórmula, como $f(x) = \frac{1}{x}$. O combinado é que o domínio são todos os reais para os quais a conta faz sentido:

- em $f(x) = \frac{1}{x}$, todo real menos o zero, porque o zero não tem inverso;
- em $g(x) = \sqrt{x}$, os reais $x \geq 0$, porque nenhum real ao quadrado é negativo.

Quando a função vem de um problema, o problema também manda. A conta $3x + 6$ funciona para $x = -2$, mas uma corrida de táxi não.

## O gráfico

Uma função com domínio nos reais tem infinitas entradas. Não dá para listar todas numa tabela, mas dá para desenhar.

Começamos com duas retas numéricas que se cruzam no zero de cada uma: a horizontal para as entradas e a vertical para as respostas. Um **par** $(x, y)$ marca o ponto que está em $x$ na horizontal e em $y$ na vertical. Foi nesse plano que desenhamos a posição contra o tempo, com pares $(t, x)$.

O **gráfico** de uma função $f$ é o conjunto de todos os pontos $(x, f(x))$, com $x$ no domínio. Em palavras: para cada entrada, ande até ela na horizontal e suba até a resposta.

No táxi, a tabela dá os primeiros pontos:

| $x$ (km) | $0$ | $1$ | $2$ | $3$ | $4$ |
|:---:|:---:|:---:|:---:|:---:|:---:|
| $f(x)$ (reais) | $6$ | $9$ | $12$ | $15$ | $18$ |

Marcando todos, inclusive os de distâncias quebradas como $1{,}5$ km, aparece uma linha reta.

![Gráfico do preço da corrida contra a distância: uma reta que começa em 6 reais no quilômetro zero e sobe 3 reais a cada quilômetro, passando pelo ponto de 4 km e 18 reais.](imagens/taxi.svg)

*O gráfico de $f(x) = 3x + 6$, para $x \geq 0$.*

Agora olhe o desenho sem fazer conta. A reta começa acima do zero: há um valor fixo para entrar no carro. Ela sobe da esquerda para a direita: quanto mais longe, mais caro. E sobe sempre no mesmo ritmo: o vigésimo quilômetro custa o mesmo que o primeiro.

O gráfico também anda nos dois sentidos. Para saber quanto custa uma corrida de $3$ km, suba a partir do $3$ até a reta e leia a altura. Para saber até onde dá para ir com $18$ reais, ande a partir do $18$ na horizontal até a reta e desça.

### O teste da reta vertical

Nem todo desenho no plano é o gráfico de uma função. E há um jeito rápido de saber.

Uma reta vertical junta todos os pontos com o mesmo $x$. Se ela cortar o desenho em dois lugares, aquele $x$ tem duas respostas, e isso a definição proíbe. Então um desenho só é gráfico de uma função quando **nenhuma reta vertical o corta mais de uma vez**.

![À esquerda, uma curva que sobe e desce, cortada uma única vez por uma reta vertical. À direita, um círculo, cortado duas vezes pela reta vertical.](imagens/teste-vertical.svg)

*A curva passa no teste. O círculo não.*

Já a reta **horizontal** pode cortar o gráfico quantas vezes quiser. Isso só quer dizer que entradas diferentes dão a mesma resposta, como no aniversário.

## A função afim

O táxi é um caso de uma família muito comum. Uma **função afim** é uma função $f: \mathbb{R} \to \mathbb{R}$ da forma

$$f(x) = ax + b$$

em que $a$ e $b$ são números reais fixos. No táxi, $a = 3$ e $b = 6$ (com o domínio cortado nas distâncias que existem). O gráfico de uma função afim é sempre uma reta, um fato de geometria que vamos aceitar aqui sem prova.

Cada um dos dois números tem um papel.

### O valor inicial

Calcule $f(0)$:

$$f(0) = a \cdot 0 + b = b$$

Então $b$ é o **valor inicial**: a resposta quando a entrada é zero, o ponto em que a reta cruza o eixo vertical. É a bandeirada.

### A inclinação

Agora aumente a entrada em uma unidade:

$$f(x + 1) = a(x + 1) + b = ax + a + b = f(x) + a$$

A resposta aumentou exatamente $a$, qualquer que seja o $x$ de partida. No táxi, cada quilômetro a mais custa $3$ reais.

Mais geral: entre duas entradas diferentes, $x_1$ e $x_2$ (os índices só servem para distinguir uma da outra),

$$f(x_2) - f(x_1) = (ax_2 + b) - (ax_1 + b) = a(x_2 - x_1)$$

Dividindo pela diferença das entradas,

$$\frac{f(x_2) - f(x_1)}{x_2 - x_1} = a$$

Quanto a resposta mudou, dividido por quanto a entrada mudou, dá sempre $a$. É a **inclinação** da reta, a mesma da cinemática.

Essa conta também permite descobrir a função a partir de dois valores. Se uma corrida de $2$ km custou $14$ reais e uma de $5$ km custou $26$, numa outra cidade, a inclinação é

$$a = \frac{26 - 14}{5 - 2} = 4$$

reais por quilômetro. E como $14 = 4 \cdot 2 + b$, a bandeirada é $b = 6$.

### Velho conhecido: o movimento uniforme

No movimento uniforme, a posição é $x(t) = x_0 + vt$. É uma função afim com outras letras: a entrada é o tempo $t$, a inclinação é a velocidade $v$ e o valor inicial é a posição de partida $x_0$.

(Aqui o $x$ passou de entrada a resposta. As letras são só nomes, o que importa é quem depende de quem.)

### Crescente, decrescente, constante

Uma função é **crescente** quando entradas maiores dão respostas maiores: se $x_1 < x_2$, então $f(x_1) < f(x_2)$. É **decrescente** quando acontece o contrário: se $x_1 < x_2$, então $f(x_1) > f(x_2)$. E é **constante** quando a resposta é sempre a mesma.

Na função afim, quem decide é o sinal de $a$.

**Teorema.** A função $f(x) = ax + b$ é crescente se $a > 0$, decrescente se $a < 0$ e constante se $a = 0$.

**Prova.** Pegue $x_1 < x_2$. Então a diferença $x_2 - x_1$ é positiva, e já vimos que $f(x_2) - f(x_1) = a(x_2 - x_1)$. São três casos:

- se $a > 0$, multiplicamos $0 < x_2 - x_1$ por $a$, o que preserva o sentido: $0 < a(x_2 - x_1)$. Logo $f(x_1) < f(x_2)$;
- se $a < 0$, multiplicar por $a$ inverte o sentido: $0 > a(x_2 - x_1)$. Logo $f(x_1) > f(x_2)$;
- se $a = 0$, a diferença das respostas é $0 \cdot (x_2 - x_1) = 0$. A resposta não muda.

As regras usadas são o axioma de ordem da multiplicação e o teorema da inversão, do [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica).

![Três retas no mesmo formato: uma que sobe, com a positivo; uma que desce, com a negativo; e uma horizontal, com a igual a zero.](imagens/tres-retas.svg)

*O sinal de $a$ diz para onde a reta vai.*

Um exemplo decrescente: um tanque com $50$ litros de água que perde $2$ litros por minuto tem, depois de $t$ minutos, $V(t) = 50 - 2t$ litros. Aqui $a = -2$ e $b = 50$.

E a constante? Um aplicativo que cobra $20$ reais por qualquer corrida dentro do bairro é $p(x) = 20$. É uma função, sim: toda entrada tem uma resposta, e uma só. Ela só não varia.

### A raiz

A **raiz** (ou zero) de uma função é a entrada que dá resposta zero. Para a função afim, achar a raiz é resolver

$$ax + b = 0$$

que é a [equação do 1º grau](/articles/por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau). Quando $a \neq 0$, há uma única solução, $x = -\frac{b}{a}$. No gráfico, é o ponto em que a reta cruza o eixo horizontal.

No tanque, $50 - 2t = 0$ dá $t = 25$: a água acaba em $25$ minutos.

No táxi, $3x + 6 = 0$ daria $x = -2$. A conta está certa, mas $-2$ não está no domínio. A função do táxi não tem raiz, e ainda bem para o taxista.

Quando $a = 0$, a reta é horizontal: ou nunca toca o eixo (se $b \neq 0$) ou está inteira em cima dele (se $b = 0$).

### Dois táxis

Uma segunda companhia cobra bandeirada maior, $10$ reais, mas só $2$ reais por quilômetro: $g(x) = 2x + 10$. Qual é mais barata?

Depende da distância. As duas cobram o mesmo quando $f(x) = g(x)$:

$$3x + 6 = 2x + 10 \;\Rightarrow\; x = 4$$

Em $4$ km, as duas cobram $18$ reais. Antes disso, a primeira ganha. Depois, a segunda. No gráfico, são duas retas que se cruzam no ponto $(4, 18)$, e a mais barata em cada distância é a que está por baixo.

> **Para programadores: `def` é função?**
>
> Em Python, uma função se define com `def`, seguido do nome e dos parâmetros. A do táxi fica quase igual à da matemática:
>
> ```python
> >>> def f(x):
> ...     return 3 * x + 6
> >>> f(4)
> 18
> ```
>
> Mas `def` aceita coisas que a matemática não chamaria de função. Veja esta, em que o resultado depende de uma variável de fora:
>
> ```python
> >>> corridas = 0
> >>> def preco(x):
> ...     global corridas
> ...     corridas = corridas + 1
> ...     return 3 * x + 6 + corridas
> >>> preco(4)
> 19
> >>> preco(4)
> 20
> ```
>
> A mesma entrada deu duas respostas. O mesmo acontece com `random.randint(1, 6)`, que sorteia um inteiro de $1$ a $6$ a cada chamada. Quem programa chama de **pura** a função que sempre devolve o mesmo resultado para os mesmos argumentos e não mexe em nada fora dela. Só a função pura se comporta como a da matemática, e por isso é tão mais fácil de testar.
>
> O domínio também aparece: uma função que calcula `1 / x`, chamada com $0$, para com um `ZeroDivisionError`.

## Resumo

| Termo | O que quer dizer |
|---|---|
| Função $f: A \to B$ | cada elemento de $A$ tem exatamente um em $B$ |
| Domínio $D(f)$ | as entradas, o conjunto $A$ |
| Contradomínio | o conjunto $B$ |
| Imagem $\text{Im}(f)$ | os elementos de $B$ que são resposta de alguém |
| Gráfico | os pontos $(x, f(x))$ |
| Teste da reta vertical | nenhuma vertical corta o gráfico duas vezes |
| Função afim | $f(x) = ax + b$, gráfico reto |
| Valor inicial | $b = f(0)$ |
| Inclinação | $a$, o quanto $f$ muda a cada unidade de $x$ |
| Raiz | o $x$ com $f(x) = 0$; se $a \neq 0$, $x = -\frac{b}{a}$ |

E o sinal da inclinação: $a > 0$ cresce, $a < 0$ decresce, $a = 0$ é constante.

## Exercícios

1. Dada $f(x) = 5x - 7$, calcule $f(0)$, $f(3)$ e $f(-1)$.

   ::: resposta
   $f(0) = -7$, $f(3) = 5 \cdot 3 - 7 = 8$ e $f(-1) = 5 \cdot (-1) - 7 = -12$.
   :::

2. Quais destas regras são funções de $\mathbb{N}$ em $\mathbb{N}$? (a) a cada $n$, o seu sucessor $n + 1$; (b) a cada $n$, o seu antecessor $n - 1$; (c) a cada $n$, um divisor dele.

   ::: resposta
   Só a (a). Na (b), o $0$ fica sem resposta, porque $-1$ não é natural. Na (c), quase todo número tem vários divisores ($6$ tem $1$, $2$, $3$ e $6$), então a regra não escolhe um só.
   :::

3. Qual é o domínio de $f(x) = \dfrac{1}{x - 5}$? E de $g(x) = \sqrt{x - 2}$?

   ::: resposta
   Em $f$, o denominador não pode ser zero: todo real com $x \neq 5$. Em $g$, o radicando não pode ser negativo: $x - 2 \geq 0$, ou seja, $[2, +\infty)$.
   :::

4. Uma função $f: \mathbb{R} \to \mathbb{R}$ é dada por $f(x) = -3x + 12$. Ela é crescente ou decrescente? Qual é a raiz? Onde o gráfico cruza o eixo vertical?

   ::: resposta
   Como $a = -3 < 0$, é decrescente. A raiz vem de $-3x + 12 = 0$, que dá $x = 4$. O gráfico cruza o eixo vertical em $f(0) = 12$, o ponto $(0, 12)$.
   :::

5. O gráfico de uma função afim passa por $(1, 5)$ e $(4, 14)$. Escreva a função.

   ::: resposta
   A inclinação é $a = \frac{14 - 5}{4 - 1} = 3$. De $5 = 3 \cdot 1 + b$ sai $b = 2$. Então $f(x) = 3x + 2$.
   :::

6. No táxi de $f(x) = 3x + 6$, até que distância se vai com $45$ reais?

   ::: resposta
   $3x + 6 = 45$ dá $x = 13$. São $13$ km.
   :::

7. A temperatura em graus Fahrenheit é dada, a partir da temperatura $c$ em graus Celsius, por $F(c) = \frac{9}{5}c + 32$. Quanto é $F(100)$? Em que temperatura as duas escalas marcam o mesmo número?

   ::: resposta
   $F(100) = 180 + 32 = 212$. Para o mesmo número, $\frac{9}{5}c + 32 = c$, ou seja, $\frac{4}{5}c = -32$ e $c = -40$.
   :::

8. Qual é a imagem de $f: \mathbb{R} \to \mathbb{R}$ com $f(x) = 2x + 1$? E se $f(x) = 4$ para todo $x$?

   ::: resposta
   Para $2x + 1$, a imagem é $\mathbb{R}$ inteiro: dado qualquer $y$, a entrada $x = \frac{y - 1}{2}$ leva até ele. Para a função constante, a imagem tem um só elemento, o $4$.
   :::

9. Um gráfico é uma reta vertical. Ele é o gráfico de uma função?

   ::: resposta
   Não. A própria reta vertical o corta em infinitos pontos: um único $x$ teria infinitas respostas. Por isso nenhuma reta vertical cabe na forma $f(x) = ax + b$.
   :::

## Concluindo

O taxímetro calcula $3x + 6$, mas o mais importante não é a conta. É a promessa que vem com ela: diga a distância, e existe um preço, um só. Essa promessa é a definição de função, e ela vale mesmo quando não há fórmula nenhuma, como no exemplo de Dirichlet.

Quando há fórmula, o gráfico deixa ver de uma vez o que a tabela mostra aos poucos: onde começa, se sobe ou desce, onde cruza o zero, quem é mais barato. Na função afim, tudo isso cabe em dois números, o $a$ e o $b$.

Só que nem tudo anda em linha reta. No martelo que cai, a posição tem um $t^2$ no meio, e o gráfico faz uma curva. Descobrir onde uma curva dessas cruza o zero é resolver uma equação do 2º grau, um dos próximos assuntos da série.

Até a próxima!

## Fontes

- [MacTutor, *The function concept*](https://mathshistory.st-andrews.ac.uk/HistTopics/Functions/): a palavra em Leibniz (1673), Bernoulli (1694), as definições de Euler (1748 e 1755) e de Fourier (1822) e o exemplo de Dirichlet.
- [MacTutor, biografia de Dirichlet](https://mathshistory.st-andrews.ac.uk/Biographies/Dirichlet/): a definição moderna de função, proposta em 1837.
- [MacTutor, biografia de Euler](https://mathshistory.st-andrews.ac.uk/Biographies/Euler/): os domingos em que Euler tirava dúvidas com Johann Bernoulli.
- [Jeff Miller, *Earliest Uses of Function Symbols* (MacTutor)](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/functions/): o símbolo $f(x)$ usado por Euler pela primeira vez em 1734.
- [MacTutor, biografia de Oresme](https://mathshistory.st-andrews.ac.uk/Biographies/Oresme/): as datas e o gráfico de uma grandeza que depende de outra.
- [MacTutor, biografia de Descartes](https://mathshistory.st-andrews.ac.uk/Biographies/Descartes/): *La Géométrie* (1637), apêndice do *Discurso do método*, e a álgebra aplicada à geometria.
- [OpenStax, *College Algebra 2e*, seção 3.1](https://openstax.org/books/college-algebra-2e/pages/3-1-functions-and-function-notation): a definição de função, domínio e imagem, a notação $f(x)$ e o teste da reta vertical.
- [OpenStax, *College Algebra 2e*, seção 4.1](https://openstax.org/books/college-algebra-2e/pages/4-1-linear-functions): a função afim, o valor inicial, a inclinação e o papel do sinal dela.
- [Documentação do Python, programação funcional](https://docs.python.org/pt-br/3/howto/functional.html): a função pura, sem efeitos colaterais e com saída que depende só da entrada.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, caps. V (Introdução às funções) e VI (Função constante, função afim): definição, domínio, imagem, gráfico e função afim.
- James Stewart, *Cálculo*, vol. 1, Cengage, cap. 1 (Funções e modelos): funções, gráficos e modelos.
