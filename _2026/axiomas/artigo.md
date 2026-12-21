---
titulo: "Por que 2 + 3 é igual a 3 + 2? Os axiomas por trás da aritmética"
slug: os-axiomas-por-tras-da-aritmetica
descricao: "Dos babilônios aos axiomas: os conjuntos numéricos e as regras da soma, da multiplicação e das desigualdades que sustentam toda a matemática."
serie: matematica-basica
ordem: 1
tags: [matemática]
requisitos: []
data: "2026-10-05"
status: pronto
---

> "Deus criou os números inteiros; todo o resto é obra do homem."
>
> Leopold Kronecker

Toda vez que você olha o relógio, está usando uma ideia de uns 4 mil anos.

Os sumérios, na antiga Mesopotâmia, contavam em grupos de 60. Os babilônios herdaram esse costume, os astrônomos gregos o usaram nas tabelas deles, e é dessa herança que a hora ganhou 60 minutos e o minuto, 60 segundos. Impérios caíram, línguas morreram, mas o 60 dos sumérios sobreviveu até o seu celular.

Os números estão tão presentes no dia a dia que parece que sempre existiram, prontos. Você aprendeu cedo que $2 + 3 = 3 + 2$, que não se divide por zero e que "menos com menos dá mais". Mas alguma vez alguém te explicou **por quê**?

Essa pergunta parece boba, mas não é. Grande parte dos erros em física, cálculo ou numa prova do ENEM não está no assunto difícil. Depois que você interpretou o enunciado, montou o raciocínio e escreveu as fórmulas, todo o resto é matemática básica: um sinal trocado, uma fração mal simplificada, uma desigualdade que deveria ter virado e não virou.

Neste artigo vamos voltar ao começo de tudo. Vamos ver de onde vieram os números, como eles se organizam em conjuntos e, principalmente, quais são as poucas regras, os **axiomas**, das quais toda a aritmética sai. No fim, você vai conseguir provar que menos com menos dá mais usando só essas regras.

Então pegue papel e caneta, e vamos lá.

## Uma breve história dos números

### Contar

Os primeiros números nasceram de uma necessidade bem prática: contar. Quantas ovelhas tem o rebanho? Quantos dias faltam para a próxima cheia do rio?

Para isso bastam os números $1, 2, 3, \dots$. Ninguém precisa de $-7$ ovelhas ou de meia ovelha (pelo menos não viva).

### Os babilônios e o valor da posição

Os sumérios, que viveram no sul da Mesopotâmia, já contavam em grupos de 60. Mas o salto de verdade veio com os babilônios, que tomaram o lugar deles por volta de 2000 a.C.: eles criaram o primeiro **sistema posicional** que se conhece.

E o que isso quer dizer? Que o valor de um símbolo depende da **posição** em que ele aparece. Nós fazemos o mesmo com o nosso sistema decimal: no número $222$, o primeiro $2$ vale duzentos, o segundo vale vinte e o último vale dois. Mesmo símbolo, três valores diferentes.

Os babilônios faziam isso com base 60. Uma curiosidade: por muito tempo eles não tiveram um símbolo para o zero. Quando uma posição estava vazia, deixavam um espaço, e quem lia precisava adivinhar pelo contexto. Só por volta de 400 a.C. passaram a usar um sinal para marcar a posição vazia.

### Os egípcios e as pirâmides

Os egípcios contavam em **base 10**, mas o sistema deles não era posicional: era **aditivo**. Havia um hieróglifo para o 1 (um traço), outro para o 10 (uma espécie de arco), outro para o 100 (uma corda enrolada) e assim por diante. Para escrever 23, desenhavam dois arcos e três traços, e a ordem não importava. Funcionava, mas escrever 999 exigia 27 símbolos.

Para construir as pirâmides, eles usavam unidades de **comprimento**. O côvado real era dividido em 7 palmos, e cada palmo em 4 dedos. A inclinação de uma pirâmide era medida pelo **seked**: quantos palmos a face avança na horizontal a cada côvado de altura. No Papiro de Rhind, o problema 56 pede o seked de uma pirâmide de 360 côvados de base e 250 de altura, e a resposta do escriba é $5\frac{1}{25}$ palmos.

O Papiro de Rhind, copiado pelo escriba Ahmes há uns 3700 anos, traz esses problemas de pirâmide e também problemas como repartir alguns pães entre dez homens. E repartir pães não dá para fazer só com números inteiros: aparecem as **frações**.

### Zero, dívidas e números negativos

Os números negativos demoraram muito para serem aceitos. Na China, o livro *Nove Capítulos sobre a Arte Matemática*, um manual de problemas práticos, já trazia regras para fazer contas com números positivos e negativos.

Na Índia, em 628, o matemático Brahmagupta escreveu o *Brahmasphutasiddhanta*, o primeiro livro conhecido a tratar o zero como um número de verdade e a dar regras para contas com ele e com os negativos. Brahmagupta chamava os positivos de **fortunas** e os negativos de **dívidas**, e uma das regras dele dizia que dívida vezes dívida dá fortuna. Guarde isso, porque vamos provar essa regra mais adiante.

Na Europa, a resistência durou séculos. Em 1544, o alemão Michael Stifel ainda chamava os negativos de *numeri absurdi*, "números absurdos". Hoje eles aparecem no extrato do banco e na previsão do tempo, e ninguém acha absurdo.

