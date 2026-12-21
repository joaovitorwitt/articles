---
titulo: "Por que dobrar a velocidade quadruplica a freada? Trabalho e energia"
slug: por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia
descricao: "Trabalho, energia cinética, potencial, conservação e potência: o atalho que resolve problemas de movimento sem calcular aceleração nem tempo."
serie: fisica-basica
ordem: 4
tags: [física]
requisitos: [quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si, qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao, por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem]
data: "2026-12-19"
status: pronto
---

Um carro freia forte e deixa uma marca de $20\ \text{m}$ no asfalto. Se ele estivesse com o dobro da velocidade, qual seria o tamanho da marca?

O palpite mais comum é $40\ \text{m}$. A resposta é $80$. Dobrar a velocidade quadruplica a distância de frenagem, e o artigo de [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao) já mostrou isso: a equação de Torricelli tem um $v_0^2$, e o quadrado faz o resto. Só que aquela conta diz o que acontece, sem dar muita intuição do porquê.

A explicação mais curta usa uma grandeza que ainda não apareceu aqui, a **energia**. Com ela, também dá para responder "com que velocidade a bola chega ao chão?" sem calcular tempo nenhum, numa linha de conta.

Vamos usar as equações da cinemática e o que o artigo das [leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton) montou: força resultante, $\sum F = m \cdot a$, peso, normal e atrito. Como lá, tudo acontece numa reta só. Pegue papel e caneta, e vamos lá.

## A briga da força viva

Descartes, no século XVII, defendia que o universo conserva uma **quantidade de movimento**: para cada corpo, o tamanho dele vezes a rapidez. Deus teria posto essa quantidade no mundo, e ela apenas passaria de um corpo para outro. Em linguagem de hoje, é algo como $mv$.

Em 1686, Leibniz publicou um texto curto dizendo que Descartes tinha escolhido a grandeza errada. O argumento é bonito. Pegue um tijolo de $4$ libras (a libra é pouco menos de meio quilo) que cai de $1$ metro e um de $1$ libra que cai de $4$ metros. Leibniz aceita que os dois acumulam a mesma "força" na queda, porque levantar cada um de volta dá o mesmo serviço. (A palavra "força" da época não é a nossa; era algo mais perto do que chamamos de energia.)

Pela queda de Galileu, a distância cresce com o quadrado do tempo, então o segundo tijolo cai durante o dobro do tempo e chega com o dobro da rapidez. Faça as contas com o primeiro chegando a $1$ unidade de rapidez e o segundo a $2$:

- quantidade de movimento, $mv$: $4 \cdot 1 = 4$ para um, $1 \cdot 2 = 2$ para o outro;
- massa vezes o quadrado, $mv^2$: $4 \cdot 1^2 = 4$ e $1 \cdot 2^2 = 4$.

Só $mv^2$ dá o mesmo número para os dois. Leibniz chamou essa grandeza de ***vis viva***, "força viva", e a briga com os seguidores de Descartes durou décadas. Em 1740, Émilie du Châtelet defendeu o lado de Leibniz no seu livro *Institutions de physique*, o que lhe rendeu uma disputa sobre o assunto com o matemático Dortous de Mairan.

O curioso é que os dois lados estavam medindo coisas que existem. A quantidade de movimento, com o sinal da velocidade, também se conserva em muitas situações, e vai ganhar um artigo próprio. A *vis viva* é o assunto de hoje, com um ajuste que veio mais de um século depois.

## Trabalho

Esse ajuste é de um engenheiro francês, Gaspard-Gustave de Coriolis, num livro de 1829 sobre o cálculo do efeito das máquinas, *Du calcul de l'effet des machines*. Ele fez duas coisas. Deu à palavra *travail*, **trabalho**, o sentido técnico que ela tem hoje. E passou a chamar de força viva a metade de $mv^2$, porque com o $\frac{1}{2}$ as fórmulas ficam mais limpas. Já vamos ver de onde sai a metade.

Uma força constante que age na direção em que o corpo se desloca faz um **trabalho**

$$W = F \cdot \Delta x$$

Aqui $F$ é a força, $\Delta x$ é o deslocamento, e o $W$ vem do inglês *work*. Como força e deslocamento têm sinal, o trabalho também tem:

- força no mesmo sentido do deslocamento: trabalho **positivo**, a força ajuda o movimento;
- força no sentido contrário: trabalho **negativo**, a força atrapalha.

