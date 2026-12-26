---
titulo: "Por que uma volta tem 360 graus? Radianos e o círculo trigonométrico"
slug: por-que-uma-volta-tem-360-graus-radianos-e-o-circulo-trigonometrico
descricao: "Da origem do 360 ao radiano: medir ângulos pelo arco, estender seno e cosseno a qualquer ângulo no círculo e ver por que sen x é quase x para x pequeno."
serie: matematica-basica
ordem: 14
tags: [matemática]
requisitos: [como-medir-uma-piramide-sem-subir-nela-pitagoras-e-trigonometria, o-que-o-taximetro-calcula-funcoes-e-graficos, o-que-o-velocimetro-mede-num-instante-limite-e-derivada]
data: "2027-03-01"
status: pronto
---

Quando alguém diz que "deu uma volta de 360", você entende na hora. Mas pare para pensar: por que 360? Não é 100, que seria redondo, nem 12, nem 1000.

A resposta curta é que ninguém sabe ao certo. A resposta longa tem uma parte boa: existe uma outra maneira de medir ângulos, sem número escolhido a dedo, em que a matemática fica mais limpa. Com ela, para ângulos pequenos, o seno de um ângulo é quase o próprio ângulo, e a conta de $\text{sen}\,0{,}01$ cabe de cabeça.

Neste artigo vamos ver de onde veio o 360, definir essa medida, o **radiano**, e usar um círculo de raio $1$ para levar o seno e o cosseno do [artigo de trigonometria](/articles/como-medir-uma-piramide-sem-subir-nela-pitagoras-e-trigonometria) para qualquer ângulo: obtuso, negativo, maior que uma volta. No fim, o gráfico deles vai aparecer sozinho.

Então pegue papel e caneta, e vamos lá.

## De onde vêm os 360 graus

O que se sabe começa na astronomia grega. Por volta de 140 a.C., Hiparco fez a primeira tabela de cordas que se conhece, e segundo o MacTutor foi ele quem levou para a Grécia a divisão do círculo em 360 graus, cada grau com 60 minutos. Ptolomeu, mais tarde, seguiu o mesmo costume, com a mesma influência babilônica.

Por que os babilônios, ou quem quer que tenha começado, escolheram 360? O livro de trigonometria de Yoshiwara, publicado pela LibreTexts, é direto: ninguém sabe, mas pode ter começado com os babilônios por volta de 600 a.C. Há duas hipóteses. Uma diz que eles tomaram o ângulo do triângulo equilátero como unidade e o dividiram em 60 partes, seguindo a base 60 deles. Como seis desses ângulos fecham o círculo, saem $6 \cdot 60 = 360$. A outra diz que os astrônomos babilônios contavam um ano de 360 dias, o que daria um grau por dia.

Nenhuma das duas está provada, e eu não vou escolher uma. O que dá para afirmar é uma vantagem prática: o número $360$ tem $24$ divisores, entre eles $2$, $3$, $4$, $5$, $6$, $8$, $9$, $10$ e $12$. Muitas divisões da volta em partes iguais dão um número inteiro de graus.

Fica a lição: 360 é uma convenção histórica. A mesma fonte diz que o número não é fundamental para o círculo: se as civilizações antigas tivessem escolhido outro número de graus para a volta, provavelmente usaríamos esse outro hoje.

## Medir o ângulo pelo arco

Existe uma medida que nasce do próprio círculo. Desenhe um círculo de raio $r$ e dois raios saindo do centro. Eles formam um ângulo no centro e **cortam um arco** na circunferência, de comprimento $s$.

![Um círculo com dois raios formando um ângulo teta. O arco entre eles, destacado, tem o mesmo comprimento do raio.](imagens/radiano.svg)

*Quando o arco tem o comprimento do raio, o ângulo vale 1 radiano.*

Agora aumente o círculo, mantendo o ângulo. Pela mesma ideia de semelhança do artigo de trigonometria, todos os comprimentos crescem pelo mesmo fator: o raio, o arco, tudo. Então a razão $\frac{s}{r}$ **não muda**. Ela só depende do ângulo, e isso a torna uma boa medida para ele. Define-se

