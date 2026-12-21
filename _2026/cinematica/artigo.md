---
titulo: "Qual cai primeiro, o martelo ou a pena? Cinemática em uma dimensão"
slug: qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao
descricao: "Da queda do martelo e da pena na Lua até as equações do movimento: posição, deslocamento, velocidade, aceleração e queda livre, com Galileu e Oresme."
serie: fisica-basica
ordem: 2
tags: [física]
requisitos: [os-axiomas-por-tras-da-aritmetica, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si]
data: "2026-12-07"
status: pronto
---

Em 2 de agosto de 1971, no fim da última caminhada da missão Apollo 15, o astronauta David Scott parou na frente da câmera de TV com um martelo de geólogo numa mão e uma pena de falcão na outra. Soltou os dois ao mesmo tempo.

Aqui na Terra, você sabe o que acontece: o martelo cai direto e a pena fica flutuando, dançando no ar até pousar. Na Lua, os dois chegaram ao chão juntos. E Scott comentou que aquilo provava que "o senhor Galileu estava certo".

Certo sobre o quê? Por quase dois mil anos, a explicação mais aceita para a queda dos corpos foi a de Aristóteles, e ela dizia que o mais pesado cai mais rápido. Galileu discordou, e para discordar com argumentos ele precisou de uma coisa que ainda não existia: uma linguagem precisa para descrever o movimento.

Essa linguagem é a **cinemática**, a parte da física que descreve como as coisas se movem, sem perguntar ainda por que se movem. Neste artigo, vamos montá-la do zero, só para movimentos em linha reta: posição, deslocamento, velocidade e aceleração. No fim, você vai saber calcular quanto tempo o martelo de Scott levou para cair.

Vamos usar a reta numérica do [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), as raízes quadradas do de [potências e raízes](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes) e as unidades do [SI](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si), com a conversão de $\text{km/h}$ para $\text{m/s}$. Então pegue papel e caneta, e vamos lá.

## Onde está o objeto?

Antes de falar de movimento, precisamos dizer onde as coisas estão. E "onde" sempre depende de um ponto de partida: o mercado fica a 300 metros, mas a 300 metros de quê? E para que lado?

Por isso a física começa escolhendo um **referencial**. Para movimentos em linha reta, basta uma reta numérica: marcamos um ponto como origem, o zero, e escolhemos um sentido como positivo. A **posição** de um objeto, que vamos chamar de $x$, é o número que corresponde ao lugar dele nessa reta, com unidade. Se a origem é a porta da sua casa e o sentido positivo aponta para a padaria, a padaria pode estar em $x = 200\ \text{m}$ e o ponto de ônibus, que fica para o outro lado, em $x = -50\ \text{m}$.

O sinal não quer dizer que a posição é "pior" ou "menor" em algum sentido físico. Ele só diz de que lado da origem o objeto está. A escolha da origem e do sentido é sua, e qualquer escolha serve, desde que você não a troque no meio da conta.

## Deslocamento e distância percorrida

Imagine um cachorro numa rua reta. Ele começa em $x = 25\ \text{m}$, corre até $x = -15\ \text{m}$ atrás de um gato, desiste, dá meia-volta e para em $x = 5\ \text{m}$.

![Reta numérica de -20 a 30 metros. O cachorro sai de 25 m, vai até -15 m e volta até 5 m. Uma seta embaixo, de 25 m até 5 m, marca o deslocamento de -20 m.](imagens/cachorro.svg)

*O caminho do cachorro (em cima) e o deslocamento (embaixo).*

O quanto ele se deslocou? Depende do que você quer saber.

O **deslocamento** é a variação da posição: a posição final menos a inicial. Em física, a letra grega $\Delta$ (delta) quer dizer "variação", sempre no sentido de final menos inicial:

$$\Delta x = x_{\text{final}} - x_{\text{inicial}}$$

Para o cachorro:

$$\Delta x = 5\ \text{m} - 25\ \text{m} = -20\ \text{m}$$