### A diagonal do quadrado

Por último, os gregos. Os pitagóricos acreditavam que tudo no universo podia ser descrito por razões entre números inteiros. Até que alguém percebeu que a diagonal de um quadrado de lado 1, que mede $\sqrt{2}$, não pode ser escrita como uma fração.

O choque foi real: existiam números que não eram frações.

Repare no padrão: contar deu origem aos naturais; dívidas e temperaturas abaixo de zero, aos negativos; repartir, às frações; e a diagonal do quadrado, a números que não são frações. Cada necessidade nova ampliou o que entendíamos por "número". É exatamente essa ampliação que os conjuntos numéricos organizam.

## Conjuntos numéricos

Um **conjunto** é uma coleção de objetos, que chamamos de **elementos**. Um **conjunto numérico** é uma coleção de números reunidos por uma característica em comum.

Antes de seguir, dois símbolos que vamos usar o tempo todo:

- $a \in A$ se lê "$a$ pertence a $A$": o número $a$ é um elemento do conjunto $A$. Por exemplo, $3 \in \mathbb{N}$.
- $A \subset B$ se lê "$A$ está contido em $B$": todo elemento de $A$ também é elemento de $B$.

### Os números naturais

Os **números naturais** são os números que usamos para contar, junto com o zero:

$$\mathbb{N} = \{0, 1, 2, 3, 4, \dots\}$$

Os três pontinhos indicam que a lista continua para sempre: não existe um maior número natural, porque qualquer que seja o número, sempre dá para somar 1.

Agora, um aviso honesto: se o zero é ou não natural depende do autor. Não existe uma resposta "certa", é uma convenção. **Nesta série, o zero é natural.** Quando quisermos o conjunto sem o zero, vamos usar um asterisco:

$$\mathbb{N}^* = \{1, 2, 3, 4, \dots\}$$

O asterisco tem esse mesmo significado em qualquer conjunto numérico: $\mathbb{Z}^*$, por exemplo, são os inteiros sem o zero.

### Os números inteiros

Os **números inteiros** são os naturais junto com os seus negativos:

$$\mathbb{Z} = \{\dots, -3, -2, -1, 0, 1, 2, 3, \dots\}$$

O zero fica bem no meio: não é positivo nem negativo. E se você está se perguntando por que a letra é $\mathbb{Z}$: vem do alemão *Zahlen*, que quer dizer "números".

Todo natural é inteiro, então $\mathbb{N} \subset \mathbb{Z}$.

### Os números racionais

Agora entram as frações. Um número é **racional** quando pode ser escrito como uma fração de dois inteiros, com o de baixo diferente de zero:

$$\mathbb{Q} = \left\{ \frac{a}{b} \;\middle|\; a \in \mathbb{Z},\ b \in \mathbb{Z},\ b \neq 0 \right\}$$

A barra vertical se lê "tal que". Em palavras: $\mathbb{Q}$ é o conjunto das frações $\frac{a}{b}$ tais que $a$ e $b$ são inteiros e $b$ é diferente de zero. A letra vem de **quociente**, o resultado de uma divisão.

Alguns exemplos: $\frac{1}{2}$, $-\frac{3}{4}$, $\frac{7}{1}$ e $0{,}25 = \frac{1}{4}$.

E aqui tem uma pegadinha que derruba muita gente: **dízimas periódicas também são racionais**. O número $0{,}333\dots$ tem infinitas casas decimais, mas é igual a $\frac{1}{3}$. Todo número com expansão decimal que termina ou que se repete em algum momento é racional.

E os inteiros? Todo inteiro $n$ pode ser escrito como $\frac{n}{1}$, com denominador $1$, que é diferente de zero. Então **todo** inteiro é racional:

$$\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q}$$

### A reta numérica e os números irracionais

Imagine uma reta com o zero marcado, o $1$ um pouco à direita e, a partir daí, todos os outros números espalhados: os positivos para a direita, os negativos para a esquerda, as frações entre eles. A ideia é que cada ponto da reta corresponda a um número, e cada número a um ponto.

Os racionais parecem preencher a reta inteira: entre duas frações quaisquer sempre cabe outra (a média das duas, por exemplo). Mas a reta tem buracos que as frações não cobrem.

Lembra da diagonal do quadrado? Desenhe um quadrado de lado $1$ apoiado na reta, a partir do zero, e gire a diagonal com um compasso até ela deitar na reta. Ela cai num ponto, o $\sqrt{2}$, e esse ponto não corresponde a nenhuma fração de inteiros. Os números da reta que não são racionais são chamados de **irracionais**.

Cuidado com um detalhe: não basta dizer "não pode ser escrito como $\frac{a}{b}$". Afinal, $\pi = \frac{\pi}{1}$, e isso é uma fração! O que torna $\pi$ irracional é que não existe nenhuma forma de escrevê-lo como fração **de dois inteiros**. A exigência de que $a$ e $b$ sejam inteiros é o coração da definição.

A expansão decimal de um irracional é infinita e **não periódica**: as casas nunca terminam e nunca entram num padrão que se repete. Alguns exemplos:

- $\sqrt{2} = 1{,}41421356\dots$
- $\pi = 3{,}14159265\dots$
- o número de Euler, $e = 2{,}71828182\dots$

Nos livros brasileiros, o conjunto dos irracionais costuma ser indicado por $\mathbb{I}$. Um número não pode ser racional e irracional ao mesmo tempo, então esses dois conjuntos não têm nenhum elemento em comum.

> **Para os curiosos: por que $\sqrt{2}$ é irracional?**
>
> Vamos supor o contrário: que $\sqrt{2} = \frac{a}{b}$, com $a$ e $b$ inteiros, $b \neq 0$, e a fração já simplificada ao máximo (sem fator comum entre $a$ e $b$).
>
> Elevando ao quadrado, $2 = \frac{a^2}{b^2}$, ou seja, $a^2 = 2b^2$. Então $a^2$ é par, e por isso $a$ também é par (o quadrado de um ímpar é ímpar). Escrevendo $a = 2k$, ficamos com $4k^2 = 2b^2$, ou seja, $b^2 = 2k^2$. Pelo mesmo motivo, $b$ também é par.
>
> Mas se $a$ e $b$ são pares, os dois têm o fator 2 em comum, e a fração não estava simplificada. Contradição! Então a suposição inicial era falsa, e $\sqrt{2}$ não é racional.

### Os números reais

Por fim, os **números reais** são todos os números da reta, sem buraco nenhum. Cada número real é racional ou irracional, nunca as duas coisas. Por isso:

$$\mathbb{R} = \mathbb{Q} \cup \mathbb{I}$$

O símbolo $\cup$ se lê "união": juntamos os elementos dos dois conjuntos.

![Reta numérica com os números -2, -1, 0, 1/2, 1, raiz de 2, 2 e pi marcados.](imagens/reta-numerica.svg)

*A reta numérica, com alguns racionais (em azul) e irracionais (em laranja) marcados.*

A imagem abaixo resume a relação entre os conjuntos. Repare que os irracionais **não** estão dentro dos racionais: os dois ficam lado a lado, e ambos estão dentro dos reais.

![Diagrama dos conjuntos numéricos: N dentro de Z, Z dentro de Q, e Q e I lado a lado, ambos dentro de R.](imagens/conjuntos.svg)

*Os conjuntos numéricos: $\mathbb{N} \subset \mathbb{Z} \subset \mathbb{Q} \subset \mathbb{R}$ e $\mathbb{I} \subset \mathbb{R}$, sem elementos em comum entre $\mathbb{Q}$ e $\mathbb{I}$.*

## O que é um axioma, afinal?

Imagine que alguém te pergunte por que $2 + 3 = 5$. Você responde contando nos dedos. Mas por que contar nos dedos funciona? E por que essa regra vale para qualquer par de números?

Em algum momento, toda cadeia de "por quês" precisa parar. Em matemática, ela para nos **axiomas**: afirmações que aceitamos como verdadeiras **sem prova**, como ponto de partida. A partir delas, todo o resto é deduzido por raciocínio lógico.

Uma boa analogia são as regras de um jogo de xadrez. Ninguém "prova" que o bispo anda na diagonal: essa é a regra, e o jogo é o que resulta dela. Se você mudar a regra, ainda tem um jogo, só que outro.

A ideia é antiga. Por volta de 300 a.C., Euclides escreveu *Os Elementos*, em que construiu toda a geometria da época a partir de dois tipos de ponto de partida: cinco **postulados**, específicos da geometria (como "é possível traçar uma reta entre dois pontos quaisquer"), e cinco **noções comuns**, que valem para qualquer grandeza (como "coisas iguais a uma mesma coisa são iguais entre si"). Eram essas noções comuns que a tradição grega chamava de axiomas.

Mais de dois mil anos depois, no século XIX, matemáticos como Lobachevsky, Bolyai e Riemann mostraram que, trocando o quinto postulado por outro, surgem geometrias diferentes, mas igualmente coerentes. Igualzinho a mudar uma regra do jogo.

E os números? Em 1889, o italiano Giuseppe Peano publicou uma lista de axiomas para os números naturais, baseada na ideia de que todo número tem um sucessor.

Antes de continuar, três palavras que vão aparecer bastante e que não são a mesma coisa:

- **Axioma:** aceito sem prova. Exemplo: "a ordem da soma não altera o resultado".
- **Definição:** dá nome a algo novo a partir do que já temos. Exemplo: "subtrair $b$ é somar o oposto de $b$".
- **Teorema** (ou propriedade): uma afirmação que **se prova** a partir dos axiomas e das definições. Exemplo: "qualquer número vezes zero dá zero".

E um último aviso, talvez o mais importante: **um exemplo não prova nada**. Ver que $2 + 9 = 9 + 2$ não prova que a ordem da soma nunca importa, assim como ver três cisnes brancos não prova que todo cisne é branco. Ao longo do artigo os exemplos servem para **ilustrar** cada regra. Quem garante que ela vale para todos os números é o axioma, ou a prova do teorema.

Os axiomas que vamos ver valem no conjunto dos **números reais**, $\mathbb{R}$. Em matemática, um conjunto com uma soma e uma multiplicação que obedecem a essas regras é chamado de **corpo**, e por isso elas são conhecidas como *axiomas de corpo*. Algumas delas falham em conjuntos menores, como $\mathbb{N}$ e $\mathbb{Z}$, e isso vai aparecer nos contraexemplos.