$$\theta = \frac{s}{r} \qquad \text{ou, o que é o mesmo,} \qquad s = r \cdot \theta$$

O valor $\theta$ é a medida do ângulo em **radianos**. Um radiano é o ângulo cujo arco tem o mesmo comprimento do raio: $s = r$ dá $\theta = 1$. É a figura acima.

Quantos radianos tem uma volta inteira? O arco é a circunferência toda, que mede $2\pi r$ (é a definição do número $\pi$: a circunferência dividida pelo diâmetro). Então

$$\theta = \frac{2\pi r}{r} = 2\pi \qquad \text{ou seja,} \qquad 2\pi\ \text{rad} = 360° \qquad \pi\ \text{rad} = 180°$$

O raio sumiu da conta, como tinha que ser. Para converter, essa igualdade basta: multiplica-se por $\frac{\pi}{180}$ para ir de graus a radianos, e por $\frac{180}{\pi}$ para voltar. Um radiano vale $\frac{180°}{\pi} \approx 57{,}3°$.

| graus | $0°$ | $30°$ | $45°$ | $60°$ | $90°$ | $180°$ | $270°$ | $360°$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| radianos | $0$ | $\frac{\pi}{6}$ | $\frac{\pi}{4}$ | $\frac{\pi}{3}$ | $\frac{\pi}{2}$ | $\pi$ | $\frac{3\pi}{2}$ | $2\pi$ |

Um aviso e uma conta. O radiano não leva símbolo de unidade quando o contexto deixa claro: um ângulo escrito sem unidade está em radianos, e é por isso que se escreve só $\frac{\pi}{2}$. O motivo é que $\theta$ é um comprimento dividido por outro comprimento, então as unidades se cancelam. O SI trata o radiano como unidade derivada, de valor $1$, e escreve rad quando quer deixar claro que a grandeza é um ângulo.

Agora a conta: o arco de um ângulo $\theta$ num círculo de raio $r$ é $s = r\theta$, sem constante nenhuma. Uma roda de $30\ \text{cm}$ de raio que gira $2$ rad rola $30 \cdot 2 = 60\ \text{cm}$. Em graus, a mesma conta pediria um $\frac{\pi}{180}$ pelo caminho.

### De onde vem o nome

A ideia de medir o ângulo pelo arco é atribuída ao inglês Roger Cotes (1682 a 1716), que, segundo o MacTutor, inventou a medida de ângulos em radianos. Ele morreu aos 33 anos, e publicou um único artigo em vida.

O nome é bem mais novo. Segundo o MacTutor, "radiano" apareceu impresso pela primeira vez em 5 de junho de 1873, em questões de prova do engenheiro James Thomson, no Queen's College, em Belfast. Thomson era irmão mais velho de Lord Kelvin (o MacTutor corrige um erro de Cajori, que o chamou de pai). O matemático Thomas Muir hesitava entre "rad", "radial" e "radiano", e em 1874 ficou com a última depois de consultar Thomson. Em 1910, Muir e o filho de Thomson discutiram na revista *Nature* quem tinha tido a ideia do nome. Fica registrado que o crédito é disputado.

## O círculo de raio 1

Agora vem a ideia central do artigo. No artigo de trigonometria, o seno e o cosseno saíam de um triângulo retângulo, e por isso só existiam para ângulos entre $0°$ e $90°$. Vamos enxergá-los de outro jeito, que não precisa de triângulo.

Desenhe os eixos $x$ e $y$ e um círculo de raio $1$ com centro na origem, o **círculo trigonométrico**. Meça o ângulo $\theta$ a partir do semieixo $x$ positivo, girando no sentido anti-horário. O raio que forma esse ângulo termina num ponto da circunferência.

Se $\theta$ é agudo, esse ponto tem um triângulo retângulo embaixo dele, de hipotenusa $1$. Pelas definições do artigo de trigonometria, o cateto adjacente (a abscissa do ponto) é $\cos\theta \cdot 1$, e o cateto oposto (a ordenada) é $\text{sen}\,\theta \cdot 1$. Então, para ângulo agudo, o ponto é $(\cos\theta,\ \text{sen}\,\theta)$.