O deslocamento é negativo porque o cachorro terminou o passeio 20 metros mais para o lado negativo do que começou. Repare que ele não liga para o caminho: só importam o começo e o fim.

Já a **distância percorrida** é o comprimento de todo o caminho, e ela nunca é negativa. De $25\ \text{m}$ até $-15\ \text{m}$ são $40\ \text{m}$; de $-15\ \text{m}$ até $5\ \text{m}$, mais $20\ \text{m}$. No total, $60\ \text{m}$.

As duas respostas estão certas: são perguntas diferentes. Se o cachorro desse uma volta completa e voltasse para $x = 25\ \text{m}$, o deslocamento seria zero, e as patas dele discordariam.

## Velocidade média

Agora o tempo entra na história. Digamos que o passeio todo do cachorro durou $20\ \text{s}$. A **velocidade média** é o deslocamento dividido pelo intervalo de tempo:

$$v_m = \frac{\Delta x}{\Delta t}$$

O índice $m$ em $v_m$ é só um rótulo, de "média". Para o cachorro:

$$v_m = \frac{-20\ \text{m}}{20\ \text{s}} = -1\ \text{m/s}$$

Na média, ele andou um metro por segundo no sentido negativo. A velocidade tem sinal pelo mesmo motivo que o deslocamento: ela diz para que lado o objeto foi.

Se você dividir a distância percorrida pelo tempo, obtém outra coisa, que vamos chamar de **rapidez média**:

$$\frac{60\ \text{m}}{20\ \text{s}} = 3\ \text{m/s}$$

É ela que diz o quanto o cachorro correu de fato. Os nomes variam de livro para livro, e é bom saber disso antes da prova: o Halliday, livro clássico da faculdade, chama a rapidez média de "velocidade escalar média", e há livros do ensino médio que usam esse mesmo nome para o deslocamento dividido pelo tempo, que aqui é a velocidade média. Na dúvida, olhe a fórmula, não o nome.

> **Na escola.** Muitos livros do ensino médio chamam a posição de $s$ (de "espaço") em vez de $x$. A física é a mesma: $\Delta s$ e $\Delta x$ são a mesma coisa com letras diferentes. Aqui ficamos com $x$, que é a letra dos livros de física da faculdade.

## A velocidade de cada instante

Em 16 de agosto de 2009, em Berlim, Usain Bolt correu os $100\ \text{m}$ rasos em $9{,}58\ \text{s}$ e bateu o recorde mundial. A velocidade média dele foi

$$v_m = \frac{100\ \text{m}}{9{,}58\ \text{s}} \approx 10{,}4\ \text{m/s}$$

o que dá uns $37{,}6\ \text{km/h}$ (multiplique por $3{,}6$, como no artigo de notação científica).

Só que Bolt não passou a prova toda a $37{,}6\ \text{km/h}$. Na largada, ele estava parado. Nos primeiros metros, foi mais devagar que a média, e no meio da prova, mais rápido. A velocidade média não conta essa história, porque resume a corrida inteira num número só.

Para saber a velocidade num instante, a ideia é encolher o intervalo. Calcule a velocidade média entre $5{,}00\ \text{s}$ e $6{,}00\ \text{s}$; depois entre $5{,}00\ \text{s}$ e $5{,}10\ \text{s}$; depois entre $5{,}00\ \text{s}$ e $5{,}01\ \text{s}$. Quanto menor o intervalo, menos a velocidade tem tempo de mudar lá dentro, e os resultados vão se aproximando de um valor. Esse valor é a **velocidade instantânea** no instante $5{,}00\ \text{s}$. É o que o velocímetro do carro mostra.

Tornar exato esse "cada vez menor" é o trabalho do limite e da derivada, que são assunto de cálculo. Para este artigo, a intuição basta. De agora em diante, quando escrevermos só "velocidade", vamos querer dizer a velocidade instantânea, com o símbolo $v$.

## O movimento num gráfico

