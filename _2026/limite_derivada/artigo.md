---
titulo: "O que o velocímetro mede num instante? Limite e derivada"
slug: o-que-o-velocimetro-mede-num-instante-limite-e-derivada
descricao: "Limite e derivada sem mistério: da velocidade média à reta tangente, com tabelas, figuras e a prova de que a derivada de x² é 2x."
serie: matematica-basica
ordem: 10
tags: [matemática]
requisitos: [qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, o-que-o-taximetro-calcula-funcoes-e-graficos, quando-a-bola-volta-ao-chao-equacao-do-2-grau]
data: "2026-12-19"
status: pronto
---

O velocímetro do carro marca $80\ \text{km/h}$. Não é a média da viagem, nem a do último minuto: é a velocidade **agora**.

Só que velocidade é distância dividida por tempo. Num instante, o carro não anda distância nenhuma e não passa tempo nenhum. A conta vira zero dividido por zero, que não é número nenhum. Então o que o ponteiro está medindo?

Na [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), nós contornamos o problema: falamos em intervalos cada vez menores e deixamos a parte exata para depois. Depois é hoje. Vamos dar nome e conta a essa ideia, com o **limite** e a **derivada**, que são a porta de entrada do Cálculo.

Você vai precisar de [funções e gráficos](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos) e de um pouco da [equação do 2º grau](/articles/quando-a-bola-volta-ao-chao-equacao-do-2-grau). Então pegue papel e caneta, e vamos lá.

## Tangentes, fluxões e uma briga

No século XVII, um problema ocupava os matemáticos: como traçar a **reta tangente** a uma curva, aquela que encosta nela num ponto e segue a sua direção.

Pierre de Fermat, na França, atacou a questão junto com outra, parecida: onde uma curva chega ao ponto mais alto ou mais baixo? Ele percebeu que ali a tangente fica deitada, paralela ao eixo horizontal, e criou um método para achar esses pontos. Lagrange, um grande matemático do século seguinte, chegou a dizer que considerava Fermat o inventor do cálculo.

Na Inglaterra, Isaac Newton (o mesmo das [leis do movimento](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton)) pensava em curvas desenhadas por um ponto que se move. Em outubro de 1666, ele escreveu um tratado sobre o que chamava de **fluxões**: as velocidades com que as grandezas mudam. O texto não foi publicado, mas vários matemáticos o viram.

Na Alemanha, Gottfried Leibniz chegou ao cálculo por conta própria, anos depois, e publicou primeiro. O artigo dele saiu em 1684, com o título de um novo método para máximos, mínimos e tangentes. Trazia regras e uma notação muito boa, mas nenhuma demonstração. Jacob Bernoulli disse que aquilo era mais um enigma do que uma explicação.

Aí veio a briga. Quem inventou o cálculo? Em 1711, Leibniz leu um artigo de um aliado de Newton, John Keill, que o acusava de plágio. Leibniz pediu uma retratação à Royal Society, a academia de ciências de Londres. Ela montou uma comissão, que não ouviu o lado dele, e publicou em 1713 um relatório a favor de Newton. O autor do relatório era o próprio Newton (sim, ele foi juiz da própria causa).

Hoje se considera que os dois chegaram lá de forma independente: Newton antes, Leibniz publicando antes.

O curioso é que nem Newton nem Leibniz explicaram direito o passo central, o das quantidades que encolhem até sumir. Em 1734, o filósofo George Berkeley publicou um livro, *The Analyst*, atacando essa falta de rigor. A pergunta incomodava: a tal quantidade pequena é zero ou não é? Se não é, o resultado está só aproximado. Se é, como você dividiu por ela? A resposta que usamos hoje passa pelo limite.

## Voltando à queda

Vamos ao problema com números. Uma pedra solta de um lugar alto, sem o ar atrapalhar, cai $x$ metros em $t$ segundos, com

$$x(t) = 4{,}9t^2$$

É a fórmula $\frac{1}{2}gt^2$ com $g \approx 9{,}8\ \text{m/s}^2$. Aqui $x$ cresce para baixo, para não carregar sinal de menos.

Qual é a velocidade exatamente em $t = 1\ \text{s}$?

O que sabemos calcular é a velocidade média entre dois instantes. Pegue o instante $1$ e um outro, um pouquinho depois, $1 + h$. A letra $h$ é a duração do intervalo. A velocidade média é

$$v_m = \frac{x(1 + h) - x(1)}{h}$$

Agora é só encolher $h$ e olhar o que acontece. Com $h$ negativo, o intervalo fica antes do instante $1$, e a conta vale do mesmo jeito.

