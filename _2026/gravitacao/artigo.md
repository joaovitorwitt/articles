---
titulo: "A Lua está caindo? Movimento circular e gravitação universal"
slug: a-lua-esta-caindo-movimento-circular-e-gravitacao-universal
descricao: "Da aceleração que só muda a direção ao argumento de Newton: por que a Lua cai sem nunca chegar, como se pesa a Terra e o que segura a Estação Espacial."
serie: fisica-basica
ordem: 8
tags: [física]
requisitos: [por-que-uma-volta-tem-360-graus-radianos-e-o-circulo-trigonometrico, por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, com-que-angulo-chutar-para-a-bola-ir-mais-longe-vetores-e-lancamento-obliquo, quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si]
data: "2027-03-08"
status: pronto
---

Solte uma bola da mão e ela cai. Agora olhe para a Lua, uma bola de uns $7{,}3 \times 10^{22}\ \text{kg}$ pendurada a mais de $380\,000\ \text{km}$ daqui. Ela também é pesada, e a Terra também a puxa. Então por que ela não despenca na nossa cabeça?

A resposta que a gente costuma ouvir, "porque está longe", não explica nada: ela está longe, mas é puxada. A resposta certa é mais estranha e mais bonita: a Lua **está** caindo, o tempo todo, e nunca chega. Isso é possível? E o que separa uma bola que cai no seu pé de um satélite que passa por cima da sua cabeça a $7{,}7\ \text{km/s}$?

Neste artigo vamos entender o movimento circular, ver por que andar em círculo, mesmo com rapidez constante, é ter aceleração, e usar isso para seguir o raciocínio de Newton até a lei da gravitação universal. No fim, você vai calcular a velocidade e o período da Estação Espacial com uma fórmula de uma linha.

Então pegue papel e caneta, e vamos lá.

## Dar voltas sem mudar de rapidez

Um corpo está em **movimento circular uniforme** quando percorre uma circunferência de raio $r$ com rapidez constante. É o ponteiro dos segundos, a roda-gigante a girar, a Lua em volta da Terra (de forma aproximada, como veremos).

Três grandezas descrevem o movimento. O **período** $T$ é o tempo de uma volta completa, e a **frequência** $f = \frac{1}{T}$ é quantas voltas cabem em um segundo. Uma roda que dá uma volta a cada $2\ \text{s}$ tem $T = 2\ \text{s}$ e $f = 0{,}5$ volta por segundo, ou $0{,}5\ \text{Hz}$ (hertz, o nome dessa unidade). Um aviso sobre as letras: no artigo de [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton), $T$ era a tração e $f$ o atrito, e no de [vetores](/articles/com-que-angulo-chutar-para-a-bola-ir-mais-longe-vetores-e-lancamento-obliquo), $T$ era o tempo de voo. Aqui as duas letras são do período e da frequência, e o contexto deixa claro qual é qual.

A terceira grandeza vem do [artigo de radianos](/articles/por-que-uma-volta-tem-360-graus-radianos-e-o-circulo-trigonometrico). A **velocidade angular** $\omega$ (letra grega ômega) é o ângulo que o corpo varre por segundo, em radianos. Uma volta completa são $2\pi$ rad, então

$$\omega = \frac{2\pi}{T}$$

e a unidade é rad/s. E a rapidez, a de verdade, em metros por segundo? Em uma volta o corpo percorre uma circunferência, $2\pi r$, e leva $T$. Logo $v = \frac{2\pi r}{T}$, ou, usando a igualdade acima,

$$v = \omega \cdot r$$

Dá para ver essa conta de outro jeito: um arco é $s = r\theta$, e dividir tudo pelo tempo troca $s$ por $v$ e $\theta$ por $\omega$. Dois pontos de uma mesma roda têm o mesmo $\omega$ (giram juntos), mas o de fora anda mais depressa: $v$ cresce com $r$.

A Lua dá uma volta em torno da Terra em $27{,}3217$ dias, a uma distância média de $384\,400\ \text{km}$ (dados da NASA). Em segundos, $T = 27{,}3217 \cdot 86\,400 \approx 2{,}36 \times 10^6\ \text{s}$, então $\omega = \frac{2\pi}{T} \approx 2{,}66 \times 10^{-6}\ \text{rad/s}$. A rapidez fica

