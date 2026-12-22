---
titulo: "Quais cartas você precisa virar? Lógica e tabelas-verdade"
slug: quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade
descricao: "O teste de quatro cartas que quase todo mundo erra: proposições, \"e\", \"ou\", \"se, então\", tabelas-verdade, leis de De Morgan e lógica no código."
serie: computacao
ordem: 3
tags: [ciência da computação]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, como-o-computador-guarda-numeros-com-virgula]
data: "2026-09-21"
status: pronto
---

Quatro cartas estão na mesa. Cada uma tem uma letra de um lado e um número do outro, e você só vê o lado de cima:

![Quatro cartas lado a lado, mostrando A, D, 4 e 7.](imagens/cartas.svg)

Alguém afirma uma regra sobre essas quatro cartas:

> Se uma carta tem uma vogal de um lado, então tem um número par do outro.

Quais cartas você precisa virar para saber se a regra é verdadeira ou falsa? Vire só as necessárias, nenhuma a mais.

Pense um pouco antes de continuar. Não tem pegadinha no enunciado: as cartas são essas, a regra é essa, e cada carta tem mesmo uma letra de um lado e um número do outro.

Se você respondeu "A e 4", está em ótima companhia. É a resposta mais comum. E está errada.

O problema é do psicólogo Peter Wason, de 1966, e já foi repetido em muitas versões. Em 1971, Wason e Diana Shapiro, da University College London, juntaram os resultados de quatro experimentos com a versão abstrata do problema, a de letras e números: dos 128 estudantes, só 5 escolheram as cartas certas. No experimento novo do mesmo artigo, foram 2 acertos em 16.

Não é falta de inteligência. A frase "se, então" engana, e o objetivo deste artigo é desmontá-la peça por peça. As peças são as mesmas que já usamos nas provas dos artigos de matemática ("e", "ou", "não", "se, então"), só que até agora sem nome. No fim, voltamos às cartas, e você vai ver por que a resposta certa é outra.

Então pegue papel e caneta, e vamos lá.

## Boole e a álgebra do pensamento

Quem primeiro tratou a lógica como uma álgebra, com letras e contas, foi um professor de escola inglês.

George Boole nasceu em 1815, em Lincoln, na Inglaterra. Ele nunca fez um curso superior e aprendeu boa parte da matemática sozinho, nos livros. Aos 16 anos já dava aulas como professor assistente, e aos 19 abriu a própria escola.

Em 1847, uma briga pública entre o matemático Augustus De Morgan e o filósofo escocês William Hamilton, sobre quem tinha tido primeiro uma certa ideia de lógica, fez Boole voltar a um assunto que o interessava havia anos. No mesmo ano, ele publicou um livrinho chamado *The Mathematical Analysis of Logic* (*A análise matemática da lógica*), e De Morgan publicou o seu *Formal Logic* (*Lógica formal*). Há quem diga que os dois saíram no mesmo dia.

A ideia de Boole era tratar o raciocínio como álgebra. Letras como $x$ e $y$ passavam a representar classes de coisas ("as ovelhas", "os animais brancos"), e as operações da aritmética ganhavam um sentido lógico. O $1$ era o universo, tudo o que existe, e o produto $xy$ eram as coisas que estão em $x$ e em $y$ ao mesmo tempo. Daí sai uma lei que a aritmética comum não tem:

$$x^2 = x$$

As ovelhas que são ovelhas são, simplesmente, as ovelhas. Na aritmética, isso só vale para dois números: $0$ e $1$. Guarde esses dois.

Em 1849, mesmo sem diploma, Boole virou professor de matemática no Queen's College, em Cork, na Irlanda. Em 1854, publicou a versão completa da teoria, *The Laws of Thought* (*As leis do pensamento*). Morreu dez anos depois, em 1864, aos 49 anos.

O que hoje se chama de álgebra booleana é uma versão um pouco modificada da de Boole, e voltaremos a ela no próximo artigo, sobre portas lógicas. É ela que está, literalmente, dentro de todo computador.

