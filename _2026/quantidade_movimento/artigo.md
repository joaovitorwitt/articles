---
titulo: "Dois carros de frente ou um carro no muro: qual batida é pior? Quantidade de movimento e colisões"
slug: dois-carros-de-frente-ou-um-carro-no-muro-qual-batida-e-pior-quantidade-de-movimento-e-colisoes
descricao: "Quantidade de movimento, impulso e colisões: por que o airbag ajuda e por que bater de frente em outro carro não é pior do que bater num muro."
serie: fisica-basica
ordem: 6
tags: [física]
requisitos: [por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton, por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia, com-que-angulo-chutar-para-a-bola-ir-mais-longe-vetores-e-lancamento-obliquo]
data: "2027-01-18"
status: pronto
---

Dois carros iguais, cada um a $50\ \text{km/h}$, batem de frente. Em outra rua, um terceiro carro, igual aos dois e também a $50\ \text{km/h}$, bate num muro de concreto. Em qual das duas batidas quem está dentro se machuca mais?

A resposta que costuma vir primeiro é a da primeira batida. Afinal, os carros se aproximam a $100\ \text{km/h}$, e há dois carros para amassar, em vez de um. A resposta certa vem de uma grandeza que a segunda lei de Newton escondia desde o começo, e que ficou esperando um artigo só para ela: a **quantidade de movimento**.

Neste artigo vamos ver o que ela é, por que se conserva e como ela explica airbag, recuo de canhão e foguete. No fim, voltamos aos carros. Por enquanto, guarde o seu palpite.

![Os dois cenários da abertura: dois carros iguais de frente, e um carro contra o muro](imagens/batidas.svg)

## Uma grandeza com duas heranças

No [artigo sobre trabalho e energia](/articles/por-que-dobrar-a-velocidade-quadruplica-a-freada-trabalho-e-energia), Descartes defendia que o universo conserva uma quantidade de movimento: o tamanho do corpo vezes a rapidez dele. A ideia estava quase certa. Faltava o sinal, ou seja, a direção. Dois corpos iguais que se aproximam em sentidos opostos têm, somando as rapidezes, uma quantidade de movimento grande, e depois de parar um contra o outro não sobra nada. Com o sinal, uma quantidade cancela a outra, e a conta fecha.

O conserto veio na década de 1660. A Royal Society, de Londres, fez uma pergunta sobre como os corpos se comportam quando batem um no outro. Christiaan Huygens, que já tinha mostrado erros nas regras de choque de Descartes, mandou sua resposta em 1668. John Wallis e Christopher Wren também responderam.

Newton conta o resto nos *Principia*: os três "determinaram, cada um por conta própria" as regras do choque de corpos duros e as comunicaram à Royal Society "exatamente de acordo entre si". Wallis foi o primeiro a publicar, depois Wren e por último Huygens. Wren ainda confirmou a regra diante da Royal Society com um experimento de pêndulos.

E o próprio Newton? Na Definição II, ele chama de **quantidade de movimento** a medida do movimento que "vem da velocidade e da quantidade de matéria juntas". Quantidade de matéria é o que chamamos de massa. E a segunda lei dele, escrita no mesmo livro, diz que "a alteração do movimento é sempre proporcional à força motriz impressa". Lido junto com a Definição II, o "movimento" desse enunciado é a quantidade de movimento. O $\sum F = m \cdot a$ que usamos desde o [artigo das leis de Newton](/articles/por-que-o-martelo-e-a-pena-caem-juntos-as-leis-de-newton) é o caso particular em que a massa não muda, e é dele que vamos partir.

## Quantidade de movimento

A **quantidade de movimento** de um corpo de massa $m$ e velocidade $\vec{v}$ é o produto

$$\vec{p} = m \cdot \vec{v}$$

Em física também se diz **momento linear**, mas vamos ficar com o nome de Newton. A unidade é o $\text{kg} \cdot \text{m/s}$.