No século XIV, o francês Nicole Oresme teve uma ideia que hoje parece óbvia: desenhar uma grandeza que depende de outra. Segundo o MacTutor, ele percebeu que tabelar os valores e desenhá-los num gráfico dava no mesmo, uns três séculos antes de Descartes.

Para o movimento, desenhamos dois eixos perpendiculares: o tempo $t$ na horizontal e a posição $x$ na vertical. Cada ponto do plano é um par $(t, x)$, que quer dizer "no instante $t$, o objeto estava na posição $x$". Ligando os pontos de todos os instantes, temos o **gráfico posição × tempo**.

O caso mais simples é o do objeto que anda sempre com a mesma velocidade, o **movimento uniforme**. Se ele parte de $x_0$ (lê-se "xis zero", a posição no instante $t = 0$) com velocidade constante $v$, então depois de um tempo $t$ ele andou $v \cdot t$, e a posição é

$$x = x_0 + vt$$

Aqui $vt$ quer dizer $v \cdot t$: letras lado a lado são multiplicação.

![Gráfico posição por tempo de um movimento uniforme. A reta começa em x = 10 m no instante zero e passa por x = 40 m em t = 3 s. Um triângulo marca Δt = 3 s e Δx = 30 m.](imagens/posicao-tempo.svg)

*O movimento uniforme com $x_0 = 10\ \text{m}$ e $v = 10\ \text{m/s}$. A inclinação da reta é a velocidade.*

O gráfico é uma reta. E repare no triângulo: entre dois pontos quaisquer dela, a subida $\Delta x$ dividida pelo avanço $\Delta t$ dá sempre o mesmo número, a **inclinação** da reta. Esse número é $\frac{\Delta x}{\Delta t}$, ou seja, a velocidade. Reta mais em pé, objeto mais rápido; reta deitada, objeto parado; reta descendo, objeto andando no sentido negativo.

Quando a velocidade muda, o gráfico vira uma curva. A ideia continua valendo ponto a ponto: a velocidade num instante é a inclinação da reta que encosta na curva naquele ponto, a **reta tangente**. Para descrever como a velocidade muda, precisamos de mais uma grandeza.

## Aceleração

Se a velocidade muda, alguma coisa mede o quanto ela muda. A **aceleração média** é a variação da velocidade dividida pelo intervalo de tempo:

$$a_m = \frac{\Delta v}{\Delta t}$$

Um carro que sai do repouso e chega a $20\ \text{m/s}$ (os $72\ \text{km/h}$ do artigo de notação científica) em $10\ \text{s}$ tem aceleração média

$$a_m = \frac{20\ \text{m/s} - 0}{10\ \text{s}} = 2\ \text{m/s}^2$$

E essa unidade, metro por segundo ao quadrado? Ela é $\frac{\text{m/s}}{\text{s}}$: a velocidade, em metros por segundo, muda $2$ a cada segundo. O carro está a $2\ \text{m/s}$ depois de $1\ \text{s}$, a $4\ \text{m/s}$ depois de $2\ \text{s}$, e assim por diante. E, como fizemos com a velocidade, encolhendo o intervalo obtemos a **aceleração instantânea**, de símbolo $a$.

A aceleração também tem sinal, e aqui mora uma pegadinha. Aceleração negativa não quer dizer "freando". Quer dizer que o número $v$ está diminuindo, andando para a esquerda na reta numérica. Se o carro anda no sentido positivo e freia, a velocidade cai de $20$ para $0$ e a aceleração é negativa: ele perde rapidez. Mas se ele anda no sentido negativo, com $v = -5\ \text{m/s}$, e passa a $v = -15\ \text{m/s}$, a aceleração também é negativa, e ele está ganhando rapidez. A regra é: **velocidade e aceleração com o mesmo sinal, o objeto ganha rapidez; com sinais opostos, perde.**

## Movimento com aceleração constante

A partir daqui, vamos supor que a aceleração $a$ não muda. Parece uma restrição forte, mas é o caso de um carro arrancando ou freando de forma regular, e, como vamos ver, de um objeto caindo perto do chão, quando o ar não atrapalha. É o **movimento uniformemente variado**.

