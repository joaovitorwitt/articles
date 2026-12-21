---
titulo: "Como medir uma pirâmide sem subir nela? Pitágoras e trigonometria"
slug: como-medir-uma-piramide-sem-subir-nela-pitagoras-e-trigonometria
descricao: "Da sombra de uma vara ao seno, cosseno e tangente: semelhança de triângulos, o teorema de Pitágoras provado e os ângulos de 30, 45 e 60 graus."
serie: matematica-basica
ordem: 9
tags: [matemática]
requisitos: [por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem, por-que-chutar-errado-da-a-resposta-certa-equacoes-e-inequacoes-do-1-grau, o-que-o-taximetro-calcula-funcoes-e-graficos, quando-a-bola-volta-ao-chao-equacao-do-2-grau]
data: "2026-12-19"
status: pronto
---

Como você mediria a altura de uma árvore? Subir com uma trena na mão é uma opção (não recomendo).

Há um jeito bem mais confortável, e ele é antigo. Conta-se que o grego Tales de Mileto, que viveu por volta de 600 a.C., mediu a altura das pirâmides do Egito sem encostar no topo delas. Numa das versões, contada por Plutarco, ele só fincou uma vara na ponta da sombra da pirâmide e comparou as duas sombras: a altura da pirâmide está para a altura da vara como a sombra de uma está para a sombra da outra.

Ninguém sabe ao certo se foi assim que aconteceu. Mas o método funciona, e neste artigo você vai entender por quê. No caminho, vamos provar o teorema de Pitágoras e conhecer três nomes que costumam assustar: **seno**, **cosseno** e **tangente**.

Então pegue papel e caneta, e vamos lá.

## Antes de tudo: ângulos e triângulos

Um **ângulo** é a abertura entre dois segmentos que saem do mesmo ponto. Medimos essa abertura em **graus**: uma volta completa tem $360°$, meia volta (uma linha reta) tem $180°$.

Um quarto de volta, $90°$, é o **ângulo reto**, o canto de uma folha de papel. Um ângulo menor que $90°$ é chamado de **agudo**. As letras gregas costumam dar nome aos ângulos, e vamos usar $\alpha$ (alfa), $\beta$ (beta) e $\theta$ (teta).

Todo triângulo tem três ângulos, e a soma deles é sempre $180°$. Euclides prova isso nos *Elementos* (livro I, proposição 32), e aqui vamos usar o resultado sem refazer a prova.

Um **triângulo retângulo** é o que tem um ângulo de $90°$. Os dois outros somam os $90°$ que faltam, então são agudos. O lado em frente ao ângulo reto é o maior dos três e se chama **hipotenusa**. Os outros dois são os **catetos**.

## Mesma forma, outro tamanho

Dois triângulos são **semelhantes** quando têm a mesma forma, podendo ter tamanhos diferentes. Na prática: os três ângulos de um são iguais aos três ângulos do outro.

E o que isso diz sobre os lados? Que eles crescem juntos, todos pelo mesmo fator. Se o triângulo grande tem um lado que é o triplo do lado correspondente do pequeno, os outros dois também são o triplo. **Lados correspondentes** são os que ficam em frente a ângulos iguais.

Em símbolos, para lados $a$, $b$, $c$ de um triângulo e $a'$, $b'$, $c'$ do outro (lê-se "a linha"), com um número $k > 0$:

$$a' = k \cdot a \qquad b' = k \cdot b \qquad c' = k \cdot c$$

Isso é um teorema, a proposição 4 do livro VI dos *Elementos*, e vamos aceitá-lo sem prova.

Há uma consequência que vai carregar o artigo inteiro. Divida um lado por outro do **mesmo** triângulo:

$$\frac{a'}{c'} = \frac{k \cdot a}{k \cdot c} = \frac{a}{c}$$

O fator $k$ se cancela, como em qualquer [fração simplificada](/articles/subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem). Ou seja, a razão entre dois lados não depende do tamanho do triângulo, só da forma.

