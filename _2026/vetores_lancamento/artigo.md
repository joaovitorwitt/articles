---
titulo: "Com que ângulo chutar para a bola ir mais longe? Vetores e lançamento oblíquo"
slug: com-que-angulo-chutar-para-a-bola-ir-mais-longe-vetores-e-lancamento-obliquo
descricao: "Vetores, componentes e lançamento oblíquo: por que a bola faz uma parábola e por que 45° leva mais longe, sem fórmula decorada."
serie: fisica-basica
ordem: 5
tags: [física]
requisitos: [qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, quando-a-bola-volta-ao-chao-equacao-do-2-grau, como-medir-uma-piramide-sem-subir-nela-pitagoras-e-trigonometria]
data: "2026-12-14"
status: pronto
---

Você vai bater um tiro de meta e quer mandar a bola o mais longe possível. Se chutar rasteiro, ela sai rápida para a frente, mas logo encontra o chão. Se chutar quase para cima, ela passa um tempão no ar e cai pertinho de você.

Em algum lugar entre os dois existe o melhor ângulo. Qual?

Muita gente responde "45 graus", e sem o ar essa é a resposta certa. O interessante é o porquê. Até aqui, toda a nossa física aconteceu numa reta: o martelo caindo, o carro freando. A bola chutada anda para a frente e para cima ao mesmo tempo, e para descrever isso precisamos de uma ferramenta nova, o **vetor**.

Vamos usar a [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao), as [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton), a [equação do 2º grau](/articles/quando-a-bola-volta-ao-chao-equacao-do-2-grau) e o [seno e o cosseno](/articles/como-medir-uma-piramide-sem-subir-nela-pitagoras-e-trigonometria). Então pegue papel e caneta, e vamos lá.

## Canhões, forças e uma parábola

A pergunta do melhor ângulo é antiga, e quem a fazia não estava jogando bola. Em 1532, em Verona, um amigo artilheiro perguntou ao matemático Niccolò Tartaglia com que inclinação um canhão atira mais longe. Tartaglia respondeu: 45 graus acima do horizonte. A resposta saiu em 1537, no livro *Nova Scientia*, sobre a matemática aplicada à artilharia.

Ele acertou o ângulo, mas ainda não tinha a física para explicar o caminho da bala. (O nome Tartaglia, aliás, é um apelido que quer dizer "gago": ele ficou com dificuldade para falar depois de ferimentos de sabre no rosto, ainda adolescente.)

Em 1586, Simon Stevin, nascido em Bruges, publicou um livro de estática, a parte da física que estuda o que está parado. Nele aparece o que hoje chamamos de teorema do **triângulo de forças**: três forças que se equilibram, desenhadas uma depois da outra, fecham um triângulo. Forças, portanto, não se somam só como números. A direção entra na conta.

A outra peça veio de Galileu. Nos primeiros anos do século XVII, estudando o movimento, ele concluiu que um projétil descreve uma **parábola**, a mesma curva do gráfico da função do 2º grau. O resultado só foi publicado décadas depois, em 1638, nos *Discorsi*. Ali ele junta dois movimentos que você já conhece: um uniforme, na horizontal, e um uniformemente acelerado, para baixo.

## O que é um vetor

Algumas grandezas cabem num número com unidade. A massa de uma bola é $0{,}4\ \text{kg}$, a duração de um jogo é $90$ minutos, e não há mais o que perguntar. Elas se chamam **escalares**.

Outras não. Se eu digo "ande $5\ \text{m}$", você pergunta: para onde? O deslocamento precisa de três informações:

- o **módulo**, que é o tamanho (os $5\ \text{m}$);
- a **direção**, que é a reta em que acontece (a da rua, a vertical);
- o **sentido**, que é para qual dos dois lados dessa reta.

Uma grandeza com módulo, direção e sentido é um **vetor**. Deslocamento, velocidade, aceleração e força são vetores. (Os livros em inglês juntam direção e sentido numa palavra só, *direction*.)