Vamos contar o tempo a partir de $t = 0$ e chamar de $v_0$ a velocidade nesse instante. São três equações, e nenhuma precisa ser decorada: as três saem da definição de aceleração e de uma ideia de Oresme.

### A velocidade

Se a aceleração é constante, a aceleração média entre $0$ e $t$ é a própria $a$:

$$a = \frac{v - v_0}{t}$$

Multiplicando os dois lados por $t$ e somando $v_0$ aos dois lados:

$$v = v_0 + at$$

A velocidade começa em $v_0$ e ganha $a$ a cada segundo. No gráfico velocidade × tempo, isso é uma reta de inclinação $a$.

### A posição

Agora o deslocamento. No movimento uniforme, $\Delta x = vt$, e $vt$ tem uma leitura geométrica: no gráfico velocidade × tempo, o movimento uniforme é uma linha horizontal na altura $v$, e $vt$ é a área do retângulo de altura $v$ e base $t$ embaixo dela. **O deslocamento é a área sob o gráfico velocidade × tempo.**

Com aceleração constante, a figura embaixo da reta é um trapézio. Oresme também provou o resultado que resolve o problema, conhecido como **teorema de Merton**, porque foi formulado antes, no século XIV, por estudiosos do Merton College, em Oxford: com aceleração constante, o objeto anda o mesmo que andaria se tivesse ficado o tempo todo com a velocidade do **meio** do intervalo.

![Gráfico velocidade por tempo. A reta sobe de v0 até v. Sob ela, um trapézio. Uma linha tracejada horizontal na altura da velocidade do meio do intervalo forma um retângulo de mesma área. Os dois triângulos pequenos, um que sobra e outro que falta, são iguais.](imagens/velocidade-tempo.svg)

*O trapézio sob a reta e o retângulo tracejado têm a mesma área: o triângulo que sobra, à direita, é igual ao que falta, à esquerda.*

A figura mostra o porquê. Na primeira metade do tempo o objeto está mais devagar que a velocidade do meio, e na segunda, mais rápido, pelos mesmos valores, porque a reta sobe por igual. Um triângulo compensa o outro. E como a velocidade cresce por igual, a velocidade do meio do tempo é a média entre a inicial e a final, $\frac{v_0 + v}{2}$. Então:

$$\Delta x = \frac{v_0 + v}{2} \cdot t$$

Trocando $v$ por $v_0 + at$:

$$\Delta x = \frac{v_0 + v_0 + at}{2} \cdot t = \frac{2v_0 + at}{2} \cdot t = v_0 t + \frac{at^2}{2}$$

O último passo é a distributividade: $\left(v_0 + \frac{at}{2}\right) \cdot t = v_0 t + \frac{at}{2} \cdot t$. Como $\Delta x = x - x_0$, a posição no instante $t$ é

$$x = x_0 + v_0 t + \frac{1}{2}at^2$$

### Sem o tempo

Às vezes o problema não fala de tempo. "A que distância o carro para?" A terceira equação junta velocidade e deslocamento sem passar pelo $t$.

Se $a \neq 0$, da primeira equação tiramos $t = \frac{v - v_0}{a}$. Pondo isso na fórmula da velocidade do meio:

$$\Delta x = \frac{v + v_0}{2} \cdot \frac{v - v_0}{a} = \frac{(v + v_0)(v - v_0)}{2a}$$

Pela distributividade, $(v + v_0)(v - v_0) = v^2 - v v_0 + v_0 v - v_0^2 = v^2 - v_0^2$, porque os dois termos do meio se cancelam. Então $2a\,\Delta x = v^2 - v_0^2$, ou

$$v^2 = v_0^2 + 2a\,\Delta x$$

No Brasil, essa costuma ser chamada de **equação de Torricelli**.

### Um exemplo: a distância de frenagem