Repare no vetor: a quantidade de movimento aponta para onde o corpo vai, exatamente como a velocidade. Numa reta, basta o sinal. Como nos artigos de [cinemática](/articles/qual-cai-primeiro-o-martelo-ou-a-pena-cinematica-em-uma-dimensao) e de [vetores](/articles/com-que-angulo-chutar-para-a-bola-ir-mais-longe-vetores-e-lancamento-obliquo), escolhemos um sentido positivo, e quem vai no sentido contrário tem $p$ negativo. Daqui em diante, numa reta, $p$ e $v$ são o valor com sinal.

Um carro de $1000\ \text{kg}$ a $20\ \text{m/s}$ ($72\ \text{km/h}$) tem $p = 1000 \cdot 20 = 20\,000\ \text{kg} \cdot \text{m/s}$. Um caminhão de $10\,000\ \text{kg}$ a $2\ \text{m/s}$, que anda a passo de gente, tem exatamente o mesmo $p$.

Para parar os dois é preciso o mesmo impulso, $20\,000\ \text{N} \cdot \text{s}$, como veremos já já. A energia cinética deles, porém, é bem diferente. A do carro é $\frac{1}{2} \cdot 1000 \cdot 20^2 = 200\,000\ \text{J}$, e a do caminhão é $\frac{1}{2} \cdot 10\,000 \cdot 2^2 = 20\,000\ \text{J}$, dez vezes menos. A energia cinética é um escalar e nunca é negativa. A quantidade de movimento é um vetor. São duas medidas diferentes do movimento, e vamos precisar das duas.

## A segunda lei na forma original

Partimos de $\sum F = m \cdot a$. A aceleração é a variação da velocidade dividida pelo tempo, $a = \frac{\Delta v}{\Delta t}$. Com a massa constante, $m \cdot \Delta v = \Delta(m \cdot v)$, e então

$$\sum F = \frac{m \cdot \Delta v}{\Delta t} = \frac{\Delta p}{\Delta t}$$

Em palavras: **a força resultante é a rapidez com que a quantidade de movimento muda.** Com a massa constante, é a mesma lei de antes. Mas esta forma vale também quando a massa muda (um foguete que vai queimando combustível), e $\sum F = m \cdot a$ não vale, desde que se escolha direito o sistema (o foguete e o gás que ele joga fora, por exemplo). Quando a força varia durante o intervalo, $\sum F$ aqui é o valor médio dela.

Multiplicando os dois lados por $\Delta t$:

$$\sum F \cdot \Delta t = \Delta p$$

O lado esquerdo ganha nome próprio. O **impulso** de uma força é o produto dela pelo tempo em que ela age, $J = F \cdot \Delta t$, e a equação diz que **o impulso da resultante é igual à variação da quantidade de movimento**:

$$J = \Delta p$$

A unidade do impulso é o $\text{N} \cdot \text{s}$, que é igual a $\text{kg} \cdot \text{m/s}$, porque $1\ \text{N} = 1\ \text{kg} \cdot \text{m/s}^2$.

Para variar uma quantidade de movimento você pode empurrar forte por pouco tempo ou empurrar de leve por muito tempo. O resultado é o mesmo, desde que o produto $F \cdot \Delta t$ seja o mesmo. É isso que explica o airbag.

## Por que o airbag ajuda

Um motorista de $80\ \text{kg}$ vai a $72\ \text{km/h}$, ou seja, $20\ \text{m/s}$, e precisa parar. A quantidade de movimento dele vai de $80 \cdot 20 = 1600\ \text{kg} \cdot \text{m/s}$ para zero. Então $\Delta p = -1600\ \text{kg} \cdot \text{m/s}$, aconteça o que acontecer. O que o airbag muda é o $\Delta t$.

Vamos supor, como valor de exemplo, que ele pare contra o volante em $0{,}05\ \text{s}$. A força média sobre ele é