Desenhamos um vetor como uma seta: o comprimento dá o módulo, e a ponta mostra o sentido. No texto, ele ganha uma setinha em cima, $\vec{v}$, e o módulo é a mesma letra sem a seta, $v$. Então $\vec{v}$ pode ser "20 metros por segundo, para o norte", enquanto $v$ é só $20\ \text{m/s}$, a rapidez.

Na reta da cinemática, o sinal de mais ou menos já dava conta do sentido. No plano, há infinitas direções, e um sinal não basta.

### Somar setas

Para somar dois vetores, desenhe o segundo começando na ponta do primeiro. A soma é a seta que vai do começo do primeiro até a ponta do último.

Duas pessoas puxam uma caixa. Uma puxa com $40\ \text{N}$ para leste, a outra com $30\ \text{N}$ para o norte. Qual é a força resultante?

![Três setas formando um triângulo retângulo: 40 N para a direita, 30 N para cima partindo da ponta da primeira, e a soma de 50 N ligando o começo da primeira à ponta da segunda.](imagens/soma.svg)

*A segunda seta começa onde a primeira termina.*

Os três vetores formam um triângulo retângulo, e Pitágoras resolve:

$$\sqrt{40^2 + 30^2} = \sqrt{2500} = 50\ \text{N}$$

Não são $70\ \text{N}$. O módulo da soma só é a soma dos módulos quando os dois vetores têm a mesma direção e o mesmo sentido. Puxando em sentidos opostos, sobrariam $10\ \text{N}$.

Que forças se somam desse jeito é um fato da natureza, conferido por experiência, e não um teorema de matemática.

### Multiplicar por um número

O vetor $2\vec{v}$ tem a mesma direção e o mesmo sentido de $\vec{v}$, com o dobro do módulo. Já $-\vec{v}$ tem o mesmo módulo e a mesma direção, no sentido contrário. Em geral, multiplicar por um número estica ou encolhe a seta, e o sinal negativo a vira.

## Componentes

Desenhar setas e medir com régua funciona, mas é pouco preciso. O jeito que rende contas é escolher dois eixos, $x$ para a direita e $y$ para cima, e perguntar quanto o vetor anda em cada um. Esses dois números são as **componentes**, $v_x$ e $v_y$. O sinal diz o sentido: $v_y$ negativo é para baixo.

Uma bola chutada a uma velocidade $v$, fazendo um ângulo $\theta$ com o chão, tem um vetor velocidade que é a hipotenusa de um triângulo retângulo. O cateto adjacente ao ângulo é $v_x$, e o oposto é $v_y$:

$$v_x = v \cdot \cos\theta \qquad v_y = v \cdot \text{sen}\,\theta$$

![Uma seta inclinada v, que faz o ângulo teta com a horizontal, e as duas componentes tracejadas: v vezes cosseno de teta na horizontal e v vezes seno de teta na vertical.](imagens/componentes.svg)

*Decompor é trocar uma seta inclinada por duas retas.*

Por exemplo, com $v = 20\ \text{m/s}$ e $\theta = 30°$:

$$v_x = 20 \cdot \frac{\sqrt{3}}{2} \approx 17{,}3\ \text{m/s} \qquad v_y = 20 \cdot \frac{1}{2} = 10\ \text{m/s}$$

O caminho de volta é por Pitágoras, que dá o módulo, e pela tangente, que dá o ângulo:

$$v = \sqrt{v_x^2 + v_y^2} \qquad \text{tg}\,\theta = \frac{v_y}{v_x}$$

(A tangente, escrita assim, vale para as duas componentes positivas, que é o nosso caso.)

A grande vantagem aparece na soma: em componentes, somar vetores é somar os $x$ com os $x$ e os $y$ com os $y$. Se $\vec{a}$ tem componentes $(3, 1)$ e $\vec{b}$ tem $(1, 4)$, então $\vec{a} + \vec{b}$ tem $(4, 5)$. E $2\vec{a}$ tem $(6, 2)$.

## Dois movimentos ao mesmo tempo

