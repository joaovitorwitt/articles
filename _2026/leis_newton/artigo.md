---
titulo: "Por que o martelo e a pena caem juntos? As leis de Newton"
slug: por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton
descricao: "Força, massa e peso, as três leis de Newton e o diagrama de corpo livre, numa reta só, para responder por que o martelo e a pena caem juntos na Lua."
serie: fisica-basica
ordem: 3
tags: [física]
requisitos: [os-axiomas-por-tras-da-aritmetica, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si, qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao]
data: "2026-09-14"
status: pronto
---

No artigo de [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), vimos o astronauta David Scott soltar um martelo e uma pena na Lua, durante a missão Apollo 15. Os dois chegaram ao chão juntos, e a conta mostrou que levaram uns $1{,}4\ \text{s}$ para cair.

Segundo a NASA, o martelo tinha $1{,}32\ \text{kg}$ e a pena, $0{,}03\ \text{kg}$. (A própria NASA desconfia desse número: uma pena costuma ter entre $0{,}3$ e $3$ gramas, então $30$ gramas parece demais. Mas vamos ficar com o valor do relatório.) Com esses números, o martelo tem 44 vezes mais massa que a pena. E a Lua puxa o martelo com uma força 44 vezes maior.

Então por que ele não chegou antes?

A cinemática não responde, porque ela só descreve o movimento. Ela diz que os dois caíram com a mesma aceleração, de $1{,}62\ \text{m/s}^2$, mas não diz por quê. Para isso, precisamos falar da causa da aceleração, e essa é a parte da física chamada **dinâmica**. Ela cabe em três leis, publicadas por Isaac Newton em 1687.

Vamos usar o que a cinemática montou (referencial, velocidade e aceleração com sinal), as unidades do SI e o símbolo $\sum$ de somatório. Tudo numa reta só: as forças em direções diferentes ficam para quando chegarmos aos vetores. Pegue papel e caneta, e vamos lá.

## O que mantém um corpo em movimento?

Empurre um livro em cima da mesa. Ele anda. Pare de empurrar, e ele para. Parece óbvio que, para uma coisa continuar se movendo, alguém tem que continuar empurrando.

Era isso que Aristóteles ensinava. Para ele, havia o movimento natural, como a pedra que cai, e o movimento forçado, como o do livro empurrado, e todo movimento precisava de algo que o causasse, um "motor". No movimento forçado, o motor está à vista: é a mão que empurra. Tire a mão e o movimento acaba.

A ideia combina tão bem com o dia a dia que durou quase dois mil anos. E ela tem um problema que você já pode ter notado: a bola de futebol continua rolando depois que sai do pé. Quem empurra a bola?

Galileu olhou para isso de outro jeito, com o mesmo plano inclinado que usou para estudar a queda. Nos *Discorsi*, de 1638, ele argumenta que uma bola que desce por um plano inclinado e sobe por outro chega, por causa do impulso que ganhou, à mesma altura de onde saiu. Se o segundo plano for menos inclinado, ela precisa andar mais para chegar àquela altura. E se ele for horizontal? Ela nunca chega lá, e não tem por que parar. Nas palavras de Galileu, o movimento num plano horizontal "é perpétuo", desde que se tirem as causas de aceleração e de retardamento.

A pergunta mudou de lado. O que precisa de explicação não é o livro continuar andando, e sim ele parar. E o que faz o livro parar é o atrito com a mesa. Sem atrito, ele seguiria.

Isaac Newton nasceu em 1643, no ano seguinte ao da morte de Galileu. Segundo o MacTutor, em 1666, aos 23 anos, ele já tinha as primeiras versões das três leis do movimento. Elas só saíram uns vinte anos depois, quando o astrônomo Edmond Halley o convenceu a escrever tudo num livro: os *Philosophiae Naturalis Principia Mathematica* (Princípios matemáticos da filosofia natural), de 1687, escritos em latim. As três leis estão logo no começo, como axiomas, do mesmo jeito que os axiomas da soma estão no começo da aritmética no [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica).

Antes das leis, precisamos dizer o que é uma força.

## Força, com sinal