### De volta à sombra

Os raios do Sol chegam praticamente paralelos. Então, no mesmo instante e no mesmo chão plano, eles fazem o mesmo ângulo $\theta$ com o chão na pirâmide e na vara. As duas estão em pé, formando $90°$ com o chão.

São dois triângulos retângulos com o mesmo ângulo $\theta$. O terceiro ângulo de cada um é $180° - 90° - \theta$, igual nos dois. Três ângulos iguais: os triângulos são semelhantes.

![Dois triângulos retângulos de mesma forma: um grande, formado por uma árvore, sua sombra e um raio de sol, e um pequeno, formado por uma vara, sua sombra e um raio de sol. O ângulo teta com o chão é o mesmo nos dois.](imagens/sombra.svg)

*O Sol desenha o mesmo ângulo na árvore e na vara.*

Vamos a um exemplo. Uma vara de $1{,}5\ \text{m}$ faz uma sombra de $2\ \text{m}$. No mesmo momento, a sombra de uma árvore mede $12\ \text{m}$. Como a razão entre altura e sombra é a mesma, chamando de $h$ a altura da árvore:

$$\frac{h}{12} = \frac{1{,}5}{2} \;\Rightarrow\; h = 12 \cdot 0{,}75 = 9$$

A árvore tem $9\ \text{m}$, e você não saiu do chão.

Repare no caso especial que aparece em outra versão da história de Tales: no instante em que a sombra da vara é do tamanho da própria vara, a sombra de qualquer coisa é do tamanho dela. Nem conta precisa.

(Numa pirâmide há um detalhe: a sombra tem que ser medida a partir do ponto do chão que fica bem embaixo do topo, no meio da base, e não a partir da borda.)

## O teorema de Pitágoras

A semelhança compara triângulos diferentes. Agora vamos olhar para um triângulo retângulo só e perguntar: conhecendo os dois catetos, dá para saber a hipotenusa?

Dá, e a resposta é o teorema mais famoso da matemática escolar.

### Muito antes de Pitágoras

O nome homenageia Pitágoras de Samos (cerca de 570 a 490 a.C.), mas o resultado é bem mais velho que ele. Na Babilônia, entre 1900 e 1600 a.C., os escribas já o usavam para resolver problemas.

Uma tábua de argila dessa época, hoje chamada YBC 7289, mostra um quadrado com as diagonais e, escrita em base 60, uma aproximação de $\sqrt{2}$ que erra só a partir da sexta casa depois da vírgula. Outra, a Plimpton 322, traz colunas de números que muitos historiadores leem como trincas do tipo $3$, $4$, $5$ (em que $3^2 + 4^2 = 5^2$), embora essa leitura seja disputada.

O que Pitágoras pode ter feito, ele ou alguém do grupo que o seguia, é ter sido o primeiro a **provar** o teorema. "Pode", porque não sobrou nada escrito por ele.

### O enunciado e a prova

**Teorema.** Num triângulo retângulo com catetos $a$ e $b$ e hipotenusa $c$,

$$a^2 + b^2 = c^2$$

Em palavras: somando os quadrados dos catetos, sai o quadrado da hipotenusa.

**Prova.** Pegue quatro cópias do triângulo e arrume-as dentro de um quadrado de lado $a + b$, uma em cada canto, como na figura.

![Um quadrado de lado a mais b com quatro triângulos retângulos iguais nos cantos, de catetos a e b. As hipotenusas, de comprimento c, delimitam um quadrado inclinado no meio.](imagens/pitagoras.svg)

*Quatro triângulos nos cantos, um quadrado inclinado no meio.*

A figura do meio tem os quatro lados iguais a $c$. Para ser um quadrado, falta os ângulos serem retos. Chame de $\alpha$ e $\beta$ os ângulos agudos do triângulo, com $\alpha + \beta = 90°$. Em cada ponto da borda onde duas cópias se encostam, há três ângulos sobre uma linha reta: um $\alpha$, um $\beta$ e o ângulo da figura do meio. Então esse último é