A segunda lei de Newton, na forma completa, é uma igualdade entre vetores:

$$\sum \vec{F} = m \cdot \vec{a}$$

E dois vetores são iguais quando as componentes são iguais. Então ela vale separadamente em cada eixo: $\sum F_x = m \cdot a_x$ e $\sum F_y = m \cdot a_y$.

Agora solte a bola no ar e despreze a resistência dele. A única força é o peso, vertical, para baixo. Não sobra nada na horizontal:

$$a_x = 0 \qquad a_y = -g$$

Na horizontal, o movimento é uniforme. Na vertical, é a queda livre. E um não interfere no outro.

Isso tem uma consequência estranha. Ponha uma moeda na beirada da mesa e dê um peteleco nela, enquanto deixa outra cair da mesma altura, no mesmo instante. A primeira sai voando para a frente, a segunda cai reto, e as duas batem no chão juntas. A velocidade horizontal não ajuda a moeda a ficar no ar.

![Duas bolas fotografadas em instantes iguais: uma solta, que cai reto, e outra lançada na horizontal, que faz uma curva. A cada instante as duas estão na mesma altura, enquanto a lançada avança sempre a mesma distância para o lado.](imagens/independencia.svg)

*Mesma altura a cada instante. Na horizontal, passos iguais.*

Vale o mesmo para um barco que atravessa um rio. Ele anda a $4\ \text{m/s}$ apontado para a outra margem, e a correnteza o carrega a $3\ \text{m/s}$ rio abaixo. A velocidade em relação à margem é a soma dos dois vetores, de módulo $\sqrt{4^2 + 3^2} = 5\ \text{m/s}$. Se o rio tem $40\ \text{m}$ de largura, a travessia leva $\frac{40}{4} = 10\ \text{s}$, com ou sem correnteza. Ela só decide onde o barco chega: $3 \cdot 10 = 30\ \text{m}$ abaixo.

### O lançamento horizontal

O caso mais simples é o da moeda: ela sai de uma altura $h$ com velocidade $v_0$ só na horizontal. Na vertical, ela parte do repouso, e a queda diz que $h = \frac{1}{2}gt^2$. Na horizontal, $x = v_0 t$.

De uma mesa de $0{,}8\ \text{m}$, com $g \approx 9{,}8\ \text{m/s}^2$:

$$t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{1{,}6}{9{,}8}} \approx 0{,}40\ \text{s}$$

Se a moeda saiu a $2\ \text{m/s}$, ela cai a uns $2 \cdot 0{,}40 = 0{,}8\ \text{m}$ do pé da mesa. Com o dobro da velocidade, o tempo é o mesmo, e a distância dobra.

## O lançamento oblíquo

Agora o chute. A bola sai do chão com velocidade inicial de módulo $v_0$, inclinada de um ângulo $\theta$. Isso se chama **lançamento oblíquo**. Para não carregar muita letra, vamos abreviar $s = \text{sen}\,\theta$ e $c = \cos\theta$. As componentes iniciais são $v_0 c$ e $v_0 s$, e as posições ficam

$$x = v_0 c\, t \qquad y = v_0 s\, t - \frac{1}{2}gt^2$$

### Por que é uma parábola

Da primeira equação, $t = \frac{x}{v_0 c}$. Colocando isso no lugar de $t$ na segunda, e lembrando que $\frac{s}{c} = \text{tg}\,\theta$:

$$y = (\text{tg}\,\theta) \cdot x - \frac{g}{2v_0^2c^2} \cdot x^2$$

Para um chute dado, $\theta$, $v_0$ e $g$ são números fixos. Sobra uma função do 2º grau em $x$, com o coeficiente de $x^2$ negativo: uma parábola de boca para baixo. É o resultado de Galileu, em duas linhas.

### Tempo de voo, altura e alcance

A bola está no chão quando $y = 0$. Colocando $t$ em evidência:

$$t \cdot \left(v_0 s - \frac{1}{2}gt\right) = 0$$