Essa observação vira a definição para **qualquer** ângulo:

> O cosseno de $\theta$ é a abscissa do ponto do círculo de raio $1$ no ângulo $\theta$, e o seno é a ordenada.

![Círculo de raio 1 com um ponto no segundo quadrante, o raio até ele, o ângulo teta de 135 graus, a abscissa marcada como cosseno de teta e a ordenada como seno de teta.](imagens/circulo.svg)

*O mesmo ponto dá o cosseno (para o lado) e o seno (para cima).*

Repare no que isso permite. Se $\theta$ passa de $90°$, o ponto entra no segundo quadrante, e o cosseno, que é a abscissa, fica negativo. Se $\theta$ é negativo, gira-se no sentido horário. Se passa de $2\pi$, o ponto dá mais uma volta e cai onde já tinha estado. O seno e o cosseno passam a estar definidos para todo número real.

### Sinais e quadrantes

Os eixos dividem o plano em quatro **quadrantes**, numerados no sentido anti-horário, e o sinal do seno e do cosseno depende só de onde o ponto cai.

| quadrante | ângulo | $\cos\theta$ (abscissa) | $\text{sen}\,\theta$ (ordenada) |
|:---:|:---:|:---:|:---:|
| I | $0$ a $\frac{\pi}{2}$ | $+$ | $+$ |
| II | $\frac{\pi}{2}$ a $\pi$ | $-$ | $+$ |
| III | $\pi$ a $\frac{3\pi}{2}$ | $-$ | $-$ |
| IV | $\frac{3\pi}{2}$ a $2\pi$ | $+$ | $-$ |

Os valores sobre os eixos saem direto do desenho. Em $\theta = 0$ o ponto é $(1, 0)$; em $\frac{\pi}{2}$, é $(0, 1)$; em $\pi$, é $(-1, 0)$; em $\frac{3\pi}{2}$, é $(0, -1)$.

### Reduzir ao primeiro quadrante

Você não precisa decorar o seno de $150°$. O círculo tem simetrias, e cada uma vira uma regra. Pegue um ângulo agudo $\theta$.

- Refletir o ponto no eixo $y$ troca o sinal da abscissa e mantém a ordenada. O ponto que estava em $\theta$ vai parar em $\pi - \theta$. Logo, $\text{sen}(\pi - \theta) = \text{sen}\,\theta$ e $\cos(\pi - \theta) = -\cos\theta$.
- Girar o ponto meia volta troca o sinal das duas coordenadas. Logo, $\text{sen}(\pi + \theta) = -\text{sen}\,\theta$ e $\cos(\pi + \theta) = -\cos\theta$.
- Refletir no eixo $x$ troca só o sinal da ordenada, e leva $\theta$ em $-\theta$. Logo, $\text{sen}(-\theta) = -\text{sen}\,\theta$ e $\cos(-\theta) = \cos\theta$.

Com isso, tudo se reduz aos valores do primeiro quadrante, os de $30°$, $45°$ e $60°$ do artigo de trigonometria. Por exemplo:

$$\text{sen}\,150° = \text{sen}(180° - 30°) = \text{sen}\,30° = \frac{1}{2}$$

$$\cos 210° = \cos(180° + 30°) = -\cos 30° = -\frac{\sqrt{3}}{2}$$

$$\text{sen}\left(-\frac{\pi}{4}\right) = -\text{sen}\,\frac{\pi}{4} = -\frac{\sqrt{2}}{2}$$

Na prática, você desenha o círculo, marca o ponto, vê o quadrante, e o resto é o sinal.

### A relação fundamental, de novo

O ponto $(\cos\theta,\ \text{sen}\,\theta)$ está num círculo de raio $1$ com centro na origem, e todo ponto $(x, y)$ desse círculo satisfaz $x^2 + y^2 = 1$. Isso é Pitágoras, com a hipotenusa valendo $1$. Trocando $x$ e $y$ pelas coordenadas do ponto:

$$\text{sen}^2\theta + \cos^2\theta = 1$$

É a mesma relação que provamos para ângulos agudos, só que agora vale para **todo** $\theta$, e passou a ter uma cara: é a equação do círculo.