$$180° - (\alpha + \beta) = 180° - 90° = 90°$$

É um quadrado de lado $c$, e a área dele é $c^2$. (A **área** de um quadrado é o lado vezes o lado, e a de um retângulo é a base vezes a altura. Um triângulo retângulo é meio retângulo, então a área dele é $\frac{a \cdot b}{2}$.)

Agora calculamos a área do quadrado grande de dois jeitos. Pelo lado dele, é $(a + b)^2$. Somando as peças, são quatro triângulos mais o quadrado do meio:

$$(a + b)^2 = 4 \cdot \frac{a \cdot b}{2} + c^2$$

O lado esquerdo é um [produto notável](/articles/quando-a-bola-volta-ao-chao-equacao-do-2-grau), $a^2 + 2ab + b^2$. O primeiro termo do lado direito é $2ab$. Então

$$a^2 + 2ab + b^2 = 2ab + c^2$$

Subtraindo $2ab$ dos dois lados, sobra $a^2 + b^2 = c^2$. $\blacksquare$

Euclides prova o mesmo teorema na proposição 47 do livro I, também com áreas, mas com outra figura: ele constrói um quadrado sobre cada lado do triângulo.

E vale a volta. Se os lados de um triângulo satisfazem $a^2 + b^2 = c^2$, então ele é retângulo. É a proposição seguinte dos *Elementos*, a 48, que fica aqui sem prova.

### Usando o teorema

Uma escada de $5\ \text{m}$ está encostada numa parede, com o pé a $3\ \text{m}$ dela. A que altura ela chega? A escada é a hipotenusa, e a altura $h$ é um cateto:

$$3^2 + h^2 = 5^2 \;\Rightarrow\; h^2 = 25 - 9 = 16 \;\Rightarrow\; h = 4$$

A equação $h^2 = 16$ também admite $-4$, mas um comprimento não é negativo. Ficamos com $h = \sqrt{16} = 4\ \text{m}$, a [raiz quadrada](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes) de sempre.

Cuidado com um erro tentador: $c = \sqrt{a^2 + b^2}$ **não** é o mesmo que $a + b$. Na escada, andar pelos catetos daria $3 + 4 = 7\ \text{m}$, e a hipotenusa mede $5\ \text{m}$. O atalho é sempre mais curto.

## Seno, cosseno e tangente

Na sombra, o que ligava a árvore à vara era a razão entre altura e sombra, a mesma para as duas porque o ângulo era o mesmo. Vale a pena dar nome a razões assim.

Escolha um dos ângulos agudos de um triângulo retângulo e chame de $\theta$. Os catetos ganham nomes conforme a posição em relação a ele: o **cateto oposto** fica em frente a $\theta$, e o **cateto adjacente** é o que forma o ângulo junto com a hipotenusa.

![Um triângulo retângulo com o ângulo teta na esquerda. O lado de baixo é o cateto adjacente, o lado vertical é o cateto oposto e o lado inclinado é a hipotenusa.](imagens/razoes.svg)

*Os nomes dos catetos dependem do ângulo que você escolheu.*

Com os três lados, definimos o **seno**, o **cosseno** e a **tangente** de $\theta$:

$$\text{sen}\,\theta = \frac{\text{cateto oposto}}{\text{hipotenusa}} \qquad \cos\theta = \frac{\text{cateto adjacente}}{\text{hipotenusa}} \qquad \text{tg}\,\theta = \frac{\text{cateto oposto}}{\text{cateto adjacente}}$$

No triângulo $3$, $4$, $5$, com $\theta$ em frente ao lado $3$:

$$\text{sen}\,\theta = \frac{3}{5} = 0{,}6 \qquad \cos\theta = \frac{4}{5} = 0{,}8 \qquad \text{tg}\,\theta = \frac{3}{4} = 0{,}75$$