$$F = \frac{\Delta p}{\Delta t} = \frac{-1600}{0{,}05} = -32\,000\ \text{N}$$

O sinal negativo diz que a força aponta contra o movimento. O peso dele é $80 \cdot 9{,}8 = 784\ \text{N}$, então são mais de 40 vezes o peso. Com o airbag e o cinto, que o fazem parar em $0{,}5\ \text{s}$, a força cai para $3200\ \text{N}$, uns 4 pesos. O livro de física da OpenStax faz uma conta parecida: $27\ \text{m/s}$, com a parada em cerca de $2{,}5\ \text{s}$ com airbag e cinto e em cerca de $0{,}20\ \text{s}$ sem eles.

O mesmo vale para quem dobra os joelhos ao cair de um degrau, para o goleiro que recolhe a bola com as mãos indo para trás e para o jogador de beisebol que recua a luva na hora da pegada. Em todos, a quantidade de movimento que precisa ser tirada é a mesma, e o corpo troca uma força grande e curta por uma força pequena e longa.

## A quantidade de movimento se conserva

Agora o resultado principal. Dois corpos, de massas $m_1$ e $m_2$, interagem entre si: batem, se empurram, se puxam. Sobre cada um age a força do outro, e mais nenhuma força de fora (ou, pelo menos, nenhuma que importe durante o intervalo).

Pela terceira lei, a força que o corpo 2 faz no corpo 1 é igual e oposta à que o 1 faz no 2, $F_{21} = -F_{12}$. Elas agem durante o mesmo intervalo $\Delta t$ (se variarem, valem os valores médios, que também são opostos), então os impulsos também são opostos:

$$F_{21} \cdot \Delta t = -F_{12} \cdot \Delta t \quad \Rightarrow \quad \Delta p_1 = -\Delta p_2$$

O que um ganha, o outro perde. E então a soma não muda:

$$\Delta p_1 + \Delta p_2 = 0 \quad \Rightarrow \quad p_1 + p_2 = \text{constante}$$

Esse é o enunciado da **conservação da quantidade de movimento**: num sistema **fechado**, sem forças externas, a quantidade de movimento total não muda. Newton já dizia isso no Corolário III dos *Principia*: a soma dos movimentos para um lado, menos a dos movimentos para o lado oposto, "não sofre mudança pela ação dos corpos entre si". Junto com a conservação da energia, é um dos fundamentos sobre os quais toda a física se apoia, nas palavras do livro da OpenStax.

Duas observações. Primeira: a prova usou a terceira lei, que vale em corpos **diferentes**, como vimos no artigo das leis de Newton. Por isso o sistema é o par de corpos, e não cada um deles. Segunda: sem forças de fora quer dizer que o atrito do chão, por exemplo, não pode ser grande perto das forças da batida. Numa colisão, as forças entre os corpos são enormes e duram pouco, então por um instante o resto é desprezável.

## Colisões

Toda colisão conserva a quantidade de movimento. A energia cinética é outra história, e é por ela que as colisões se classificam.

- Na colisão **elástica**, a energia cinética total é a mesma antes e depois. Bolas de sinuca chegam perto disso.
- Na colisão **inelástica**, o sistema perde energia cinética, que vira deformação, calor e barulho (a energia térmica do artigo de trabalho e energia). A batida de carros é assim.
- A **perfeitamente inelástica** é a inelástica em que os corpos ficam grudados depois da batida. É onde a perda de energia cinética é a maior possível.

Vamos fazer as contas em uma reta, com um sentido positivo escolhido.

![Antes e depois das duas colisões: os corpos que grudam e os que quicam](imagens/colisoes.svg)

### Quando grudam

Se os dois corpos saem juntos, com a mesma velocidade $v$, a conservação diz que