Para cada axioma, vamos seguir sempre a mesma ordem: o enunciado, o que ele quer dizer em palavras, um exemplo e, quando houver, um contraexemplo, uma situação em que a regra falha.

## Axiomas da soma

### Existência e unicidade da soma

**Axioma.** Para quaisquer $a, b \in \mathbb{R}$, existe um **único** número real $c$ tal que

$$a + b = c$$

**Em palavras:** somar dois números reais sempre dá um número real, e sempre o mesmo. Existência quer dizer que a soma sempre tem resultado; unicidade, que esse resultado é um só.

**Exemplo:** $4 + 3 = 7$, e não existe outro resultado possível.

Pode parecer óbvio demais para ser regra, mas pense no que aconteceria sem ela. Se $4 + 3$ pudesse dar $7$ numa segunda-feira e $8$ numa terça, nenhuma conta faria sentido. É a unicidade que garante que, se dois números são iguais, somar a mesma coisa aos dois mantém a igualdade. Vamos usar isso o tempo todo.

**Contraexemplo:** em outros conjuntos, a soma pode "sair" do conjunto. No conjunto dos números ímpares, $3 + 5 = 8$, que não é ímpar. Já a soma de dois reais nunca sai de $\mathbb{R}$: é isso que o axioma garante.

### Comutatividade da soma

**Axioma.** Para quaisquer $a, b \in \mathbb{R}$,

$$a + b = b + a$$

**Em palavras:** a ordem das parcelas não altera a soma.

**Exemplo:** $2 + 9 = 11$ e $9 + 2 = 11$.

**Contraexemplo:** no dia a dia, a ordem importa o tempo todo. Calçar a meia e depois o sapato não dá o mesmo resultado que calçar o sapato e depois a meia. E na própria matemática, $5 - 3 = 2$, mas $3 - 5 = -2$. A comutatividade não é óbvia: é uma propriedade especial da soma.

### Associatividade da soma

**Axioma.** Para quaisquer $a, b, c \in \mathbb{R}$,

$$(a + b) + c = a + (b + c)$$

**Em palavras:** quando somamos três números, o **agrupamento** não altera o resultado. Repare que a ordem dos números é a mesma dos dois lados, $a$, depois $b$, depois $c$. O que muda é qual soma fazemos primeiro.

**Exemplo:**

$$(1 + 7) + 3 = 8 + 3 = 11$$

$$1 + (7 + 3) = 1 + 10 = 11$$

**Contraexemplo:** de novo a subtração:

$$(10 - 5) - 2 = 5 - 2 = 3$$

$$10 - (5 - 2) = 10 - 3 = 7$$

É a associatividade que nos deixa escrever $1 + 7 + 3$ sem parênteses. Com a subtração, os parênteses fazem diferença.

Não confunda: a comutatividade fala de **ordem**, a associatividade fala de **agrupamento**.

### Existência do elemento neutro da soma

**Axioma.** Existe um número real, indicado por $0$, tal que, para todo $a \in \mathbb{R}$,

$$a + 0 = a$$

**Em palavras:** existe um número que, somado a qualquer outro, não muda nada. Esse número é o zero, e o chamamos de **elemento neutro** da soma.

**Exemplo:** $9 + 0 = 9$.

Repare no verbo: o axioma não "define" o zero, ele afirma que um número com essa propriedade **existe**.

### Existência do oposto

**Axioma.** Para todo $a \in \mathbb{R}$, existe um número real, indicado por $-a$, tal que

$$a + (-a) = 0$$

**Em palavras:** todo número tem um parceiro que, somado a ele, dá zero. Esse parceiro é o **oposto** de $a$. (Dá para provar, a partir dos axiomas, que cada número tem um único oposto.)

**Exemplo:** o oposto de $5$ é $-5$, porque $5 + (-5) = 0$. E o oposto de $-5$ é $5$.

**Contraexemplo:** nos naturais, $5$ não tem oposto: não existe nenhum natural que somado a $5$ dê zero. É exatamente esse axioma que falha em $\mathbb{N}$ e passa a valer em $\mathbb{Z}$.

Um aviso sobre os nomes: nesta série, **oposto** é sempre o da soma ($-a$). Daqui a pouco vamos ver o **inverso**, que é o da multiplicação. São coisas diferentes, e vamos manter esses dois nomes até o fim.

### Subtração

A subtração não ganha axiomas próprios. Ela é uma **definição**:

**Definição.** Para quaisquer $a, b \in \mathbb{R}$,

$$a - b = a + (-b)$$

**Em palavras:** subtrair $b$ é somar o oposto de $b$.

**Exemplo:** $3 - 5 = 3 + (-5) = -2$.

E aqui mora um erro muito comum: achar que a subtração tem as mesmas propriedades da soma. Ela **não** tem. Já vimos que $5 - 3 \neq 3 - 5$ e que $(10 - 5) - 2 \neq 10 - (5 - 2)$. A subtração não é comutativa nem associativa.

O truque é que, quando reescrevemos a subtração como soma do oposto, voltamos a poder usar todas as regras da soma. Veja:

$$10 - 5 - 2 = 10 + (-5) + (-2)$$

