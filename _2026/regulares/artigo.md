---
titulo: "Como o site sabe que isso parece um e-mail? Linguagens regulares e expressões regulares"
slug: como-o-site-sabe-que-isso-parece-um-email-linguagens-regulares-e-expressoes-regulares
descricao: "Linguagem como conjunto de palavras, as três operações, expressões regulares, o módulo re do Python e o que nenhuma delas consegue conferir."
serie: computacao
ordem: 9
tags: [ciência da computação]
requisitos: [o-que-uma-catraca-consegue-lembrar-automatos-finitos, quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade]
data: "2027-02-01"
status: pronto
---

Você digita `ana@site.com` no campo de cadastro e nada acontece. Digita `ana@site` e aparece um aviso vermelho: "e-mail inválido". Tudo isso antes de o site ter mandado qualquer coisa para o servidor.

Como ele sabe? Não foi até a sua caixa de entrada conferir. Ele só olhou a **forma** do que você escreveu: alguma coisa, depois uma arroba, depois alguma coisa, um ponto e mais alguma coisa. Essa descrição de forma é uma **expressão regular**, e ela roda tão depressa que você nunca percebe.

Só que a mesma ferramenta que confere e-mails em microssegundos não consegue conferir se os parênteses de uma conta estão balanceados. No artigo sobre [autômatos finitos](/articles/o-que-uma-catraca-consegue-lembrar-automatos-finitos), vimos que nenhuma máquina de estados faz isso. Agora vamos descobrir por que as duas coisas têm a mesma força, e o que fazer com esse fato no dia a dia.

## Linguagem é um conjunto de palavras

Primeiro, uma revisão rápida. Um **alfabeto** $\Sigma$ é um conjunto finito de símbolos, e uma **palavra** é uma sequência finita deles, como $0110$ sobre $\{0, 1\}$. A palavra vazia é $\varepsilon$. Uma **linguagem** é um conjunto de palavras, e uma linguagem é **regular** quando algum autômato finito a reconhece.

Linguagens são conjuntos, então se pode fazer com elas o que se faz com conjuntos. Três operações bastam para tudo o que vem adiante. Vamos usar duas linguagens pequenas sobre $\{0, 1\}$:

$$L = \{0,\ 11\} \qquad M = \{1,\ 00\}$$

**União.** É a que você já conhece, $L \cup M$: as palavras que estão em $L$ ou em $M$ (o "ou" de sempre, [inclusivo](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade)). Aqui, $L \cup M = \{0,\ 11,\ 1,\ 00\}$.

**Concatenação.** Escolha uma palavra de $L$, escreva uma de $M$ logo depois dela, lado a lado, e você tem uma palavra de $L \cdot M$. Todas as combinações:

$$L \cdot M = \{01,\ 000,\ 111,\ 1100\}$$

Pegamos $0$ com $1$ e com $00$, depois $11$ com $1$ e com $00$. A ordem importa: $M \cdot L = \{10,\ 111,\ 000,\ 0011\}$ é outro conjunto.

**Estrela.** A terceira operação repete. O conjunto $L^*$ reúne todas as palavras que se formam colando **zero ou mais** palavras de $L$, na quantidade que você quiser:

$$L^* = \{\varepsilon,\ 0,\ 11,\ 00,\ 011,\ 110,\ 1111,\ 000,\ \dots\}$$

A palavra vazia está sempre lá, porque zero palavras coladas dão $\varepsilon$. E o conjunto é infinito, mesmo que $L$ tenha só duas palavras. (O asterisco aqui não tem relação com o de $\mathbb{N}^*$, que tira o zero. É a mesma marca para outra coisa.) Esse sinal se chama **estrela de Kleene**, em homenagem ao lógico Stephen Kleene, de quem falamos adiante.

Um caso que vai servir muito: se $\Sigma = \{0, 1\}$, então $\Sigma^*$ é o conjunto de **todas** as palavras sobre $\Sigma$, de qualquer tamanho.

## Expressão regular: descrever uma linguagem escrevendo