$$m_1 \cdot v_1 + m_2 \cdot v_2 = (m_1 + m_2) \cdot v \quad \Rightarrow \quad v = \frac{m_1 \cdot v_1 + m_2 \cdot v_2}{m_1 + m_2}$$

Um carro de $1000\ \text{kg}$ a $20\ \text{m/s}$ bate em outro de $1000\ \text{kg}$ parado, e os dois saem grudados:

$$v = \frac{1000 \cdot 20 + 1000 \cdot 0}{2000} = 10\ \text{m/s}$$

A energia cinética era $\frac{1}{2} \cdot 1000 \cdot 20^2 = 200\,000\ \text{J}$ e passou a $\frac{1}{2} \cdot 2000 \cdot 10^2 = 100\,000\ \text{J}$. Metade foi embora, e a quantidade de movimento, nem um pouco: $20\,000$ antes, $2000 \cdot 10 = 20\,000$ depois.

### Quando quicam

Na colisão elástica valem as duas conservações, e dá para chegar a um resultado bonito. Chamando de $u_1$ e $u_2$ as velocidades **depois** da batida:

$$m_1 \cdot v_1 + m_2 \cdot v_2 = m_1 \cdot u_1 + m_2 \cdot u_2$$

$$\tfrac{1}{2} m_1 v_1^2 + \tfrac{1}{2} m_2 v_2^2 = \tfrac{1}{2} m_1 u_1^2 + \tfrac{1}{2} m_2 u_2^2$$

Se preferir, pule a dedução e vá direto ao resultado em negrito. Passando o que é do corpo 1 para um lado e o do corpo 2 para o outro, e cortando o $\frac{1}{2}$ da segunda equação:

$$m_1 (v_1 - u_1) = m_2 (u_2 - v_2) \qquad m_1 (v_1^2 - u_1^2) = m_2 (u_2^2 - v_2^2)$$

Na segunda, usamos $a^2 - b^2 = (a - b)(a + b)$. Dividindo a segunda pela primeira, os fatores iguais $m_1 (v_1 - u_1)$ e $m_2 (u_2 - v_2)$ se cancelam (supondo que houve batida, ou seja, que $u_1 \neq v_1$):

$$v_1 + u_1 = u_2 + v_2 \quad \Rightarrow \quad v_1 - v_2 = u_2 - u_1$$

Isto é: **numa colisão elástica, os corpos se afastam com a mesma rapidez com que se aproximavam.** É a definição que o livro da OpenStax usa para a colisão elástica.

Agora o caso em que o corpo 2 está parado, $v_2 = 0$. Da relação acima, $u_1 = u_2 - v_1$. Colocando na conservação da quantidade de movimento, $m_1 v_1 = m_1 (u_2 - v_1) + m_2 u_2$, e então

$$u_2 = \frac{2 m_1}{m_1 + m_2} \cdot v_1 \qquad u_1 = \frac{m_1 - m_2}{m_1 + m_2} \cdot v_1$$

Três casos mostram o que essas fórmulas dizem:

- **Massas iguais** ($m_1 = m_2$): $u_1 = 0$ e $u_2 = v_1$. O corpo que chegou para e o outro sai com a velocidade dele. É o que se vê, quase, quando uma bola de sinuca bate de frente em outra, sem efeito.
- **O corpo que bate é muito mais pesado** ($m_1 \gg m_2$): $u_1 \approx v_1$ e $u_2 \approx 2 v_1$. O pesado quase nem nota, e o leve sai com o dobro da rapidez.
- **O corpo que bate é muito mais leve** ($m_1 \ll m_2$): $u_1 \approx -v_1$ e $u_2 \approx 0$. O leve volta com a mesma rapidez com que veio, e o pesado quase não se mexe. Uma bola que quica na parede, aproximadamente.

Guarde o último caso: o corpo pesado quase não se mexe, e é assim que o muro vai aparecer na abertura.

## Voltando aos carros