Uma **força** é um empurrão ou um puxão. Ela tem um tamanho, que diz o quanto empurra, e um sentido, que diz para que lado. Numa reta, o sentido vem do sinal, exatamente como na cinemática: escolhemos um sentido positivo, e uma força para esse lado é positiva; para o outro, negativa.

O tamanho da força se mede em **newtons**, de símbolo $\text{N}$, e já vamos ver de onde vem essa unidade. Para ter uma ideia, um newton é mais ou menos o que você sente segurando uma maçã pequena, de uns $100$ gramas.

Quase sempre um corpo sofre várias forças ao mesmo tempo. O que importa para o movimento é a soma de todas, com os sinais, que se chama **força resultante**. Se as forças sobre o corpo são $F_1, F_2, \dots, F_k$, escrevemos

$$\sum F = F_1 + F_2 + \dots + F_k$$

É o mesmo $\sum$ do [artigo de bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), sem os limites embaixo e em cima: $\sum F$ quer dizer "a soma de todas as forças".

Por exemplo, duas crianças puxam uma caixa numa corda, uma para cada lado. Com o sentido positivo para a direita, uma puxa com $+50\ \text{N}$ e a outra com $-30\ \text{N}$. A resultante é

$$\sum F = 50\ \text{N} + (-30\ \text{N}) = 20\ \text{N}$$

para a direita. Se as duas puxassem com $50\ \text{N}$, a resultante seria zero, e a caixa se comportaria como se ninguém a puxasse.

## Primeira lei: a inércia

Na tradução para o inglês de Andrew Motte, a primeira lei de Newton diz que todo corpo persevera no seu estado de repouso, ou de movimento uniforme em linha reta, a menos que seja obrigado a mudar esse estado por forças aplicadas sobre ele.

Em linguagem de hoje: **se a força resultante sobre um corpo é zero, a velocidade dele não muda.** Parado, ele continua parado. Andando, continua andando em linha reta, com a mesma velocidade. Essa tendência de manter a velocidade se chama **inércia**.

Repare que a lei não diz que, sem força, o corpo para. Ela diz que, sem força resultante, nada muda, nem a velocidade. Força não é o que mantém o movimento: é o que muda o movimento. Essa é a correção de Galileu e Newton sobre Aristóteles.

No dia a dia, quase nada anda para sempre porque quase sempre existe atrito ou resistência do ar. O próprio Newton dá o exemplo dos projéteis, que continuam em movimento "enquanto não são retardados pela resistência do ar" nem puxados para baixo pela gravidade. Na Lua não há ar, e é por isso que a pena de Scott caiu como uma pedra.

### O ônibus que freia

Você está em pé no ônibus, e ele freia de repente. Seu corpo vai para a frente. Que força empurrou você?

Nenhuma. Você estava andando com a velocidade do ônibus, e pela primeira lei tende a continuar com ela. Quem mudou de velocidade foi o ônibus, que o atrito dos freios segurou. Seus pés, presos ao chão pelo atrito, frearam junto com ele; o resto do corpo seguiu por inércia.

Só que, para quem está dentro do ônibus, parece mesmo que uma força misteriosa empurrou todo mundo para a frente. A primeira lei não vale para quem mede tudo a partir do ônibus freando. Ela vale para um **referencial inercial**, que é justamente um referencial em que a primeira lei funciona. Um referencial que acelera em relação a um inercial, como o ônibus freando, não é inercial.

E qual referencial é inercial, então? A rigor, nenhum na Terra, que gira. Mas, para tudo o que vamos fazer aqui, o chão serve. Daqui em diante, todas as velocidades e acelerações são medidas em relação ao chão.

## Segunda lei: força, massa e aceleração

Se força resultante zero quer dizer velocidade constante, o que uma força resultante diferente de zero faz? Muda a velocidade, ou seja, produz aceleração. A segunda lei diz quanto.

Newton escreveu que a mudança do movimento é proporcional à força aplicada, e acontece na direção dessa força. No comentário, ele explica: se uma força gera um movimento, uma força dupla gera o dobro, uma tripla, o triplo. Hoje, a lei se escreve assim:

$$\sum F = m \cdot a$$

A força resultante sobre um corpo é igual à massa dele vezes a aceleração. A **massa** $m$, medida em quilogramas, é a quantidade de matéria do corpo, e é ela que mede a inércia: quanto mais massa, mais difícil mudar a velocidade.