| $h$ (em segundos) | $v_m$ (em m/s) |
|---|---|
| $1$ | $14{,}7$ |
| $0{,}1$ | $10{,}29$ |
| $0{,}01$ | $9{,}849$ |
| $0{,}001$ | $9{,}8049$ |
| $-0{,}001$ | $9{,}7951$ |
| $-0{,}01$ | $9{,}751$ |
| $-0{,}1$ | $9{,}31$ |

Dos dois lados, os valores se apertam em volta de $9{,}8$. Dá para ver por quê. Abrindo o quadrado,

$$x(1 + h) - x(1) = 4{,}9(1 + 2h + h^2) - 4{,}9 = 9{,}8h + 4{,}9h^2$$

e, dividindo por $h$,

$$v_m = 9{,}8 + 4{,}9h$$

Quanto menor o $h$, menos sobra da segunda parcela. A velocidade em $t = 1\ \text{s}$ é $9{,}8\ \text{m/s}$.

Repare no que fizemos. Não colocamos $h = 0$ na fração do começo, porque isso daria zero sobre zero, e [não se divide por zero](/articles/os-axiomas-por-tras-da-aritmetica). Dividimos por $h$ enquanto ele era diferente de zero, simplificamos, e só então perguntamos para onde o resultado vai.

## O limite

Essa pergunta, "para onde vai?", tem nome. Chamamos de **limite** o valor de que uma função se aproxima quando a variável se aproxima de um ponto. No nosso caso,

$$\lim_{h \to 0} (9{,}8 + 4{,}9h) = 9{,}8$$

Lê-se "o limite de $9{,}8 + 4{,}9h$, quando $h$ tende a zero, é $9{,}8$".

Em geral, $\lim_{h \to a} f(h) = L$ quer dizer que os valores de $f(h)$ ficam tão perto de $L$ quanto você quiser, desde que $h$ esteja perto o bastante de $a$, **sem precisar ser $a$**.

Esse final é o ponto principal. O limite não se importa com o que acontece em $a$, só com a vizinhança. A função

$$q(h) = \frac{4{,}9(1 + h)^2 - 4{,}9}{h}$$

não existe em $h = 0$. O gráfico dela é a reta $9{,}8 + 4{,}9h$ com um furo. O limite é a altura onde o furo está.

![Gráfico da velocidade média em função de h: uma reta crescente com uma bolinha vazia em h igual a zero, na altura 9,8. Setas mostram os valores chegando ao furo pelos dois lados.](imagens/furo.svg)

*A função não tem valor no furo, mas tem limite.*

Uma definição que dispensa as palavras "perto o bastante" existe, e só ficou firme no século XIX, com Cauchy. Ela é assunto de curso de Cálculo. Aqui vamos usar a ideia, e aceitar sem prova que, numa expressão como $9{,}8 + 4{,}9h$ ou $2a + h$, sem divisão por $h$, o limite em zero é o que se obtém trocando $h$ por zero.

### Quando não há limite

Nem sempre existe um valor. Olhe para

$$\frac{|h|}{h}$$

Para $h$ positivo, $|h| = h$, e a fração vale $1$. Para $h$ negativo, $|h| = -h$, e ela vale $-1$. Por mais perto de zero que você chegue, a direita diz uma coisa e a esquerda diz outra. Esse limite não existe.

### Um palpite pela tabela

Às vezes a conta não simplifica tão fácil, e a tabela é o primeiro recurso. Olhe para

$$\frac{2^h - 1}{h}$$

Em $h = 0$ ela também vira zero sobre zero, e não há fator $h$ para cortar. Com a calculadora:

| $h$ | valor |
|---|---|
| $0{,}1$ | $0{,}7177$ |
| $0{,}01$ | $0{,}6956$ |
| $0{,}001$ | $0{,}6934$ |
| $-0{,}001$ | $0{,}6929$ |
| $-0{,}01$ | $0{,}6908$ |

Os números se apertam perto de $0{,}693$. A tabela não prova nada, porque só olhamos alguns pontos, mas dá um bom palpite. (O número exato é um velho conhecido dos [logaritmos](/articles/em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo), e fica para quando o número $e$ aparecer.)

## Da secante à tangente

Agora o mesmo raciocínio no desenho. Pegue a curva $f(x) = x^2$ e o ponto $(1, 1)$. Queremos a tangente ali.

Uma reta precisa de dois pontos, e só temos um. Então pegamos um segundo ponto na curva, em $x = 1 + h$. A reta que passa pelos dois se chama **secante**, e a inclinação dela é a subida dividida pelo avanço:

$$\frac{f(1 + h) - f(1)}{h}$$

Essa fração se chama **quociente de diferenças**. Com $h = 2$, a secante vai até $(3, 9)$ e tem inclinação $4$. Com $h = 1$, vai até $(2, 4)$ e tem inclinação $3$. Com $h = 0{,}5$, a inclinação é $2{,}5$.

![A parábola x ao quadrado com três retas secantes partindo do ponto (1, 1), de inclinações 4, 3 e 2,5, e a reta tangente, de inclinação 2, que só encosta na curva nesse ponto.](imagens/secantes.svg)

*Conforme o segundo ponto escorrega para o primeiro, a secante gira até a tangente.*

As contas já entregam o palpite: as inclinações vão para $2$. E é a reta que passa por $(1, 1)$ com inclinação $2$ que chamamos de **tangente** à curva nesse ponto.

Note que é a mesma conta da pedra. Velocidade média é a inclinação de uma secante no gráfico da posição, e velocidade instantânea é a inclinação da tangente.

## A derivada

Juntando tudo, temos a definição principal deste artigo. A **derivada** de uma função $f$ no ponto $a$ é

$$f'(a) = \lim_{h \to 0} \frac{f(a + h) - f(a)}{h}$$

quando esse limite existe. O símbolo $f'(a)$ se lê "f linha de a".

A derivada é a inclinação da tangente. Também é a rapidez com que $f$ muda naquele ponto: se $x$ anda um tiquinho, $f(x)$ anda aproximadamente $f'(a)$ vezes esse tiquinho.

O velocímetro fica explicado. Se $x(t)$ é a posição do carro no instante $t$, a velocidade instantânea é $x'(t)$. Marcar $80\ \text{km/h}$ não quer dizer que o carro andou $80\ \text{km}$ em hora alguma. Quer dizer que as velocidades médias, em intervalos cada vez menores em volta de agora, se aproximam de $80\ \text{km/h}$.

### Unidades e previsões

A derivada tem unidade: é a unidade de $f$ dividida pela de $x$. Posição em metros e tempo em segundos dão metros por segundo. Se $f$ é o custo em reais e $x$ a quantidade de pães, $f'$ é medida em reais por pão, e diz quanto custa, aproximadamente, fazer mais um.

Isso permite prever valores próximos. Perto de $a$, a curva e a tangente quase não se distinguem, então

$$f(a + h) \approx f(a) + f'(a) \cdot h$$

para $h$ pequeno. É o que você faz na estrada sem perceber: a $80\ \text{km/h}$, em um minuto o carro deve andar uns $1{,}3\ \text{km}$, desde que a velocidade não mude muito nesse minuto.

### A derivada de uma reta

Comece pela função afim, $f(x) = ax + b$. Em qualquer ponto $x$,

$$\frac{f(x + h) - f(x)}{h} = \frac{a(x + h) + b - (ax + b)}{h} = \frac{ah}{h} = a$$

O quociente vale $a$ para todo $h$ diferente de zero, então o limite é $a$:

$$f'(x) = a$$

Era de se esperar: a inclinação de uma reta é a mesma em todo lugar. Em particular, com $a = 0$, a função é constante e a derivada é zero. O que não muda tem taxa de mudança nula.

### A derivada de x²

Agora o caso que importa, $f(x) = x^2$:

$$\frac{(x + h)^2 - x^2}{h} = \frac{x^2 + 2xh + h^2 - x^2}{h} = \frac{2xh + h^2}{h} = 2x + h$$

Fazendo $h$ tender a zero, sobra $2x$. Está provado:

$$f'(x) = 2x$$

Em $x = 1$, a inclinação é $2$, como o desenho prometia.

Dá também para testar a previsão. Quanto é $1{,}01^2$? Com $a = 1$ e $h = 0{,}01$, a previsão dá $1 + 2 \cdot 0{,}01 = 1{,}02$. O valor exato é $1{,}0201$. O erro é o $h^2$ que a tangente ignora.

Com a derivada dá para escrever a tangente. A reta por $(1, 1)$ com inclinação $2$ é $y = 2x - 1$. E ela só encosta? Faça a distância vertical entre a curva e a reta:

$$x^2 - (2x - 1) = (x - 1)^2$$

Um quadrado nunca é negativo, e só é zero em $x = 1$. A parábola fica toda acima da reta e toca nela num ponto só.

## A derivada como função

Repare que $f'(x) = 2x$ não é um número, é uma receita: para cada ponto $x$, ela devolve a inclinação ali. Ou seja, a derivada é outra função.

