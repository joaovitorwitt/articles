---
titulo: "Quantos grãos de areia cabem no universo? Notação científica e o SI"
slug: quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si
descricao: "De Arquimedes ao SI de 2019: notação científica, ordens de grandeza, algarismos significativos e os prefixos que vão de quecto a quetta."
serie: fisica-basica
ordem: 1
tags: [física]
requisitos: [os-axiomas-por-tras-da-aritmetica, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes]
data: "2026-08-24"
status: pronto
---

Há mais de 2200 anos, um matemático de Siracusa resolveu contar quantos grãos de areia caberiam no universo.

Parece brincadeira, mas era uma provocação séria. Havia quem achasse que a areia era infinita, e quem achasse que, mesmo não sendo, nenhum número com nome era grande o bastante para contá-la. Arquimedes discordava dos dois. Em *O Contador de Areia*, dedicado a Gelon, filho do rei Hierão de Siracusa, ele estimou o tamanho do universo como os gregos o imaginavam, calculou quantos grãos caberiam lá dentro e concluiu que não passariam de um número que hoje escrevemos como $10^{63}$: um $1$ seguido de 63 zeros.

Para chegar lá, ele precisou inventar um jeito de nomear números grandes. O sistema grego se apoiava na **miríade**, que valia $10\,000$, e o que passava disso era escrito em miríades. Arquimedes foi mais longe: tomou a miríade de miríades, $10^8$, como nova unidade e contou em potências dela. Os números até $10^8$ eram a primeira ordem, os de $10^8$ até $10^{16}$ a segunda, e assim por diante. A areia do universo coube na oitava ordem.

Ele trocou um número impossível de escrever por algumas potências. Essa é a ideia da **notação científica**, que você vai ver neste artigo junto com as ordens de grandeza, os algarismos significativos e o Sistema Internacional de Unidades, o **SI**: as ferramentas que a física usa para falar, na mesma língua, do raio de um próton e do tamanho do universo.

Vamos usar bastante o que vimos sobre potências, principalmente $a^m \cdot a^n = a^{m+n}$ e $10^{-n} = \frac{1}{10^n}$. Então pegue papel e caneta, e vamos lá.

## Notação científica

Escreva a velocidade da luz no vácuo por extenso:

$$c = 299\,792\,458\ \text{m/s}$$

Agora imagine números de 20 ou 30 algarismos. Você logo se perde contando zeros, e é aí que a gente erra sem perceber.

Um número está em **notação científica** quando é escrito na forma

$$a \times 10^n$$

com $1 \leq |a| < 10$ e $n$ inteiro. O número $a$ se chama **coeficiente** e $n$ é o **expoente**. A condição $1 \leq |a| < 10$ quer dizer que o coeficiente tem exatamente um algarismo diferente de zero antes da vírgula.

**Exemplos:**

$$299\,792\,458 = 2{,}997\,924\,58 \times 10^8$$

$$0{,}000\,52 = 5{,}2 \times 10^{-4}$$

$$-4100 = -4{,}1 \times 10^3$$

Para converter, ande com a vírgula. Cada casa para a esquerda divide o coeficiente por $10$, e o expoente sobe $1$ para compensar; cada casa para a direita multiplica por $10$, e o expoente desce $1$. No primeiro exemplo a vírgula andou 8 casas para a esquerda; no segundo, 4 para a direita, por isso o expoente é $-4$.

Cuidado: $52 \times 10^{-5}$ e $0{,}52 \times 10^{-3}$ valem o mesmo que $5{,}2 \times 10^{-4}$, mas só o último está em notação científica. Os outros dois não respeitam $1 \leq |a| < 10$.

> **Para programadores.** Calculadoras e linguagens de programação escrevem $\times 10^n$ com a letra `e`. Em Python, `6.02214076e+23` quer dizer $6{,}022\,140\,76 \times 10^{23}$ e `1.166e-5` quer dizer $1{,}166 \times 10^{-5}$ (no código, o separador decimal é o ponto). Guarde essa notação, porque ela volta quando falarmos de como o computador guarda números com vírgula.

### Multiplicar e dividir