Hora de responder à pergunta do começo. Vamos supor carros iguais, de $1000\ \text{kg}$, a $50\ \text{km/h}$, que são cerca de $13{,}9\ \text{m/s}$. Duas idealizações: os dois carros se deformam do mesmo jeito, e o muro não se mexe nem se deforma.

**Dois carros de frente.** Escolha o sentido do primeiro como positivo. O primeiro tem $p = +13\,900$, o segundo tem $p = -13\,900$, e o total é zero. Depois da batida, a quantidade de movimento total continua zero. Se os carros ficam amassados um no outro, ficam parados. Cada um passou de $13{,}9\ \text{m/s}$ para zero.

**Um carro no muro.** O carro passa de $13{,}9\ \text{m/s}$ para zero. É a mesma variação de velocidade, na mesma massa, e portanto o mesmo $\Delta p$ e o mesmo impulso. Se o carro se amassa do mesmo jeito nos dois casos, a parada dura o mesmo tempo, e a força média sobre quem está dentro é a mesma.

Há também um argumento de simetria. Na batida de frente, o ponto onde os carros se encontram não se mexe, porque os dois chegam com quantidades de movimento opostas e iguais. É como se houvesse um muro ali, e cada carro batesse nele. As duas batidas são, para quem está dentro, equivalentes.

E a energia? Na batida de frente, os dois carros perdem a energia cinética toda, o dobro da energia de um carro só. Mas essa energia se divide entre dois carros amassados, então cada um fica com a mesma parte que ficaria no muro.

E para onde foi o movimento, que a pergunta da abertura cobrava? Na batida dos dois carros, não foi para lugar nenhum: eram quantidades opostas, que somavam zero e continuam somando zero. No muro, ele foi para a Terra. O muro está preso ao chão, que está preso ao planeta todo, e o planeta ganha a quantidade de movimento que o carro perdeu.

Como a massa da Terra é imensa, a velocidade que ela ganha é tão pequena que não faz diferença nenhuma. É o caso do corpo leve batendo no pesado, da seção anterior, só que o carro não quica: fica parado. A energia, nos dois casos, virou deformação do metal, calor e barulho.

Para fechar a comparação: se um carro a $50\ \text{km/h}$ bate num carro **parado**, de mesma massa, e os dois saem grudados, a conta de antes mostra que a velocidade final é $25\ \text{km/h}$. Cada carro tem uma variação de velocidade de $25\ \text{km/h}$, metade da dos casos anteriores. O que pesa não é a velocidade de aproximação de $100\ \text{km/h}$, e sim a **variação da velocidade de cada carro**.

A comparação tem um limite: carros reais têm massas diferentes. Se os dois carros da batida de frente não têm a mesma massa, o mais leve sofre a maior variação de velocidade, como o exercício 6 vai mostrar.

## Recuo: o canhão e o foguete

A conservação serve para o caminho inverso, em que algo parado se parte em pedaços. Antes, a quantidade de movimento total é zero. Depois, a soma dos pedaços também precisa dar zero.

Um canhão sobre rodas, de $1000\ \text{kg}$, dispara uma bala de $10\ \text{kg}$ a $100\ \text{m/s}$. A bala sai com $p = +1000\ \text{kg} \cdot \text{m/s}$, então o canhão sai com $-1000$, ou seja, $v = -1\ \text{m/s}$: ele recua. O curioso é a energia. A bala fica com $\frac{1}{2} \cdot 10 \cdot 100^2 = 50\,000\ \text{J}$, e o canhão, com $\frac{1}{2} \cdot 1000 \cdot 1^2 = 500\ \text{J}$. A quantidade de movimento se divide em partes iguais, e a energia, não: o corpo leve leva quase tudo.