Escrever conjuntos com chaves e reticências cansa e deixa dúvida. A saída é uma notação curta que diz como montar a linguagem a partir das três operações. É a **expressão regular**.

As regras são poucas:

- um símbolo $a$ do alfabeto, sozinho, descreve a linguagem $\{a\}$;
- $\varepsilon$ descreve $\{\varepsilon\}$;
- se $R$ e $S$ são expressões, então $R \cup S$ descreve a união das duas linguagens, $R S$ descreve a concatenação (aqui, escrever lado a lado quer dizer concatenar, e não multiplicar) e $R^*$ descreve a estrela.

A estrela se aplica antes da concatenação, que se aplica antes da união, e parênteses mudam isso. Parece o que acontece em $2 + 3 \cdot 4^2$: o expoente primeiro, depois o produto, depois a soma.

Alguns exemplos sobre $\{0, 1\}$:

| Expressão | Linguagem que descreve |
|---|---|
| $0 \cup 1$ | só as palavras $0$ e $1$ |
| $(0 \cup 1)^*$ | todas as palavras, que é o $\Sigma^*$ |
| $(0 \cup 1)^* 1$ | as palavras que terminam em $1$ |
| $1^*$ | $\varepsilon$, $1$, $11$, $111$, ... |
| $0^* 1 0^*$ | as palavras com exatamente um $1$ |
| $0^*(1 0^* 1 0^*)^*$ | as palavras com uma quantidade **par** de $1$ |

A última merece uma leitura devagar. Zeros no começo, em quantidade qualquer. Depois, zero ou mais blocos, cada bloco com dois uns e zeros entre e depois deles. Como cada bloco gasta dois uns, a quantidade total é sempre par. Conhecemos essa linguagem: é a que o autômato de $P$ e $I$ dos autômatos finitos, aceitava.

Outro detalhe: nenhuma dessas expressões é um programa. Ela não diz *como* procurar, só *o que* procurar. Quem decide como conferir é outra pessoa, e vamos chegar nela.

## A mesma linguagem de dois jeitos

Cada expressão acima descreve uma linguagem regular? A resposta é sim, e vale também ao contrário: toda linguagem que um autômato finito reconhece tem uma expressão regular. Autômatos finitos e expressões regulares têm o **mesmo poder**. Esse resultado costuma levar o nome de Kleene, e a prova geral vai ficar de fora deste artigo. O que dá para fazer é ver o caminho por exemplos, nos dois sentidos.

### Da expressão ao autômato

Pegue $(0 \cup 1)^* 1$, as palavras que terminam em $1$. Para decidir, a máquina só precisa lembrar uma coisa: o último símbolo lido foi $1$ ou não? Dois estados: $A$ (o último não foi $1$, ou ainda não leu nada) e $B$ (o último foi $1$).

![Dois estados em coluna, A no alto e B embaixo. A tem um laço com 0 e é o estado inicial. Uma seta com 1 leva de A a B, e uma seta com 0 volta de B a A. B tem um laço com 1 e é o estado de aceitação, de círculo duplo.](imagens/termina_em_1.svg)

*Qualquer 1 leva a B, qualquer 0 leva a A. Se a palavra acabar em B, o último símbolo foi 1.*

O mesmo vale para as outras: cada expressão sugere os estados que a máquina precisa. Para uma expressão qualquer existe uma construção que monta o autômato peça por peça, uma para cada operação. Foi Ken Thompson quem a descreveu, num artigo de 1968.

### Do autômato à expressão

Voltemos ao autômato dos autômatos finitos, aquele de três estados que aceita os binários múltiplos de $3$, com os restos $r_0$, $r_1$ e $r_2$. Para achar a expressão, pense nos caminhos que saem de $r_0$ e voltam a $r_0$, já que é lá que a máquina começa e aceita.

Há dois jeitos de fazer uma volta completa:

- ler um $0$, e ficar em $r_0$;
- ler um $1$, que leva a $r_1$; de $r_1$, o único caminho que não sai direto para $r_0$ é um $0$, que leva a $r_2$; em $r_2$ pode-se ler $1$ quantas vezes quiser, e um $0$ leva de volta a $r_1$; por fim, um $1$ em $r_1$ fecha a volta em $r_0$.