| $x$ | $-2$ | $-1$ | $0$ | $1$ | $2$ |
|---|---|---|---|---|---|
| $f(x) = x^2$ | $4$ | $1$ | $0$ | $1$ | $4$ |
| $f'(x) = 2x$ | $-4$ | $-2$ | $0$ | $2$ | $4$ |

Onde a derivada é negativa, a curva desce. Onde é positiva, sobe (dá para provar em geral, num curso de Cálculo). No zero, a tangente está deitada: é o fundo da parábola.

### O vértice de novo

Vale para qualquer função do 2º grau, $f(x) = ax^2 + bx + c$, com $a \neq 0$. Calculando a diferença,

$$f(x + h) - f(x) = 2axh + ah^2 + bh$$

e dividindo por $h$, sobra $2ax + b + ah$. No limite,

$$f'(x) = 2ax + b$$

Onde a tangente fica deitada? Onde $f'(x) = 0$:

$$2ax + b = 0 \Rightarrow x = -\frac{b}{2a}$$

É o $x$ do vértice, que tínhamos achado completando o quadrado. Dois caminhos diferentes, o mesmo ponto. É a ideia de Fermat: para achar o máximo ou o mínimo, procure onde a tangente deita.

Um exemplo. Com $40\ \text{m}$ de tela, qual é o maior cercado retangular que dá para fazer? Se um lado mede $x$, o outro mede $20 - x$, e a área é

$$A(x) = x(20 - x) = -x^2 + 20x$$

A derivada é $A'(x) = -2x + 20$, que zera em $x = 10$. Antes disso ela é positiva (a área cresce), depois é negativa (a área encolhe). O máximo é o quadrado de lado $10\ \text{m}$, com $100\ \text{m}^2$.

![Gráfico da área do cercado em função do lado x: uma parábola de boca para baixo, que sobe de 0 a 10 e desce de 10 a 20, com a tangente horizontal no topo, em 100 metros quadrados.](imagens/vertice.svg)

*No topo, a tangente fica deitada.*

Um cuidado: derivada zero não garante máximo nem mínimo. A função $x^3$ tem derivada zero em $x = 0$ (o quociente ali é $h^2$), e mesmo assim ela sobe antes e depois. É preciso olhar o sinal dos dois lados.

### Quando não há derivada

A função $f(x) = |x|$ tem um bico em $x = 0$. O quociente de diferenças ali é $\frac{|h|}{h}$, que acabamos de ver: não tem limite. Logo $|x|$ não tem derivada em zero. No desenho, faz sentido, porque num bico não há uma direção só para a reta seguir.

## Derivar no computador

E se a função for complicada, e a gente só quiser um número? Uma saída é calcular o quociente com um $h$ bem pequeno.

> **Para programadores: quanto menor o h, melhor?** Na matemática, sim. No computador, não.
>
> ```python
> >>> def derivada(f, x, h):
> ...     return (f(x + h) - f(x)) / h
> ...
> >>> def quadrado(x):
> ...     return x * x
> ...
> >>> for h in (0.1, 0.001, 1e-08, 1e-12, 1e-15, 1e-16):
> ...     print(h, derivada(quadrado, 1.0, h))
> ...
> 0.1 2.100000000000002
> 0.001 2.0009999999996975
> 1e-08 1.999999987845058
> 1e-12 2.000177801164682
> 1e-15 2.220446049250313
> 1e-16 0.0
>
> ```
>
> A resposta certa é $2$. No começo, diminuir o `h` ajuda. Depois atrapalha, e com `1e-16` o resultado é zero. O motivo é o [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula): `1.0 + 1e-16` é arredondado de volta para `1.0`, e a diferença some. Antes disso, subtrair dois números quase iguais deixa só os algarismos contaminados pelo arredondamento, que depois são divididos por um número minúsculo.
>
> Um truque que melhora bastante é olhar um passo para cada lado, `(f(x + h) - f(x - h)) / (2 * h)`. O erro proporcional ao `h`, que vem de um lado com um sinal e do outro com o sinal trocado, se cancela.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Limite | o valor de que a função se aproxima, sem precisar estar no ponto |
| Secante | reta por dois pontos da curva |
| Quociente de diferenças | $\frac{f(a + h) - f(a)}{h}$, a inclinação da secante |
| Derivada | o limite desse quociente quando $h \to 0$ |
| Tangente | a reta por $(a, f(a))$ com inclinação $f'(a)$ |
| Função afim | $(ax + b)' = a$ |
| Função do 2º grau | $(ax^2 + bx + c)' = 2ax + b$ |
| Vértice | onde $f'(x) = 0$ |

## Exercícios