## O gráfico do seno e do cosseno

Para cada número real $x$ (o ângulo em radianos) existe um seno só. É uma [função](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos), de domínio $\mathbb{R}$. Como o ponto está sempre no círculo de raio $1$, sua ordenada fica entre $-1$ e $1$, e a imagem é o intervalo $[-1, 1]$. O mesmo vale para o cosseno.

Para desenhar o gráfico, imagine o ponto subindo e descendo enquanto o ângulo cresce. Em $x = 0$ o seno vale $0$, sobe até $1$ em $\frac{\pi}{2}$, volta a $0$ em $\pi$, desce até $-1$ em $\frac{3\pi}{2}$ e retorna a $0$ em $2\pi$.

![Gráficos do seno, linha contínua, e do cosseno, linha tracejada, de 0 a 2π. O seno começa em 0, sobe a 1, desce a menos 1 e volta a 0. O cosseno começa em 1.](imagens/grafico.svg)

*O seno e o cosseno têm o mesmo formato, um deslocado em relação ao outro.*

Depois de $2\pi$ o ponto passa de novo pelos mesmos lugares, então

$$\text{sen}(x + 2\pi) = \text{sen}\,x \qquad \cos(x + 2\pi) = \cos x$$

Uma função assim, que se repete, é **periódica**, e o menor deslocamento que a faz repetir é o **período**. Aqui o período é $2\pi$. A altura máxima do gráfico acima do eixo, que é $1$, se chama **amplitude**.

Os dois gráficos têm a mesma forma. O cosseno é o seno deslocado, e dá para ver por que usando o que já temos. Refletir o círculo na reta $y = x$ troca a abscissa com a ordenada de cada ponto e leva o ângulo $\theta$ no ângulo $\frac{\pi}{2} - \theta$, então $\cos\theta = \text{sen}(\frac{\pi}{2} - \theta)$ (é o resultado dos ângulos complementares, agora para qualquer $\theta$). Com a regra $\text{sen}(\pi - u) = \text{sen}\,u$ da reflexão, fica:

$$\cos x = \text{sen}\left(\frac{\pi}{2} - x\right) = \text{sen}\left(\pi - \left(\frac{\pi}{2} - x\right)\right) = \text{sen}\left(x + \frac{\pi}{2}\right)$$

Ou seja, o gráfico do cosseno é o do seno empurrado $\frac{\pi}{2}$ para a esquerda.

Esse formato vai reaparecer no movimento circular e nas ondas, mais adiante na trilha. Para ajustá-lo a cada caso, mexem-se dois números. Em $f(x) = A\,\text{sen}(bx)$, com $A$ e $b$ positivos, a amplitude é $A$, porque $A$ multiplica a altura. E o período é $\frac{2\pi}{b}$, porque $bx$ percorre $2\pi$ quando $x$ percorre $\frac{2\pi}{b}$. Em $3\,\text{sen}(2x)$, a amplitude é $3$ e o período é $\pi$: o gráfico fica três vezes mais alto e se repete duas vezes mais rápido.

## Por que o radiano é a medida certa

Agora, a promessa do começo. Pegue um ângulo pequeno e compare o seno com o próprio ângulo, em radianos. A tabela vem de uma calculadora:

| $x$ (rad) | $\text{sen}\,x$ | erro relativo de usar $x$ no lugar de $\text{sen}\,x$ |
|:---:|:---:|:---:|
| $1$ | $0{,}8415$ | $18{,}8\%$ |
| $0{,}5$ | $0{,}4794$ | $4{,}3\%$ |
| $0{,}1$ | $0{,}09983$ | $0{,}17\%$ |
| $0{,}01$ | $0{,}0099998$ | $0{,}0017\%$ |

Quanto menor o ângulo, mais o seno se cola nele. Dá para entender isso no desenho. Pegue $\theta$ agudo e compare três áreas no círculo de raio $1$: o triângulo pequeno, com vértices na origem, em $(1, 0)$ e no ponto do círculo; o **setor**, a fatia de pizza entre os dois raios; e o triângulo grande, que sobe pela reta tangente em $(1, 0)$ até encontrar o prolongamento do raio.