## Proposições

A lógica deste artigo trabalha com um tipo especial de frase. Uma **proposição** é uma frase declarativa que é verdadeira ou falsa, uma das duas e não as duas ao mesmo tempo. Diremos que o seu **valor lógico** é V (verdadeiro) ou F (falso).

São proposições:

- "$7$ é primo" (V);
- "$2^{10} = 1000$" (F, porque $2^{10} = 1024$);
- "Existem infinitos números primos" (V, como provamos no [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos)).

Não são proposições:

- "Que horas são?", que é uma pergunta;
- "Feche a porta", que é uma ordem;
- "$x + 1 = 5$", porque depende de quem é $x$. Com $x = 4$ é verdadeira, com $x = 2$ é falsa. Uma frase assim, com uma letra no lugar de um número, só vira proposição quando a letra recebe um valor.

Repare que uma proposição não precisa ser verdadeira, nem precisamos saber se ela é verdadeira. "Existe vida em outra galáxia" é uma proposição: ou existe, ou não existe, mesmo que ninguém saiba qual das duas.

Vamos usar letras minúsculas, $p$, $q$, $r$, para proposições quaisquer. E agora começamos a combinar umas com as outras.

## Não, e, ou

### A negação

A **negação** de $p$, escrita $\neg p$ e lida "não $p$", é a proposição que tem o valor contrário ao de $p$. Se $p$ é "$7$ é primo", $\neg p$ é "$7$ não é primo".

O jeito mais seguro de definir um conectivo é dizer o valor dele em cada caso possível, numa **tabela-verdade**. Para a negação, só há dois casos:

| $p$ | $\neg p$ |
|:---:|:---:|
| V | F |
| F | V |

### O "e"

A **conjunção** $p \land q$, lida "$p$ e $q$", é verdadeira só quando as duas são verdadeiras. "$6$ é par e $6$ é múltiplo de $3$" é verdadeira; "$6$ é par e $6$ é primo" é falsa, porque basta uma parte falhar.

Com duas proposições, já são quatro casos: as duas verdadeiras, só a primeira, só a segunda, nenhuma.

| $p$ | $q$ | $p \land q$ |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | F |

### O "ou"

Aqui o português atrapalha. Quando o garçom pergunta "café ou chá?", ele espera que você escolha um só. Mas quando o edital diz "podem se inscrever alunos de escola pública ou bolsistas", quem é as duas coisas também pode.

Na lógica e na matemática, "ou" tem sempre o segundo sentido. A **disjunção** $p \lor q$, lida "$p$ ou $q$", é verdadeira quando pelo menos uma das duas é verdadeira, inclusive as duas:

| $p$ | $q$ | $p \lor q$ |
|:---:|:---:|:---:|
| V | V | V |
| V | F | V |
| F | V | V |
| F | F | F |

Ela só é falsa quando as duas são falsas. Por isso, "$6$ é par ou $6$ é múltiplo de $3$" é verdadeira, mesmo com as duas partes verdadeiras.

O "ou" do garçom também tem nome. O **ou exclusivo**, $p \oplus q$, é verdadeiro quando exatamente uma das duas é verdadeira:

| $p$ | $q$ | $p \oplus q$ |
|:---:|:---:|:---:|
| V | V | F |
| V | F | V |
| F | V | V |
| F | F | F |

Outro jeito de ler a coluna: $p \oplus q$ é verdadeiro quando $p$ e $q$ são **diferentes**. Guarde isso também, porque o ou exclusivo vai aparecer quando o computador precisar somar dois bits.

Um detalhe histórico: o "ou" de Boole era o do garçom. Na álgebra dele, $x + y$ só fazia sentido quando $x$ e $y$ não tinham nada em comum. Foi o lógico William Stanley Jevons quem, em 1863, sugeriu numa carta a Boole trocar pelo "ou" inclusivo. Boole recusou, porque a mudança desmontava a semelhança da teoria dele com a álgebra comum. A versão de Jevons acabou vencendo, e é a que usamos hoje.