Uma solução é $t = 0$, o momento do chute. A outra é o **tempo de voo**:

$$T = \frac{2v_0 s}{g}$$

A **altura máxima** acontece quando a velocidade vertical zera. Pela equação de Torricelli na vertical, $0 = (v_0 s)^2 - 2gH$, e então

$$H = \frac{v_0^2 s^2}{2g}$$

No ponto mais alto, a bola não está parada. Só $v_y$ é zero, e ela continua andando para a frente com $v_0 c$.

O **alcance** é a distância horizontal percorrida durante o voo, ou seja, $v_0 c$ vezes $T$:

$$R = \frac{2v_0^2 \cdot s \cdot c}{g}$$

As três fórmulas supõem que a bola sai e chega na mesma altura. Do alto de um morro, é preciso voltar às equações de $x$ e $y$.

## O melhor ângulo

Com $v_0$ e $g$ fixos, o alcance só depende do produto $s \cdot c$. Se o ângulo é pequeno, $s$ é quase zero. Se é quase $90°$, $c$ é quase zero. O máximo está no meio, mas onde exatamente?

Aqui entra um truque com o quadrado da diferença. Sabemos que

$$(s - c)^2 = s^2 - 2sc + c^2$$

e também que $s^2 + c^2 = 1$, para qualquer ângulo. Juntando as duas:

$$2sc = 1 - (s - c)^2$$

Um quadrado nunca é negativo. Então $2sc$ é no máximo $1$, e só chega a $1$ quando $s - c = 0$, isto é, quando o seno é igual ao cosseno. Entre os ângulos agudos, isso acontece em $45°$, e só ali, porque é quando os dois catetos são iguais.

Está provado. O alcance máximo é

$$R_{\text{máx}} = \frac{v_0^2}{g}$$

Com um chute de $20\ \text{m/s}$ ($72\ \text{km/h}$), dá $\frac{400}{9{,}8} \approx 40{,}8\ \text{m}$.

### Um chute do começo ao fim

Vamos juntar tudo num chute a $20\ \text{m/s}$ com $30°$. Primeiro, a velocidade vira duas: $v_x \approx 17{,}3\ \text{m/s}$ e $v_y = 10\ \text{m/s}$, as componentes que já calculamos.

A vertical decide o tempo. A gravidade tira $9{,}8\ \text{m/s}$ da velocidade para cima a cada segundo, então os $10\ \text{m/s}$ acabam em pouco mais de um segundo, no alto. A descida leva o mesmo tanto, e o voo todo dura $T = \frac{20}{9{,}8} \approx 2{,}04\ \text{s}$.

A horizontal decide a distância. Durante esses $2{,}04\ \text{s}$, a bola segue a $17{,}3\ \text{m/s}$, sem ganhar nem perder nada, e cai a uns $35{,}3\ \text{m}$. A altura máxima fica em $\frac{10^2}{19{,}6} \approx 5{,}1\ \text{m}$.

Repare que nenhuma conta misturou os dois eixos até a última, em que o tempo de um serve para o outro. É assim em quase todo problema de lançamento: o tempo é a ponte entre $x$ e $y$.

### Dois ângulos, o mesmo lugar

E a $30°$ e a $60°$? Esses ângulos são complementares, e o seno de um é o cosseno do outro. Trocar $s$ por $c$ não muda o produto $s \cdot c$, então o alcance é o mesmo: nos dois casos, uns $35{,}3\ \text{m}$.

![Três trajetórias da mesma bola a 30, 45 e 60 graus. A de 45 graus vai mais longe, 41 metros. As de 30 e 60 caem juntas, a 35 metros, uma baixa e a outra alta.](imagens/angulos.svg)

*Mesma rapidez, três ângulos. Sem resistência do ar.*

A diferença está no caminho. A $60°$, a bola sobe três vezes mais alto e passa mais tempo no ar. Quem quer dar tempo para o ataque chegar chuta por cima, e quem quer pegar a defesa desarrumada chuta por baixo.