A unidade é força vezes distância, $\text{N} \cdot \text{m}$, e ela tem nome próprio, o **joule**, de símbolo $\text{J}$:

$$1\ \text{J} = 1\ \text{N} \cdot \text{m}$$

É o trabalho de uma força de $1\ \text{N}$ ao longo de $1\ \text{m}$, mais ou menos o de levantar uma maçã pequena até a altura de um metro. O joule apareceu na tabela do artigo de [notação científica](/articles/quantos-graos-de-areia-cabem-no-universo-notacao-cientifica-e-o-si) com a promessa de ser explicado, e a promessa está cumprida.

Por exemplo, você empurra uma caixa por $3\ \text{m}$ com $100\ \text{N}$, contra um atrito de $60\ \text{N}$. Com o sentido positivo para onde a caixa vai:

$$W_{\text{você}} = 100 \cdot 3 = 300\ \text{J} \qquad W_{\text{atrito}} = (-60) \cdot 3 = -180\ \text{J}$$

A soma, $120\ \text{J}$, é o **trabalho da resultante**. Dá o mesmo que multiplicar a resultante, $40\ \text{N}$, pelos $3\ \text{m}$, o que é só a distributividade.

E se você empurra uma parede que não sai do lugar? $\Delta x = 0$, então o trabalho é zero, por mais que você se canse. (Seus músculos gastam energia mesmo parados, mas nada disso vai para a parede.) Para a física, trabalho não é esforço, é força ao longo de um caminho.

Há outro jeito de dar zero: uma força perpendicular ao movimento, como a normal numa caixa que desliza num chão plano, não faz trabalho. Forças em ângulo, que ficam no meio do caminho, pedem vetores, que ainda não temos.

## Energia cinética

Agora vem a conta que junta tudo. Um corpo de massa $m$ está com velocidade $v_0$, sofre uma resultante constante $\sum F$ na direção do movimento, anda $\Delta x$ e termina com velocidade $v$. Qual o trabalho da resultante?

Pela segunda lei, $\sum F = m \cdot a$. Então

$$W = \sum F \cdot \Delta x = m \cdot a \cdot \Delta x$$

A força constante dá aceleração constante, e vale Torricelli, $v^2 = v_0^2 + 2a\,\Delta x$. Isolando o produto que apareceu na conta:

$$a\,\Delta x = \frac{v^2 - v_0^2}{2}$$

Colocando no lugar e distribuindo a massa:

$$W = \frac{1}{2}mv^2 - \frac{1}{2}mv_0^2$$

Olhe o que sobrou. A aceleração sumiu, o deslocamento sumiu, e o trabalho virou a diferença entre um número calculado no fim e o mesmo número calculado no começo. Esse número é a **energia cinética**:

$$E_c = \frac{1}{2}mv^2$$

É a *vis viva* de Leibniz com o $\frac{1}{2}$ de Coriolis. E o resultado que acabamos de deduzir se chama **teorema do trabalho e energia cinética**:

$$W_{\text{resultante}} = \Delta E_c$$

O trabalho da força resultante é igual à variação da energia cinética. Trabalho positivo aumenta $E_c$, trabalho negativo diminui. Como é uma igualdade, a energia cinética tem a mesma unidade do trabalho, o joule. E como $v$ aparece ao quadrado, ela nunca é negativa: um carro de ré tem tanta energia cinética quanto um de frente com a mesma rapidez.

Um carro de $1000\ \text{kg}$ a $20\ \text{m/s}$, ou $72\ \text{km/h}$, tem

$$E_c = \frac{1}{2} \cdot 1000 \cdot 20^2 = 200\,000\ \text{J}$$

## De volta à freada

Na frenagem, quem para o carro é o atrito do chão nos pneus, e o peso e a normal são perpendiculares ao movimento, sem trabalho. A velocidade final é zero. Chamando de $f$ o tamanho do atrito e de $d$ o comprimento da freada, o trabalho do atrito é $-f \cdot d$, e o teorema diz

$$-f \cdot d = 0 - \frac{1}{2}mv_0^2 \quad\Rightarrow\quad d = \frac{mv_0^2}{2f}$$

A distância é proporcional a $v_0^2$. Para parar, o atrito precisa tirar do carro toda a energia cinética, e cada metro de freada tira a mesma quantidade, $f$ joules. Com o dobro da velocidade há quatro vezes mais energia para tirar, e portanto quatro vezes mais metros.