Agora são só somas, e podemos trocar a ordem e agrupar como quisermos:

$$10 + (-5) + (-2) = 10 + (-7) = 3$$

Em outras palavras: a subtração não herda as propriedades da soma, mas sempre dá para transformá-la numa soma. É por isso que muita gente prefere pensar em "$-5$" como "somar menos cinco", e é um ótimo hábito para evitar sinais trocados.

## Axiomas da multiplicação

Os axiomas da multiplicação são parentes próximos dos da soma: existência e unicidade, comutatividade, associatividade, elemento neutro e um "parceiro" que desfaz a operação. A novidade fica para o final: um axioma que **liga** a soma e a multiplicação.

Para indicar a multiplicação, vamos usar o ponto, $a \cdot b$, ou o sinal $\times$. Nunca a letra x, que vai ser usada como variável. Quando um número multiplica uma letra, também é comum simplesmente colar os dois: $3x$ quer dizer $3 \cdot x$. Entre dois números isso não vale, porque $32$ é trinta e dois, e não $3 \cdot 2$.

### Existência e unicidade do produto

**Axioma.** Para quaisquer $a, b \in \mathbb{R}$, existe um **único** número real $c$ tal que

$$a \cdot b = c$$

**Em palavras:** o produto de dois reais sempre existe, é real e é um só.

**Exemplo:** $4 \cdot 3 = 12$.

### Comutatividade da multiplicação

**Axioma.** Para quaisquer $a, b \in \mathbb{R}$,

$$a \cdot b = b \cdot a$$

**Em palavras:** a ordem dos fatores não altera o produto.

**Exemplo:** $2 \cdot 3 = 6$ e $3 \cdot 2 = 6$.

**Contraexemplo:** a divisão. $6 \div 3 = 2$, mas $3 \div 6 = \frac{1}{2}$.

### Associatividade da multiplicação

**Axioma.** Para quaisquer $a, b, c \in \mathbb{R}$,

$$(a \cdot b) \cdot c = a \cdot (b \cdot c)$$

**Em palavras:** ao multiplicar três números, o agrupamento não altera o produto.

**Exemplo:**

$$(5 \cdot 4) \cdot 3 = 20 \cdot 3 = 60$$

$$5 \cdot (4 \cdot 3) = 5 \cdot 12 = 60$$

**Contraexemplo:** a divisão de novo.

$$(16 \div 4) \div 2 = 4 \div 2 = 2$$

$$16 \div (4 \div 2) = 16 \div 2 = 8$$

### Existência do elemento neutro da multiplicação

**Axioma.** Existe um número real, indicado por $1$, diferente de $0$, tal que, para todo $a \in \mathbb{R}$,

$$a \cdot 1 = a$$

**Em palavras:** multiplicar por $1$ não muda nada. O $1$ é o elemento neutro da multiplicação.

**Exemplo:** $7 \cdot 1 = 7$.

O detalhe "$1 \neq 0$" parece estranho, mas está ali de propósito. Sem ele, um conjunto com um único número, o zero, satisfaria todos os axiomas, e isso não teria graça nenhuma. Vamos precisar dele daqui a pouco.

### Existência do inverso

**Axioma.** Para todo $a \in \mathbb{R}$ **com $a \neq 0$**, existe um número real, indicado por $\frac{1}{a}$ ou $a^{-1}$, tal que

$$a \cdot \frac{1}{a} = 1$$

**Em palavras:** todo número diferente de zero tem um parceiro que, multiplicado por ele, dá $1$. Esse parceiro é o **inverso** de $a$.

**Exemplo:** o inverso de $4$ é $\frac{1}{4}$, porque $4 \cdot \frac{1}{4} = 1$. O inverso de $\frac{2}{3}$ é $\frac{3}{2}$.

**Contraexemplo:** nos inteiros, $2$ não tem inverso: nenhum inteiro multiplicado por $2$ dá $1$. É esse axioma que falha em $\mathbb{Z}$ e passa a valer em $\mathbb{Q}$, do mesmo jeito que o oposto falhava em $\mathbb{N}$ e passava a valer em $\mathbb{Z}$.

E a restrição $a \neq 0$? Ela não está ali por acaso. Já já vamos entender por quê.

### Distributividade

**Axioma.** Para quaisquer $a, b, c \in \mathbb{R}$,

$$a \cdot (b + c) = a \cdot b + a \cdot c$$

**Em palavras:** multiplicar um número por uma soma é o mesmo que multiplicar por cada parcela e somar os resultados.

**Exemplo:**

$$3 \cdot (2 + 5) = 3 \cdot 7 = 21$$

$$3 \cdot 2 + 3 \cdot 5 = 6 + 15 = 21$$

Este é o único axioma que mistura as duas operações, e por isso é o mais poderoso. É ele que está por trás do "chuveirinho" e de toda fatoração que você já fez.

**Contraexemplo:** a soma não distribui sobre a multiplicação. Se distribuísse, teríamos $2 + (3 \cdot 4) = (2 + 3) \cdot (2 + 4)$, mas o lado esquerdo dá $14$ e o direito dá $30$.

### Divisão

Assim como a subtração, a divisão é uma **definição**:

**Definição.** Para quaisquer $a, b \in \mathbb{R}$ com $b \neq 0$,