$$v = \omega r \approx 2{,}66 \times 10^{-6} \cdot 3{,}844 \times 10^{8} \approx 1{,}02 \times 10^{3}\ \text{m/s}$$

Cerca de $1{,}02\ \text{km/s}$, e a NASA dá $1{,}022\ \text{km/s}$ para a velocidade orbital média. A conta bate.

## Acelerar sem ganhar rapidez

Aqui vem a parte que contraria a intuição. Na cinemática, rapidez constante queria dizer aceleração zero. Em uma reta, sim. Mas a aceleração é a variação da **velocidade**, e a velocidade é um vetor, com módulo, direção e sentido. No círculo, o módulo fica igual, mas a direção muda a cada instante. Então a velocidade muda, e há aceleração.

Vamos achar quanto vale, com o que já sabemos de vetores. Pegue o corpo em dois instantes, A e B, separados por um intervalo curto $\Delta t$. Nos dois, a rapidez é $v$. Em $\Delta t$ ele percorre um arco de comprimento $v \cdot \Delta t$, e como arco é raio vezes ângulo, o ângulo girado é

$$\Delta\theta = \frac{v \cdot \Delta t}{r}$$

A velocidade é sempre tangente à circunferência, perpendicular ao raio. Quando o raio gira $\Delta\theta$, o vetor velocidade gira o mesmo $\Delta\theta$. Agora desenhe $\vec{v}_1$ e $\vec{v}_2$ saindo do mesmo ponto, como na figura, e ligue as pontas: o vetor $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$ fecha um triângulo isósceles, de dois lados $v$ com ângulo $\Delta\theta$ entre eles.

![Os dois vetores velocidade, no mesmo ponto, e a diferença entre eles](imagens/aceleracao.svg)

Para um ângulo pequeno, o terceiro lado é quase um pedacinho de arco de raio $v$ e ângulo $\Delta\theta$, ou seja, $|\Delta\vec{v}| \approx v \cdot \Delta\theta$. Trocando $\Delta\theta$:

$$|\Delta\vec{v}| \approx v \cdot \frac{v \cdot \Delta t}{r} \quad\Rightarrow\quad \frac{|\Delta\vec{v}|}{\Delta t} \approx \frac{v^2}{r}$$

Isso é o módulo da aceleração. O "quase" vira igual quando $\Delta t$ encolhe, o mesmo truque do intervalo cada vez menor da cinemática. E a direção? Os dois ângulos da base do triângulo isósceles medem $90° - \frac{\Delta\theta}{2}$ cada um, e vão a $90°$ quando $\Delta\theta$ vai a zero: $\Delta\vec{v}$ fica perpendicular à velocidade. Como a velocidade é tangente, a aceleração é **radial**, e na figura ela aponta para dentro, para o centro. Por isso se chama **aceleração centrípeta** (do latim, "que busca o centro"), escrita $a_c$:

$$a_c = \frac{v^2}{r} = \omega^2 \cdot r$$

A segunda igualdade sai de $v = \omega r$. Repare no que a fórmula diz: mesma rapidez numa curva mais fechada (raio menor) pede aceleração maior, e dobrar a rapidez numa mesma curva quadruplica a aceleração.

Um carro de $1000\ \text{kg}$ faz uma curva de $100\ \text{m}$ de raio a $72\ \text{km/h}$, que são $20\ \text{m/s}$. A aceleração é $\frac{20^2}{100} = 4\ \text{m/s}^2$, apontando para o centro da curva. Pela segunda lei, $\sum F = m \cdot a$, a resultante das forças vale $1000 \cdot 4 = 4000\ \text{N}$, e também aponta para o centro.