O miolo, o "vai para $r_2$, fica por lá e volta", é $0 1^* 0$. Pode se repetir quantas vezes você quiser, antes do $1$ final. Então uma volta é $1 (0 1^* 0)^* 1$, e a expressão completa é

$$\big(0 \cup 1(0 1^* 0)^* 1\big)^*$$

Parece hieróglifo, mas lido em voz alta é a história do autômato. E não precisa confiar: na seção do Python você vai testar essa expressão contra os dez mil primeiros naturais.

## Na prática: o módulo `re` do Python

Quase toda linguagem de programação tem expressões regulares, mas escritas com letras do teclado. Em vez de $\cup$, usa-se a barra `|`. A estrela é o próprio `*`. Em Python, o módulo `re` faz o serviço.

```python
>>> import re
>>> bool(re.fullmatch(r"(0|1[01]*)", "1011"))
True
>>> bool(re.fullmatch(r"(0|1[01]*)", "0110"))
False
```

Essa expressão descreve os números em binário escritos sem zeros à esquerda: ou o próprio `0`, ou um `1` seguido de zeros e uns à vontade.

A função `re.fullmatch` pergunta se a palavra **inteira** pertence à linguagem da expressão, que é exatamente o que um autômato faz. (A função `re.search`, ao contrário, procura a expressão em *qualquer pedaço* do texto, o que é outra pergunta.) O `r` antes das aspas deixa as barras invertidas passarem sem mudança.

Agora a expressão do múltiplo de $3$, com a mesma estrutura da fórmula, trocando $\cup$ por `|`:

```python
>>> multiplo3 = r"(0|1(01*0)*1)*"
>>> bool(re.fullmatch(multiplo3, "10010"))
True
>>> bool(re.fullmatch(multiplo3, "1101"))
False
>>> all(bool(re.fullmatch(multiplo3, bin(n)[2:])) == (n % 3 == 0)
...     for n in range(10_000))
True
```

O $10010$ é o $18$, que é múltiplo de $3$, e o $1101$ é o $13$, que não é. O último teste confere a expressão contra o operador de resto, nos dez mil primeiros naturais. Ele não substitui a justificativa da seção anterior, mas pega um erro de digitação na hora.

### As abreviações

Quem escreve expressão à mão logo enjoa de repetir. Por isso as ferramentas ganharam abreviações, e todas elas se desmontam nas três operações:

| Escreve | Quer dizer | Em notação de conjuntos |
|:---:|---|---|
| `R+` | uma ou mais repetições de `R` | $R R^*$ |
| `R?` | `R` zero ou uma vez | $R \cup \varepsilon$ |
| `[abc]` | um símbolo qualquer da lista | $a \cup b \cup c$ |
| `[0-9]` | um algarismo | $0 \cup 1 \cup \dots \cup 9$ |
| `.` | qualquer caractere, menos a quebra de linha | a união de todos eles |
| `R{3}` | `R` exatamente três vezes | $R R R$ |

Nada disso aumenta o poder. É só açúcar: tudo o que se escreve com as abreviações se escreve só com união, concatenação e estrela, mais comprido.

### E-mails e datas

Voltemos ao campo de cadastro. Um jeito simples de descrever "parece um e-mail":

```python
>>> email = r"[^@\s]+@[^@\s]+\.[^@\s]+"
>>> [bool(re.fullmatch(email, s)) for s in ("ana@site.com.br", "ana@site", "ana@@site.com")]
[True, False, False]
```

Em `[^@\s]`, o acento circunflexo logo depois do colchete inverte a lista: qualquer caractere **exceto** a arroba e o espaço em branco (`\s`). A expressão lê: um ou mais desses, uma arroba, um ou mais desses, um ponto (com barra invertida, porque o ponto sozinho é "qualquer caractere") e mais um ou mais desses.