![Duas barras comparam a freada do mesmo carro: a 10 metros por segundo, a marca tem um bloco de comprimento; a 20 metros por segundo, a marca tem quatro blocos.](imagens/frenagem.svg)

*Com o mesmo atrito, cada trecho igual de freada tira a mesma energia. O dobro da velocidade tem o quádruplo da energia.*

No carro de $1000\ \text{kg}$, com atrito de $5000\ \text{N}$, a conta dá $d = \frac{200\,000}{5000} = 40\ \text{m}$, o mesmo resultado da cinemática. A $40\ \text{m/s}$, são $160\ \text{m}$.

(Isso supõe que o atrito é o mesmo nas duas velocidades, e conta só a freada. No trânsito, antes dela ainda existe o tempo de reação do motorista.)

## Energia potencial

Levante um livro e solte. Ele chega ao chão com energia cinética, que antes não tinha. De onde ela veio?

Do trabalho do peso. Vamos usar o eixo $y$ para cima, como na cinemática, e medir a altura $h$ de um corpo a partir de um nível que escolhemos. O peso vale $mg$ para baixo, ou seja, $-mg$. Quando o corpo vai da altura $h_0$ para a altura $h$, o deslocamento é $h - h_0$, e

$$W_{\text{peso}} = -mg \cdot (h - h_0) = mgh_0 - mgh$$

De novo o trabalho virou uma diferença de um número no começo e no fim. O número $mgh$ se chama **energia potencial gravitacional**:

$$E_p = mgh$$

É "potencial" porque está guardada na posição e pode virar movimento. Quando o corpo desce, o peso faz trabalho positivo e $E_p$ diminui; quando sobe, o trabalho é negativo e $E_p$ aumenta:

$$W_{\text{peso}} = -\Delta E_p$$

O zero da altura é escolha sua: o chão, o tampo da mesa, o ponto mais baixo do problema. Mudar o zero muda o valor de $E_p$, mas não muda a diferença entre duas alturas, e é a diferença que entra nas contas. Um livro de $1\ \text{kg}$ a $2\ \text{m}$ do chão, com $g \approx 9{,}8\ \text{m/s}^2$, tem $19{,}6\ \text{J}$ em relação ao chão. Em relação a uma mesa de $1\ \text{m}$, tem $9{,}8\ \text{J}$.

Uma condição: $E_p = mgh$ vale perto do chão, onde $g$ é praticamente o mesmo em qualquer altura. Para foguetes e satélites é preciso a gravitação, que fica para depois.

## A energia mecânica se conserva

Junte as duas peças. Numa queda sem ar, a única força é o peso, então a resultante é o peso:

- pelo teorema, $W_{\text{peso}} = \Delta E_c$;
- pela definição de energia potencial, $W_{\text{peso}} = -\Delta E_p$.

Logo $\Delta E_c = -\Delta E_p$, ou seja, $\Delta E_c + \Delta E_p = 0$. O que uma ganha, a outra perde. A soma das duas se chama **energia mecânica**:

$$E_m = E_c + E_p$$

e ela **se conserva**: tem o mesmo valor do começo ao fim. O mesmo vale se, além do peso, só houver forças que não fazem trabalho, como a normal de um piso sem atrito.

![Uma bola em três alturas de uma queda, com barras ao lado. No alto, toda a energia é potencial; no meio, metade potencial e metade cinética; perto do chão, toda cinética. A soma das barras é sempre a mesma.](imagens/queda.svg)

*Na queda sem ar, a energia potencial vira cinética, e a soma não muda.*

Agora, a bola que cai de uma altura $h$, solta do repouso. No alto, $E_c = 0$ e $E_p = mgh$. No chão, $E_p = 0$ e $E_c = \frac{1}{2}mv^2$. Como a soma é a mesma:

$$mgh = \frac{1}{2}mv^2 \quad\Rightarrow\quad v = \sqrt{2gh}$$

Sem tempo, sem aceleração no meio do caminho. De $5\ \text{m}$, a bola chega a $\sqrt{2 \cdot 9{,}8 \cdot 5} = \sqrt{98} \approx 9{,}9\ \text{m/s}$.

E repare no que aconteceu com a massa: cancelou. O martelo e a pena de Scott, soltos da mesma altura na Lua, chegam com a mesma velocidade. O martelo tem mais energia potencial no alto e mais cinética no fim, na mesma proporção em que tem mais massa.