## Quantas linhas tem uma tabela?

Com uma proposição, a tabela tem 2 linhas. Com duas, tem 4. E com três?

Cada proposição tem dois valores possíveis, V ou F. Para cada escolha do valor de $p$, há duas escolhas para $q$, e para cada uma dessas, duas para $r$. São $2 \cdot 2 \cdot 2 = 2^3 = 8$ linhas. Com $n$ proposições:

$$n \text{ proposições} \longrightarrow 2^n \text{ linhas}$$

Se isso parece familiar, é porque é a mesma conta do [artigo sobre bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario): $n$ bits guardam $2^n$ valores. Trocando V por $1$ e F por $0$, cada linha da tabela é um número binário de $n$ bits. Na ordem que usamos, as linhas contam de trás para frente, de $(111)_2$ até $(000)_2$:

| $p$ | $q$ | $r$ | em binário |
|:---:|:---:|:---:|:---:|
| V | V | V | $(111)_2 = 7$ |
| V | V | F | $(110)_2 = 6$ |
| V | F | V | $(101)_2 = 5$ |
| V | F | F | $(100)_2 = 4$ |
| F | V | V | $(011)_2 = 3$ |
| F | V | F | $(010)_2 = 2$ |
| F | F | V | $(001)_2 = 1$ |
| F | F | F | $(000)_2 = 0$ |

É um bom truque para não esquecer nenhuma linha: na coluna da última proposição, V e F se alternam; na penúltima, de dois em dois; na anterior, de quatro em quatro.

Repare também que, com o $1$ no lugar de V e o $0$ no lugar de F, a tabela do "e" é a tabuada da multiplicação entre $0$ e $1$: só $1 \cdot 1$ dá $1$. É a mesma multiplicação da álgebra de Boole, em que $x^2 = x$.

### Montando uma tabela passo a passo

Proposições compostas se avaliam por partes, de dentro para fora, como uma expressão com parênteses. Para montar a tabela de $\neg(p \land q)$, primeiro listamos os casos, depois calculamos $p \land q$, e só então negamos essa coluna:

![Tabela-verdade de não (p e q) montada em três etapas: primeiro as colunas p e q com as quatro combinações, depois a coluna p e q, depois a coluna da negação, que inverte a anterior.](imagens/tabela-passo-a-passo.svg)

*A coluna nova sempre se calcula a partir de colunas que já estão prontas.*

## "Se, então"

Chegamos ao conectivo que derruba quase todo mundo nas cartas. A **implicação** $p \to q$, lida "se $p$, então $q$", tem esta tabela:

| $p$ | $q$ | $p \to q$ |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | V |
| F | F | V |

A proposição $p$ se chama **hipótese** (ou premissa), e $q$, **conclusão** (ou tese). A implicação só é falsa num caso: quando a hipótese é verdadeira e a conclusão é falsa.

As duas primeiras linhas ninguém discute. As duas últimas costumam incomodar: como "se $p$, então $q$" pode ser verdadeira quando $p$ é falsa?

Pense numa promessa. Um pai diz ao filho: "se você passar no vestibular, eu te dou uma bicicleta". Em que situação ele mentiu? Só se o filho passar e não ganhar a bicicleta. Se o filho não passar, a promessa não foi quebrada, ganhe ele a bicicleta ou não. O pai não disse nada sobre o que faria nesse caso.

A matemática dá um motivo mais forte. Considere a frase

$$\text{se } n \text{ é múltiplo de } 4\text{, então } n \text{ é par}$$

Ela vale para todo inteiro $n$, e queremos que ela continue verdadeira com qualquer valor de $n$ que a gente coloque nela. Agora teste:

- $n = 8$: hipótese V, conclusão V;
- $n = 6$: hipótese F, conclusão V;
- $n = 3$: hipótese F, conclusão F.