Repare no que ela confere: a **forma**. `x@y.z` passa, e não existe garantia nenhuma de que alguém leia aquela caixa. A única prova de que um e-mail funciona é mandar uma mensagem. O que as regras do mundo real dizem sobre endereços também é mais estranho do que parece, de modo que tentar descrever "o e-mail perfeito" quase sempre rejeita alguém que existe. Por isso a recomendação é conferir só o essencial e confirmar pelo envio.

As datas pedem outro cuidado.

```python
>>> data = r"[0-9]{2}/[0-9]{2}/[0-9]{4}"
>>> bool(re.fullmatch(data, "25/01/2027")), bool(re.fullmatch(data, "31/02/2027"))
(True, True)
```

O dia 31 de fevereiro tem a forma certa e não existe. Se você quiser que o dia fique entre $01$ e $31$, dá para escrever isso na expressão. Se quiser barrar fevereiro com 31, abril com 31 e anos bissextos, a expressão fica monstruosa, e o jeito sensato é entregar o resto da conferência para quem conhece o calendário:

```python
>>> import datetime
>>> try:
...     datetime.date(2027, 2, 31)
... except ValueError:
...     print("data inexistente")
data inexistente
```

Divisão de trabalho: a expressão regular confere se a forma cabe num autômato, e o resto é com um programa de verdade.

## O que as linguagens regulares não conseguem

Nos autômatos finitos provamos que nenhum autômato finito reconhece os parênteses balanceados. A mesma prova serve para uma linguagem mais limpa, que costuma ser o exemplo-padrão: as palavras com $n$ zeros seguidos de $n$ uns, que se escreve $\{0^n 1^n \mid n \in \mathbb{N}\}$ (o expoente quer dizer repetir o símbolo $n$ vezes). Fazem parte dela $\varepsilon$, $01$, $0011$ e $000111$. Ficam de fora $0$, $011$ e $0101$.

Por que um autômato falha? Para conferir que os uns são tantos quanto os zeros, é preciso **contar** os zeros, e a contagem não tem limite. Um autômato com $p$ estados só lembra, no máximo, $p$ situações diferentes.

A ideia por trás disso, em contagem de estados, é a seguinte. Suponha que um autômato com $p$ estados aceita uma palavra de $p$ símbolos ou mais. Ao ler os primeiros $p$ símbolos, ele passa por $p + 1$ estados, contando o inicial, e pela casa dos pombos algum estado aparece duas vezes. Entre as duas visitas a máquina deu uma **volta**. E se uma volta foi possível, dá para repeti-la quantas vezes quiser, ou pulá-la, que a máquina termina no mesmo estado final e a palavra continua aceita.

Agora é só aplicar na linguagem de $0^n 1^n$. Escolha $n = p$, de modo que a palavra $0^p 1^p$ tenha a volta inteira dentro dos zeros. Repita a volta uma vez a mais, e a máquina passa a aceitar uma palavra com **mais zeros do que uns**, que não pertence à linguagem. Contradição: o autômato não existe. Essa ideia tem nome, **lema do bombeamento**, e a prova rigorosa fica nos livros (o de Sipser, por exemplo, tem um capítulo sobre ele).

Daqui sai uma consequência para quem programa. Uma expressão regular, no sentido do artigo, **nunca** vai conferir parênteses balanceados nem a estrutura de um HTML com marcas dentro de marcas. Se o problema pede contar sem limite, precisa de outra ferramenta, como um analisador de verdade.

Existe um detalhe aqui. As bibliotecas de expressões regulares foram além da teoria: o recurso de **referência anterior** (`\1`, que repete o que um grupo já casou) permite descrever coisas que nenhuma linguagem regular descreve, e por isso, na teoria, expressões com ele já não são expressões regulares. A diferença tem preço, como o quadro a seguir mostra.