A conta funciona também para um escorregador sem atrito. A normal é sempre perpendicular ao movimento e não faz trabalho, e o trabalho do peso só depende de quanto se desceu (aqui peço que você aceite sem prova, porque demonstrar isso em rampas pede vetores). Quem sai do repouso e desce $2\ \text{m}$ chega a uns $6{,}3\ \text{m/s}$, em qualquer formato de escorregador. A cinemática que temos não resolveria isso, porque a aceleração muda a cada curva.

### E o atrito?

Empurre um livro pela mesa e solte. Ele para. A energia cinética sumiu, e a potencial não mudou, porque a mesa é plana. A energia mecânica **não** se conservou.

Para onde ela foi? Esfregue as mãos com força e você sente a resposta: virou calor. O atrito transforma energia mecânica em **energia térmica**, que aquece o livro e a mesa (e os pneus, e os freios do carro).

No século XIX, essa ideia foi posta em números. O inglês James Prescott Joule montou um recipiente com água e uma roda de pás lá dentro, girada por pesos que desciam presos a cordas. As pás agitavam a água, e ele media com um termômetro o quanto ela esquentava. A libra você já conhece, o pé mede uns $30\ \text{cm}$, e o grau Fahrenheit é pouco mais de meio grau Celsius. O resultado, publicado em 1850, foi que aquecer uma libra de água em um grau Fahrenheit pede sempre o mesmo trabalho: o de um peso de $772$ libras descendo um pé.

Em unidades de hoje, o número de Joule diz que aquecer $1\ \text{kg}$ de água em $1\ \text{°C}$ custa uns $4150\ \text{J}$. É muito: é a energia de deixar esse mesmo quilo de água cair de mais de $400$ metros.

O trabalho e o calor são duas formas de passar energia, e a unidade de energia ganhou o nome dele. Quando se conta também a energia térmica, o total volta a fechar: a energia muda de forma, mas não é criada nem destruída.

## Potência

Duas pessoas sobem a mesma escada, uma andando e a outra correndo. Se têm a mesma massa, o ganho de energia potencial é o mesmo. O que muda é a rapidez com que ele acontece.

**Potência** é o trabalho (ou a energia transferida) dividido pelo tempo que levou. Como $P$ já é o peso, vamos escrever $P_{\text{ot}}$:

$$P_{\text{ot}} = \frac{W}{\Delta t}$$

A unidade é o joule por segundo, que se chama **watt**, de símbolo $\text{W}$:

$$1\ \text{W} = 1\ \text{J/s}$$

(Sim, o símbolo do watt é a mesma letra que usamos para o trabalho. O do watt vem em fonte reta, depois de um número.)

Uma pessoa de $60\ \text{kg}$ sobe $3\ \text{m}$ de escada. O trabalho contra o peso é $mgh = 60 \cdot 9{,}8 \cdot 3 = 1764\ \text{J}$. Andando, em $10\ \text{s}$, a potência é de uns $176\ \text{W}$. Correndo, em $3\ \text{s}$, $588\ \text{W}$.

### Rendimento

Nenhuma máquina entrega como trabalho útil tudo o que recebe. Uma parte sempre vira calor onde você não queria. O **rendimento** é a fração da energia recebida que sai do jeito útil:

$$\text{rendimento} = \frac{\text{energia útil}}{\text{energia recebida}}$$

É uma razão entre duas energias, sem unidade, e costuma ser escrita como porcentagem, como no artigo de [frações e porcentagem](/articles/subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem). Segundo os valores representativos do livro *College Physics*, da OpenStax, um motor elétrico chega a $98\%$, e um motor a gasolina fica em torno de $30\%$. De cada $100$ joules que saem do combustível, o carro aproveita uns $30$, e o resto esquenta o motor, o escapamento e o ar.