Se a terceira ou a quarta linha da tabela dessem F, a frase ficaria falsa para $n = 6$ ou $n = 3$, e um teorema verdadeiro ganharia contraexemplos que não contradizem nada. A única linha que pode derrubar a frase é a segunda: um múltiplo de $4$ que fosse ímpar. E esse número não existe.

Repare em outra coisa. A implicação não diz que $p$ **causa** $q$, nem que um tem a ver com o outro. "Se $2 + 2 = 5$, então a Lua é de queijo" é verdadeira pela tabela, porque a hipótese é falsa. É estranho no português do dia a dia, mas na matemática é exatamente o que precisamos.

## Recíproca e contrapositiva

A partir de $p \to q$, dá para montar outras implicações trocando a ordem e negando as partes. Duas delas têm nome:

- a **recíproca** é $q \to p$;
- a **contrapositiva** é $\neg q \to \neg p$.

Com a frase do múltiplo de 4:

- original: "se $n$ é múltiplo de $4$, então $n$ é par" (verdadeira);
- recíproca: "se $n$ é par, então $n$ é múltiplo de $4$" (falsa: $n = 6$);
- contrapositiva: "se $n$ não é par, então $n$ não é múltiplo de $4$" (verdadeira).

Isso não é coincidência. Dizemos que duas proposições são **equivalentes**, e escrevemos $\equiv$, quando elas têm o mesmo valor lógico em todas as linhas da tabela. E a tabela mostra que a original e a contrapositiva são equivalentes, enquanto a recíproca não é:

| $p$ | $q$ | $p \to q$ | $q \to p$ | $\neg q$ | $\neg p$ | $\neg q \to \neg p$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| V | V | V | V | F | F | V |
| V | F | F | V | V | F | F |
| F | V | V | F | F | V | V |
| F | F | V | V | V | V | V |

A coluna de $p \to q$ e a de $\neg q \to \neg p$ são iguais, linha por linha. A da recíproca difere em duas linhas. Então:

$$p \to q \;\equiv\; \neg q \to \neg p$$

Faz sentido também sem tabela. Se todo múltiplo de $4$ é par, um número que não é par não tem como ser múltiplo de $4$. Dizer uma coisa é dizer a outra.

Confundir uma implicação com a recíproca é um erro comum, e vamos reencontrá-lo nas cartas. "Quem estuda passa; fulano passou, então estudou." Não necessariamente: a regra não diz nada sobre quem passou sem estudar.

### Se, e somente se

Quando uma implicação **e** a sua recíproca são verdadeiras, usamos a **bicondicional** $p \leftrightarrow q$, lida "$p$ se, e somente se, $q$". Ela é verdadeira quando $p$ e $q$ têm o mesmo valor:

| $p$ | $q$ | $p \leftrightarrow q$ |
|:---:|:---:|:---:|
| V | V | V |
| V | F | F |
| F | V | F |
| F | F | V |

Compare com o ou exclusivo: as colunas são opostas. Faz sentido, porque $p \oplus q$ diz que os valores são diferentes, e $p \leftrightarrow q$ diz que são iguais.

Já usamos esse conectivo sem esse nome. No [artigo sobre ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), o teorema dizia que uma fração irredutível tem expansão finita na base $b$ **se, e somente se**, todo primo do denominador divide $b$. E a prova tinha duas partes, a "ida" e a "volta". Agora dá para dizer por quê: provar $p \leftrightarrow q$ é provar duas implicações, $p \to q$ e $q \to p$.

## As leis de De Morgan

Como se nega uma frase com "e"? Pense em "o número é par e é maior que $10$". Para essa frase ser falsa, basta uma das partes falhar: ou o número não é par, ou não é maior que $10$.

Isso é uma das **leis de De Morgan**, que levam o nome do mesmo De Morgan da briga com Hamilton:

$$\neg(p \land q) \;\equiv\; \neg p \lor \neg q$$

$$\neg(p \lor q) \;\equiv\; \neg p \land \neg q$$