Galileu mostrou as duas coisas nos *Discorsi*: o máximo em $45°$ e os alcances iguais para ângulos que passam ou faltam de $45°$ pela mesma quantidade. O livro é escrito como uma conversa, e um dos personagens, Sagredo, conta que já sabia dos 45 graus pelos artilheiros. Eles chamavam esse ângulo de "sexto ponto do quadrante": o quarto de volta entre o chão e a vertical vinha dividido em 12 pontos, e o sexto é o do meio.

O mesmo Sagredo diz que entender o motivo vale muito mais do que ouvir dizer, ou até do que repetir a experiência várias vezes. A regra dos artilheiros servia para atirar. A demonstração diz também o que acontece nos outros ângulos, coisa que, segundo o livro, talvez nunca tivesse sido observada.

E no campo de verdade? O ar freia a bola, e o ângulo de maior alcance fica um pouco abaixo de $45°$.

## Simular o chute

> **Para programadores: o lançamento em passos `dt`.** A simulação da queda livre ganha uma linha para o eixo $x$. Em cada passo, a posição anda com a velocidade atual, e só a velocidade vertical muda.
>
> ```python
> >>> import math
> >>> def alcance(graus, v0=20.0, g=9.8, dt=0.0001):
> ...     angulo = math.radians(graus)
> ...     x, y = 0.0, 0.0
> ...     vx, vy = v0 * math.cos(angulo), v0 * math.sin(angulo)
> ...     while y >= 0:
> ...         x, y = x + vx * dt, y + vy * dt
> ...         vy = vy - g * dt
> ...     return round(x, 1)
> ...
> >>> [alcance(a) for a in (30, 45, 60)]
> [35.4, 40.8, 35.3]
>
> ```
>
> Os resultados batem com as contas, com um décimo de diferença aqui e ali: a simulação anda em passinhos retos, e a $30°$ ela passa um pouco do ponto. A vantagem da simulação é que dá para mexer nela: some uma força contra a velocidade (o ar) e procure o novo melhor ângulo, coisa que as fórmulas deste artigo não fazem.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Vetor | tem módulo, direção e sentido |
| Soma | ponta com cauda; em componentes, $x$ com $x$ e $y$ com $y$ |
| Componentes | $v_x = v\cos\theta$, $v_y = v\,\text{sen}\,\theta$ |
| Módulo | $v = \sqrt{v_x^2 + v_y^2}$ |
| Independência | sem ar, $a_x = 0$ e $a_y = -g$ |
| Tempo de voo | $T = \frac{2v_0 \text{sen}\,\theta}{g}$ |
| Altura máxima | $H = \frac{v_0^2 \text{sen}^2\theta}{2g}$ |
| Alcance | $R = \frac{2v_0^2 \text{sen}\,\theta\cos\theta}{g}$, máximo em $45°$ |

## Exercícios

Use $g = 9{,}8\ \text{m/s}^2$ e despreze a resistência do ar.

1. Uma pessoa anda $6\ \text{m}$ para leste e depois $8\ \text{m}$ para o norte. Qual o módulo do deslocamento? E a distância percorrida?

   ::: resposta
   O deslocamento tem módulo $\sqrt{6^2 + 8^2} = 10\ \text{m}$. A distância percorrida é $6 + 8 = 14\ \text{m}$.
   :::

2. $\vec{a}$ tem componentes $(2, -3)$ e $\vec{b}$ tem $(1, 7)$. Ache as componentes e o módulo de $\vec{a} + \vec{b}$.

   ::: resposta
   A soma é $(3, 4)$, de módulo $\sqrt{9 + 16} = 5$.
   :::

3. Uma força de $50\ \text{N}$ faz $37°$ com a horizontal. Quais as componentes? Use $\text{sen}\,37° \approx 0{,}6$ e $\cos 37° \approx 0{,}8$.

   ::: resposta
   $F_x = 50 \cdot 0{,}8 = 40\ \text{N}$ e $F_y = 50 \cdot 0{,}6 = 30\ \text{N}$.
   :::