Essa resultante tem nome: **força centrípeta**. Mas cuidado, porque ela **não é uma força nova**. É o nome que se dá à resultante quando o movimento é circular, e o que a produz depende do caso. No carro, é o atrito dos pneus com o chão. Na pedra girando num barbante, é a tração. Na Lua, como vamos ver, é a gravidade. Se o atrito acabar (óleo na pista), o carro segue em linha reta, tangente à curva, como manda a primeira lei. A sensação de ser jogado para fora é a inércia do seu corpo, que quer continuar em linha reta enquanto o carro vira.

## A ideia de Newton

Agora podemos voltar à Lua. Ela tem rapidez constante num círculo (quase), então tem aceleração centrípeta. Com os dados da NASA, $a_c = \frac{4\pi^2 r}{T^2} \approx 2{,}7 \times 10^{-3}\ \text{m/s}^2$, e essa expressão sai de $\omega^2 r$ com $\omega = \frac{2\pi}{T}$. Pelas leis de Newton, uma aceleração pede uma força. Que força aponta da Lua para a Terra?

A história mais famosa é a da maçã. Newton contou, perto do fim da vida, que em 1665, quando se retirou da universidade por causa da peste, a queda de uma maçã o fez pensar no sistema da gravidade. Quem registrou o relato foram dois conhecidos dele, John Conduitt e William Stukeley, e nesses relatos a maçã apenas cai da árvore: Stukeley conta uma tarde de chá debaixo de macieiras, no jardim. A maçã na cabeça não aparece neles.

O que importa é a pergunta. O MacTutor resume assim: a ideia nova de Newton, por volta de 1666, foi imaginar que a gravidade da Terra também chega até a Lua. A mesma força que derruba a maçã seria a que segura a Lua na órbita.

Como testar? Se a força que a Terra faz cai com a distância, a Lua, que está muito mais longe, deveria sentir uma força bem menor que a maçã. A distância dela, $384\,400\ \text{km}$, é $\frac{384\,400}{6371} \approx 60$ vezes o raio médio da Terra ($6371\ \text{km}$, também da NASA). Vamos ver quanto a força cai. Na superfície, a aceleração é $g \approx 9{,}8\ \text{m/s}^2$. A da Lua, a que acabamos de calcular, é $2{,}7 \times 10^{-3}\ \text{m/s}^2$. A razão é

$$\frac{9{,}8}{2{,}7 \times 10^{-3}} \approx 3600 = 60^2$$

A Lua está a $60$ raios da Terra, e a aceleração dela é $60^2$ vezes menor. Dobrar a distância divide a força por $4$, triplicar divide por $9$, e assim por diante: a força cai com o **inverso do quadrado** da distância. Foi o que Newton concluiu.

Falta saber de que mais a força depende. O peso de um corpo na Terra é proporcional à massa $m$ dele. Pela terceira lei, o corpo puxa a Terra com a mesma força, e então, pela simetria, a força tem que ser proporcional também à massa $M$ da Terra. Esse raciocínio é um argumento de Newton, e quem o sustenta, no fim, é o acordo com as medidas. Juntando tudo, a **lei da gravitação universal**:

$$F = G \cdot \frac{m_1 \cdot m_2}{r^2}$$

Dois corpos quaisquer, de massas $m_1$ e $m_2$, com os centros a uma distância $r$, se atraem com forças de mesmo módulo $F$ (uma em cada corpo, em sentidos opostos, como a terceira lei manda). A letra $G$ é a **constante gravitacional**, a mesma para todo o universo, e dá o fator certo para as unidades baterem. "Universal" quer dizer que vale para a maçã, a Lua, a Estação Espacial e dois grãos de areia. Newton publicou isso nos *Principia*, em 1687. A fórmula vale para pontos e para corpos esféricos, com $r$ medido entre os centros, que é o caso da Terra e da Lua. Para outros corpos, funciona bem quando a distância é grande perto do tamanho deles.

## A constante que ninguém sentia

Newton chegou à proporcionalidade com $m_1 m_2 / r^2$, mas o valor de $G$ não estava nela. Sem ele, só dava para comparar forças, nunca calcular uma.

O número só apareceu cerca de um século depois. Em 1798, o inglês Henry Cavendish mediu a atração entre massas que dava para pôr em cima de uma mesa. Ele pendurou massas pequenas num fio e pôs duas massas grandes e fixas perto delas. A atração torcia o fio um pouquinho, e essa torção podia ser medida. Torção medida, massas e distância conhecidas, sobrava $G$.