![Círculo de raio 1, no primeiro quadrante. O seno é o segmento vertical do ponto até o eixo, o arco vai de (1,0) até o ponto, e a tangente é o segmento vertical em (1,0) até o prolongamento do raio.](imagens/desigualdade.svg)

*O arco fica entre o seno e a tangente.*

O triângulo pequeno tem base $1$ e altura $\text{sen}\,\theta$, então área $\frac{\text{sen}\,\theta}{2}$. O triângulo grande tem base $1$ e altura $\text{tg}\,\theta$ (o cateto oposto sobre o adjacente, que vale $1$), então área $\frac{\text{tg}\,\theta}{2}$. O setor é a fração $\frac{\theta}{2\pi}$ do círculo, que tem área $\pi$ (a fórmula $\pi r^2$, aceita sem prova), então sua área é $\frac{\theta}{2}$. Pelo desenho, o setor cobre o triângulo pequeno e cabe dentro do grande:

$$\frac{\text{sen}\,\theta}{2} < \frac{\theta}{2} < \frac{\text{tg}\,\theta}{2} \qquad \Rightarrow \qquad \text{sen}\,\theta < \theta < \frac{\text{sen}\,\theta}{\cos\theta}$$

Dividindo tudo por $\text{sen}\,\theta$ (que é positivo) e invertendo:

$$\cos\theta < \frac{\text{sen}\,\theta}{\theta} < 1$$

Quando $\theta$ vai a zero, o ponto do círculo desce para o eixo $x$ e o cosseno se aproxima de $1$. A fração $\frac{\text{sen}\,\theta}{\theta}$ está espremida entre algo que tende a $1$ e o próprio $1$, então também tende:

$$\lim_{\theta \to 0} \frac{\text{sen}\,\theta}{\theta} = 1$$

É a aproximação $\text{sen}\,\theta \approx \theta$ da tabela, agora com motivo. (O argumento do "espremido" fica sem formalismo, no espírito do [artigo sobre limite](/articles/o-que-o-velocimetro-mede-num-instante-limite-e-derivada).)

E o que isso tem a ver com o radiano? Em graus, um ângulo de $1°$ vale $\frac{\pi}{180}$ radianos, então $\text{sen}\,1° \approx \frac{\pi}{180} \approx 0{,}017453$, e a aproximação ganha uma constante que atrapalha. Em radianos ela some. O mesmo acontece com $s = r\theta$: em graus, a constante $\frac{\pi}{180}$ apareceria em toda fórmula em que o ângulo entra. Mais adiante na série, quando formos derivar o seno, esse limite será o passo principal, e ele só vale como está escrito, com $\theta$ em radianos.

> **Para programadores: radianos por padrão**
>
> No Python, `math.sin`, `math.cos` e `math.tan` esperam o ângulo em radianos. Para converter, existem `math.radians` e `math.degrees`:
>
> ```python
> >>> import math
> >>> math.radians(180)
> 3.141592653589793
> >>> math.degrees(1)
> 57.29577951308232
> >>> math.sin(math.radians(1))
> 0.01745240643728351
> ```
>
> Repare no último: o seno de $1°$ é $0{,}017452\ldots$, quase igual aos $\frac{\pi}{180} \approx 0{,}017453$ de antes.
>
> E aqui está uma armadilha. O seno de $\pi$ deveria ser exatamente $0$:
>
> ```python
> >>> math.sin(math.pi)
> 1.2246467991473532e-16
> ```
>
> O valor `math.pi` é só o double mais próximo de $\pi$, e o erro dele vira esse resíduo, perto de $10^{-16}$. Por isso nunca se compara com `==`, nem com `math.isclose` sem cuidado: perto de zero, a tolerância relativa padrão não ajuda, e é preciso dar uma absoluta.
>
> ```python
> >>> math.isclose(math.sin(math.pi), 0)
> False
> >>> math.isclose(math.sin(math.pi), 0, abs_tol=1e-9)
> True
> ```

## Resumo