$$\frac{a}{b} = a \cdot \frac{1}{b}$$

**Em palavras:** dividir por $b$ é multiplicar pelo inverso de $b$.

**Exemplo:** $\frac{12}{4} = 12 \cdot \frac{1}{4} = 3$.

E, assim como a subtração, a divisão não é comutativa nem associativa (vimos os contraexemplos acima). Quando reescrita como multiplicação pelo inverso, ela volta a poder usar as regras da multiplicação.

### Por que não se divide por zero?

Lembra de Brahmagupta? Ele tentou dar uma regra para a divisão por zero e disse que $0 \div 0 = 0$. Errou, e os matemáticos levaram séculos para entender direito o porquê. Com os axiomas em mãos, você vai entender em poucas linhas.

Primeiro, um teorema.

**Teorema.** Para todo $a \in \mathbb{R}$, $a \cdot 0 = 0$.

**Prova.** Pelo elemento neutro da soma, $0 + 0 = 0$. Então:

$$a \cdot 0 = a \cdot (0 + 0)$$

Pela distributividade, o lado direito fica:

$$a \cdot 0 = a \cdot 0 + a \cdot 0$$

Agora somamos o oposto de $a \cdot 0$ aos dois lados (a unicidade da soma garante que a igualdade se mantém):

$$a \cdot 0 + (-(a \cdot 0)) = a \cdot 0 + a \cdot 0 + (-(a \cdot 0))$$

Do lado esquerdo, um número mais o seu oposto dá $0$. Do lado direito, usando a associatividade, sobra $a \cdot 0 + 0$, que é $a \cdot 0$. Logo:

$$0 = a \cdot 0$$

Repare que nenhum exemplo foi usado. A prova vale para **todo** número real, porque só usamos os axiomas.

Agora sim: suponha que o zero tivesse um inverso, um número $z$ tal que $0 \cdot z = 1$. Mas acabamos de provar que qualquer número vezes zero dá zero, então $0 \cdot z = 0$. Juntando as duas coisas, $1 = 0$. E o axioma do elemento neutro exige que $1 \neq 0$.

Ou seja: se o zero tivesse inverso, os axiomas se contradiriam. Por isso o axioma do inverso exige $a \neq 0$, e por isso a divisão por zero não está definida. Não é capricho de professor: é que ela quebraria toda a aritmética.

> **Por que menos com menos dá mais?**
>
> Hora de cumprir a promessa do começo do artigo. Primeiro, vamos mostrar que $(-1) \cdot a = -a$, ou seja, que multiplicar por $-1$ dá o oposto.
>
> $$a + (-1) \cdot a = 1 \cdot a + (-1) \cdot a = (1 + (-1)) \cdot a = 0 \cdot a = 0$$
>
> Usamos, nessa ordem, o elemento neutro da multiplicação, a distributividade (com a comutatividade), o oposto e o teorema que acabamos de provar. Então $(-1) \cdot a$ é um número que, somado a $a$, dá zero, ou seja, é o oposto de $a$.
>
> Agora, aplicando isso com $a = -1$:
>
> $$(-1) \cdot (-1) = -(-1)$$
>
> E quem é $-(-1)$? É o oposto de $-1$, o número que somado a $-1$ dá zero. Esse número é o $1$. Então:
>
> $$(-1) \cdot (-1) = 1$$
>
> Dívida vezes dívida dá fortuna, como dizia Brahmagupta. Só que agora nós provamos, em vez de decorar. Com o mesmo raciocínio dá para mostrar que $(-a) \cdot (-b) = a \cdot b$ para quaisquer $a$ e $b$. Fica como desafio.

## Igualdades e desigualdades

### Propriedades da igualdade

O sinal de igual parece a coisa mais simples da matemática, mas ele também tem regras. As três primeiras não são axiomas da aritmética: são regras da lógica, que dizem o que significa "ser igual" (a terceira é praticamente uma das noções comuns de Euclides). Para quaisquer $a, b, c \in \mathbb{R}$:

- **Reflexiva:** $a = a$.
- **Simétrica:** se $a = b$, então $b = a$.
- **Transitiva:** se $a = b$ e $b = c$, então $a = c$.

E duas consequências da unicidade da soma e do produto, que são as mais usadas na prática:

- se $a = b$, então $a + c = b + c$;
- se $a = b$, então $a \cdot c = b \cdot c$.

Em palavras: se você faz a mesma operação dos dois lados de uma igualdade, ela continua valendo.

Agora, lembra do "passa para o outro lado trocando o sinal"? Vamos ver o que ele é de verdade. Resolvendo $x + 5 = 12$:

$$x + 5 + (-5) = 12 + (-5)$$

$$x + 0 = 7$$

$$x = 7$$

Nada "passou" para lugar nenhum. O que fizemos foi **somar o oposto de 5 aos dois lados**. O "passa dividindo" é a mesma coisa com a multiplicação: para resolver $3x = 12$, multiplicamos os dois lados pelo inverso de 3:

$$\frac{1}{3} \cdot 3x = \frac{1}{3} \cdot 12$$

$$x = 4$$

Os atalhos funcionam, mas saber o que está por trás deles é o que evita erros, principalmente no próximo assunto.

### Axiomas de ordem