Se você trocar de ângulo, os catetos trocam de papel: para o outro ângulo agudo, o seno é $\frac{4}{5}$ e o cosseno é $\frac{3}{5}$.

Isso não é coincidência. O outro ângulo mede $90° - \theta$ (dois ângulos que somam $90°$ são chamados de **complementares**), e o cateto adjacente a $\theta$ é o oposto a ele. Então

$$\cos\theta = \text{sen}\,(90° - \theta)$$

O cosseno de um ângulo é o seno do que falta para chegar a $90°$.

### Por que são funções

Um triângulo pequeno e um enorme, ambos com um ângulo de $35°$, são semelhantes. Logo, as razões entre os lados são iguais nos dois. O seno de $35°$ é um número só, que não depende do triângulo que você desenhou.

É exatamente a promessa de uma [função](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos): cada entrada com uma única resposta. A entrada é o ângulo, entre $0°$ e $90°$, sem incluir as pontas, e a saída é a razão.

Como a hipotenusa é o maior lado, o seno e o cosseno de um ângulo agudo ficam sempre entre $0$ e $1$. A tangente não tem esse teto: quando o cateto oposto é maior que o adjacente, ela passa de $1$.

### De onde vêm esses nomes

Os primeiros a fazer tabelas desse tipo foram os astrônomos. O grego Hiparco, por volta de 140 a.C., tabelava **cordas**: o comprimento do segmento que liga dois pontos de um círculo, para cada ângulo de abertura. Ptolomeu fez o mesmo mais tarde.

Por volta do ano 500, o indiano Aryabhata passou a tabelar a **meia corda**, que é essencialmente o nosso seno. A palavra que ele usava era *jya*.

A palavra depois fez uma viagem curiosa. Os árabes a escreveram como *jiba*, um som sem significado na língua deles, que com o tempo virou *jaib*, que quer dizer "dobra". Os tradutores europeus passaram isso para o latim como *sinus*, que também é dobra. Daí vem "seno": o nome é, no fundo, um mal-entendido que deu certo.

### A relação que une seno e cosseno

**Teorema.** Para todo ângulo agudo $\theta$,

$$\text{sen}^2\theta + \cos^2\theta = 1$$

A escrita $\text{sen}^2\theta$ é uma abreviação de $(\text{sen}\,\theta)^2$: eleva-se ao quadrado o seno, e não o ângulo.

**Prova.** Chame de $a$ o cateto oposto, de $b$ o adjacente e de $c$ a hipotenusa. Então

$$\text{sen}^2\theta + \cos^2\theta = \frac{a^2}{c^2} + \frac{b^2}{c^2} = \frac{a^2 + b^2}{c^2} = \frac{c^2}{c^2} = 1$$

No penúltimo passo entrou Pitágoras. $\blacksquare$

No exemplo: $0{,}6^2 + 0{,}8^2 = 0{,}36 + 0{,}64 = 1$.

Isso quer dizer que conhecer um dos dois já dá o outro. Se $\text{sen}\,\theta = \frac{5}{13}$, então $\cos^2\theta = 1 - \frac{25}{169} = \frac{144}{169}$, e $\cos\theta = \frac{12}{13}$ (o valor positivo, porque é uma razão entre comprimentos).

A tangente também sai dos outros dois. Dividindo o seno pelo cosseno, a hipotenusa se cancela:

$$\frac{\text{sen}\,\theta}{\cos\theta} = \frac{a}{c} \cdot \frac{c}{b} = \frac{a}{b} = \text{tg}\,\theta$$

## Os ângulos de 30°, 45° e 60°

Para a maioria dos ângulos, o seno é um número chato de calcular à mão. Três deles, porém, saem de figuras que você já conhece.

### 45°: meio quadrado

Corte um quadrado de lado $1$ pela diagonal. Sobra um triângulo retângulo com os dois catetos iguais a $1$. Num triângulo, lados iguais ficam em frente a ângulos iguais (*Elementos*, I.5), então os dois ângulos agudos são iguais. Como somam $90°$, cada um tem $45°$.