| Ideia | O que diz |
|---|---|
| Grau | $\frac{1}{360}$ de volta, convenção histórica de origem incerta |
| Radiano | $\theta = \frac{s}{r}$: o arco dividido pelo raio, sem depender do raio |
| Conversão | $\pi\ \text{rad} = 180°$; $1\ \text{rad} \approx 57{,}3°$ |
| Arco | $s = r\theta$, com $\theta$ em radianos |
| Círculo trigonométrico | o ponto do ângulo $\theta$ é $(\cos\theta,\ \text{sen}\,\theta)$, para qualquer $\theta$ |
| Sinais | seno positivo nos quadrantes I e II, cosseno positivo nos I e IV |
| Redução | $\text{sen}(\pi - \theta) = \text{sen}\,\theta$, $\cos(\pi - \theta) = -\cos\theta$, e assim por diante |
| Relação fundamental | $\text{sen}^2\theta + \cos^2\theta = 1$, a equação do círculo |
| Gráfico | período $2\pi$, imagem $[-1, 1]$, $\cos x = \text{sen}(x + \frac{\pi}{2})$ |
| Ângulo pequeno | $\text{sen}\,\theta < \theta < \text{tg}\,\theta$, e $\frac{\text{sen}\,\theta}{\theta} \to 1$ |

## Exercícios

1. Converta para radianos: $45°$, $120°$ e $300°$. Converta para graus: $\frac{5\pi}{6}$, $\frac{3\pi}{2}$ e $2$ rad.

   ::: resposta
   Multiplicando por $\frac{\pi}{180}$: $45 \cdot \frac{\pi}{180} = \frac{\pi}{4}$, $120 \cdot \frac{\pi}{180} = \frac{2\pi}{3}$ e $300 \cdot \frac{\pi}{180} = \frac{5\pi}{3}$. Multiplicando por $\frac{180}{\pi}$: $\frac{5\pi}{6} = 150°$, $\frac{3\pi}{2} = 270°$ e $2$ rad $= \frac{360}{\pi}° \approx 114{,}6°$.
   :::

2. Um arco de círculo de raio $4\ \text{cm}$ corresponde a um ângulo de $1{,}5$ rad. Qual é o comprimento do arco?

   ::: resposta
   $s = r\theta = 4 \cdot 1{,}5 = 6\ \text{cm}$.
   :::

3. O ponteiro dos minutos de um relógio mede $10\ \text{cm}$. Que distância a ponta dele percorre em $20$ minutos?

   ::: resposta
   Em $60$ minutos o ponteiro dá uma volta, $2\pi$ rad. Em $20$ minutos, um terço dela: $\theta = \frac{2\pi}{3}$. Então $s = 10 \cdot \frac{2\pi}{3} = \frac{20\pi}{3} \approx 20{,}9\ \text{cm}$.
   :::

4. Calcule, sem calculadora: $\text{sen}\,150°$, $\cos 240°$, $\text{sen}\left(-\frac{\pi}{6}\right)$ e $\cos\frac{7\pi}{4}$.

   ::: resposta
   $\text{sen}\,150° = \text{sen}\,30° = \frac{1}{2}$. $\cos 240° = \cos(180° + 60°) = -\cos 60° = -\frac{1}{2}$. $\text{sen}\left(-\frac{\pi}{6}\right) = -\text{sen}\,\frac{\pi}{6} = -\frac{1}{2}$. $\cos\frac{7\pi}{4} = \cos\left(2\pi - \frac{\pi}{4}\right) = \cos\frac{\pi}{4} = \frac{\sqrt{2}}{2}$.
   :::

5. O seno de $4$ rad é positivo ou negativo? E o cosseno?

   ::: resposta
   Como $\pi \approx 3{,}14$ e $\frac{3\pi}{2} \approx 4{,}71$, o valor $4$ está entre os dois, no terceiro quadrante. Os dois são negativos.
   :::

6. Sabendo que $\text{sen}\,\theta = \frac{3}{5}$ e que $\theta$ está no segundo quadrante, quanto vale $\cos\theta$?

   ::: resposta
   $\cos^2\theta = 1 - \frac{9}{25} = \frac{16}{25}$, então $\cos\theta = \pm\frac{4}{5}$. No segundo quadrante, o cosseno é negativo: $\cos\theta = -\frac{4}{5}$.
   :::