Em palavras: negar um "e" vira um "ou" das negações, e negar um "ou" vira um "e" das negações. O conectivo troca, e o "não" entra em cada parte.

Para provar a primeira, basta comparar as colunas:

| $p$ | $q$ | $p \land q$ | $\neg(p \land q)$ | $\neg p$ | $\neg q$ | $\neg p \lor \neg q$ |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| V | V | V | F | F | F | F |
| V | F | F | V | F | V | V |
| F | V | F | V | V | F | V |
| F | F | F | V | V | V | V |

A quarta e a sétima colunas são iguais em todas as linhas. Como a tabela cobre todos os casos possíveis, isso é uma prova, e não um exemplo. A segunda lei se prova do mesmo jeito, e fica como exercício.

Com elas, dá para negar a própria implicação. A tabela de $p \to q$ é igual à de $\neg p \lor q$ (confira: as duas só dão F quando $p$ é V e $q$ é F). Aplicando De Morgan:

$$\neg(p \to q) \;\equiv\; \neg(\neg p \lor q) \;\equiv\; p \land \neg q$$

Ou seja: a negação de "se $p$, então $q$" não é "se $p$, então não $q$". É "$p$ e não $q$". Para derrubar "se passar no vestibular, ganha a bicicleta", é preciso alguém que passou **e** não ganhou.

## De volta às provas

No [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), na prova de que $\sqrt{2}$ é irracional, há uma passagem rápida: "$a^2$ é par, e por isso $a$ também é par (o quadrado de um ímpar é ímpar)". Aquele parêntese era uma contrapositiva, e agora dá para ver isso por inteiro.

**Teorema.** Se $a$ é um inteiro e $a^2$ é par, então $a$ é par.

Provar isso direto é desajeitado: saber que $a^2 = 2k$ não diz muito sobre $a$. Então provamos a contrapositiva, que é equivalente: **se $a$ é ímpar, então $a^2$ é ímpar.**

**Prova.** Um ímpar deixa resto $1$ na divisão por $2$, então se escreve $a = 2k + 1$, com $k$ inteiro. Pela distributividade,

$$a^2 = (2k + 1)(2k + 1) = 4k^2 + 4k + 1 = 2 \cdot (2k^2 + 2k) + 1$$

que é o dobro de um inteiro mais $1$, ou seja, ímpar. $\blacksquare$

Como a contrapositiva é equivalente à original, o teorema está provado.

### A prova por absurdo

A mesma prova de $\sqrt{2}$ começa com "vamos supor o contrário". Esse é outro tipo de prova, a **prova por absurdo** (ou por contradição).

Uma **contradição** é uma proposição que é falsa em todas as linhas da tabela, como $q \land \neg q$: nenhuma coisa é verdadeira e falsa ao mesmo tempo. A prova por absurdo funciona assim. Queremos provar $p$. Supomos $\neg p$ e, a partir daí, chegamos a uma contradição. Como de uma suposição verdadeira só se tiram consequências verdadeiras, e a contradição é falsa, a suposição $\neg p$ é que estava errada. Logo, $p$ é verdadeira.

Na prova de $\sqrt{2}$, o $p$ é "$\sqrt{2}$ é irracional". Supomos o contrário, $\sqrt{2} = \frac{a}{b}$ com a fração simplificada, e chegamos a "$a$ e $b$ são pares", ou seja, a fração **não** estava simplificada. Com $q$ sendo "a fração está simplificada", chegamos a $q \land \neg q$. Absurdo.

As peças eram as mesmas desde o começo da trilha. Agora elas têm nome.

## Lógica no código