1. Calcule $\lim_{h \to 0} (6 + h)$ e $\lim_{h \to 0} \frac{h^2 + 3h}{h}$.

   ::: resposta
   O primeiro é $6$. No segundo, para $h \neq 0$, a fração vale $h + 3$, e o limite é $3$.
   :::

2. Para $f(x) = x^2$, ache a inclinação da secante entre $x = 3$ e $x = 3{,}1$. Compare com a derivada em $3$.

   ::: resposta
   $\frac{9{,}61 - 9}{0{,}1} = 6{,}1$. A derivada é $f'(3) = 6$, e a diferença é o próprio $h = 0{,}1$.
   :::

3. Qual a derivada de $f(x) = -3x + 7$?

   ::: resposta
   É a inclinação da reta: $f'(x) = -3$, em todo ponto.
   :::

4. Escreva a reta tangente a $f(x) = x^2$ no ponto de $x = 3$.

   ::: resposta
   O ponto é $(3, 9)$ e a inclinação é $6$: $y = 9 + 6(x - 3) = 6x - 9$.
   :::

5. A pedra do artigo tem $x(t) = 4{,}9t^2$. Qual a velocidade em $t = 3\ \text{s}$?

   ::: resposta
   $x'(t) = 9{,}8t$, então $x'(3) = 29{,}4\ \text{m/s}$. É o $v = gt$ da cinemática.
   :::

6. Ache o vértice de $f(x) = 2x^2 - 8x + 1$ usando a derivada.

   ::: resposta
   $f'(x) = 4x - 8 = 0$ dá $x = 2$, e $f(2) = -7$. O vértice é $(2, -7)$, um mínimo, porque a derivada passa de negativa para positiva.
   :::

7. Uma bola chutada para cima tem altura $y(t) = 20t - 5t^2$, em metros. Quando ela está no ponto mais alto, e a que altura?

   ::: resposta
   $y'(t) = 20 - 10t$ zera em $t = 2\ \text{s}$, e $y(2) = 20\ \text{m}$.
   :::

8. Use a definição para mostrar que a derivada de $f(x) = x^3$ é $3x^2$.

   ::: resposta
   $(x + h)^3 = x^3 + 3x^2h + 3xh^2 + h^3$. Tirando $x^3$ e dividindo por $h$, sobra $3x^2 + 3xh + h^2$, cujo limite é $3x^2$.
   :::

## Concluindo

O velocímetro não divide zero por zero. A velocidade num instante é o valor para onde as velocidades médias caminham quando o intervalo encolhe, e a isso demos o nome de derivada. No desenho, é a inclinação da reta tangente.

Com uma definição só, saíram a velocidade da pedra, a tangente da parábola e o maior cercado. O passo seguinte é não precisar abrir o limite toda vez: há regras prontas para derivar somas, produtos e potências, e há a conta inversa, que recupera a posição a partir da velocidade. É por aí que o Cálculo começa de verdade.

Até a próxima!

## Fontes

- [MacTutor, a ascensão do cálculo](https://mathshistory.st-andrews.ac.uk/HistTopics/The_rise_of_calculus/): os máximos e mínimos de Fermat, o elogio de Lagrange, o tratado das fluxões de 1666, a crítica de Berkeley em 1734 e a definição firme com Cauchy.
- [MacTutor, Leibniz](https://mathshistory.st-andrews.ac.uk/Biographies/Leibniz/): o artigo de 1684, a opinião de Bernoulli, a acusação de Keill e o relatório da Royal Society escrito por Newton.
- [MacTutor, Newton](https://mathshistory.st-andrews.ac.uk/Biographies/Newton/): o método das fluxões e a descoberta independente de Leibniz.
- [OpenStax, *Calculus*, vol. 1, seção 2.2](https://openstax.org/books/calculus-volume-1/pages/2-2-the-limit-of-a-function): a ideia de limite, as tabelas de valores e os limites que não existem.
- [OpenStax, *Calculus*, vol. 1, seção 3.1](https://openstax.org/books/calculus-volume-1/pages/3-1-defining-the-derivative): secante, tangente, quociente de diferenças, derivada e velocidade instantânea.
- Gelson Iezzi, Carlos Murakami e Nilson José Machado, *Fundamentos de Matemática Elementar*, vol. 8 (Limites, derivadas e noções de integral), Atual, caps. II (Limite) e VI (Derivadas): a definição de limite, a interpretação geométrica e a interpretação cinemática da derivada.
- James Stewart, *Cálculo*, vol. 1, Cengage, cap. 2 (Limites e derivadas): o problema da tangente e da velocidade, o limite de uma função e a derivada como função.