7. Dê a amplitude e o período de $3\,\text{sen}\,x$, de $\text{sen}(2x)$ e de $\text{sen}\left(\frac{x}{2}\right)$.

   ::: resposta
   $3\,\text{sen}\,x$: amplitude $3$, período $2\pi$. $\text{sen}(2x)$: amplitude $1$, período $\frac{2\pi}{2} = \pi$. $\text{sen}\left(\frac{x}{2}\right)$: amplitude $1$, período $\frac{2\pi}{1/2} = 4\pi$.
   :::

8. Use $\text{sen}\,\theta \approx \theta$ para estimar $\text{sen}\,2°$. Compare com o valor da calculadora, $0{,}0348995$.

   ::: resposta
   Primeiro, passe para radianos: $2° = \frac{2\pi}{180} \approx 0{,}034907$. Então $\text{sen}\,2° \approx 0{,}034907$. A diferença para $0{,}0348995$ é de uns $0{,}000007$, em torno de $0{,}02\%$.
   :::

## Concluindo

Começamos perguntando por que uma volta tem 360 graus, e a resposta honesta é que é uma herança, talvez babilônica, que chegou até nós por Hiparco e Ptolomeu. O número é conveniente, mas arbitrário.

O radiano não é arbitrário: ele mede o ângulo pelo que o ângulo faz, o arco dividido pelo raio. Com ele, o arco é $s = r\theta$, o seno e o cosseno viram as coordenadas de um ponto num círculo de raio $1$, e a relação $\text{sen}^2\theta + \cos^2\theta = 1$ ganha a cara de equação do círculo. De quebra, o gráfico sai sozinho, e o seno de um ângulo pequeno é o próprio ângulo.

Falta uma pergunta: o que acontece quando o ponto não fica parado, e sim anda pelo círculo? É o movimento circular, assunto do próximo artigo, em que o radiano vai trabalhar de verdade.

Até a próxima!

## Fontes

- [MacTutor, Hipparchus](https://mathshistory.st-andrews.ac.uk/Biographies/Hipparchus/): Hiparco e a divisão do círculo em 360 graus de 60 minutos.
- [MacTutor, The trigonometric functions](https://mathshistory.st-andrews.ac.uk/HistTopics/Trigonometric_functions/): a primeira tabela de cordas, por volta de 140 a.C., e o 360 em Ptolomeu.
- [Yoshiwara, *Trigonometry*, cap. 6 (LibreTexts)](https://math.libretexts.org/Bookshelves/Precalculus/Trigonometry_(Yoshiwara)/06%3A_Radians): a origem incerta do 360 e as duas hipóteses.
- [OpenStax, *Precalculus 2e*, seção 5.1](https://openstax.org/books/precalculus-2e/pages/5-1-angles): a definição de radiano, $s = r\theta$ e $\pi\ \text{rad} = 180°$.
- [OpenStax, *Precalculus 2e*, seção 5.2](https://openstax.org/books/precalculus-2e/pages/5-2-unit-circle-sine-and-cosine-functions): o círculo de raio $1$, as coordenadas $(\cos t, \text{sen}\,t)$ e a identidade pitagórica.
- [Python, módulo `math`](https://docs.python.org/3/library/math.html): `sin`, `cos` e `tan` em radianos e as conversões `radians` e `degrees`.
- [BIPM, *The International System of Units* (9ª edição)](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf): o radiano como unidade derivada, de valor $1$.
- [MacTutor, Roger Cotes](https://mathshistory.st-andrews.ac.uk/Biographies/Cotes/): Cotes e a medida de ângulos em radianos.
- [MacTutor, Earliest Known Uses of Some of the Words of Mathematics (R)](https://mathshistory.st-andrews.ac.uk/Miller/mathword/r/): o nome "radiano", James Thomson em 1873 e a disputa com Muir.
- Iezzi e outros, *Fundamentos de Matemática Elementar*, volume 3 (Trigonometria), Atual, capítulos III (Arcos e ângulos) e VIII (Funções circulares): arcos, radianos e funções circulares.