Aqui a notação científica brilha. Como $10^m \cdot 10^n = 10^{m+n}$ e $\frac{10^m}{10^n} = 10^{m-n}$, basta multiplicar (ou dividir) os coeficientes e somar (ou subtrair) os expoentes.

**Exemplo:** quanto a luz percorre em um ano? Um ano tem cerca de $365$ dias de $86\,400\ \text{s}$, uns $3{,}15 \times 10^7\ \text{s}$. Com $c \approx 3 \times 10^8\ \text{m/s}$:

$$(3 \times 10^8) \cdot (3{,}15 \times 10^7) = (3 \cdot 3{,}15) \times 10^{8+7} = 9{,}45 \times 10^{15}$$

A luz anda quase $10^{16}$ metros em um ano. É mais ou menos essa a distância que chamamos de **ano-luz**.

**Outro exemplo:** quanto tempo a luz do Sol leva para chegar até nós? O Sol fica a cerca de uma **unidade astronômica** da Terra, e a unidade astronômica vale, por definição, $149\,597\,870\,700\ \text{m}$, cerca de $1{,}50 \times 10^{11}\ \text{m}$. Dividindo pela velocidade da luz:

$$\frac{1{,}50 \times 10^{11}}{3{,}00 \times 10^8} = \frac{1{,}50}{3{,}00} \times 10^{11-8} = 0{,}500 \times 10^3$$

O coeficiente ficou menor que $1$, então ajustamos: $5{,}00 \times 10^2$. São $500$ segundos, uns 8 minutos e 20 segundos: a luz que você vê agora saiu do Sol há mais de 8 minutos.

E a soma? Para somar, os expoentes precisam ser iguais: $3 \times 10^5 + 2 \times 10^4 = 3 \times 10^5 + 0{,}2 \times 10^5 = 3{,}2 \times 10^5$. Somar os expoentes aqui é um erro clássico.

## Ordem de grandeza

Muitas vezes nem precisamos do coeficiente: basta saber em que potência de 10 o número está. A **ordem de grandeza** de um número positivo é a potência de 10 mais próxima dele.

Mas "mais próxima" em que sentido? Entre $10^0 = 1$ e $10^1 = 10$, o meio do caminho não é $5{,}5$. Numa escala de potências, o meio é o número que multiplicado por ele mesmo dá $10$, ou seja, $\sqrt{10} = 10^{\frac{1}{2}} \approx 3{,}16$: de $1$ até $3{,}16$ multiplicamos por $3{,}16$, e de $3{,}16$ até $10$, também.

Daí a regra. Escreva o número como $a \times 10^n$, em notação científica. Se $a < 3{,}16$, a ordem de grandeza é $10^n$; se $a \geq 3{,}16$, é $10^{n+1}$.

A regra é uma convenção, e os casos de fronteira (um coeficiente perto de $3{,}16$) podem cair para qualquer lado.

**Exemplos:** a unidade astronômica, $1{,}5 \times 10^{11}\ \text{m}$, tem ordem de grandeza $10^{11}\ \text{m}$. Já o raio da Terra, uns $6{,}4 \times 10^6\ \text{m}$, tem ordem $10^7\ \text{m}$, porque $6{,}4 > 3{,}16$.

### Estimativas de Fermi

O físico italiano Enrico Fermi era tão bom em estimar coisas com quase nenhum dado que esse tipo de conta ganhou o nome dele. Em 16 de julho de 1945, no teste Trinity, a primeira explosão nuclear, ele soltou pedacinhos de papel antes de a onda de choque passar, viu que eles foram deslocados uns $2{,}5$ metros e, só com isso, estimou a energia liberada em cerca de 10 mil toneladas de TNT. A análise radioquímica feita depois deu uns 21 mil.

Errou por um fator de 2, mas acertou a ordem de grandeza, $10^4$. Com pedacinhos de papel.

A técnica é quebrar uma pergunta impossível em perguntas pequenas, chutar cada uma com bom senso e multiplicar. Vamos fazer uma: **quantos brigadeiros os brasileiros comem em festas de aniversário por ano?**

O Censo 2022 contou $203\,080\,756$ pessoas no Brasil; vamos usar $2 \times 10^8$. Digamos que cada pessoa vá a umas 5 festas por ano e coma uns 5 brigadeiros em cada uma (sem julgamentos). Então:

$$2 \times 10^8 \cdot 5 \cdot 5 = 50 \times 10^8 = 5 \times 10^9$$

Como $5 > 3{,}16$, a ordem de grandeza é $10^{10}$: uns dez bilhões de brigadeiros por ano. Talvez sejam 3 bilhões, talvez 20, mas dificilmente 100 milhões ou um trilhão. A estimativa não entrega o número exato, e sim a escala do problema.

## Algarismos significativos

Se você mede uma mesa com uma trena e encontra $1{,}52\ \text{m}$, escrever $1{,}520\,000\ \text{m}$ seria mentir. Os zeros a mais dizem que você mediu até o micrometro, e a trena não chega nem perto disso.

Os **algarismos significativos** de uma medida são os algarismos de que temos certeza, mais o primeiro duvidoso. Em $1{,}52\ \text{m}$ são três. Zeros à esquerda não contam, porque só marcam a vírgula: $0{,}0045$ tem dois. Zeros no meio contam: $1{,}05$ tem três. E zeros à direita depois da vírgula também: $2{,}30\ \text{m}$ tem três significativos e diz mais do que $2{,}3\ \text{m}$.

Aqui a notação científica resolve uma ambiguidade. Se alguém diz que o estádio fica a $1500\ \text{m}$ daqui, os dois zeros foram medidos ou são arredondamento? Em notação científica não há dúvida: $1{,}5 \times 10^3\ \text{m}$ tem dois significativos, e $1{,}500 \times 10^3\ \text{m}$ tem quatro. O coeficiente carrega os algarismos significativos, e a potência de 10 só diz onde fica a vírgula.

Numa multiplicação ou divisão, a regra prática é dar ao resultado o mesmo número de significativos do fator que tem menos. Foi por isso que, na conta do Sol, usamos $1{,}50$ e $3{,}00$ e escrevemos $5{,}00 \times 10^2\ \text{s}$. Na conta do ano-luz, o $3$ da velocidade da luz tinha um significativo só, então o honesto seria dizer "uns $9 \times 10^{15}\ \text{m}$".

O tratamento rigoroso da incerteza fica para outro dia. Por enquanto: não escreva mais algarismos do que a sua medida tem.

## O Sistema Internacional de Unidades

Um número sozinho não diz muito em física. "A mesa mede $1{,}52$": metro? Palmo? Côvado? O valor de uma grandeza é sempre o **produto de um número por uma unidade**.

Lembra do côvado dos egípcios, dividido em palmos e dedos, do [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica)? Era a unidade deles, e outros povos tinham as suas. Imagine se cada país ainda tivesse a própria unidade de comprimento, como tem a própria moeda: cada receita, cada peça importada e cada artigo científico precisaria de uma tabela de conversão.

### Do metro de platina às constantes

O **sistema métrico decimal** nasceu na Revolução Francesa. Em 22 de junho de 1799, dois padrões de platina, um para o metro e outro para o quilograma, foram depositados nos Arquivos da República, em Paris. Em 20 de maio de 1875, dezessete países, o Brasil entre eles, assinaram a **Convenção do Metro**.

Em 1889, a primeira Conferência Geral de Pesos e Medidas (a CGPM) aprovou os protótipos internacionais do metro e do quilograma, feitos de platina com 10% de irídio. E em 1960 o sistema ganhou o nome que tem até hoje: **Sistema Internacional de Unidades**, ou SI.

Só que um objeto pode mudar com o tempo, e não há como perceber, porque ele é a própria definição. Se o protótipo do quilograma "engordasse", continuaria tendo exatamente um quilograma, e o resto do mundo é que teria emagrecido.

O metro se livrou do objeto primeiro: em 1960 passou a ser definido por uma radiação do criptônio 86, e em 1983 pela luz. O quilograma resistiu mais. De 1889 até 2019, a unidade de massa do mundo inteiro foi a massa de um artefato de platina iridiada guardado no BIPM, o Bureau Internacional de Pesos e Medidas.