Lendo a fórmula de outro jeito, $a = \frac{\sum F}{m}$. Duas consequências:

- para a mesma massa, o dobro da força dá o dobro da aceleração;
- para a mesma aceleração, o dobro da massa pede o dobro da força.

A segunda é o que você sente empurrando um carrinho de supermercado vazio e depois cheio. Para arrancar do mesmo jeito, o cheio pede mais força. (Cuidado com uma confusão comum: mais massa não pede mais aceleração. Pede mais força para a mesma aceleração.)

E a primeira lei cabe dentro da segunda: se $\sum F = 0$, então $m \cdot a = 0$, e como a massa não é zero, $a = 0$. É o teorema do [artigo de potências e raízes](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes), de que um produto só dá zero se um dos fatores for zero.

### O newton

A segunda lei dá a unidade de força. Se a massa está em $\text{kg}$ e a aceleração em $\text{m/s}^2$, a força sai em $\text{kg} \cdot \text{m/s}^2$, e essa combinação ganhou um nome:

$$1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$$

Um newton é a força que dá a uma massa de $1\ \text{kg}$ uma aceleração de $1\ \text{m/s}^2$. É uma unidade derivada do SI, como as do [artigo de notação científica](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si), e o nome segue a regra de lá: minúscula para a unidade, maiúscula para o símbolo.

## Massa e peso

Na linguagem do dia a dia, "peso" e "massa" são a mesma coisa: você "pesa" 70 quilos. Na física, são duas grandezas diferentes.

A massa é uma propriedade do corpo e não muda de lugar: o martelo de Scott tinha $1{,}32\ \text{kg}$ na Terra e na Lua. O **peso** é a força com que a Terra (ou a Lua, ou o planeta em que você estiver) puxa o corpo. Ele é uma força, medida em newtons, e depende de onde você está.

Quanto vale o peso? Solte um corpo onde o ar não atrapalhe, e ele cai em queda livre. A única força sobre ele é o peso, $P$, e a aceleração é $g$, a aceleração da gravidade. A segunda lei, $\sum F = m \cdot a$, vira $P = m \cdot g$:

$$P = mg$$

Na Terra, com $g \approx 9{,}8\ \text{m/s}^2$, uma pessoa de $70\ \text{kg}$ tem peso

$$P = 70\ \text{kg} \cdot 9{,}8\ \text{m/s}^2 = 686\ \text{N}$$

Na Lua, com $g \approx 1{,}62\ \text{m/s}^2$, a mesma pessoa, com a mesma massa, tem peso de uns $113\ \text{N}$, cerca de um sexto. Ela não emagreceu: a Lua é que puxa menos.

E a balança do banheiro, que mostra quilogramas? Ela mede uma força, a com que você aperta a balança, e é calibrada para mostrar quilogramas, como se dividisse essa força por $9{,}8$. Na Lua, a mesma balança mostraria uns $12$ quilos para a pessoa de $70\ \text{kg}$. Guarde isso, porque a balança vai voltar no elevador.

## A resposta do martelo

Agora dá para responder à pergunta do começo. Na Lua, o peso do martelo é

$$P_{\text{martelo}} = 1{,}32\ \text{kg} \cdot 1{,}62\ \text{m/s}^2 \approx 2{,}14\ \text{N}$$

e o da pena, $0{,}03\ \text{kg} \cdot 1{,}62\ \text{m/s}^2 \approx 0{,}049\ \text{N}$. A Lua puxa mesmo o martelo com uma força 44 vezes maior.

Mas o martelo também tem 44 vezes mais massa, ou seja, 44 vezes mais inércia. Ele é mais puxado e, na mesma proporção, mais difícil de acelerar. Sem ar, a única força sobre cada um é o peso, e a segunda lei dá

$$a = \frac{\sum F}{m} = \frac{mg}{m} = g$$

A massa se cancela. Qualquer corpo, com qualquer massa, cai com a mesma aceleração $g$, desde que nenhuma outra força atrapalhe. É a mesma conclusão que Galileu tirou das pedras amarradas, agora com a causa explicada.