Os números reais não só podem ser somados e multiplicados: eles também podem ser **comparados**. Para isso existe a relação $<$ ("é menor que"), e $a > b$ quer dizer o mesmo que $b < a$. Assim como a soma e a multiplicação, a relação $<$ não é definida a partir de outra coisa: quem diz como ela funciona são os axiomas abaixo. A reta numérica é a imagem que nos ajuda a enxergá-los: $a < b$ corresponde a $a$ estar à esquerda de $b$. Também usamos $a \leq b$ para "$a$ é menor que ou igual a $b$", e $a \geq b$ para "$a$ é maior que ou igual a $b$".

Um número é **positivo** quando é maior que zero, e **negativo** quando é menor que zero.

Os axiomas de ordem são quatro. Para quaisquer $a, b, c \in \mathbb{R}$:

**Tricotomia.** Vale **exatamente uma** das três possibilidades:

$$a < b, \quad a = b \quad \text{ou} \quad a > b$$

Em palavras: dois números sempre podem ser comparados, e só existe uma resposta.

**Transitividade.** Se $a < b$ e $b < c$, então $a < c$.

Exemplo: $2 < 5$ e $5 < 9$, então $2 < 9$.

**Compatibilidade com a soma.** Se $a < b$, então $a + c < b + c$.

Em palavras: somar o mesmo número aos dois lados preserva a desigualdade. Exemplo: $2 < 5$, então $2 + 10 < 5 + 10$, ou seja, $12 < 15$. Na reta numérica, somar $c$ desloca os dois pontos pela mesma distância, e quem estava à esquerda continua à esquerda.

**Compatibilidade com a multiplicação.** Se $a < b$ e $c > 0$, então $a \cdot c < b \cdot c$.

Em palavras: multiplicar os dois lados por um número **positivo** preserva a desigualdade. Exemplo: $2 < 5$, então $2 \cdot 3 < 5 \cdot 3$, ou seja, $6 < 15$.

E se $c$ for negativo?

### Por que a desigualdade inverte?

Pegue $2 < 5$ e multiplique os dois lados por $-1$. Do lado esquerdo fica $-2$, do direito fica $-5$. E na reta numérica, $-5$ está à **esquerda** de $-2$. Ou seja, $-2 > -5$. A desigualdade virou.

Faz sentido: multiplicar por $-1$ é como espelhar a reta em torno do zero. O que estava à esquerda vai para a direita, e vice-versa.

Mas isso foi um exemplo. Vamos ao teorema.

**Teorema.** Se $a < b$ e $c < 0$, então $a \cdot c > b \cdot c$.

**Prova.** Somando $-a$ aos dois lados de $a < b$ (compatibilidade com a soma), temos $0 < b - a$: o número $b - a$ é positivo. Somando $-c$ aos dois lados de $c < 0$, temos $0 < -c$: o número $-c$ também é positivo.

Multiplicando os dois lados de $0 < b - a$ pelo positivo $-c$ (compatibilidade com a multiplicação):

$$0 \cdot (-c) < (b - a) \cdot (-c)$$

O lado esquerdo é $0$. Para o lado direito, escrevemos $-a = (-1) \cdot a$ e $-c = (-1) \cdot c$, como no quadro anterior, e usamos a distributividade e o fato de que $(-1) \cdot (-1) = 1$:

$$(b - a) \cdot (-c) = (-1) \cdot b \cdot c + (-1) \cdot (-1) \cdot a \cdot c = -b \cdot c + a \cdot c$$

Então $0 < a \cdot c - b \cdot c$. Somando $b \cdot c$ aos dois lados:

$$b \cdot c < a \cdot c$$

que é exatamente $a \cdot c > b \cdot c$. A desigualdade inverteu.

Esquecer de inverter a desigualdade é o erro mais comum ao resolver inequações. Veja:

$$-2x < 6$$

Para isolar $x$, multiplicamos os dois lados por $-\frac{1}{2}$, que é negativo. Então a desigualdade **vira**:

$$x > -3$$

Se você esquecer de virar, chega em $x < -3$, que é exatamente o contrário da resposta. Teste: $x = 0$ satisfaz $-2 \cdot 0 < 6$, e de fato $0 > -3$.

E com $\leq$ e $\geq$? Como $a \leq b$ quer dizer "$a < b$ ou $a = b$", as regras de compatibilidade e a inversão passam direto para eles: somar preserva, multiplicar por positivo preserva, multiplicar por negativo inverte. (A tricotomia é a exceção: $a \leq b$ e $a = b$ podem valer ao mesmo tempo.)

## Resumo

Todos os axiomas valem para quaisquer números reais $a$, $b$ e $c$.

| Axioma | Soma | Multiplicação |
|---|---|---|
| Existência e unicidade | $a + b$ é um único real | $a \cdot b$ é um único real |
| Comutatividade | $a + b = b + a$ | $a \cdot b = b \cdot a$ |
| Associatividade | $(a + b) + c = a + (b + c)$ | $(a \cdot b) \cdot c = a \cdot (b \cdot c)$ |
| Elemento neutro | $a + 0 = a$ | $a \cdot 1 = a$, com $1 \neq 0$ |
| Oposto e inverso | $a + (-a) = 0$ | $a \cdot \frac{1}{a} = 1$, se $a \neq 0$ |