Em novembro de 2018, a 26.ª CGPM aprovou a mudança que resolveu isso: o SI passou a ser definido por **sete constantes definidoras**, quase todas constantes da natureza (a da candela, $K_{\text{cd}}$, é uma constante técnica), com valores numéricos fixados, sem incerteza nenhuma. As novas definições entraram em vigor em 20 de maio de 2019, aniversário da Convenção do Metro.

| Constante definidora | Símbolo | Valor exato |
|---|---|---|
| frequência da transição hiperfina do césio 133 | $\Delta\nu_{\text{Cs}}$ | $9\,192\,631\,770\ \text{Hz}$ |
| velocidade da luz no vácuo | $c$ | $299\,792\,458\ \text{m/s}$ |
| constante de Planck | $h$ | $6{,}626\,070\,15 \times 10^{-34}\ \text{J s}$ |
| carga elementar | $e$ | $1{,}602\,176\,634 \times 10^{-19}\ \text{C}$ |
| constante de Boltzmann | $k$ | $1{,}380\,649 \times 10^{-23}\ \text{J/K}$ |
| constante de Avogadro | $N_{\text{A}}$ | $6{,}022\,140\,76 \times 10^{23}\ \text{mol}^{-1}$ |
| eficácia luminosa (radiação de $540 \times 10^{12}\ \text{Hz}$) | $K_{\text{cd}}$ | $683\ \text{lm/W}$ |

Não se preocupe com as unidades da tabela (hertz, joule, coulomb…): elas aparecem quando chegarmos aos assuntos delas. O que importa aqui é a coluna da direita: os valores são exatos.

E o que quer dizer "fixar" uma constante? Declaramos que $c$ vale **exatamente** $299\,792\,458\ \text{m/s}$, e o metro passa a ser a distância que a luz percorre no vácuo em $\frac{1}{299\,792\,458}$ de segundo. A constante virou a régua. Com o quilograma foi igual: antes o protótipo era exato e $h$ era medida; agora $h$ é exata, e quem é medida é a massa do protótipo.

### As sete unidades de base

Todas as unidades do SI saem de sete **unidades de base**:

| Grandeza | Unidade | Símbolo |
|---|---|---|
| tempo | segundo | $\text{s}$ |
| comprimento | metro | $\text{m}$ |
| massa | quilograma | $\text{kg}$ |
| corrente elétrica | ampere | $\text{A}$ |
| temperatura termodinâmica | kelvin | $\text{K}$ |
| quantidade de matéria | mol | $\text{mol}$ |
| intensidade luminosa | candela | $\text{cd}$ |

O segundo é a duração de $9\,192\,631\,770$ períodos de uma radiação do átomo de césio 133. Não precisa decorar as definições: o importante é que cada unidade depende de uma constante fixada, e não de um objeto.

As outras unidades, as **derivadas**, são combinações dessas sete. A velocidade, por exemplo, é medida em metros por segundo, $\text{m/s}$. No Brasil, a norma em vigor é a Portaria n.º 615 do Inmetro, de 2023, que segue o SI.

## Prefixos: de quecto a quetta

Ninguém diz "$3 \times 10^3$ metros" no dia a dia. Dizemos "3 quilômetros". O "quilo" é um **prefixo**: multiplica a unidade por uma potência de 10. O SI tem 24:

| Fator | Prefixo | Símbolo | | Fator | Prefixo | Símbolo |
|---|---|---|---|---|---|---|
| $10^{1}$ | deca | $\text{da}$ | | $10^{-1}$ | deci | $\text{d}$ |
| $10^{2}$ | hecto | $\text{h}$ | | $10^{-2}$ | centi | $\text{c}$ |
| $10^{3}$ | quilo | $\text{k}$ | | $10^{-3}$ | mili | $\text{m}$ |
| $10^{6}$ | mega | $\text{M}$ | | $10^{-6}$ | micro | $\mu$ |
| $10^{9}$ | giga | $\text{G}$ | | $10^{-9}$ | nano | $\text{n}$ |
| $10^{12}$ | tera | $\text{T}$ | | $10^{-12}$ | pico | $\text{p}$ |
| $10^{15}$ | peta | $\text{P}$ | | $10^{-15}$ | femto | $\text{f}$ |
| $10^{18}$ | exa | $\text{E}$ | | $10^{-18}$ | atto | $\text{a}$ |
| $10^{21}$ | zetta | $\text{Z}$ | | $10^{-21}$ | zepto | $\text{z}$ |
| $10^{24}$ | yotta | $\text{Y}$ | | $10^{-24}$ | yocto | $\text{y}$ |
| $10^{27}$ | ronna | $\text{R}$ | | $10^{-27}$ | ronto | $\text{r}$ |
| $10^{30}$ | quetta | $\text{Q}$ | | $10^{-30}$ | quecto | $\text{q}$ |