Na Terra, a pena perde porque existe uma segunda força, a resistência do ar, que é pequena perto do peso do martelo e enorme perto do peso da pena. Na Lua, ela não existe.

## Terceira lei: ação e reação

A terceira lei é a mais citada e a mais mal entendida. Na tradução de Motte: a toda ação se opõe sempre uma reação igual; ou, as ações mútuas de dois corpos um sobre o outro são sempre iguais e dirigidas em sentidos contrários.

Newton dá dois exemplos. Se você aperta uma pedra com o dedo, o dedo também é apertado pela pedra. E se um cavalo puxa uma pedra amarrada numa corda, o cavalo também é puxado para trás, na direção da pedra.

Em linguagem de hoje: **se um corpo A faz uma força sobre um corpo B, então B faz sobre A uma força de mesmo tamanho e sentido contrário.** As duas forças formam um par de ação e reação. Elas sempre aparecem juntas, e nenhuma vem antes da outra.

O ponto que confunde quase todo mundo: **as duas forças do par agem em corpos diferentes.** A força do dedo age na pedra; a da pedra age no dedo. Por isso elas não se cancelam. Cancelar só faz sentido entre forças que agem no mesmo corpo, porque a força resultante é a soma das forças sobre um corpo só.

É assim que você anda. Seu pé empurra o chão para trás, e o chão empurra seu pé para a frente. A força para a frente está em você, e é ela que acelera você. Um nadador faz o mesmo quando empurra a parede da piscina com os pés. E um foguete empurra os gases para trás em alta velocidade, e os gases empurram o foguete para a frente. O foguete não precisa de chão nem de ar para se apoiar, e por isso funciona no espaço.

### O peso e a normal não são um par

Uma caixa está parada em cima de uma mesa. Sobre ela agem duas forças: o peso, para baixo, e a força com que a mesa empurra a caixa para cima. Essa força de apoio se chama **força normal**, de símbolo $N$, porque é perpendicular à superfície ("normal" quer dizer perpendicular). A caixa está parada, então a resultante é zero, e as duas têm o mesmo tamanho.

Mesmo tamanho, sentidos contrários. Então são ação e reação? Não, e é uma das pegadinhas preferidas das provas.

![A caixa, a mesa e a Terra desenhadas separadas. Na caixa, o peso P aponta para baixo e a normal N para cima. Na Terra, uma seta da mesma cor do peso aponta para cima: é a caixa puxando a Terra. Na mesa, uma seta da mesma cor da normal aponta para baixo: é a caixa empurrando a mesa.](imagens/pares.svg)

*A caixa, a mesa e a Terra separadas. As duas forças de cada par têm a mesma cor, e as duas que agem na caixa são de pares diferentes.*

As duas agem no mesmo corpo, a caixa, e um par de ação e reação age sempre em corpos diferentes. Os pares verdadeiros são outros:

- o peso é a Terra puxando a caixa; a reação é a caixa puxando a Terra para cima, com a mesma força;
- a normal é a mesa empurrando a caixa para cima; a reação é a caixa empurrando a mesa para baixo.

O peso e a normal são iguais aqui por causa da segunda lei (a caixa está parada), não da terceira. E isso nem sempre acontece. Se você apertar a caixa para baixo com a mão, a normal aumenta e fica maior que o peso. No elevador, como vamos ver, a normal também muda.

## O diagrama de corpo livre

Para usar a segunda lei, precisamos de todas as forças que agem num corpo, e só delas. O jeito mais seguro de não esquecer nenhuma (e de não incluir nenhuma a mais) é o **diagrama de corpo livre**: desenhe só o corpo, isolado do resto, e uma seta para cada força que age **nele**.

As forças que vamos usar são quatro:

- o **peso**, $P = mg$, sempre para baixo;
- a **normal**, $N$, de uma superfície que apoia o corpo, perpendicular a ela;
- a **tração**, $T$, de uma corda ou cabo esticado, que sempre puxa, ao longo da corda;
- o **atrito**, $f$, de uma superfície em que o corpo se arrasta ou tenta se arrastar, contra o deslizamento.

Quanto o atrito vale fica para outro artigo.

O roteiro é o mesmo da cinemática, com um passo a mais:

1. Escolha o corpo e desenhe o diagrama de corpo livre.
2. Escolha o eixo e o sentido positivo, de preferência o sentido da aceleração.
3. Escreva cada força com o seu sinal e some: isso é $\sum F$.
4. Iguale a $m \cdot a$ e resolva.
5. Desconfie do resultado: a unidade está certa? O sinal faz sentido?

## Três exemplos

### A caixa empurrada

Você empurra uma caixa de $20\ \text{kg}$ no chão com uma força horizontal de $100\ \text{N}$. O atrito do chão vale $60\ \text{N}$. Qual a aceleração da caixa?

![Diagrama de corpo livre de uma caixa: o peso P para baixo, a normal N para cima, a força F de 100 N para a direita e o atrito f de 60 N para a esquerda.](imagens/caixa.svg)

*As quatro forças sobre a caixa. Na vertical, o peso e a normal se cancelam.*

Na vertical, a caixa não sobe nem afunda no chão, então a aceleração vertical é zero e $N = P$. Toda a ação está na horizontal. Com o sentido positivo para a direita:

$$\sum F = 100\ \text{N} - 60\ \text{N} = 40\ \text{N}$$

$$a = \frac{\sum F}{m} = \frac{40\ \text{N}}{20\ \text{kg}} = 2\ \text{m/s}^2$$

E se você empurrasse com $60\ \text{N}$, igual ao atrito? A resultante seria zero e a aceleração também. Se a caixa já estivesse andando, continuaria andando com a mesma velocidade, empurrada e segurada na mesma medida. A primeira lei de novo.

### O elevador

Uma pessoa de $60\ \text{kg}$ está em cima de uma balança, dentro de um elevador que sobe ganhando rapidez, com aceleração de $2\ \text{m/s}^2$. O que a balança mostra?

![Diagrama de corpo livre de uma pessoa num elevador: a normal N da balança para cima, maior, e o peso P para baixo, menor. Ao lado, uma seta indica a aceleração a para cima.](imagens/elevador.svg)

*Sobre a pessoa agem o peso e a normal da balança. Com a aceleração para cima, a normal precisa ser maior que o peso.*

A balança mede a força com que a pessoa a aperta. Pela terceira lei, essa força tem o mesmo tamanho da normal $N$ que a balança faz na pessoa, e é essa que entra no diagrama. Com o eixo para cima, o mesmo sentido da aceleração, e $g = 9{,}8\ \text{m/s}^2$:

$$\sum F = N - P = m \cdot a$$

$$N = P + m \cdot a = 60 \cdot 9{,}8 + 60 \cdot 2 = 588 + 120 = 708\ \text{N}$$

A balança, calibrada como se dividisse por $9{,}8$, mostra uns $72$ quilos, e não $60$. É aquela sensação de ficar mais pesado quando o elevador arranca para cima. Com o elevador subindo ou descendo com velocidade constante, $a = 0$ e a balança mostra os $60$ quilos de sempre. E se o elevador descer ganhando rapidez, a aceleração aponta para baixo, $a$ fica negativo e a balança mostra menos que o normal.

Se o cabo arrebentasse, o elevador cairia em queda livre, com $a = -g$, e a conta daria $N = m \cdot g - m \cdot g = 0$. A balança mostraria zero, e a pessoa flutuaria lá dentro (por pouco tempo).

### A frenagem do carro

Na cinemática, um carro a $20\ \text{m/s}$ freava com aceleração de $-5\ \text{m/s}^2$ e parava em $40\ \text{m}$. Se o carro tem $1000\ \text{kg}$, que força o parou?

Com o sentido positivo para a frente, a segunda lei dá

$$\sum F = m \cdot a = 1000\ \text{kg} \cdot (-5\ \text{m/s}^2) = -5000\ \text{N}$$