> **Para programadores: `and`, `or` e `not`**
>
> A condição de um `if` é uma proposição. Em Python, os conectivos são `and` ($\land$), `or` ($\lor$) e `not` ($\neg$), e o resultado é `True` ou `False`. Dá para gerar as tabelas deste artigo com a função `product`, do módulo `itertools`, que lista todas as combinações:
>
> ```python
> >>> from itertools import product
> >>> for p, q in product([True, False], repeat=2):
> ...     print(p, q, p and q, p or q, p != q)
> ...
> True True True True False
> True False False True True
> False True False True True
> False False False False False
> ```
>
> A última coluna é o ou exclusivo: entre dois valores lógicos, "diferentes" é exatamente $p \oplus q$. Já a implicação não tem operador próprio, e se escreve `not p or q`, pela equivalência que vimos.
>
> **Curto-circuito.** O `and` só avalia o segundo lado se o primeiro for verdadeiro, e o `or` só avalia o segundo se o primeiro for falso. Se o primeiro lado já decide a resposta, o segundo nem roda. É isso que torna seguro escrever:
>
> ```python
> >>> x = 0
> >>> x != 0 and 10 / x > 1
> False
> ```
>
> Como `x != 0` é falso, a divisão por zero nunca acontece. Invertendo a ordem, `10 / x > 1 and x != 0` dá erro. Pela tabela, $p \land q$ e $q \land p$ são equivalentes; no código, a ordem importa.
>
> Um detalhe: com valores que não são `True` ou `False`, o `and` e o `or` devolvem um dos próprios operandos, e não um valor lógico. `0 or 5` dá `5`, e `'' or 'anônimo'` dá `'anônimo'`, porque o Python trata o zero e o texto vazio como falsos.
>
> **Negar uma condição.** De Morgan é a ferramenta do dia a dia para limpar um `if`. Uma regra de entrada "maior de idade e com ingresso" se nega assim:
>
> ```python
> >>> idade, tem_ingresso = 20, False
> >>> not (idade >= 18 and tem_ingresso)
> True
> >>> idade < 18 or not tem_ingresso
> True
> ```
>
> O erro clássico é negar as duas partes e esquecer de trocar o `and` por `or`.

## As cartas, de novo

Agora temos tudo para resolver o problema do começo. A regra é uma implicação:

$$\underbrace{\text{vogal de um lado}}_{p} \to \underbrace{\text{par do outro}}_{q}$$

E ela só é falsa num caso: uma carta com $p$ verdadeira e $q$ falsa, ou seja, uma vogal com um ímpar. A pergunta das cartas é, no fundo: qual carta pode esconder uma vogal com um ímpar?

- **A:** é uma vogal ($p$ é V). Se tiver um ímpar atrás, a regra cai. **Precisa virar.**
- **D:** não é vogal ($p$ é F). Com a hipótese falsa, a implicação é verdadeira, tenha o que tiver atrás. Não precisa virar.
- **4:** é par ($q$ é V). Com a conclusão verdadeira, a implicação é verdadeira, seja a letra uma vogal ou não. Não precisa virar.
- **7:** é ímpar ($q$ é F). Se tiver uma vogal atrás, é justamente o caso que derruba a regra. **Precisa virar.**

A resposta é **A e 7**.

A carta $7$ é a contrapositiva em ação. A regra "se vogal, então par" equivale a "se ímpar, então consoante", e o $7$ é o ímpar que precisa ser conferido. Já o $4$, que quase todo mundo vira, testa a recíproca, "se par, então vogal", que a regra nunca afirmou. Na tabela que Wason e Shapiro reuniram, a escolha mais comum, de 59 dos 128 estudantes, foi exatamente essa: a carta da hipótese e a da conclusão. Viramos as cartas que podem **confirmar** a regra, e esquecemos a que pode **derrubá-la**.

O curioso é que o mesmo problema fica fácil quando o assunto é do dia a dia. No mesmo artigo de 1971, com a regra "toda vez que vou a Manchester, vou de carro" e cartas com cidades e meios de transporte, 10 dos 16 estudantes acertaram, contra 2 de 16 na versão com letras e números. A lógica é idêntica. O que muda é que, com as cidades, a gente para de olhar para as cartas e começa a pensar em quem quebraria a regra.

## Resumo