A partir do mil, os prefixos andam de três em três expoentes. E os símbolos de mega para cima são maiúsculos, enquanto os dos submúltiplos são minúsculos. Por isso $\text{M}$ e $\text{m}$ não são a mesma coisa: $1\ \text{Mm}$ é um megametro, $10^6\ \text{m}$, e $1\ \text{mm}$ é um milímetro, $10^{-3}\ \text{m}$. Uma letra trocada, nove ordens de grandeza de diferença.

Os quatro últimos são novíssimos. Ronna, quetta, ronto e quecto foram aprovados pela 27.ª CGPM, em 2022, e o primeiro motivo citado na resolução é a ciência de dados, que em breve vai precisar falar de quantidades de informação digital acima de $10^{24}$, o limite do yotta.

> **Para programadores: quilo não é 1024.** A brochura do SI é explícita: os prefixos do SI valem só para potências de 10, e $1\ \text{kB}$ são $1000$ bytes. Para as potências de 2, ela recomenda outros: kibi ($\text{Ki}$, $2^{10} = 1024$), mebi ($\text{Mi}$, $2^{20}$), gibi ($\text{Gi}$, $2^{30}$) e assim por diante. A diferença cresce com o tamanho: $64\ \text{GB}$ são $64 \times 10^9$ bytes, só uns $59{,}6\ \text{GiB}$.

### Como se escreve

O Inmetro publica a versão oficial em português das regras de escrita do SI. As que mais aparecem:

1. **Espaço entre o número e o símbolo:** $5\ \text{kg}$, e não $5\text{kg}$.
2. **Símbolo não tem plural nem ponto:** nada de "5 kgs" ou "5 kg.". O nome por extenso tem plural: cinco quilogramas.
3. **Nome da unidade em minúscula,** mesmo quando homenageia alguém: newton, kelvin, ampere. Já o símbolo, nesse caso, é maiúsculo: $\text{N}$, $\text{K}$, $\text{A}$.
4. **Não misture nome e símbolo:** "quilômetros por hora" ou $\text{km/h}$, mas não "km por hora".
5. **Um prefixo só:** nada de dois prefixos juntos, como "milimicro".
6. **Vírgula decimal,** e algarismos que podem ser agrupados de três em três com um pequeno espaço, como em $299\,792\,458$.

O quilograma é uma exceção curiosa: é a única unidade de base do SI que já tem um prefixo no nome. Por isso os múltiplos e submúltiplos da massa saem do **grama**: um milionésimo de quilograma é um miligrama, $\text{mg}$, e não um "microquilograma".

E a grafia? A tradução oficial do SI feita pelo Inmetro junta o prefixo à unidade sem mudar a pronúncia, o que dá "kilometro" e "kilograma". A Portaria de 2023 aceita essa grafia e também as formas consagradas no Brasil, como quilômetro, quilograma, centímetro e milímetro. Aqui ficamos com as consagradas, que são as que você vai encontrar no livro e na prova.

## Do próton ao universo

Agora dá para colocar tudo numa régua só.

![Régua de potências de 10, de 10 elevado a menos 16 até 10 elevado a 27 metros, com o próton, o átomo de hidrogênio, uma pessoa, a Terra, a distância Terra–Sol e o universo observável marcados.](imagens/escala.svg)

*Cada marca da régua é dez vezes maior que a anterior.*