> **Para programadores: o dia em que a expressão ficou exponencial**
>
> Há dois jeitos de rodar uma expressão regular. O primeiro, o do autômato, lê a palavra uma vez e, a cada símbolo, guarda o *conjunto* de estados em que a máquina poderia estar. O tempo cresce na proporção do tamanho da entrada.
>
> O segundo, que muitas linguagens usam, é o **backtracking**: tenta um caminho, e se der errado volta atrás e tenta outro. É o método que permite recursos como a referência anterior, mas, no pior caso, o número de caminhos a testar é exponencial.
>
> O exemplo clássico é a expressão em que `a?` se repete $n$ vezes, seguida de $n$ letras `a`, aplicada à palavra com $n$ letras `a`. Para $n = 3$, é `a?a?a?aaa`. A palavra é aceita, mas o backtracking tenta primeiro usar cada `a?`, e só descobre o erro mais tarde.
>
> ```text
> import re, time
> for n in (16, 18, 20, 22):
>     padrao = re.compile("a?" * n + "a" * n)
>     inicio = time.perf_counter()
>     padrao.fullmatch("a" * n)
>     print(n, time.perf_counter() - inicio)
> ```
>
> Rodando esse trecho no Python 3.15, o tempo foi de uns $0{,}002$ segundo com $n = 16$ e de uns $0{,}2$ segundo com $n = 22$: cada dois `a` a mais multiplicam o tempo por quatro, ou seja, ele dobra a cada acréscimo de uma letra. Russ Cox mediu o mesmo caso em Perl com $n = 29$ e passou de um minuto, contra vinte microssegundos do método do autômato.
>
> A moral prática: uma expressão aplicada a texto que **vem do usuário** pode ficar lenta demais, e basta uma entrada bem escolhida. Prefira expressões simples, sem repetições dentro de repetições.

## De onde vem tudo isso

A ideia nasceu da teoria. Em 1951, o lógico americano Stephen Kleene passou o verão na RAND Corporation e escreveu um relatório com a pergunta que aparece lá: a que tipos de acontecimento pode reagir um autômato finito, ao parar num certo estado? Os "eventos regulares" dele são o ancestral das linguagens regulares.

Quem levou a ideia para os programadores foi Ken Thompson, que a usou no editor de texto QED, do sistema CTSS, e publicou em 1968, na *Communications of the ACM*, o método de busca que descrevemos acima. Dali vieram as ferramentas do Unix: no fim dos anos 1970, expressões regulares estavam no `ed`, no `sed`, no `grep`, no `awk` e no `lex`.

## Resumo

| Ideia | O que quer dizer |
|---|---|
| Linguagem | conjunto de palavras sobre um alfabeto |
| União $L \cup M$ | palavras que estão em $L$ ou em $M$ |
| Concatenação $L \cdot M$ | uma palavra de $L$ seguida de uma de $M$ |
| Estrela $L^*$ | zero ou mais palavras de $L$ coladas |
| Expressão regular | descrição de uma linguagem com as três operações |
| Teorema de Kleene | autômatos finitos e expressões regulares têm o mesmo poder |
| `+`, `?`, `[ ]`, `.` | abreviações; não aumentam o poder |
| $0^n 1^n$ | linguagem que nenhum autômato finito (e nenhuma expressão regular) descreve |
| Backtracking | jeito de rodar a expressão que pode ficar exponencial |

## Exercícios

1. Sejam $L = \{a, bb\}$ e $M = \{c\}$. Escreva $L \cdot M$ e $M \cdot L$.

   ::: resposta
   $L \cdot M = \{ac,\ bbc\}$ e $M \cdot L = \{ca,\ cbb\}$. A ordem muda o resultado.
   :::

2. Quantas palavras tem $L \cdot M$ se $L$ tem $4$ palavras e $M$ tem $3$, supondo que nenhuma combinação se repita?

   ::: resposta
   Cada uma das $4$ palavras de $L$ se junta a cada uma das $3$ de $M$, e dão $4 \cdot 3 = 12$ palavras.
   :::

3. Descreva em palavras a linguagem de $(0 \cup 1)^* 0 0$, sobre $\{0, 1\}$.

   ::: resposta
   São as palavras que terminam em $00$: qualquer coisa, seguida de dois zeros. Por exemplo, $00$, $100$ e $11000$.
   :::