Um carro a $72\ \text{km/h}$, ou $20\ \text{m/s}$, freia com aceleração constante de $-5\ \text{m/s}^2$. Em quantos metros ele para?

Ele para quando $v = 0$. Não sabemos o tempo e não precisamos dele, então é Torricelli (o símbolo $\Rightarrow$ quer dizer "então"):

$$0^2 = 20^2 + 2 \cdot (-5) \cdot \Delta x \quad\Rightarrow\quad 10\,\Delta x = 400 \quad\Rightarrow\quad \Delta x = 40\ \text{m}$$

Agora refaça a conta a $144\ \text{km/h}$, o dobro, que são $40\ \text{m/s}$: $10\,\Delta x = 1600$, e $\Delta x = 160\ \text{m}$. A velocidade dobrou e a distância de frenagem **quadruplicou**, por causa do $v_0^2$. É a física por trás das placas de limite de velocidade.

### Os números ímpares de Galileu

Pegue um objeto que parte do repouso, $v_0 = 0$, e meça a posição a partir de onde ele saiu, $x_0 = 0$. Então $x = \frac{1}{2}at^2$, e a distância cresce com o **quadrado** do tempo. Chamando $\frac{1}{2}a$ de $k$, depois de $1$, $2$, $3$ e $4$ segundos ele terá andado $k$, $4k$, $9k$ e $16k$.

Agora olhe o que ele anda **em cada segundo**: $k$, depois $4k - k = 3k$, depois $9k - 4k = 5k$, depois $16k - 9k = 7k$. Os números ímpares, em ordem. Galileu enunciou exatamente isso nos *Discorsi*, de 1638: em intervalos de tempo iguais, a partir do repouso, os espaços percorridos estão entre si como os ímpares $1, 3, 5, 7, \dots$

## Queda livre

Voltemos à pergunta do começo.

Aristóteles ensinava que a velocidade de queda depende do peso. Na versão que Galileu põe na boca de um personagem dos *Discorsi*, uma bola de ferro de 100 libras, solta de 100 côvados, chegaria ao chão antes que uma de 1 libra tivesse caído um côvado só. E não é uma ideia absurda: no dia a dia, a pedra cai antes da folha.

Galileu atacou com um argumento sem experimento nenhum. Suponha que a pedra grande caia com velocidade 8 e a pequena com velocidade 4, como Aristóteles diria. Amarre as duas. A pequena, mais lenta, deveria segurar a grande, e o conjunto cairia com velocidade menor que 8. Só que o conjunto pesa mais que a pedra grande sozinha, e então deveria cair com velocidade maior que 8. As duas conclusões não podem valer ao mesmo tempo. A saída é que o peso não muda a velocidade de queda, e o que atrasa a folha é o ar. Galileu escreveu que, num meio sem resistência nenhuma, todos os corpos cairiam com a mesma velocidade.

Ele não tinha como testar isso diretamente: não havia como tirar o ar de um lugar. A bomba de vácuo só foi construída por volta de 1650, por Otto von Guericke, e Galileu tinha morrido em 1642. A famosa demonstração da pena e da moeda caindo juntas num tubo sem ar veio depois dele. O teste mais limpo de todos esperou até 1971, na Lua, que não tem atmosfera.

A queda, por sua vez, era rápida demais para os relógios da época. Então Galileu a "diluiu": fez uma bola rolar por um plano inclinado, que funciona como uma queda em câmera lenta, e mediu o tempo pesando a água que escorria de um recipiente durante cada descida. Repetindo com distâncias diferentes, encontrou a distância proporcional ao quadrado do tempo, que é a assinatura da aceleração constante.

### A aceleração da gravidade

Hoje sabemos que, perto da superfície da Terra e desprezando o ar, todo objeto cai com a mesma aceleração constante, a **aceleração da gravidade**, de símbolo $g$:

$$g \approx 9{,}8\ \text{m/s}^2$$