| Conectivo | Símbolo | É verdadeiro quando |
|---|---|---|
| negação | $\neg p$ | $p$ é falsa |
| conjunção ("e") | $p \land q$ | as duas são verdadeiras |
| disjunção ("ou") | $p \lor q$ | pelo menos uma é verdadeira |
| ou exclusivo | $p \oplus q$ | exatamente uma é verdadeira |
| implicação | $p \to q$ | não é o caso de $p$ V e $q$ F |
| bicondicional | $p \leftrightarrow q$ | as duas têm o mesmo valor |

- Uma **proposição** é uma frase que é verdadeira ou falsa. Pergunta, ordem e frase com uma letra sem valor não são.
- Com $n$ proposições, a tabela-verdade tem $2^n$ linhas.
- Duas proposições são **equivalentes** ($\equiv$) quando têm a mesma coluna na tabela.
- $p \to q \equiv \neg q \to \neg p$ (contrapositiva). A recíproca, $q \to p$, **não** é equivalente.
- Leis de De Morgan: $\neg(p \land q) \equiv \neg p \lor \neg q$ e $\neg(p \lor q) \equiv \neg p \land \neg q$.
- $\neg(p \to q) \equiv p \land \neg q$.
- Prova pela contrapositiva: para provar $p \to q$, prove $\neg q \to \neg p$. Prova por absurdo: suponha $\neg p$ e chegue a uma contradição.

## Exercícios

1. Quais frases são proposições? Para as que forem, diga o valor lógico. a) "$91$ é primo." b) "Quanto é $7 \cdot 13$?" c) "$x^2 \geq 0$ para todo real $x$." d) "$x > 3$."

   ::: resposta
   a) Proposição, falsa: $91 = 7 \cdot 13$. b) Não é proposição, é pergunta. c) Proposição, verdadeira (um quadrado nunca é negativo). d) Não é proposição, porque depende do valor de $x$.
   :::

2. Quantas linhas tem a tabela-verdade de uma proposição composta com $5$ proposições simples?

   ::: resposta
   $2^5 = 32$ linhas.
   :::

3. Monte a tabela-verdade de $\neg(p \lor q)$ e de $\neg p \land \neg q$, e conclua a segunda lei de De Morgan.

   ::: resposta
   Nas linhas VV, VF, FV e FF, a coluna de $p \lor q$ é V, V, V, F, e a de $\neg(p \lor q)$ é F, F, F, V. Já $\neg p$ é F, F, V, V e $\neg q$ é F, V, F, V, então $\neg p \land \neg q$ é F, F, F, V. As duas colunas são iguais em todas as linhas, então $\neg(p \lor q) \equiv \neg p \land \neg q$.
   :::

4. Escreva a recíproca e a contrapositiva de "se um número termina em $0$, então ele é divisível por $5$". Qual delas é verdadeira?

   ::: resposta
   Recíproca: "se um número é divisível por $5$, então termina em $0$". É falsa: $15$. Contrapositiva: "se um número não é divisível por $5$, então não termina em $0$". É verdadeira, porque é equivalente à original, que é verdadeira pelo critério de divisibilidade por $5$.
   :::

5. Negue a frase "todo dia que chove, eu levo guarda-chuva", pensando nela como "se chove, então levo guarda-chuva".

   ::: resposta
   Pela regra $\neg(p \to q) \equiv p \land \neg q$: "choveu e eu não levei guarda-chuva" (em algum dia). A negação **não** é "se chove, não levo guarda-chuva".
   :::

6. Prove, pela contrapositiva, que se $n^2$ é ímpar, então $n$ é ímpar ($n$ inteiro).

   ::: resposta
   A contrapositiva é "se $n$ é par, então $n^2$ é par". Se $n = 2k$, então $n^2 = 4k^2 = 2 \cdot (2k^2)$, que é par. Como a contrapositiva é equivalente à original, a original está provada.
   :::

7. Por que `lista and lista[0] > 0` não dá erro com uma lista vazia, em Python?

   ::: resposta
   A lista vazia é tratada como falsa, e o `and` não avalia o segundo lado quando o primeiro é falso (curto-circuito). Por isso `lista[0]` nunca é acessado, e a expressão devolve a própria lista vazia, `[]`.
   :::