O foguete é o mesmo problema. O foguete e o combustível que ele vai queimar formam um sistema, que começa parado. Quando os gases saem para trás, o foguete vai para a frente, porque a soma precisa continuar zero. Nada disso exige ar nem chão para empurrar, e por isso o foguete funciona no espaço. Se um foguete de $1000\ \text{kg}$ expulsa de uma vez $10\ \text{kg}$ de gás a $2000\ \text{m/s}$ para trás, o que sobra, com $990\ \text{kg}$, ganha

$$v = \frac{10 \cdot 2000}{990} \approx 20{,}2\ \text{m/s}$$

Um foguete de verdade expulsa o gás aos poucos, e a massa vai diminuindo ao longo do tempo. É aí que a forma $\sum F = \frac{\Delta p}{\Delta t}$ é necessária, e a conta fica mais longa. Mas o princípio é este, e é mecânica de Newton do começo ao fim.

## E em duas dimensões?

Quando os corpos não andam numa reta, a conservação continua valendo, e a quantidade de movimento é um vetor. Isso quer dizer que ela se conserva **em cada componente**, do mesmo modo que a segunda lei vale em cada eixo no artigo de vetores.

Um carro de $1000\ \text{kg}$ vai para o leste a $20\ \text{m/s}$ e um de $2000\ \text{kg}$ vai para o norte a $10\ \text{m/s}$. Os dois se encontram num cruzamento e saem grudados. Em cada eixo:

- leste: $1000 \cdot 20 + 2000 \cdot 0 = 3000 \cdot v_x$, então $v_x \approx 6{,}67\ \text{m/s}$;
- norte: $1000 \cdot 0 + 2000 \cdot 10 = 3000 \cdot v_y$, então $v_y \approx 6{,}67\ \text{m/s}$.

A rapidez é $\sqrt{6{,}67^2 + 6{,}67^2} \approx 9{,}4\ \text{m/s}$, e a direção é de $45°$ entre o leste e o norte, porque $v_x = v_y$. O motivo é que os dois carros trouxeram a mesma quantidade de movimento, $20\,000\ \text{kg} \cdot \text{m/s}$, uma para cada eixo.

> **Para programadores: a conservação como teste.** Uma função que calcula colisões se confere sozinha: a quantidade de movimento tem que ser a mesma antes e depois, e na elástica a energia também.
>
> ```python
> >>> def elastica(m1, v1, m2, v2):
> ...     soma = m1 + m2
> ...     u1 = ((m1 - m2) * v1 + 2 * m2 * v2) / soma
> ...     u2 = ((m2 - m1) * v2 + 2 * m1 * v1) / soma
> ...     return u1, u2
> >>> m1, v1, m2, v2 = 3, 4, 1, -2
> >>> u1, u2 = elastica(m1, v1, m2, v2)
> >>> u1, u2
> (1.0, 7.0)
> >>> m1 * v1 + m2 * v2, m1 * u1 + m2 * u2
> (10, 10.0)
> >>> m1 * v1**2 / 2 + m2 * v2**2 / 2, m1 * u1**2 / 2 + m2 * u2**2 / 2
> (26.0, 26.0)
> >>> v1 - v2, u2 - u1
> (6, 6.0)
> ```
>
> O mesmo raciocínio da dedução, sem supor $v_2 = 0$, leva às fórmulas do código, que servem também para corpos que vêm um contra o outro (velocidades de sinais opostos). A última linha confere a regra de que a rapidez de afastamento é igual à de aproximação.

## Resumo

| Ideia | Em uma linha |
|---|---|
| Quantidade de movimento | $\vec{p} = m \cdot \vec{v}$, vetor, em $\text{kg} \cdot \text{m/s}$ |
| Segunda lei | $\sum F = \frac{\Delta p}{\Delta t}$, vale também com a massa variando |
| Impulso | $J = F \cdot \Delta t = \Delta p$, em $\text{N} \cdot \text{s}$ |
| Airbag | mesmo $\Delta p$, mais $\Delta t$, menos força |
| Conservação | num sistema fechado, $p_1 + p_2$ não muda (terceira lei) |
| Perfeitamente inelástica | grudam, $v = \frac{m_1 v_1 + m_2 v_2}{m_1 + m_2}$, perda máxima de energia cinética |
| Elástica | conserva $p$ e a energia cinética; afastamento com a rapidez da aproximação |
| Recuo | de um sistema parado, os pedaços somam $p = 0$ |
| Duas dimensões | conserva em cada componente |