O valor muda um pouco com o lugar da Terra, e existe um valor padrão, fixado por convenção, de $9{,}806\,65\ \text{m/s}^2$. Muitos vestibulares usam $g = 10\ \text{m/s}^2$ para facilitar a conta. Na Lua, segundo a NASA, $g$ é de uns $1{,}62\ \text{m/s}^2$, cerca de um sexto do da Terra.

Como a queda livre é um movimento com aceleração constante, as três equações valem para ela. Só precisamos de cuidado com o sinal. Vamos usar um eixo vertical, chamado $y$, apontando **para cima**. A gravidade puxa para baixo, então

$$a = -g$$

### Um exemplo: a bola para cima

Você joga uma bola para cima a $20\ \text{m/s}$. Até que altura ela sobe, e em quanto tempo?

No ponto mais alto, a bola para por um instante: $v = 0$. Pela equação de Torricelli, com $a = -9{,}8\ \text{m/s}^2$:

$$0 = 20^2 + 2 \cdot (-9{,}8) \cdot \Delta y \quad\Rightarrow\quad \Delta y = \frac{400}{19{,}6} \approx 20{,}4\ \text{m}$$

E o tempo de subida sai de $v = v_0 + at$:

$$0 = 20 - 9{,}8\,t \quad\Rightarrow\quad t = \frac{20}{9{,}8} \approx 2{,}04\ \text{s}$$

E quando ela volta à mão, em $\Delta y = 0$? Torricelli dá $v^2 = 20^2 + 0$, então $v = 20\ \text{m/s}$ ou $v = -20\ \text{m/s}$. A bola está descendo, e o sinal é negativo: ela volta com a mesma rapidez com que saiu.

### O martelo de Scott

Segundo o relatório da NASA, Scott soltou o martelo e a pena de uma altura de uns $1{,}6\ \text{m}$ (a medida é aproximada, e há quem a conteste). Partindo do repouso, a queda até o chão é $\Delta y = -1{,}6\ \text{m}$:

$$-1{,}6 = 0 \cdot t - \frac{1}{2} \cdot 1{,}62 \cdot t^2 \quad\Rightarrow\quad t^2 = \frac{2 \cdot 1{,}6}{1{,}62} \approx 1{,}98$$

Como o tempo é positivo, $t = \sqrt{1{,}98} \approx 1{,}4\ \text{s}$. Na Terra, sem o ar, seria $\sqrt{\frac{3{,}2}{9{,}8}} \approx 0{,}57\ \text{s}$. Na Lua, a queda leva umas duas vezes e meia mais tempo, e por isso, no vídeo, os dois descem devagar, como se estivessem em câmera lenta. Mas descem juntos.

> **Para programadores: simulando a queda.** Um jeito de calcular o movimento sem fórmula nenhuma é andar no tempo em passos pequenos de tamanho `dt`: a cada passo, a posição anda `v * dt` e a velocidade muda `g * dt`.
>
> ```python
> g = 9.8
>
> def queda(dt, t_final=2.0):
>     x, v = 0.0, 0.0
>     for _ in range(round(t_final / dt)):
>         x = x + v * dt   # anda com a velocidade de agora
>         v = v + g * dt   # e só depois atualiza a velocidade
>     return x
>
> for dt in (0.1, 0.01, 0.001):
>     print(dt, queda(dt))
> ```
>
> A fórmula dá $\frac{1}{2} \cdot 9{,}8 \cdot 2^2 = 19{,}6\ \text{m}$ em $2\ \text{s}$. A simulação dá `18.62` com `dt = 0.1`, `19.502` com `0.01` e `19.5902` com `0.001` (mais alguns dígitos de lixo do ponto flutuante). Ela erra porque usa, em cada passo, a velocidade do começo do passo, que é sempre menor que a do resto dele. Quanto menor o passo, menor o erro, e a ideia é a mesma da velocidade instantânea. É assim, com passos pequenos e métodos melhores que este, que os jogos e os simuladores calculam movimentos para os quais não existe fórmula.

## Como resolver um problema de cinemática