Uma força de $5000\ \text{N}$ para trás. Quem faz essa força? Não é o freio: o freio é parte do carro, e força interna não acelera o corpo inteiro, como você não se levanta puxando o próprio cabelo. O freio segura as rodas, e quem empurra o carro para trás é o **chão**, pelo atrito com os pneus. Num chão de gelo, com pouco atrito, o freio trava as rodas e o carro continua deslizando.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Força | empurrão ou puxão, em newtons; numa reta, o sinal dá o sentido |
| Força resultante | $\sum F$, a soma de todas as forças sobre um corpo, com sinal |
| Primeira lei | se $\sum F = 0$, a velocidade não muda (inércia); vale num referencial inercial |
| Segunda lei | $\sum F = m \cdot a$; $1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$ |
| Massa e peso | massa em $\text{kg}$, não muda; peso $P = mg$, em $\text{N}$, muda com o lugar |
| Queda sem ar | $a = \frac{mg}{m} = g$, para qualquer massa |
| Terceira lei | A em B e B em A: mesmo tamanho, sentidos contrários, **corpos diferentes** |
| Peso e normal | não são um par de ação e reação; são iguais só às vezes, pela segunda lei |
| Diagrama de corpo livre | só o corpo e as forças que agem nele: peso, normal, tração, atrito |

## Exercícios

1. Três forças agem numa caixa, ao longo de uma reta: $+40\ \text{N}$, $-25\ \text{N}$ e $+10\ \text{N}$. Qual a força resultante e qual a aceleração, se a caixa tem $5\ \text{kg}$?

   ::: resposta
   $\sum F = 40 - 25 + 10 = 25\ \text{N}$, no sentido positivo. $a = \frac{25\ \text{N}}{5\ \text{kg}} = 5\ \text{m/s}^2$.
   :::

2. Qual a massa e qual o peso, na Terra e na Lua, de um astronauta de $80\ \text{kg}$? Use $g = 9{,}8\ \text{m/s}^2$ e $g_{\text{Lua}} = 1{,}62\ \text{m/s}^2$.

   ::: resposta
   A massa é $80\ \text{kg}$ nos dois lugares. O peso é $80 \cdot 9{,}8 = 784\ \text{N}$ na Terra e $80 \cdot 1{,}62 \approx 130\ \text{N}$ na Lua.
   :::

3. Um carrinho de $50\ \text{kg}$ parte do repouso empurrado com uma força resultante de $100\ \text{N}$. Qual a velocidade dele depois de $3\ \text{s}$?

   ::: resposta
   $a = \frac{100}{50} = 2\ \text{m/s}^2$. Pela cinemática, $v = v_0 + at = 0 + 2 \cdot 3 = 6\ \text{m/s}$.
   :::

4. Verdadeiro ou falso: um corpo em movimento precisa de uma força resultante para continuar se movendo. Justifique.

   ::: resposta
   Falso. Pela primeira lei, com força resultante zero a velocidade não muda: o corpo continua andando em linha reta com a mesma velocidade. Força resultante muda a velocidade, não a mantém.
   :::

5. Um livro está parado em cima de uma mesa. Qual é a reação ao peso do livro? E qual é a reação à normal que a mesa faz no livro?

   ::: resposta
   O peso é a Terra puxando o livro; a reação é o livro puxando a Terra para cima. A normal é a mesa empurrando o livro para cima; a reação é o livro empurrando a mesa para baixo. O peso e a normal agem no mesmo corpo e não formam um par.
   :::

6. Uma pessoa de $70\ \text{kg}$ está numa balança dentro de um elevador que desce ganhando rapidez, com aceleração de $1{,}5\ \text{m/s}^2$ para baixo. Com $g = 9{,}8\ \text{m/s}^2$, qual a normal da balança e quantos quilos ela mostra?

   ::: resposta
   Com o eixo para cima, $a = -1{,}5\ \text{m/s}^2$. $N - P = m \cdot a$, então $N = 70 \cdot 9{,}8 + 70 \cdot (-1{,}5) = 686 - 105 = 581\ \text{N}$. A balança mostra $\frac{581}{9{,}8} \approx 59$ quilos.
   :::

7. Um caminhão e um carro batem de frente. Pela terceira lei, a força do caminhão no carro tem o mesmo tamanho da força do carro no caminhão. Então por que o carro sofre uma mudança de velocidade muito maior?

   ::: resposta
   As forças são iguais, mas agem em corpos diferentes, com massas diferentes. Pela segunda lei, $a = \frac{F}{m}$: com a mesma força, o carro, de massa menor, tem uma aceleração muito maior.
   :::