> **Para programadores: a energia como teste.** No artigo de cinemática, simulamos uma queda em passos de tamanho `dt`. A conservação da energia permite conferir a simulação sem conhecer a fórmula da posição: a cada instante, $\frac{1}{2}v^2 + gy$ (a energia por quilograma) deveria continuar igual ao valor do começo.
>
> ```python
> g = 9.8
>
> def energia_final(dt, t_final=2.0):
>     y, v = 20.0, 0.0
>     for _ in range(round(t_final / dt)):
>         y = y + v * dt   # anda com a velocidade de agora
>         v = v - g * dt   # e só depois atualiza a velocidade
>     return v**2 / 2 + g * y
>
> print(9.8 * 20)
> for dt in (0.1, 0.01, 0.001):
>     print(dt, energia_final(dt))
> ```
>
> A energia por quilograma começa em $196\ \text{J/kg}$. Depois de $2\ \text{s}$, a simulação dá $205{,}6$ com `dt = 0.1`, $196{,}96$ com `0.01` e $196{,}096$ com `0.001` (com alguns dígitos de ponto flutuante no fim). A energia **cresceu**, do nada. É o erro do método: em cada passo, a bola desce menos do que deveria para a velocidade que ganha, e fica alta demais. Com o passo dez vezes menor, a energia que aparece do nada também fica dez vezes menor.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Trabalho | $W = F \cdot \Delta x$, força na direção do movimento; positivo se ajuda, negativo se atrapalha |
| Joule | $1\ \text{J} = 1\ \text{N} \cdot \text{m}$ |
| Energia cinética | $E_c = \frac{1}{2}mv^2$, nunca negativa |
| Teorema | $W_{\text{resultante}} = \Delta E_c$ |
| Energia potencial gravitacional | $E_p = mgh$, perto do chão; o zero é escolha |
| Energia mecânica | $E_m = E_c + E_p$, constante se só o peso faz trabalho |
| Atrito | tira energia mecânica, que vira energia térmica |
| Freada | $d = \frac{mv_0^2}{2f}$: o dobro da velocidade, o quádruplo da distância |
| Potência | $P_{\text{ot}} = \frac{W}{\Delta t}$; $1\ \text{W} = 1\ \text{J/s}$ |
| Rendimento | energia útil sobre energia recebida |

## Exercícios

Use $g = 9{,}8\ \text{m/s}^2$ e despreze a resistência do ar.

1. Você puxa uma mala por $20\ \text{m}$ com uma força de $30\ \text{N}$ na direção do movimento, contra um atrito de $25\ \text{N}$. Qual o trabalho de cada força e o da resultante?

   ::: resposta
   O seu é $30 \cdot 20 = 600\ \text{J}$; o do atrito, $-25 \cdot 20 = -500\ \text{J}$. O da resultante é a soma, $100\ \text{J}$.
   :::

2. Qual a energia cinética de uma bola de $0{,}4\ \text{kg}$ a $25\ \text{m/s}$?

   ::: resposta
   $E_c = \frac{1}{2} \cdot 0{,}4 \cdot 25^2 = 125\ \text{J}$.
   :::

3. Um carrinho de $10\ \text{kg}$ parte do repouso e uma resultante de $20\ \text{N}$ age nele por $4\ \text{m}$. Com que velocidade ele fica?

   ::: resposta
   O trabalho é $20 \cdot 4 = 80\ \text{J}$, igual a $\frac{1}{2} \cdot 10 \cdot v^2$. Então $v^2 = 16$ e $v = 4\ \text{m/s}$.
   :::

4. Uma pedra é solta de uma ponte a $20\ \text{m}$ da água. Com que velocidade ela chega lá embaixo?

   ::: resposta
   $v = \sqrt{2gh} = \sqrt{2 \cdot 9{,}8 \cdot 20} = \sqrt{392} \approx 19{,}8\ \text{m/s}$.
   :::

5. Uma bola é jogada para cima a $14\ \text{m/s}$. Que altura ela sobe? E qual a velocidade quando está a $5\ \text{m}$ do ponto de partida?

   ::: resposta
   No alto, toda a energia é potencial: $gh = \frac{14^2}{2}$, então $h = \frac{196}{19{,}6} = 10\ \text{m}$. A $5\ \text{m}$, $\frac{v^2}{2} + 9{,}8 \cdot 5 = 98$, então $v^2 = 98$ e $v \approx 9{,}9\ \text{m/s}$, subindo ou descendo.
   :::

6. Um carro freando a $15\ \text{m/s}$ precisa de $18\ \text{m}$ para parar. Com o mesmo atrito, de quanto precisa a $25\ \text{m/s}$?

   ::: resposta
   A distância é proporcional a $v^2$: $18 \cdot \left(\frac{25}{15}\right)^2 = 18 \cdot \frac{25}{9} = 50\ \text{m}$.
   :::