O valor atual recomendado (CODATA 2022) é

$$G = 6{,}674\,30 \times 10^{-11}\ \text{N} \cdot \text{m}^2/\text{kg}^2$$

com uma incerteza relativa de $2{,}2 \times 10^{-5}$. O $10^{-11}$, que o [artigo de notação científica](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si) ensinou a ler, é muito pequeno. Duas pessoas, uma de $70\ \text{kg}$ e outra de $60\ \text{kg}$, a $1\ \text{m}$ uma da outra, se atraem com

$$F = 6{,}674 \times 10^{-11} \cdot \frac{70 \cdot 60}{1^2} \approx 2{,}8 \times 10^{-7}\ \text{N}$$

Menos de um milionésimo de newton, bilhões de vezes menos que o peso de uma delas. Por isso você não se sente atraído pela pessoa do lado: a gravidade só se faz notar quando pelo menos um dos corpos é do tamanho de um planeta.

E o planeta? Com $G$ conhecido, dá para calcular a gravidade de um planeta. Olhe a força que a Terra, de massa $M$ e raio $R$, faz num corpo de massa $m$ na superfície. Pela lei, $F = \frac{G M m}{R^2}$. Pela segunda lei, esse é o peso, $F = mg$. As massas $m$ se cancelam:

$$g = \frac{G \cdot M}{R^2}$$

Aqui está o $g \approx 9{,}8\ \text{m/s}^2$ da cinemática, que agora tem uma causa e um motivo para ser igual para qualquer massa: o $m$ do corpo que cai aparece dos dois lados e sai da conta, a mesma razão do martelo e da pena. E $g$ não é uma constante da natureza, é uma consequência da massa e do raio da Terra, e vale outro número em outro astro. Com os dados da NASA, $\frac{G M}{R^2}$ dá $9{,}82\ \text{m/s}^2$ na superfície média, que é o valor da tabela deles.

Dá também para ir ao contrário. Se $g$ e $R$ foram medidos muito antes de Cavendish, $M = \frac{g R^2}{G}$ só dependia de $G$. Em 1798, de repente, a massa da Terra deixou de ser um mistério: $M = \frac{9{,}82 \cdot (6{,}371 \times 10^6)^2}{6{,}674 \times 10^{-11}} \approx 5{,}97 \times 10^{24}\ \text{kg}$, igual aos $5{,}9722 \times 10^{24}\ \text{kg}$ da NASA.

## Satélite: a gravidade fazendo o papel de centrípeta

Agora juntamos as duas metades do artigo. Um satélite de massa $m$ em órbita circular de raio $r$, em volta de um astro de massa $M$, só tem a gravidade puxando-o. Essa é a força centrípeta, então

$$\frac{G M m}{r^2} = m \cdot \frac{v^2}{r}$$

A massa $m$ do satélite cancela de novo, e $v^2 = \frac{G M}{r}$:

$$v = \sqrt{\frac{G M}{r}}$$

Não importa se o satélite é uma lata ou uma estação inteira: a velocidade da órbita depende só do astro e da distância. E repare na direção da dependência: quanto **mais longe**, **mais devagar**. O período é uma volta, $2\pi r$, dividida por essa rapidez:

$$T = \frac{2\pi r}{v} = 2\pi\sqrt{\frac{r^3}{G M}}$$

Um detalhe prático: a NASA publica direto o produto $GM_T = 3{,}986 \times 10^{14}\ \text{m}^3/\text{s}^2$, que bate com $G$ vezes a massa da Terra. Vamos usar esse número (note que $r$ é medido do **centro** da Terra, e não da superfície).

A Estação Espacial Internacional orbita a uma altitude de $370$ a $460\ \text{km}$, segundo a NASA. Tome $400\ \text{km}$ e o raio médio da Terra, $6371\ \text{km}$, então $r = 6771\ \text{km}$. Em Python:

```python
>>> from math import pi, sqrt
>>> GM = 3.986e14                      # G vezes a massa da Terra, em m^3/s^2
>>> def orbita(r):
...     v = sqrt(GM / r)
...     T = 2 * pi * r / v
...     return v, T
...
>>> v, T = orbita(6.371e6 + 4.0e5)     # Estação Espacial, a 400 km
>>> round(v), round(T / 60, 1)
(7673, 92.4)
>>> v, T = orbita(3.844e8)             # Lua
>>> round(v), round(T / 86400, 1)
(1018, 27.5)
```

A estação anda a $7673\ \text{m/s}$, perto de $7{,}7\ \text{km/s}$, e dá uma volta em $92{,}4$ minutos. A NASA diz que ela viaja a cerca de cinco milhas por segundo e orbita a Terra mais ou menos a cada $90$ minutos, e que faz $16$ órbitas por dia. A conta fecha. Para a Lua, saem $1018\ \text{m/s}$ e $27{,}5$ dias, contra $1022\ \text{m/s}$ e $27{,}32$ dias das tabelas. A pequena diferença vem das simplificações da conta: a órbita da Lua é uma elipse levemente achatada (excentricidade de $0{,}055$), e ignoramos a massa da própria Lua. Para uma primeira conta, círculo serve.

> **Para programadores: a função que dá a velocidade.** A função `orbita` é uma linha de física e serve para qualquer astro, basta trocar o `GM`. Com o da Lua ($4{,}90 \times 10^{12}\ \text{m}^3/\text{s}^2$, também da NASA) e o raio dela mais a altura, você acha a velocidade de uma sonda que a orbita.

## O canhão de Newton

E a Lua, afinal? Ela está caindo ou não? Está. Com a aceleração de $2{,}7 \times 10^{-3}\ \text{m/s}^2$ dirigida para a Terra, a Lua "cai" em direção à Terra cerca de $\frac{1}{2} \cdot 2{,}7 \times 10^{-3} \cdot 1^2 \approx 1{,}4\ \text{mm}$ a cada segundo. Pouquíssimo. Mas nesse mesmo segundo ela anda $1{,}02\ \text{km}$ para o lado, e o círculo da órbita se afasta da reta tangente justamente esses $1{,}4\ \text{mm}$. A Lua cai exatamente o que a curva pede: ela cai sem se aproximar.

Newton explicou isso com uma figura que ficou famosa como o "canhão de Newton" (a palavra canhão não está no texto dele, mas é o nome que pegou). Ele imagina um corpo lançado na horizontal do alto de uma montanha, sem ar. Quanto maior a velocidade do lançamento, mais longe ele cai, porque o próprio peso o desvia da reta. Com velocidades cada vez maiores, diz Newton, o corpo chegaria enfim além da circunferência da Terra e voltaria à montanha de onde partiu.

![Corpo lançado de uma montanha: quanto mais rápido, mais longe cai, até dar a volta na Terra](imagens/canhao.svg)

Um satélite, portanto, não escapou da gravidade: está em queda livre, só que com tanta velocidade lateral que o chão nunca chega. É o lançamento horizontal do artigo de vetores levado ao limite. Nesse limite, a velocidade é a $\sqrt{\frac{GM}{r}}$ que calculamos, perto de $7{,}9\ \text{km/s}$ na altura do solo, se não houvesse ar nem montanhas.

Isso explica o astronauta que flutua na estação. A $400\ \text{km}$ de altitude, a gravidade ainda vale $\frac{GM}{r^2} \approx 8{,}7\ \text{m/s}^2$, uns $89\%$ da de superfície. Ele não flutua por falta de gravidade. Flutua porque ele, a estação e tudo lá dentro caem juntos, com a mesma aceleração, e por isso nada o empurra contra o piso, como num elevador cujo cabo arrebentou (e a balança não marca nada, como no artigo das leis de Newton).

## As leis de Kepler

Antes de Newton, Johannes Kepler já tinha descrito como os planetas se movem, sem saber o porquê. Analisando as observações de Tycho Brahe, chegou a três leis, publicadas em 1609 e 1619. Só vamos enunciá-las:

1. **Lei das órbitas:** cada planeta se move numa elipse, com o Sol em um dos focos.
2. **Lei das áreas:** a reta que liga o planeta ao Sol varre áreas iguais em tempos iguais (o planeta anda mais depressa perto do Sol).
3. **Lei dos períodos:** o quadrado do período é proporcional ao cubo do semieixo maior da órbita.

As duas primeiras aparecem na *Astronomia nova* (1609) e a terceira na *Harmonices mundi* (1619). Newton mostrou que as três decorrem da gravitação universal. Provar as duas primeiras, com a elipse, fica fora deste artigo (o ponto de partida é a órbita circular), mas a terceira, para o círculo, já está na nossa mão. Elevando ao quadrado o período que achamos:

$$T^2 = \frac{4\pi^2}{G M} \cdot r^3$$

O quadrado do período é proporcional ao cubo do raio, e a constante $\frac{4\pi^2}{GM}$ só depende do astro central. Para o círculo, o semieixo maior é o próprio raio. É a terceira lei de Kepler, que saiu da gravitação sem nenhum dado de planeta.

E a história ainda tem uma volta. Segundo o MacTutor, foi da lei da força no movimento circular e da terceira lei de Kepler que Newton tirou a lei do inverso do quadrado. Dá para refazer: $a_c = \frac{4\pi^2 r}{T^2}$, e se $T^2$ é proporcional a $r^3$, então $a_c$ é proporcional a $\frac{r}{r^3} = \frac{1}{r^2}$. A lei de Kepler, que já estava nos livros, escondia o quadrado dentro dela.

Um teste com os números que temos. A Estação ($r = 6771\ \text{km}$, $T = 92{,}4\ \text{min}$) e a Lua ($r = 384\,400\ \text{km}$) giram em torno da mesma Terra, então $\frac{T^2}{r^3}$ tem que ser igual para as duas. A razão entre os raios é $\frac{384\,400}{6771} \approx 56{,}8$, e $56{,}8^{\,3/2} \approx 428$ vezes o período da estação dá $92{,}4 \cdot 428 \approx 39\,500\ \text{min}$, perto de $27{,}4$ dias. Um período de um satélite a $400\ \text{km}$, conhecido, entrega o período da Lua sem saber $G$ nem a massa da Terra.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Movimento circular uniforme | rapidez constante, raio $r$, período $T$, frequência $f = \frac{1}{T}$ |
| Velocidade angular | $\omega = \frac{2\pi}{T}$, em rad/s, e $v = \omega \cdot r$ |
| Aceleração centrípeta | $a_c = \frac{v^2}{r} = \omega^2 r$, para o centro, mesmo com rapidez constante |
| Força centrípeta | a resultante que aponta para o centro: atrito, tração, gravidade; não é força nova |
| Gravitação universal | $F = G\frac{m_1 m_2}{r^2}$, forças iguais e opostas nos dois corpos |
| Constante $G$ | $6{,}674\,30 \times 10^{-11}\ \text{N} \cdot \text{m}^2/\text{kg}^2$; Cavendish, 1798 |
| Gravidade de um astro | $g = \frac{GM}{R^2}$, igual para qualquer massa |
| Órbita circular | $v = \sqrt{\frac{GM}{r}}$ e $T = 2\pi\sqrt{\frac{r^3}{GM}}$ |
| Satélite | cai sempre, com velocidade lateral tal que o chão se curva junto |
| Terceira lei de Kepler | $T^2 = \frac{4\pi^2}{GM} r^3$ para a órbita circular |

## Exercícios

1. A Terra gira em torno do próprio eixo uma vez a cada $23{,}9345\ \text{h}$. No equador, onde o raio é $6378\ \text{km}$, calcule $\omega$, a rapidez $v$ de quem está parado no chão e a aceleração centrípeta. Compare com $g$.

   ::: resposta
   $T = 23{,}9345 \cdot 3600 \approx 86\,164\ \text{s}$, então $\omega = \frac{2\pi}{T} \approx 7{,}29 \times 10^{-5}\ \text{rad/s}$. A rapidez é $v = \omega r \approx 7{,}29 \times 10^{-5} \cdot 6{,}378 \times 10^6 \approx 465\ \text{m/s}$, uns $1670\ \text{km/h}$. A aceleração é $a_c = \omega^2 r \approx 0{,}034\ \text{m/s}^2$, só $0{,}35\%$ de $g$. É por isso que a Terra girando mal altera o seu peso.
   :::