A distributividade não cabe em nenhuma das colunas, porque liga as duas:

$$a \cdot (b + c) = a \cdot b + a \cdot c$$

E as definições: $a - b = a + (-b)$ e, para $b \neq 0$, $\frac{a}{b} = a \cdot \frac{1}{b}$.

## Exercícios

1. Para cada número, diga se ele é irracional ou, se for racional, qual o menor dos conjuntos $\mathbb{N}$, $\mathbb{Z}$ e $\mathbb{Q}$ a que pertence: $-4$, $0{,}777\dots$, $\sqrt{9}$, $\sqrt{3}$, $\frac{10}{5}$.
2. Qual axioma é usado em cada passagem?
   - a) $7 + (3 + 8) = (7 + 3) + 8$
   - b) $(7 + 3) + 8 = 8 + (7 + 3)$
   - c) $5 \cdot (x + 2) = 5x + 10$
3. Mostre, com um contraexemplo, que a divisão não é associativa.
4. Resolva $5 - 3x \geq 11$, justificando cada passagem com um axioma ou teorema.
5. Usando o quadro "Por que menos com menos dá mais?", mostre que $(-a) \cdot b = -(a \cdot b)$.

**Respostas.** 1: $-4 \in \mathbb{Z}$; $0{,}777\dots = \frac{7}{9} \in \mathbb{Q}$; $\sqrt{9} = 3 \in \mathbb{N}$; $\sqrt{3} \in \mathbb{I}$; $\frac{10}{5} = 2 \in \mathbb{N}$. 2: a) associatividade da soma; b) comutatividade da soma; c) distributividade. 3: por exemplo, $(16 \div 4) \div 2 = 2$, mas $16 \div (4 \div 2) = 8$. 4: $x \leq -2$. 5: escreva $-a = (-1) \cdot a$ e use a associatividade.

## Concluindo

Começamos com uma pergunta que parecia boba: por que $2 + 3 = 3 + 2$? E a resposta mais honesta é: porque essa é uma das regras do jogo. Um punhado de axiomas, que cabem numa tabela, sustenta toda a aritmética que você já fez na vida. Não se divide por zero porque isso faria $1 = 0$. Menos com menos dá mais porque os axiomas obrigam. E a desigualdade vira porque multiplicar por um negativo espelha a reta.

Kronecker dizia que Deus criou os inteiros. Talvez. Mas as regras que nos deixam fazer contas com eles foram escritas por gente: sumérios contando em grupos de 60, escribas egípcios repartindo pães, Brahmagupta somando dívidas, Peano organizando tudo em uma lista. Nós só herdamos o resultado.

Nos próximos artigos da série, essas regras vão estar por trás de cada conta. Agora que você sabe de onde elas vêm, nenhum sinal vai te pegar desprevenido.

Até a próxima!

## Fontes

- [MacTutor: Babylonian mathematics](https://mathshistory.st-andrews.ac.uk/HistTopics/Babylonian_mathematics/): os babilônios substituindo os sumérios por volta de 2000 a.C., o sistema posicional de base 60 e a divisão da hora em minutos e segundos.
- [MacTutor: Zero](https://mathshistory.st-andrews.ac.uk/HistTopics/Zero/): a falta de zero no sistema babilônico, o sinal de posição vazia por volta de 400 a.C. e as regras de Brahmagupta para o zero.
- [MacTutor: Egyptian numerals](https://mathshistory.st-andrews.ac.uk/HistTopics/Egyptian_numerals/): os numerais egípcios, de base 10 e aditivos (276 pedia quinze símbolos).
- [The Rhind Mathematical Papyrus (Universidade de Washington)](https://sites.math.washington.edu/~greenber/Rhind.html): a data do papiro (por volta de 1650 a.C.), o escriba Ahmes e o problema 56, o seked da pirâmide.
- [MacTutor: Nine Chapters on the Mathematical Art](https://mathshistory.st-andrews.ac.uk/HistTopics/Nine_chapters/): o manual chinês de problemas práticos, com regras de cálculo para números negativos.
- [MacTutor: Brahmagupta](https://mathshistory.st-andrews.ac.uk/Biographies/Brahmagupta/): o *Brahmasphutasiddhanta* de 628, as "fortunas" e "dívidas" e o erro em $0 \div 0$.
- [MacTutor: Michael Stifel](https://mathshistory.st-andrews.ac.uk/Biographies/Stifel/): a *Arithmetica integra* (1544) e os números "absurdos".
- [MacTutor: Giuseppe Peano](https://mathshistory.st-andrews.ac.uk/Biographies/Peano/): os axiomas de Peano, publicados em 1889.
- [MacTutor: Leopold Kronecker](https://mathshistory.st-andrews.ac.uk/Biographies/Kronecker/): a frase "Deus criou os inteiros; todo o resto é obra do homem".
- [Euclides, *Elementos*, edição de D. E. Joyce (Clark University)](http://aleph0.clarku.edu/~djoyce/elements/bookI/bookI.html): os cinco postulados e as cinco noções comuns do Livro I. O site está com o certificado HTTPS vencido, por isso o link é HTTP.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, cap. III (Conjuntos numéricos): naturais, inteiros, racionais, reais e intervalos.