Por muito tempo, achei que resolver problema de física era achar a fórmula certa e jogar os números nela. Às vezes funciona, mas você acerta sem saber por quê, e erra quando o problema muda um pouco. Um roteiro que funciona melhor:

1. **Entenda o que se pede.** Se a pergunta é "quanto tempo?", a resposta vai ser em segundos; se é "a que distância?", em metros. Isso já elimina muita conta errada.
2. **Desenhe.** Um eixo, a origem, o sentido positivo e o objeto no começo e no fim. Não precisa ser bonito.
3. **Liste os dados, com sinal.** "Parte do repouso" quer dizer $v_0 = 0$. "Para" quer dizer $v = 0$ no fim. "Solto" quer dizer $v_0 = 0$. E a gravidade, com o eixo para cima, é $a = -g$.
4. **Escolha a equação** que tem a incógnita e, fora ela, só coisas que você conhece. Se o tempo não aparece no problema, Torricelli costuma ser o caminho.
5. **Calcule e desconfie do resultado.** A unidade está certa? O sinal faz sentido? Um carro que freia em $4000\ \text{m}$ ou uma bola que sobe $0{,}02\ \text{m}$ indicam erro em algum lugar.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Posição | $x$: o lugar na reta, com origem e sentido escolhidos |
| Deslocamento | $\Delta x = x_{\text{final}} - x_{\text{inicial}}$; pode ser negativo; distância percorrida não |
| Velocidade média | $v_m = \frac{\Delta x}{\Delta t}$; rapidez média é distância sobre tempo |
| Velocidade instantânea | a média num intervalo cada vez menor; a inclinação do gráfico $x \times t$ |
| Aceleração | $a_m = \frac{\Delta v}{\Delta t}$, em $\text{m/s}^2$; mesmo sinal de $v$, ganha rapidez; sinal oposto, perde |
| Aceleração constante | $v = v_0 + at$, $\ x = x_0 + v_0 t + \frac{1}{2}at^2$, $\ v^2 = v_0^2 + 2a\,\Delta x$ |
| Área sob $v \times t$ | é o deslocamento |
| Queda livre | $a = -g$ com o eixo para cima, $g \approx 9{,}8\ \text{m/s}^2$, igual para todo corpo sem ar |

## Exercícios

1. Um carro numa estrada reta passa por $x = 40\ \text{m}$, vai até $x = 100\ \text{m}$ e volta até $x = 70\ \text{m}$, tudo em $10\ \text{s}$. Calcule o deslocamento, a distância percorrida, a velocidade média e a rapidez média.
2. Uma moto passa de $10\ \text{m/s}$ para $30\ \text{m/s}$ em $4\ \text{s}$, com aceleração constante. Qual a aceleração? Quanto ela andou nesses $4\ \text{s}$?
3. Um carro a $108\ \text{km/h}$ freia com aceleração constante de $-6\ \text{m/s}^2$. Em quanto tempo e em quantos metros ele para?
4. Uma pedra é solta do alto de um prédio e leva $3{,}0\ \text{s}$ para chegar ao chão. Com $g = 9{,}8\ \text{m/s}^2$ e sem o ar, qual a altura do prédio e com que velocidade a pedra chega?
5. Um objeto parte do repouso com aceleração constante e anda $2\ \text{m}$ no primeiro segundo. Quanto ele anda durante o terceiro segundo? E nos três primeiros segundos, ao todo?
6. Verdadeiro ou falso: se a aceleração é negativa, o objeto está freando. Justifique.
7. Uma bola é lançada para cima a $5\ \text{m/s}$. Quanto ela sobe na Terra ($g = 9{,}8\ \text{m/s}^2$) e na Lua ($g = 1{,}62\ \text{m/s}^2$)?