2. Um carro de $1200\ \text{kg}$ faz uma curva de $50\ \text{m}$ de raio a $54\ \text{km/h}$. Qual é a aceleração e que força o chão faz nele?

   ::: resposta
   $54\ \text{km/h} = 15\ \text{m/s}$, então $a_c = \frac{15^2}{50} = 4{,}5\ \text{m/s}^2$. A força (de atrito, para o centro da curva) é $F = 1200 \cdot 4{,}5 = 5400\ \text{N}$.
   :::

3. Se a velocidade do carro do exercício anterior dobrasse, e o raio continuasse o mesmo, o que aconteceria com a aceleração e a força necessárias?

   ::: resposta
   Como $a_c = \frac{v^2}{r}$, dobrar $v$ quadruplica a aceleração, para $18\ \text{m/s}^2$, e a força vai a $21\,600\ \text{N}$. Se o atrito não der essa força, o carro sai da curva pela tangente.
   :::

4. Uma pessoa de $70\ \text{kg}$ e outra de $60\ \text{kg}$ estão a $1\ \text{m}$ uma da outra. Qual é a força gravitacional entre elas? Quantas vezes ela é menor que o peso da pessoa de $70\ \text{kg}$ ($g = 9{,}8\ \text{m/s}^2$)?

   ::: resposta
   $F = 6{,}674 \times 10^{-11} \cdot \frac{70 \cdot 60}{1^2} \approx 2{,}8 \times 10^{-7}\ \text{N}$. O peso é $70 \cdot 9{,}8 = 686\ \text{N}$, e $\frac{686}{2{,}8 \times 10^{-7}} \approx 2{,}4 \times 10^{9}$: a atração é cerca de dois bilhões e meio de vezes menor.
   :::

5. A Lua tem $GM_{\text{Lua}} = 4{,}90 \times 10^{12}\ \text{m}^3/\text{s}^2$ e raio médio de $1737{,}4\ \text{km}$. Calcule a aceleração da gravidade na superfície dela e compare com os $1{,}62\ \text{m/s}^2$ do artigo sobre as leis de Newton.

   ::: resposta
   $g_{\text{Lua}} = \frac{GM}{R^2} = \frac{4{,}90 \times 10^{12}}{(1{,}7374 \times 10^6)^2} \approx 1{,}62\ \text{m/s}^2$. O mesmo valor, agora com a explicação.
   :::

6. Um satélite **geoestacionário** fica sempre sobre o mesmo ponto do equador, ou seja, dá uma volta em $23{,}9345\ \text{h}$, o período de rotação da Terra. A que distância do centro da Terra ele orbita, e a que altitude? Com que rapidez ele anda?

   ::: resposta
   De $T^2 = \frac{4\pi^2}{GM} r^3$ sai $r = \left(\frac{GM \cdot T^2}{4\pi^2}\right)^{1/3}$. Com $T \approx 86\,164\ \text{s}$ e $GM = 3{,}986 \times 10^{14}$, $r \approx 4{,}216 \times 10^7\ \text{m}$, ou $42\,164\ \text{km}$ do centro. Tirando o raio da Terra, $6371\ \text{km}$, a altitude é de uns $35\,800\ \text{km}$. A rapidez é $v = \sqrt{\frac{GM}{r}} \approx 3{,}07\ \text{km/s}$, bem menos que a da estação, porque está bem mais longe.
   :::

7. Sem usar $G$ nem a massa da Terra, use o período de $92{,}4$ minutos da estação (a $6771\ \text{km}$ do centro) e a terceira lei de Kepler para achar o período da Lua, a $384\,400\ \text{km}$.

   ::: resposta
   $\frac{T_L^2}{T_E^2} = \left(\frac{r_L}{r_E}\right)^3$, logo $T_L = T_E \cdot \left(\frac{384\,400}{6771}\right)^{3/2} \approx 92{,}4 \cdot 427{,}7 \approx 39\,500\ \text{min}$, que são $27{,}4$ dias. A NASA dá $27{,}32$.
   :::