Por Pitágoras, a diagonal $d$ satisfaz $d^2 = 1^2 + 1^2 = 2$, então $d = \sqrt{2}$. É o número irracional do [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), e o mesmo que o escriba babilônio aproximou. Daí

$$\text{sen}\,45° = \cos 45° = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2} \qquad \text{tg}\,45° = 1$$

A segunda forma do seno vem de multiplicar em cima e embaixo por $\sqrt{2}$, a racionalização.

A tangente igual a $1$ é o caso especial de Tales: quando o Sol está a $45°$, a sombra é do tamanho do objeto.

### 30° e 60°: meio triângulo equilátero

Um triângulo **equilátero** tem os três lados iguais, e por isso os três ângulos iguais: $60°$ cada. Desenhe um de lado $2$ e trace a **altura**, o segmento que desce de um vértice fazendo $90°$ com o lado de baixo.

Ela divide o triângulo em duas metades. Cada metade tem um ângulo de $60°$, um de $90°$ e, portanto, um de $30°$ no topo. As duas são semelhantes e têm a altura como lado correspondente, então o fator $k$ é $1$: elas são iguais. Logo a base se divide em dois pedaços de tamanho $1$.

![À esquerda, um quadrado de lado 1 cortado pela diagonal, que mede raiz de 2, formando ângulos de 45 graus. À direita, um triângulo equilátero de lado 2 cortado pela altura, que mede raiz de 3, formando ângulos de 30 e 60 graus.](imagens/notaveis.svg)

*Um quadrado e um triângulo equilátero guardam os três ângulos.*

A altura $h$ sai de Pitágoras: $1^2 + h^2 = 2^2$, então $h = \sqrt{3}$. Agora é só ler as razões na metade. Para $30°$, o cateto oposto é $1$ e o adjacente é $\sqrt{3}$. Para $60°$, eles trocam.

| $\theta$ | $30°$ | $45°$ | $60°$ |
|:---:|:---:|:---:|:---:|
| $\text{sen}\,\theta$ | $\frac{1}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{\sqrt{3}}{2}$ |
| $\cos\theta$ | $\frac{\sqrt{3}}{2}$ | $\frac{\sqrt{2}}{2}$ | $\frac{1}{2}$ |
| $\text{tg}\,\theta$ | $\frac{\sqrt{3}}{3}$ | $1$ | $\sqrt{3}$ |

(O $\frac{\sqrt{3}}{3}$ é o $\frac{1}{\sqrt{3}}$ racionalizado.)

Não precisa decorar a tabela. Se esquecer, desenhe o quadrado e o triângulo, e ela volta em um minuto.

## Medindo sem sombra

E se o dia estiver nublado? Aí a trigonometria substitui o Sol.

Fique a uma distância conhecida da base da árvore e meça o ângulo entre a horizontal e a sua linha de visão até o topo. Esse é o **ângulo de elevação**, e existem aplicativos de celular e instrumentos simples que o medem.

Suponha que você esteja a $20\ \text{m}$ da árvore, com os olhos a $1{,}6\ \text{m}$ do chão, e o ângulo seja $35°$. A altura acima dos seus olhos é o cateto oposto, e a distância é o adjacente. A razão que liga os dois é a tangente:

$$\text{tg}\,35° = \frac{x}{20} \;\Rightarrow\; x = 20 \cdot \text{tg}\,35°$$

Uma calculadora (em que o botão se chama $\tan$) dá $\text{tg}\,35° \approx 0{,}700$. Então $x \approx 14{,}0\ \text{m}$, e a árvore tem cerca de $14{,}0 + 1{,}6 = 15{,}6\ \text{m}$.

O roteiro é sempre esse: desenhe o triângulo, marque o que você sabe e o que quer saber, e escolha a razão que tem os dois.