**Respostas.** 1: deslocamento $70 - 40 = 30\ \text{m}$; distância $60 + 30 = 90\ \text{m}$; velocidade média $3\ \text{m/s}$; rapidez média $9\ \text{m/s}$. 2: $a = \frac{20}{4} = 5\ \text{m/s}^2$; $\Delta x = \frac{10 + 30}{2} \cdot 4 = 80\ \text{m}$. 3: $108\ \text{km/h} = 30\ \text{m/s}$; $t = \frac{30}{6} = 5\ \text{s}$; $\Delta x = \frac{30^2}{2 \cdot 6} = 75\ \text{m}$. 4: $\frac{1}{2} \cdot 9{,}8 \cdot 3{,}0^2 \approx 44\ \text{m}$; $v = 9{,}8 \cdot 3{,}0 \approx 29\ \text{m/s}$, para baixo. 5: pelos ímpares, $5 \cdot 2 = 10\ \text{m}$ no terceiro segundo e $9 \cdot 2 = 18\ \text{m}$ ao todo. 6: falso; se a velocidade também for negativa, o objeto ganha rapidez no sentido negativo. 7: $\frac{5^2}{2 \cdot 9{,}8} \approx 1{,}3\ \text{m}$ na Terra e $\frac{5^2}{2 \cdot 1{,}62} \approx 7{,}7\ \text{m}$ na Lua, umas seis vezes mais.

## Concluindo

Aristóteles olhou para o mundo e viu que a pedra cai antes da folha. Ele não estava enganado sobre o que via, e sim sobre a causa: o que separa os dois é o ar, não o peso. Galileu precisou de uma linguagem para dizer isso com precisão, e é a linguagem que montamos aqui: posição, deslocamento, velocidade e aceleração, com três equações que saem da definição de aceleração e de um trapézio desenhado por Oresme há mais de seiscentos anos. Com elas, dá para prever em quantos metros um carro para e quanto tempo um martelo leva para cair na Lua.

Mas a cinemática só descreve. Ela diz que o martelo cai com aceleração de $1{,}62\ \text{m/s}^2$ na Lua e $9{,}8\ \text{m/s}^2$ aqui, sem dizer por quê. Por que as coisas aceleram, e por que a pena e o martelo, com massas tão diferentes, caem com a mesma aceleração? Essas perguntas ficam para as [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton), no próximo artigo da física.

Até a próxima!

## Fontes

- [Galileu, *Discorsi* (1638), tradução de Crew e de Salvio](https://archive.org/stream/dialoguesconcern00galiuoft/dialoguesconcern00galiuoft_djvu.txt): as pedras amarradas, o plano inclinado e os números ímpares.
- [MacTutor: Galileo Galilei](https://mathshistory.st-andrews.ac.uk/Biographies/Galileo/): a vida de Galileu e a morte em 1642.
- [MacTutor: Nicole Oresme](https://mathshistory.st-andrews.ac.uk/Biographies/Oresme/): os gráficos de Oresme e o teorema de Merton.
- [Museo Galileo: Air pump](https://catalogue.museogalileo.it/indepth/AirPump.html): a primeira bomba de vácuo de Guericke, por volta de 1650.
- [NASA: Apollo 15 Feather Drop](https://nssdc.gsfc.nasa.gov/planetary/lunar/apollo_15_feather_drop.html): o martelo e a pena na Lua, em 2 de agosto de 1971.
- [NASA: Apollo 15 Lunar Surface Journal](https://www.nasa.gov/history/alsj/a15/a15.clsout3.html): a fala de Scott e o tempo de queda.
- [NASA: Moon Fact Sheet](https://nssdc.gsfc.nasa.gov/planetary/factsheet/moonfact.html): a gravidade na superfície da Lua, $1{,}62\ \text{m/s}^2$.
- [NIST: Standard acceleration of gravity](https://physics.nist.gov/cgi-bin/cuu/Value?gn): o valor padrão $g_n = 9{,}806\,65\ \text{m/s}^2$.
- [World Athletics: Bolt, 9,58 em Berlim](https://worldathletics.org/news/report/event-report-mens-100m-final-1): o recorde mundial dos $100\ \text{m}$ em 2009.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, cap. 2 (Movimento unidimensional): o movimento em linha reta.