## Concluindo

Começamos com uma pergunta: por que a Lua não cai? A resposta foi que ela cai, só que a velocidade para o lado é tanta que o chão se curva junto. Para chegar aí foi preciso ver que andar em círculo é ser acelerado para o centro, com $a_c = \frac{v^2}{r}$, e que a força que causa isso, a centrípeta, é o nome do papel que uma força faz, e não uma força nova.

Newton juntou o que Kepler descreveu com as leis do movimento que ele mesmo formulou, e concluiu que a mesma gravidade que derruba a maçã segura a Lua. Cavendish deu o número que faltava. Com ele, $g$ e $M$ deixaram de ser dois dados soltos e viraram uma só coisa, e uma linha de álgebra, $v = \sqrt{\frac{GM}{r}}$, descreveu a Lua, a Estação Espacial e qualquer satélite.

Ficaram de fora as órbitas que não são círculos, a energia de uma órbita e a velocidade necessária para escapar da Terra de vez. Para isso a conservação da energia vai precisar de uma forma de energia potencial que sirva a grandes distâncias, e esse é o assunto que vem mais adiante, na física.

Até a próxima!

## Fontes

- [OpenStax, *University Physics* vol. 1, 4.4 Uniform and Nonuniform Circular Motion](https://openstax.org/books/university-physics-volume-1/pages/4-4-uniform-circular-motion): período, velocidade angular, $a_c = \frac{v^2}{r}$ e a direção para o centro.
- [OpenStax, 13.1 Newton's Law of Universal Gravitation](https://openstax.org/books/university-physics-volume-1/pages/13-1-newtons-law-of-universal-gravitation) e [13.2 Gravitation Near Earth's Surface](https://openstax.org/books/university-physics-volume-1/pages/13-2-gravitation-near-earths-surface): a comparação de Newton entre a Lua e a queda na Terra, o inverso do quadrado, o experimento de Cavendish (1798), $g = \frac{GM}{R^2}$ e a massa da Terra.
- [OpenStax, 13.4 Satellite Orbits and Energy](https://openstax.org/books/university-physics-volume-1/pages/13-4-satellite-orbits-and-energy) e [13.5 Kepler's Laws of Planetary Motion](https://openstax.org/books/university-physics-volume-1/pages/13-5-keplers-laws-of-planetary-motion): $v = \sqrt{\frac{GM}{r}}$, o período, o exemplo da Estação Espacial e o enunciado das leis de Kepler.
- [NIST, CODATA 2022: constante gravitacional](https://physics.nist.gov/cgi-bin/cuu/Value?bg): o valor de $G$ e a incerteza.
- NASA, fichas de dados da [Terra](https://nssdc.gsfc.nasa.gov/planetary/factsheet/earthfact.html) e da [Lua](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html): massas, raios, $GM$, períodos e velocidades usados nas contas.
- [NASA, Space Station Facts and Figures](https://www.nasa.gov/international-space-station/space-station-facts-and-figures/) e [NASA, International Space Station](https://www.nasa.gov/reference/international-space-station/): velocidade, período e altitude da estação.
- [Newton, *The System of the World* (tradução de Motte)](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/The_System_of_the_World): o corpo lançado do alto de uma montanha.
- [MacTutor, Newton](https://mathshistory.st-andrews.ac.uk/Biographies/Newton/) e [MacTutor, Kepler](https://mathshistory.st-andrews.ac.uk/Biographies/Kepler/): a ideia de 1666, a lei do inverso do quadrado e as datas das leis de Kepler.
- [Keesing, *The history of Newton's apple tree*](https://www.physics.wisc.edu/wp-content/uploads/2018/08/The-history-of-Newton%E2%80%99s-apple-tree.pdf): os relatos de Conduitt e Stukeley sobre a maçã.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, cap. 10 (Gravitação): a gravitação universal e as leis de Kepler.