8. Agora com cartas que têm uma cidade de um lado e um meio de transporte do outro. Regra: "se a viagem é para Manchester, foi de carro". As cartas mostram Manchester, Leeds, carro e trem. Quais você vira?

   ::: resposta
   Manchester (a hipótese) e trem (a negação da conclusão). Leeds tem hipótese falsa, e carro tem conclusão verdadeira: em nenhuma das duas a regra pode falhar.
   :::

## Concluindo

As quatro cartas da abertura parecem um problema de atenção, mas são um problema de implicação. A frase "se $p$, então $q$" só é falsa quando $p$ é verdadeira e $q$ é falsa, e ela diz o mesmo que a contrapositiva, e não o mesmo que a recíproca. Quem vira o $4$ está testando a recíproca. Quem vira o $7$ está testando a contrapositiva.

Essas mesmas peças estavam em todas as provas da trilha, da irracionalidade de $\sqrt{2}$ ao "se, e somente se" do ponto flutuante. E elas estão em todo `if` que você escreve: negar uma condição com De Morgan, ou pôr a parte que protege na frente por causa do curto-circuito, é lógica aplicada.

Boole tratou o raciocínio como uma álgebra de dois valores, $0$ e $1$. No próximo artigo, sobre portas lógicas, esses dois valores viram dois estados de um circuito elétrico, os conectivos viram peças de hardware, e o ou exclusivo, junto com o "e", vai somar dois bits.

Até a próxima!

## Fontes

- [Wason e Shapiro (1971), *Natural and contrived experience in a reasoning problem*](https://iphils.uj.edu.pl/~a.trybus/classes/logic/cs/15.Wason.Natural.And.Contrived.Reasoning.pdf), *Quarterly Journal of Experimental Psychology*, 23: 5 acertos em 128 nos experimentos anteriores, 59 escolhendo hipótese e conclusão, e 2 de 16 contra 10 de 16 no experimento com Manchester.
- [Universidade de Sussex, material de aula sobre a tarefa de Wason](https://users.sussex.ac.uk/~grahamh/RM1web/Wason%20materials2010.pdf): as cartas A, D, 4 e 7, a resposta A e 7 e o erro mais comum.
- [MacTutor, biografia de George Boole](https://mathshistory.st-andrews.ac.uk/Biographies/Boole/): datas, formação autodidata, escola aos 19 anos, Cork em 1849 e *As leis do pensamento* (1854).
- [MacTutor, biografia de Augustus De Morgan](https://mathshistory.st-andrews.ac.uk/Biographies/De_Morgan/): De Morgan e as leis que levam o seu nome.
- [Stanford Encyclopedia of Philosophy, George Boole](https://plato.stanford.edu/entries/boole/): a briga entre De Morgan e Hamilton, o livro de 1847, a lei $x^2 = x$ e a soma só entre classes sem elementos em comum.
- [Stanford Encyclopedia of Philosophy, a tradição da álgebra da lógica](https://plato.stanford.edu/entries/algebra-logic-tradition/): os livros de Boole e De Morgan em 1847 e a proposta de Jevons, em 1863, de um "ou" inclusivo, recusada por Boole.
- [Stanford Encyclopedia of Philosophy, lógica proposicional](https://plato.stanford.edu/entries/logic-propositional/): a tabela da implicação, a equivalência com $\neg p \lor q$ e as $2^n$ linhas.
- [Documentação do Python, operações booleanas](https://docs.python.org/pt-br/3/library/stdtypes.html): `and`, `or` e `not`, o curto-circuito e os valores tratados como falsos.
- Gelson Iezzi e Carlos Murakami, *Fundamentos de Matemática Elementar*, vol. 1 (Conjuntos e funções), Atual, cap. I (Noções de lógica): proposições, negação, conectivos, condicionais, tautologias e quantificadores.