> **Para programadores: cuidado com os graus**
>
> O módulo `math` do Python tem `sin`, `cos` e `tan`, mas eles não esperam graus. Esperam **radianos**, outra unidade de ângulo, em que meia volta vale $\pi$ (o número $3{,}14159\ldots$) em vez de $180$. Para converter, use `math.radians`:
>
> ```python
> >>> import math
> >>> math.sin(30)
> -0.9880316240928618
> >>> math.sin(math.radians(30))
> 0.49999999999999994
> >>> round(20 * math.tan(math.radians(35)), 1)
> 14.0
> ```
>
> A primeira chamada não dá erro, só responde à pergunta errada: o seno de $30$ radianos. A segunda deveria dar $0{,}5$ e erra na última casa, pelo motivo de sempre, o [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula). Para comparar, use `math.isclose` em vez de `==`.
>
> Para a hipotenusa existe `math.hypot`, que recebe os dois catetos:
>
> ```python
> >>> math.hypot(3, 4)
> 5.0
> ```
>
> É a conta da distância entre dois pontos numa tela: um cateto é a diferença das posições na horizontal, o outro na vertical. É o que um jogo pode fazer para saber se um tiro acertou o alvo.

## Resumo

| Ideia | O que diz |
|---|---|
| Soma dos ângulos | os três ângulos de um triângulo somam $180°$ |
| Semelhança | mesmos ângulos, lados multiplicados pelo mesmo fator |
| Consequência | a razão entre dois lados só depende da forma |
| Pitágoras | $a^2 + b^2 = c^2$ no triângulo retângulo |
| Seno | oposto sobre hipotenusa |
| Cosseno | adjacente sobre hipotenusa |
| Tangente | oposto sobre adjacente, igual a $\frac{\text{sen}\,\theta}{\cos\theta}$ |
| Relação fundamental | $\text{sen}^2\theta + \cos^2\theta = 1$ |
| Ângulos complementares | $\cos\theta = \text{sen}\,(90° - \theta)$ |

## Exercícios

1. Um poste tem uma sombra de $6\ \text{m}$ no mesmo instante em que uma pessoa de $1{,}8\ \text{m}$ tem uma sombra de $1{,}2\ \text{m}$. Qual é a altura do poste?

   ::: resposta
   A razão entre altura e sombra é $\frac{1{,}8}{1{,}2} = 1{,}5$. O poste mede $6 \cdot 1{,}5 = 9\ \text{m}$.
   :::

2. Os catetos de um triângulo retângulo medem $5$ e $12$. Quanto mede a hipotenusa?

   ::: resposta
   $c^2 = 25 + 144 = 169$, então $c = 13$.
   :::

3. Um triângulo de lados $8$, $15$ e $17$ é retângulo? E um de lados $4$, $5$ e $6$?

   ::: resposta
   $8^2 + 15^2 = 64 + 225 = 289 = 17^2$, então o primeiro é retângulo, pela volta do teorema. No segundo, $4^2 + 5^2 = 41$ e $6^2 = 36$: não é.
   :::

4. No triângulo de lados $5$, $12$ e $13$, ache o seno, o cosseno e a tangente do ângulo oposto ao lado $5$.

   ::: resposta
   $\text{sen}\,\theta = \frac{5}{13}$, $\cos\theta = \frac{12}{13}$ e $\text{tg}\,\theta = \frac{5}{12}$.
   :::

5. Para um ângulo agudo $\theta$, $\cos\theta = 0{,}28$. Quanto é $\text{sen}\,\theta$?

   ::: resposta
   $\text{sen}^2\theta = 1 - 0{,}0784 = 0{,}9216$, então $\text{sen}\,\theta = 0{,}96$.
   :::

6. Uma rampa de $8\ \text{m}$ de comprimento faz um ângulo de $30°$ com o chão. Que altura ela vence?

   ::: resposta
   A rampa é a hipotenusa e a altura é o cateto oposto: $8 \cdot \text{sen}\,30° = 8 \cdot \frac{1}{2} = 4\ \text{m}$.
   :::