| Objeto | Tamanho | Ordem de grandeza |
|---|---|---|
| raio do próton | $8{,}4 \times 10^{-16}\ \text{m}$ | $10^{-15}\ \text{m}$ |
| raio de Bohr (o "tamanho" do átomo de hidrogênio) | $5{,}3 \times 10^{-11}\ \text{m}$ | $10^{-10}\ \text{m}$ |
| altura de uma pessoa | $1{,}7\ \text{m}$ | $10^{0}\ \text{m}$ |
| raio da Terra no equador | $6{,}4 \times 10^{6}\ \text{m}$ | $10^{7}\ \text{m}$ |
| distância Terra–Sol | $1{,}5 \times 10^{11}\ \text{m}$ | $10^{11}\ \text{m}$ |
| raio do universo observável | $4{,}4 \times 10^{26}\ \text{m}$ | $10^{27}\ \text{m}$ |

Do próton ao universo observável são 42 ordens de grandeza. Por extenso, o raio do universo teria 27 algarismos, e o do próton, 15 zeros depois da vírgula antes do primeiro algarismo significativo. Em notação científica, os dois cabem numa linha. Com prefixos, o raio do próton é de uns $0{,}84\ \text{fm}$ (femtometros), e o do universo, uns $440\ \text{Ym}$ (yottametros).

## Erros comuns

### Quilômetro quadrado não é mil metros quadrados

O prefixo gruda na unidade e forma um símbolo novo, inseparável. Quando aparece um expoente, ele vale para o conjunto todo, como se houvesse parênteses: $\text{km}^2$ quer dizer $(\text{km})^2$. Então

$$1\ \text{km}^2 = (10^3\ \text{m})^2 = 10^6\ \text{m}^2$$

Um quilômetro quadrado é um **milhão** de metros quadrados, e não mil. Faz sentido: é um quadrado de $1000\ \text{m}$ por $1000\ \text{m}$. Do mesmo jeito, $1\ \text{cm}^3 = (10^{-2}\ \text{m})^3 = 10^{-6}\ \text{m}^3$.

### Converter é multiplicar por 1

Como $1\ \text{km} = 1000\ \text{m}$, a fração $\frac{1000\ \text{m}}{1\ \text{km}}$ tem o mesmo valor em cima e embaixo: ela vale $1$. E multiplicar por $1$ não muda nada, pelo elemento neutro da multiplicação. Converter unidades é só isso: multiplicar por frações que valem $1$, escolhidas para cancelar a unidade que você não quer.

**Exemplo:** $72\ \text{km/h}$ em metros por segundo, com $1\ \text{h} = 3600\ \text{s}$:

$$72\ \frac{\text{km}}{\text{h}} \cdot \frac{1000\ \text{m}}{1\ \text{km}} \cdot \frac{1\ \text{h}}{3600\ \text{s}} = \frac{72 \cdot 1000}{3600}\ \frac{\text{m}}{\text{s}} = 20\ \text{m/s}$$

O $\text{km}$ de cima cancela com o de baixo, a $\text{h}$ de baixo cancela com a de cima, e sobram metros por segundo. Se você montar uma fração de cabeça para baixo, as unidades não cancelam e o erro aparece na hora. Para áreas e volumes, a fração vai elevada à mesma potência: $\left(\frac{1000\ \text{m}}{1\ \text{km}}\right)^2$ continua valendo $1$.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Notação científica | $a \times 10^n$, com $1 \leq \lvert a \rvert < 10$ e $n$ inteiro |
| Multiplicar e dividir | coeficiente com coeficiente; expoentes somam ou subtraem |
| Ordem de grandeza | $10^n$ se $a < \sqrt{10} \approx 3{,}16$; senão, $10^{n+1}$ |
| Algarismos significativos | os certos mais o primeiro duvidoso; o resultado acompanha o dado menos preciso |
| SI | 7 unidades de base, definidas desde 2019 por 7 constantes de valor exato |
| Prefixos | de quecto ($10^{-30}$) a quetta ($10^{30}$); $\text{km}^2 = (\text{km})^2$ |
| Conversão | multiplicar por frações que valem $1$ |

## Exercícios