4. Uma bola rola a $3\ \text{m/s}$ e cai de uma varanda a $4{,}9\ \text{m}$ do chão. Quanto tempo ela leva e a que distância da varanda cai?

   ::: resposta
   Na vertical, $4{,}9 = \frac{1}{2} \cdot 9{,}8 \cdot t^2$, então $t = 1\ \text{s}$. Na horizontal, $x = 3 \cdot 1 = 3\ \text{m}$.
   :::

5. Uma bola é chutada a $14\ \text{m/s}$, com $45°$. Calcule o alcance, a altura máxima e o tempo de voo.

   ::: resposta
   $R = \frac{14^2}{9{,}8} = 20\ \text{m}$. A altura é $H = \frac{196 \cdot \frac{1}{2}}{19{,}6} = 5\ \text{m}$. O tempo é $T = \frac{2 \cdot 14 \cdot \frac{\sqrt{2}}{2}}{9{,}8} \approx 2{,}0\ \text{s}$.
   :::

6. Um chute a $25°$ vai a certa distância. Que outro ângulo, com a mesma rapidez, leva a bola ao mesmo lugar?

   ::: resposta
   O complementar, $90° - 25° = 65°$.
   :::

7. Que velocidade mínima um chute precisa ter para a bola alcançar $50\ \text{m}$?

   ::: resposta
   A mínima é a do ângulo de maior alcance: $\frac{v_0^2}{9{,}8} = 50$, então $v_0 = \sqrt{490} \approx 22{,}1\ \text{m/s}$, uns $80\ \text{km/h}$.
   :::

8. Mostre que, a $45°$, o alcance é quatro vezes a altura máxima.

   ::: resposta
   Em $45°$, $s^2 = \frac{1}{2}$, então $H = \frac{v_0^2}{4g}$. Como $R = \frac{v_0^2}{g}$, temos $R = 4H$.
   :::

## Concluindo

A resposta para o tiro de meta é $45°$, menos um pouco por causa do ar. Para chegar nela, trocamos uma velocidade inclinada por duas, uma que ninguém mexe e outra que a gravidade puxa, e o resto foi a cinemática que já existia.

Os vetores vão voltar sempre que a física sair da reta: no plano inclinado, nas batidas entre carros e na órbita dos planetas. Antes disso, a matemática precisa acertar uma dívida. Desde a cinemática falamos em velocidade num instante sem dizer direito o que isso é, e é o assunto do próximo artigo, sobre limite e derivada.

Até a próxima!

## Fontes

- [Edition Open Sources, introdução à *Nova scientia*](https://edition-open-sources.org/sources/6/2/index.html): a pergunta do artilheiro em Verona, em 1532, e a resposta de 45°.
- [MacTutor, Tartaglia](https://mathshistory.st-andrews.ac.uk/Biographies/Tartaglia/): a *Nova Scientia* (1537) e a origem do apelido.
- [MacTutor, Stevin](https://mathshistory.st-andrews.ac.uk/Biographies/Stevin/): o livro de estática de 1586 e o triângulo de forças.
- [MacTutor, Galileu](https://mathshistory.st-andrews.ac.uk/Biographies/Galileo/): a trajetória parabólica, nos estudos a partir de 1602.
- [Galileu, *Duas Novas Ciências*, quarto dia (tradução em inglês)](https://galileoandeinstein.phys.virginia.edu/tns_draft/tns_244to279.html): a composição dos dois movimentos, o máximo em 45°, os alcances iguais e a fala sobre os artilheiros.
- OpenStax, *University Physics*, vol. 1: [vetores](https://openstax.org/books/university-physics-volume-1/pages/2-1-scalars-and-vectors), [componentes](https://openstax.org/books/university-physics-volume-1/pages/2-2-coordinate-systems-and-components-of-a-vector) e [lançamento de projéteis](https://openstax.org/books/university-physics-volume-1/pages/4-3-projectile-motion), com o efeito do ar sobre o melhor ângulo.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, cap. 3 (Movimento bidimensional): o movimento no plano.