7. De um ponto a $30\ \text{m}$ da base de um prédio, rente ao chão, o ângulo de elevação até o topo é de $60°$. Qual é a altura do prédio? Use $\sqrt{3} \approx 1{,}732$.

   ::: resposta
   $h = 30 \cdot \text{tg}\,60° = 30\sqrt{3} \approx 52\ \text{m}$.
   :::

8. A tela de um celular mede $7\ \text{cm}$ de largura por $15\ \text{cm}$ de altura. Qual é o comprimento da diagonal?

   ::: resposta
   $d^2 = 49 + 225 = 274$, então $d = \sqrt{274} \approx 16{,}6\ \text{cm}$.
   :::

9. Existe ângulo agudo com $\text{sen}\,\theta = 1{,}2$?

   ::: resposta
   Não. O cateto oposto é menor que a hipotenusa, então o seno fica abaixo de $1$.
   :::

## Concluindo

Começamos com uma vara e uma sombra. O que fazia o truque funcionar era a semelhança: triângulos com os mesmos ângulos têm as mesmas razões entre os lados.

Seno, cosseno e tangente são essas razões com nome próprio. Uma vez tabeladas (ou calculadas por uma máquina), elas dispensam o Sol e a vara: basta um ângulo e uma distância. Pitágoras completa o conjunto, ligando os três lados de um mesmo triângulo.

O caminho também vale ao contrário. Uma flecha inclinada, como a velocidade de uma bola chutada para o alto, pode ser separada num pedaço horizontal e num vertical, com o cosseno e o seno. É o próximo passo da trilha, com os vetores e o lançamento oblíquo.

Até a próxima!

## Fontes

- [MacTutor, biografia de Tales](https://mathshistory.st-andrews.ac.uk/Biographies/Thales/): as datas e os relatos sobre a medida das pirâmides pela sombra, incluindo o de Plutarco com a vara.
- [MacTutor, o teorema de Pitágoras na matemática babilônica](https://mathshistory.st-andrews.ac.uk/HistTopics/Babylonian_Pythagoras/): as tábuas YBC 7289 e Plimpton 322 e a disputa sobre a segunda.
- [MacTutor, biografia de Pitágoras](https://mathshistory.st-andrews.ac.uk/Biographies/Pythagoras/): as datas e o que se pode atribuir a Pitágoras.
- [MacTutor, *Trigonometric functions*](https://mathshistory.st-andrews.ac.uk/HistTopics/Trigonometric_functions/): as cordas de Hiparco e Ptolomeu, as meias cordas de Aryabhata e a origem da palavra "seno".
- [Euclides, *Elementos*, I.5](https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI5.html): lados iguais ficam em frente a ângulos iguais.
- [Euclides, *Elementos*, I.32](https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI32.html): a soma dos ângulos de um triângulo.
- [Euclides, *Elementos*, I.47](https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI47.html) e [I.48](https://mathcs.clarku.edu/~djoyce/java/elements/bookI/propI48.html): o teorema de Pitágoras e a volta dele.
- [Euclides, *Elementos*, VI.4](https://mathcs.clarku.edu/~djoyce/java/elements/bookVI/propVI4.html): triângulos de ângulos iguais têm lados proporcionais.
- [OpenStax, *Algebra and Trigonometry 2e*, seção 7.2](https://openstax.org/books/algebra-and-trigonometry-2e/pages/7-2-right-triangle-trigonometry): as razões no triângulo retângulo, os ângulos notáveis e o ângulo de elevação.
- [Documentação do Python, módulo `math`](https://docs.python.org/pt-br/3/library/math.html): `sin`, `tan`, `radians` e `hypot`.
- Gelson Iezzi, *Fundamentos de Matemática Elementar*, vol. 3 (Trigonometria), Atual, caps. II (Razões trigonométricas no triângulo retângulo) e V (Relações fundamentais): seno, cosseno, tangente, os ângulos de 30°, 45° e 60° e a relação fundamental.