7. Um elevador leva $400\ \text{kg}$ a uma altura de $12\ \text{m}$ em $16\ \text{s}$, com velocidade constante. Qual a potência útil? Se o motor tem rendimento de $80\%$, que potência ele consome?

   ::: resposta
   O trabalho útil é $mgh = 400 \cdot 9{,}8 \cdot 12 = 47\,040\ \text{J}$, e a potência, $\frac{47\,040}{16} = 2940\ \text{W}$. A consumida é $\frac{2940}{0{,}8} = 3675\ \text{W}$.
   :::

8. Um trenó de $30\ \text{kg}$ desce um morro de $5\ \text{m}$ de altura partindo do repouso e chega embaixo a $8\ \text{m/s}$. Quanta energia mecânica virou calor (e outras formas) no caminho?

   ::: resposta
   No alto, $E_m = mgh = 30 \cdot 9{,}8 \cdot 5 = 1470\ \text{J}$. Embaixo, $E_m = \frac{1}{2} \cdot 30 \cdot 8^2 = 960\ \text{J}$. A diferença, $510\ \text{J}$, se perdeu pelo atrito e pelo ar.
   :::

## Concluindo

A freada de $80\ \text{m}$ cabe numa frase: o carro mais rápido tem quatro vezes mais energia cinética, e o atrito tira a mesma quantidade em cada metro. A mesma contabilidade dá a velocidade da pedra que cai, do trenó e do escorregador, olhando só o começo e o fim.

Foi preciso juntar Leibniz, que viu o $v^2$, Coriolis, que deu nome ao trabalho e colocou o $\frac{1}{2}$, e Joule, que mostrou para onde a energia vai quando parece sumir. Descartes não saiu de mãos vazias: a quantidade de movimento dele, consertada com o sinal, é a que resolve batidas e explosões, e vai ganhar um artigo próprio na física, assim como a gravitação.

Até a próxima!

## Fontes

- [Stanford Encyclopedia of Philosophy, Leibniz's Philosophy of Physics](https://plato.stanford.edu/entries/leibniz-physics/): a quantidade de movimento de Descartes, o texto de Leibniz de 1686, o argumento dos dois tijolos e a *vis viva*.
- [Stanford Encyclopedia of Philosophy, Émilie du Châtelet](https://plato.stanford.edu/entries/emilie-du-chatelet/): os *Institutions de physique* (1740), a defesa da força viva e a disputa com Mairan.
- [Dictionary of Scientific Biography, Coriolis](https://mathshistory.st-andrews.ac.uk/DSB/Coriolis.pdf): o sentido técnico de *travail* e o $\frac{1}{2}$ na força viva.
- [MacTutor, Coriolis](https://mathshistory.st-andrews.ac.uk/Biographies/Coriolis/): o livro de 1829 sobre o cálculo do efeito das máquinas.
- [Joule, *On the Mechanical Equivalent of Heat* (1850)](https://www2.lawrence.edu/fast/STONEKIM/COURSES/Joule_1850.pdf): a roda de pás, os pesos e o resultado das $772$ libras.
- OpenStax, *University Physics*, vol. 1: [trabalho](https://openstax.org/books/university-physics-volume-1/pages/7-1-work), [teorema do trabalho e energia](https://openstax.org/books/university-physics-volume-1/pages/7-3-work-energy-theorem), [potência](https://openstax.org/books/university-physics-volume-1/pages/7-4-power), [energia potencial](https://openstax.org/books/university-physics-volume-1/pages/8-1-potential-energy-of-a-system) e [conservação](https://openstax.org/books/university-physics-volume-1/pages/8-3-conservation-of-energy).
- OpenStax, *College Physics* 2e: [forças não conservativas](https://openstax.org/books/college-physics-2e/pages/7-5-nonconservative-forces) (o atrito e a energia térmica) e [conservação da energia](https://openstax.org/books/college-physics-2e/pages/7-6-conservation-of-energy) (rendimento e os valores dos motores).
- [BIPM, *The International System of Units*](https://www.bipm.org/documents/20126/41483022/SI-Brochure-9-EN.pdf): o joule como $\text{N} \cdot \text{m}$ e o watt como $\text{J/s}$.
- H. Moysés Nussenzveig, *Curso de Física Básica*, vol. 1 (Mecânica), Blucher, caps. 6 (Trabalho e energia mecânica) e 7 (Conservação da energia no movimento geral): trabalho, energia mecânica e a conservação da energia.