8. Um balde de $10\ \text{kg}$ é puxado para cima por uma corda e sobe ganhando rapidez, com aceleração de $1\ \text{m/s}^2$. Desenhe o diagrama de corpo livre e calcule a tração na corda, com $g = 9{,}8\ \text{m/s}^2$.

   ::: resposta
   Sobre o balde agem a tração $T$, para cima, e o peso $P$, para baixo. Com o eixo para cima, $T - P = m \cdot a$, então $T = 10 \cdot 9{,}8 + 10 \cdot 1 = 98 + 10 = 108\ \text{N}$. A tração é maior que o peso, como a normal no elevador.
   :::

9. Um carro de $1200\ \text{kg}$ a $30\ \text{m/s}$ freia e para em $5\ \text{s}$, com aceleração constante. Qual a força resultante sobre ele, e quem faz essa força?

   ::: resposta
   $a = \frac{0 - 30}{5} = -6\ \text{m/s}^2$, e $\sum F = 1200 \cdot (-6) = -7200\ \text{N}$: $7200\ \text{N}$ para trás. Quem faz é o chão, pelo atrito com os pneus.
   :::

## Concluindo

Por quase dois mil anos, a resposta para "o que mantém um corpo em movimento?" foi "alguma coisa empurrando". Galileu e Newton mostraram que a pergunta estava do lado errado: nada precisa manter o movimento, e força é o que o muda. Daí saem as três leis, a inércia, $\sum F = m \cdot a$ e o par de ação e reação, e com elas a resposta do martelo e da pena. A Lua puxa o martelo 44 vezes mais forte, mas ele tem 44 vezes mais inércia, e as duas coisas se cancelam na conta.

Até aqui, tudo coube numa reta. Um corpo empurrado num plano inclinado, uma bola chutada para cima e para a frente, uma caixa puxada por uma corda torta: tudo isso pede forças em direções diferentes, que se somam como setas, e não como números. São os vetores, que ficam para um próximo artigo. Antes deles vêm o trabalho, que é o que uma força faz ao longo de um caminho, e a energia.

Até a próxima!

## Fontes

- [NASA, Apollo 15 Hammer-Feather Drop](https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html): as massas do martelo ($1{,}32\ \text{kg}$) e da pena ($0{,}03\ \text{kg}$, com a ressalva de que parece alto demais).
- [NASA, Moon Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html): a gravidade na superfície da Lua, $1{,}62\ \text{m/s}^2$.
- [Newton, *Axioms, or Laws of Motion*](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion), tradução de Andrew Motte: os enunciados das três leis e os exemplos dos projéteis, do dedo e da pedra, e do cavalo.
- [MacTutor, Isaac Newton](https://mathshistory.st-andrews.ac.uk/Biographies/Newton/): nascimento em 1643, as primeiras versões das leis em 1666, Halley e os *Principia* de 1687.
- [Stanford Encyclopedia of Philosophy, Aristotle's Natural Philosophy](https://plato.stanford.edu/entries/aristotle-natphil/): movimento natural e forçado, e a exigência de um motor para todo movimento.
- [Galileu, *Dialogues Concerning Two New Sciences*](https://archive.org/stream/dialoguesconcern00galiuoft/dialoguesconcern00galiuoft_djvu.txt), tradução de Crew e de Salvio, pp. 215 a 217: a bola que sobe até a mesma altura e o movimento perpétuo no plano horizontal.
- OpenStax, *University Physics*, vol. 1: [primeira lei](https://openstax.org/books/university-physics-volume-1/pages/5-2-newtons-first-law) (referencial inercial), [massa e peso](https://openstax.org/books/university-physics-volume-1/pages/5-4-mass-and-weight) ($P = mg$ e o newton), [terceira lei](https://openstax.org/books/university-physics-volume-1/pages/5-5-newtons-third-law) (forças em corpos diferentes, o nadador, o foguete) e [forças comuns](https://openstax.org/books/university-physics-volume-1/pages/5-6-common-forces) (normal e tração).
- [OpenStax, *College Physics* 2e, seção 4.7](https://openstax.org/books/college-physics-2e/pages/4-7-further-applications-of-newtons-laws-of-motion): a balança no elevador.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, caps. 4 (Os princípios da dinâmica) e 5 (Aplicações das leis de Newton): as leis de Newton e suas aplicações.