1. Escreva em notação científica: a) $45\,000\,000$; b) $0{,}000\,078$; c) $602 \times 10^{21}$.
2. Calcule e dê o resultado em notação científica: a) $(4 \times 10^5) \cdot (5 \times 10^{-2})$; b) $\frac{6 \times 10^{3}}{2 \times 10^{-4}}$.
3. Qual a ordem de grandeza de: a) $2{,}9 \times 10^{4}$; b) $3{,}5 \times 10^{-7}$; c) a população do Brasil no Censo 2022?
4. Quantos algarismos significativos tem cada medida? a) $0{,}0205\ \text{m}$; b) $3{,}00 \times 10^{8}\ \text{m/s}$; c) $1{,}2\ \text{kg}$.
5. Um terreno tem $0{,}3\ \text{km}^2$. Quantos metros quadrados são?
6. Converta $25\ \text{m/s}$ para $\text{km/h}$.
7. Estimativa de Fermi: quantas vezes o seu coração bate em um ano? Dê a ordem de grandeza.

**Respostas.** 1: a) $4{,}5 \times 10^{7}$; b) $7{,}8 \times 10^{-5}$; c) $6{,}02 \times 10^{23}$. 2: a) $20 \times 10^{3} = 2 \times 10^{4}$; b) $3 \times 10^{7}$. 3: a) $10^{4}$; b) $10^{-6}$, porque $3{,}5 > 3{,}16$; c) $2{,}03 \times 10^{8}$, ordem $10^{8}$. 4: a) três (o $2$, o $0$ do meio e o $5$); b) três; c) dois. 5: $0{,}3 \cdot 10^{6} = 3 \times 10^{5}\ \text{m}^2$. 6: $25 \cdot \frac{3600}{1000} = 90\ \text{km/h}$. 7: com 70 batimentos por minuto, $70 \cdot 60 \cdot 24 \cdot 365 \approx 3{,}7 \times 10^{7}$, ordem $10^{8}$. Com 60 por minuto, dá $3{,}15 \times 10^{7}$ e ordem $10^{7}$: caso de fronteira.

## Concluindo

Arquimedes queria mostrar que a areia não é infinita, só muito numerosa. Para isso inventou um jeito de escrever números grandes, e o truque dele, contar em potências, é o mesmo da notação científica. Com ela, a ordem de grandeza diz a escala de um problema, os algarismos significativos dizem o quanto confiamos num número, e o SI garante que um metro em Siracusa, em Paris ou em Manaus é o mesmo metro, definido pela luz, e não por uma barra de metal.

E o computador? Ele também guarda números com vírgula em notação científica, só que em base 2, a do [artigo de bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario). É por isso que, num programa, $0{,}1 + 0{,}2$ pode não dar exatamente $0{,}3$. Esse é o assunto do próximo artigo, sobre [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula).

Até a próxima!

## Fontes

- [BIPM, *The International System of Units (SI Brochure)*, 9.ª ed.](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf): as sete unidades de base, as unidades derivadas, as regras de escrita, o metro e o quilograma, e a unidade astronômica.
- [BIPM: Defining constants](https://www.bipm.org/en/measurement-units/si-defining-constants): as sete constantes definidoras e seus valores exatos.
- [BIPM, Resolução 3 da 27.ª CGPM (2022)](https://www.bipm.org/en/cgpm-2022/resolution-3): os prefixos quetta, ronna, ronto e quecto.
- [Portaria Inmetro n.º 615/2023](https://www.normasbrasil.com.br/norma/portaria-615-2023_453815.html): o Quadro Geral de Unidades de Medida adotado no Brasil, com a grafia das unidades.
- [NIST: Prefixes for binary multiples](https://physics.nist.gov/cuu/Units/binary.html): os prefixos kibi, mebi e gibi.
- [MacTutor: Archimedes](https://mathshistory.st-andrews.ac.uk/Biographies/Archimedes/): *O Contador de Areia*, dedicado a Gelon, filho de Hierão.
- [MacTutor: Greek numbers](https://mathshistory.st-andrews.ac.uk/HistTopics/Greek_numbers/): o sistema numérico grego e a miríade.
- [J. I. Katz, *Fermi at Trinity* (arXiv)](https://arxiv.org/abs/2103.05784): a estimativa de Fermi no teste Trinity.
- [IBGE, Censo Demográfico 2022](https://biblioteca.ibge.gov.br/visualizacao/periodicos/3102/cd_2022_populacao_idade_sexo_br.pdf): a população do Brasil em 2022.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, cap. 1 (Introdução): ordens de grandeza, algarismos significativos e medidas de comprimento.