4. Escreva uma expressão regular para as palavras sobre $\{0, 1\}$ que **começam** com $1$ e terminam com $0$.

   ::: resposta
   $1 (0 \cup 1)^* 0$. O $1$ do começo, qualquer miolo, e o $0$ final. (Note que a palavra $10$ já serve: o miolo pode ser vazio.)
   :::

5. Reescreva `ab+c?` usando só união, concatenação e estrela.

   ::: resposta
   `b+` é $b b^*$ e `c?` é $c \cup \varepsilon$. A expressão fica $a\, b\, b^* (c \cup \varepsilon)$.
   :::

6. A expressão `[0-9]{3}-[0-9]{4}` descreve que tipo de texto? Dê uma palavra que ela aceita e uma que rejeita.

   ::: resposta
   Três algarismos, um hífen e quatro algarismos, como um telefone sem o código de área. Aceita `555-0123`. Rejeita `5550-123`, que tem o hífen no lugar errado.
   :::

7. A linguagem das palavras sobre $\{0, 1\}$ com **no máximo dois** zeros é regular? Por quê?

   ::: resposta
   É. A máquina só precisa contar até $2$ zeros, e conta num número fixo de estados: zero, um ou dois zeros lidos, mais um estado de erro. Como o limite é fixo, não há contagem sem teto. Uma expressão: $1^*(0 \cup \varepsilon)1^*(0 \cup \varepsilon)1^*$.
   :::

8. Por que `re.fullmatch(r"(0|1)*", s)` aceita qualquer palavra sobre $\{0, 1\}$ e rejeita a palavra `"102"`?

   ::: resposta
   A expressão descreve $\Sigma^*$ com $\Sigma = \{0, 1\}$, ou seja, todas as palavras feitas só de zeros e uns. A palavra $102$ tem o símbolo $2$, que não está no alfabeto.
   :::

## Concluindo

A pergunta do começo tinha duas pontas: como o site decide "parece um e-mail" tão depressa, e por que nenhuma expressão consegue conferir parênteses. Elas têm a mesma resposta. Uma expressão regular é um autômato finito escrito em outra notação, e um autômato finito só lembra uma quantidade fixa de situações. Confere forma em um passo por símbolo. Não conta sem limite.

Isso também explica o dia a dia. A expressão serve para a forma de um e-mail, de um telefone, de um CEP, e não serve para o que exige memória sem teto. E a escolha entre o autômato e o backtracking decide se um padrão parece inofensivo ou derruba o servidor.

Para ir além da forma, é preciso uma máquina com mais memória, e mais adiante na trilha a máquina de Turing mostra o que acontece quando a memória deixa de ter teto. Antes disso, voltamos à física: no próximo artigo, sobre eletricidade, vamos falar de carga, corrente e tensão.

Até a próxima!

## Fontes

- [Russ Cox, *Regular Expression Matching Can Be Simple And Fast*](https://swtch.com/~rsc/regexp/regexp1.html): a origem teórica das expressões, Thompson e o QED, as ferramentas do Unix, o caso exponencial do backtracking e a equivalência com os autômatos.
- [Kleene, *Representation of Events in Nerve Nets and Finite Automata* (RAND, 1951)](https://www.rand.org/pubs/research_memoranda/RM704.html): a pergunta do relatório de 1951.
- [MacTutor, biografia de Kleene](https://mathshistory.st-andrews.ac.uk/Biographies/Kleene/): o verão de 1951 na RAND.
- [Documentação do Python: módulo `re`](https://docs.python.org/3/library/re.html): sintaxe de `|`, `*`, `+`, `?`, `.`, `[ ]`, `{m}`, `fullmatch` e quantificadores gulosos.
- [Thompson, *Regular expression search algorithm*, *Communications of the ACM* 11(6), 1968](https://doi.org/10.1145/363347.363387): o método de busca por expressão regular.
- Sipser, *Uma Introdução à Teoria da Computação*, capítulo 1 (Linguagens regulares): operações regulares, expressões regulares e o lema do bombeamento.