## Exercícios

1. Um carro de $1200\ \text{kg}$ anda a $72\ \text{km/h}$. Qual é a quantidade de movimento dele? Com que rapidez uma pessoa de $60\ \text{kg}$ precisaria correr para ter a mesma?

   ::: resposta
   $72\ \text{km/h} = 20\ \text{m/s}$, então $p = 1200 \cdot 20 = 24\,000\ \text{kg} \cdot \text{m/s}$. Para a pessoa, $v = \frac{24\,000}{60} = 400\ \text{m/s}$. Ninguém corre assim.
   :::

2. Uma bola de tênis de $0{,}060\ \text{kg}$ chega à raquete a $40\ \text{m/s}$ e volta, na direção contrária, a $30\ \text{m/s}$. O contato dura $0{,}005\ \text{s}$. Qual é o impulso e qual é a força média?

   ::: resposta
   Escolha como positivo o sentido da volta: $p_{\text{antes}} = 0{,}060 \cdot (-40) = -2{,}4$ e $p_{\text{depois}} = 0{,}060 \cdot 30 = 1{,}8$. O impulso é $J = \Delta p = 1{,}8 - (-2{,}4) = 4{,}2\ \text{N} \cdot \text{s}$. A força média é $F = \frac{4{,}2}{0{,}005} = 840\ \text{N}$.
   :::

3. Um canhão de $800\ \text{kg}$ sobre rodas dispara uma bala de $8\ \text{kg}$ a $200\ \text{m/s}$. Com que velocidade ele recua? Qual é a energia cinética de cada um?

   ::: resposta
   A bala tem $p = 8 \cdot 200 = 1600$, então o canhão tem $-1600$ e $v = \frac{-1600}{800} = -2\ \text{m/s}$. Energias: bala, $\frac{1}{2} \cdot 8 \cdot 200^2 = 160\,000\ \text{J}$; canhão, $\frac{1}{2} \cdot 800 \cdot 2^2 = 1600\ \text{J}$.
   :::

4. Um vagão de $20\,000\ \text{kg}$ a $3\ \text{m/s}$ bate num vagão parado de $10\,000\ \text{kg}$, e os dois engatam. Qual é a velocidade depois? Quanta energia cinética se perdeu?

   ::: resposta
   $v = \frac{20\,000 \cdot 3}{30\,000} = 2\ \text{m/s}$. Antes: $\frac{1}{2} \cdot 20\,000 \cdot 3^2 = 90\,000\ \text{J}$. Depois: $\frac{1}{2} \cdot 30\,000 \cdot 2^2 = 60\,000\ \text{J}$. Perderam-se $30\,000\ \text{J}$, um terço.
   :::

5. Uma bola de $2\ \text{kg}$ a $6\ \text{m/s}$ bate, de frente e elasticamente, numa bola de $1\ \text{kg}$ parada. Qual é a velocidade de cada uma depois? Confira que a quantidade de movimento e a energia cinética se conservam.

   ::: resposta
   $u_1 = \frac{2 - 1}{2 + 1} \cdot 6 = 2\ \text{m/s}$ e $u_2 = \frac{2 \cdot 2}{3} \cdot 6 = 8\ \text{m/s}$. Quantidade de movimento: $2 \cdot 6 = 12$ antes e $2 \cdot 2 + 1 \cdot 8 = 12$ depois. Energia: $\frac{1}{2} \cdot 2 \cdot 6^2 = 36\ \text{J}$ antes e $\frac{1}{2} \cdot 2 \cdot 2^2 + \frac{1}{2} \cdot 1 \cdot 8^2 = 4 + 32 = 36\ \text{J}$ depois. A rapidez de afastamento, $8 - 2 = 6$, é a de aproximação.
   :::

6. Um carro de $1000\ \text{kg}$ vai para o leste a $20\ \text{m/s}$ e bate de frente num de $1500\ \text{kg}$ que vai para o oeste a $20\ \text{m/s}$. Eles saem grudados. Qual é a velocidade depois e qual dos dois sofre a maior variação de velocidade?

   ::: resposta
   Com o leste positivo, $v = \frac{1000 \cdot 20 + 1500 \cdot (-20)}{2500} = \frac{-10\,000}{2500} = -4\ \text{m/s}$: os dois seguem para o oeste a $4\ \text{m/s}$. O carro leve passa de $+20$ para $-4$, uma variação de $24\ \text{m/s}$; o pesado passa de $-20$ para $-4$, uma variação de $16\ \text{m/s}$. O mais leve sofre a maior variação, e o impulso sobre os dois é o mesmo: $1000 \cdot 24 = 1500 \cdot 16 = 24\,000\ \text{N} \cdot \text{s}$.
   :::

## Concluindo

Começamos com duas batidas e um palpite. Agora dá para ver que o que decide uma batida não é a velocidade com que os carros se aproximam, e sim o quanto a velocidade de cada carro muda, e em quanto tempo. É a quantidade de movimento, junto com o impulso, que conta isso. A energia conta outra coisa: quanto estrago a batida tem para distribuir.

No século XVII, Descartes viu a quantidade de movimento sem o sinal, Huygens, Wallis e Wren acertaram as regras do choque, e Newton a pôs na definição e na segunda lei, ainda em palavras. Vale lembrar que ela se conserva por causa da terceira lei, que torna os impulsos opostos.

A forma $\frac{\Delta p}{\Delta t}$ é uma taxa de variação, e a matemática que trata delas é a derivada. No próximo artigo, sobre as regras de derivação, vamos calcular taxas assim sem contas longas. A física volta mais adiante, com o movimento circular e a gravitação.

Até a próxima!

## Fontes

- [OpenStax, *University Physics* vol. 1, 9.1 Linear Momentum](https://openstax.org/books/university-physics-volume-1/pages/9-1-linear-momentum): a definição $\vec{p} = m\vec{v}$, o caráter vetorial e a origem do nome.
- [OpenStax, 9.2 Impulse and Collisions](https://openstax.org/books/university-physics-volume-1/pages/9-2-impulse-and-collisions): o impulso, o teorema $J = \Delta p$, a força na forma $\frac{\Delta p}{\Delta t}$ com massa variável e o exemplo do airbag.
- [OpenStax, 9.3 Conservation of Linear Momentum](https://openstax.org/books/university-physics-volume-1/pages/9-3-conservation-of-linear-momentum): a conservação a partir da terceira lei e o sistema fechado.
- [OpenStax, 9.4 Types of Collisions](https://openstax.org/books/university-physics-volume-1/pages/9-4-types-of-collisions): colisões elásticas, inelásticas e perfeitamente inelásticas, e as explosões.
- [Newton, *Definitions* (Principia, tradução de Motte)](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Definitions): a Definição II, da quantidade de movimento.
- [Newton, *Axioms, or Laws of Motion*](https://en.wikisource.org/wiki/The_Mathematical_Principles_of_Natural_Philosophy_(1846)/Axioms,_or_Laws_of_Motion): a segunda lei em termos de movimento, o Corolário III e o relato sobre Wallis, Wren e Huygens.
- [MacTutor, Huygens](https://mathshistory.st-andrews.ac.uk/Biographies/Huygens/): a memória sobre o choque, de 1668, e o erro das regras de Descartes.
