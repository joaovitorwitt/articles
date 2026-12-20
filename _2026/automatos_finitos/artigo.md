---
titulo: "O que uma catraca consegue lembrar? Autômatos finitos"
slug: o-que-uma-catraca-consegue-lembrar-automatos-finitos
descricao: "Estados, transições e palavras: como uma máquina de três estados descobre se um número em binário é divisível por 3, e o que nenhuma delas consegue."
serie: computacao
ordem: 7
tags: [ciência da computação]
requisitos: [os-axiomas-por-tras-da-aritmetica, os-atomos-da-aritmetica-divisibilidade-e-numeros-primos, por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade, o-que-o-taximetro-calcula-funcoes-e-graficos]
data: "2026-12-19"
status: pronto
---

Uma catraca de ônibus ou de metrô está sempre numa de duas situações: trancada ou destrancada. Você encosta o cartão (ou põe a ficha) e ela destranca. Você empurra, passa, e ela tranca de novo.

Ela não sabe quantas pessoas passaram hoje nem quem foi a última. Tudo o que ela "lembra" é em qual das duas situações está, e isso basta para fazer o serviço direito.

Até onde dá para ir com uma memória tão pequena? Bem mais longe do que parece. Uma máquina com três situações consegue ler um número em binário, de um milhão de bits se você quiser, e dizer se ele é divisível por $3$. Mas há perguntas bem simples que nenhuma máquina desse tipo responde, por maior que seja. Neste artigo vamos ver as duas coisas e provar ambas.

## Máquinas que só lembram o estado

A ideia de descrever uma máquina pelas situações em que ela pode estar é do século XX. Em 1936, o inglês Alan Turing imaginou uma máquina abstrata que passa de uma situação para outra seguindo um conjunto finito e preciso de regras. Ele queria saber o que pode ser calculado. A máquina de Turing não tem limite prévio para o quanto pode anotar enquanto trabalha.

Em 1943, Warren McCulloch e Walter Pitts, que estudavam o sistema nervoso, propuseram um modelo de redes de neurônios, uma das primeiras formas do que hoje chamamos de autômato finito. Em 1951, o matemático Stephen Kleene, num relatório para a RAND Corporation, perguntou a que tipos de acontecimentos essas redes, e qualquer autômato finito, conseguem reagir.

Em 1959, Michael Rabin e Dana Scott publicaram *Finite Automata and Their Decision Problems*. Eles observaram que a máquina de Turing é generosa demais para servir de modelo de um computador de verdade, porque não se sabe de antemão quanta anotação ela vai precisar. E estudaram máquinas com um número finito de estados que, no fim, só respondem "sim" ou "não". É essa versão que vamos usar.

## A catraca por dentro

Cada situação em que a máquina pode estar é um **estado**. A catraca tem dois: trancada, que vou chamar de $T$, e destrancada, $D$.

Duas coisas podem acontecer com ela: a ficha, $f$, e o empurrão, $e$. Cada acontecimento faz a catraca mudar de estado, ou ficar onde está. Essa mudança é uma **transição**. Juntando todas:

| Estado | com $f$ | com $e$ |
|:---:|:---:|:---:|
| $T$ | $D$ | $T$ |
| $D$ | $D$ | $T$ |

Leia a primeira linha assim: se a catraca está trancada e recebe uma ficha, destranca; se está trancada e alguém empurra, continua trancada. Essa é a **tabela de transição**.

A mesma informação pode ser desenhada. Cada estado vira um círculo, e cada transição, uma seta com o nome do que a provocou. Esse desenho é o **diagrama de estados**.

![Dois círculos, T à esquerda e D à direita. Uma seta com f vai de T para D, uma seta com e volta de D para T. Sobre T há um laço com e, e sobre D um laço com f. Uma seta sem origem aponta para T.](imagens/catraca.svg)

*A catraca. A seta que chega do nada marca onde ela começa.*

Repare nos dois laços. Pôr uma segunda ficha numa catraca destrancada não muda nada (e você perde a ficha). Empurrar uma catraca trancada também não.

## Alfabeto e palavra

Para o matemático, tanto faz se $f$ é uma ficha de metal ou um cartão. São só símbolos que chegam, um depois do outro.

Um **alfabeto** é um [conjunto](/articles/os-axiomas-por-tras-da-aritmetica) finito e não vazio de símbolos, e costuma ser escrito com a letra grega $\Sigma$ (sigma maiúsculo). O da catraca é $\Sigma = \{f, e\}$. O dos números em [binário](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario) é $\Sigma = \{0, 1\}$.

Uma **palavra** sobre um alfabeto é uma sequência finita de símbolos dele, escritos lado a lado. Com $\{0, 1\}$, são palavras $1$, $0110$ e $000$. Não precisa significar nada: aqui "palavra" é só a sequência. E lado a lado, neste artigo, quer dizer em sequência, e não multiplicação.

Existe também a palavra sem símbolo nenhum, a **palavra vazia**, escrita $\varepsilon$ (a letra grega épsilon, que aqui não tem nada a ver com o épsilon da máquina do [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula)). Ela é o que a catraca "leu" antes de qualquer coisa acontecer.

Um dia de catraca é uma palavra. Se alguém paga, passa e a pessoa seguinte tenta empurrar sem pagar, a palavra é $fee$. Seguindo a tabela a partir de $T$: a ficha leva a $D$, o empurrão leva a $T$, o outro empurrão deixa em $T$.

## A transição é uma função

A tabela de transição tem uma cara conhecida. Você entrega um estado e um símbolo, e ela devolve exatamente um estado. No [artigo de funções](/articles/o-que-o-taximetro-calcula-funcoes-e-graficos), isso tinha nome: **função**.

A diferença é que agora a entrada tem duas partes. Para dar conta disso, existe o **produto cartesiano**. Dados dois conjuntos $A$ e $B$, o produto $A \times B$ é o conjunto de todos os pares $(a, b)$ em que $a \in A$ e $b \in B$. (O sinal $\times$ é o mesmo da multiplicação, mas entre conjuntos ele faz pares.)

Se $Q = \{T, D\}$ é o conjunto dos estados da catraca, então

$$Q \times \Sigma = \{(T, f), (T, e), (D, f), (D, e)\}$$

A ordem dentro do par importa: o primeiro lugar é do estado, o segundo, do símbolo. E a quantidade de pares é o produto das quantidades. Cada um dos $2$ estados se junta a cada um dos $2$ símbolos, e são $2 \cdot 2 = 4$ pares, um para cada casa da tabela.

A transição é uma função desses pares para os estados, chamada de $\delta$ (delta minúsculo):

$$\delta: Q \times \Sigma \to Q$$

Em vez de $\delta((q, a))$, escrevemos $\delta(q, a)$. Na catraca, $\delta(T, f) = D$ e $\delta(D, e) = T$.

Como $\delta$ é uma função, não há dúvida sobre o que fazer: para cada estado e cada símbolo existe um próximo estado, e um só. Por isso se diz que a máquina é **determinística**. Existe uma versão que pode ter vários caminhos ao mesmo tempo, a não determinística, que o artigo de Rabin e Scott apresentou e que fica para outro dia.

## O autômato completo

Falta dizer duas coisas. A máquina precisa começar em algum lugar, o **estado inicial**. E, para responder "sim" ou "não", alguns estados são marcados como **estados de aceitação**.

**Definição.** Um **autômato finito determinístico** é formado por cinco coisas:

1. um conjunto finito $Q$ de estados;
2. um alfabeto $\Sigma$;
3. uma função de transição $\delta: Q \times \Sigma \to Q$;
4. um estado inicial $q_0$, que pertence a $Q$;
5. um conjunto $F$ de estados de aceitação, contido em $Q$.

(O número embaixo, em $q_0$, é um índice: serve só para dar nome, como em $x_0$.)

A máquina começa em $q_0$ e lê a palavra da esquerda para a direita, um símbolo por vez. A cada símbolo, aplica $\delta$ e muda de estado. Quando a palavra acaba, olhamos onde ela parou. Se for um estado de $F$, a palavra é **aceita**. Se não for, é rejeitada.

Dá para escrever isso sem falar em tempo. Chame de $E(w)$ o estado em que a máquina está depois de ler a palavra $w$. Então

$$E(\varepsilon) = q_0 \quad \text{e} \quad E(wa) = \delta\big(E(w), a\big)$$

em que $wa$ é a palavra $w$ seguida do símbolo $a$. É uma definição por recorrência, como a que usamos para as [potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes). A palavra $w$ é aceita quando $E(w) \in F$.

O conjunto de todas as palavras aceitas é a **linguagem** reconhecida pelo autômato. A máquina divide as palavras em dois grupos, as de dentro e as de fora, e isso é tudo o que ela faz.

### Um exemplo: contar par ou ímpar

Queremos aceitar as palavras de $0$ e $1$ que têm uma quantidade **par** de algarismos $1$. Contar os uns até o fim exigiria guardar um número que pode ficar enorme. Mas a pergunta não é quantos são, só se são pares.

Então bastam dois estados: $P$ (até agora, par) e $I$ (até agora, ímpar). Um $1$ troca de um para o outro, um $0$ não mexe. Começamos em $P$, porque zero é par, e $F = \{P\}$.

| Estado | lendo $0$ | lendo $1$ |
|:---:|:---:|:---:|
| $P$ (inicial, aceita) | $P$ | $I$ |
| $I$ | $I$ | $P$ |

Para a palavra $1011$, os estados são $P$, depois $I$, $I$, $P$ e $I$. Ela termina em $I$ e é rejeitada: tem três uns.

Repare na escolha que resolveu o problema. Cada estado é um resumo de tudo o que já foi lido, e o resumo guarda só o que ainda pode fazer diferença. Projetar um autômato é, quase sempre, descobrir qual é esse resumo.

## Divisível por 3, lendo bit a bit

Agora o problema do começo. A máquina recebe um número natural em binário, do bit da esquerda para o da direita, e precisa aceitar exatamente os múltiplos de $3$.

No [artigo de divisibilidade](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos), vimos um critério para o $3$ em base $10$: somar os algarismos. Em binário esse critério não vale. O número $(11)_2$ é o $3$, e a soma dos seus algarismos é $2$.

### O que acontece a cada bit

Pense no número lido até agora. Em binário, acrescentar um bit $b$ à direita empurra todos os outros uma casa, o que dobra o valor, e depois soma $b$. Se o número era $n$, passa a ser $2n + b$.

Lendo $110$, por exemplo: primeiro temos $1$; com o segundo bit, $2 \cdot 1 + 1 = 3$; com o terceiro, $2 \cdot 3 + 0 = 6$.

O problema é que $n$ cresce sem limite, e a máquina não tem onde guardá-lo. Aqui entra a divisão euclidiana. Escreva $n = 3m + k$, em que $m$ é o quociente e $k$ é o resto, que vale $0$, $1$ ou $2$. Então

$$2n + b = 2 \cdot (3m + k) + b = 3 \cdot (2m) + (2k + b)$$

A parcela $3 \cdot (2m)$ é múltiplo de $3$ e não muda o resto. Logo, **o resto de $2n + b$ é o resto de $2k + b$**. Para saber o próximo resto, o resto atual basta, e o número pode ser esquecido.

### A máquina

São três restos possíveis, então três estados: $r_0$, $r_1$ e $r_2$. A transição sai da conta $2k + b$. Do estado $r_1$ lendo $1$, por exemplo, $2 \cdot 1 + 1 = 3$, que deixa resto $0$: vamos para $r_0$.

| Estado | lendo $0$ | lendo $1$ |
|:---:|:---:|:---:|
| $r_0$ (inicial, aceita) | $r_0$ | $r_1$ |
| $r_1$ | $r_2$ | $r_0$ |
| $r_2$ | $r_1$ | $r_2$ |

![Três estados em coluna, r0 no alto, r1 no meio e r2 embaixo. r0 tem um laço com 0 e é o estado inicial e de aceitação, desenhado com círculo duplo. Setas com 1 ligam r0 a r1 nos dois sentidos, setas com 0 ligam r1 a r2 nos dois sentidos, e r2 tem um laço com 1.](imagens/tres.svg)

*O círculo duplo marca o estado de aceitação.*

Vamos testar com $10010$, que é o $18$. Começamos em $r_0$:

| Bit lido | Número até aqui | Estado |
|:---:|:---:|:---:|
| $1$ | $1$ | $r_1$ |
| $0$ | $2$ | $r_2$ |
| $0$ | $4$ | $r_1$ |
| $1$ | $9$ | $r_0$ |
| $0$ | $18$ | $r_0$ |

Terminou em $r_0$, aceita. A coluna do meio está ali para você conferir. A máquina nunca a viu.

### A prova

Um exemplo que funciona não garante os outros. Vamos provar que a máquina acerta sempre.

**Teorema.** Depois de ler uma palavra $w$ que representa o número $n$, a máquina está no estado $r_k$, em que $k$ é o resto de $n$ por $3$.

**Prova.** Por indução no tamanho da palavra. Para a palavra vazia, combinamos que ela vale $0$. O resto é $0$, e a máquina está em $r_0$, como deve.

Agora suponha que a afirmação vale para uma palavra $w$ de valor $n = 3m + k$. A máquina está em $r_k$, o estado do resto $k$. Se chega mais um bit $b$, a palavra $wb$ vale $2n + b$, e a tabela leva a máquina ao estado do resto de $2k + b$. Pela conta de cima, esse é o resto de $2n + b$. A afirmação vale para $wb$.

Como toda palavra se monta a partir da vazia, um bit por vez, o teorema vale para todas. E $3$ divide $n$ exatamente quando o resto é $0$, ou seja, quando a máquina para em $r_0$.

(Com essa combinação, a palavra vazia é aceita. Zeros à esquerda não atrapalham: em $r_0$, ler um $0$ não muda nada.)

Vale parar um segundo. A palavra pode ter um milhão de bits, um número com umas trezentas mil casas decimais. A máquina continua com três estados, e não faz uma divisão sequer. Ela só segue a tabela.

> **Para programadores: a tabela é um `dict`**
>
> A função $\delta$ recebe um par e devolve um estado. Em Python, isso é um dicionário com tuplas como chaves:
>
> ```python
> >>> delta = {
> ...     ("r0", "0"): "r0", ("r0", "1"): "r1",
> ...     ("r1", "0"): "r2", ("r1", "1"): "r0",
> ...     ("r2", "0"): "r1", ("r2", "1"): "r2",
> ... }
> >>> def aceita(palavra, delta, inicial, finais):
> ...     estado = inicial
> ...     for simbolo in palavra:
> ...         estado = delta[estado, simbolo]
> ...     return estado in finais
> ...
> >>> aceita("10010", delta, "r0", {"r0"})
> True
> >>> aceita("1101", delta, "r0", {"r0"})
> False
> ```
>
> A função `aceita` não sabe nada sobre o número $3$. Troque o dicionário e ela vira outra máquina. Toda a inteligência está na tabela.
>
> Dá para conferir o teorema nos primeiros dez mil naturais, comparando com o operador de resto, `%`:
>
> ```python
> >>> all(aceita(bin(n)[2:], delta, "r0", {"r0"}) == (n % 3 == 0)
> ...     for n in range(10_000))
> True
> ```
>
> O `bin(n)` devolve o número em binário com o prefixo `0b`, e o `[2:]` joga o prefixo fora. O teste não substitui a prova, que vale para todos os naturais, mas é um bom jeito de descobrir uma casa errada na tabela.

## O que um autômato finito não consegue

Parênteses parecem um problema mais fácil que a divisão por $3$. Uma sequência está **balanceada** quando cada parêntese aberto é fechado depois, e nenhum é fechado antes de abrir. Assim, `(())()` está balanceada, e `())(` não está.

Para conferir no papel, você conta: soma $1$ quando abre, tira $1$ quando fecha. A contagem nunca pode ficar negativa e precisa terminar em zero.

Só que essa contagem não tem teto. Na paridade, o resumo cabia em duas possibilidades; na divisão por $3$, em três. Aqui é preciso lembrar quantos parênteses ainda estão abertos, e esse número pode ser qualquer um.

Isso ainda não é uma prova. Talvez exista um truque que ninguém pensou. Não existe.

**Teorema.** Nenhum autômato finito sobre o alfabeto $\{ ( , ) \}$ aceita exatamente as palavras balanceadas.

**Prova.** Por absurdo, como no [artigo de lógica](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade). Suponha que exista um, com $k$ estados.

Chame de $A_i$ a palavra feita de $i$ parênteses abertos, e de $C_i$ a feita de $i$ parênteses fechados. Olhe para as $k + 1$ palavras $A_1, A_2, \dots, A_{k+1}$. Depois de ler cada uma, a máquina para em algum estado. São $k + 1$ palavras e só $k$ estados, então pelo menos duas param no mesmo. (Esse argumento tem nome, o **princípio da casa dos pombos**: se há mais pombos que casas, alguma casa fica com dois.)

Digamos que $A_i$ e $A_j$, com $i \neq j$, levem ao mesmo estado. Agora continue as duas com o mesmo final, $C_i$. Como a máquina é determinística, a partir do mesmo estado e lendo os mesmos símbolos, ela termina no mesmo lugar. Então ou aceita as duas palavras inteiras, ou rejeita as duas.

Mas $A_i$ seguida de $C_i$ tem $i$ aberturas e $i$ fechamentos, na ordem certa: é balanceada. Já $A_j$ seguida de $C_i$ tem $j$ aberturas e $i$ fechamentos, com $j \neq i$: não é. A máquina erra uma das duas, o que contradiz a hipótese. Logo, ela não existe.

Repare que o número $k$ não importou. Um autômato com um bilhão de estados cai no mesmo argumento, só que com palavras mais compridas.

O limite aparece porque não há teto para os parênteses. Se você prometer que nunca haverá mais de, digamos, três abertos ao mesmo tempo, aí um autômato resolve, e é um dos exercícios.

Um programa com um contador também resolve. Ele não é um autômato finito, desde que o contador possa crescer sem limite. Em rigor, o seu computador tem memória finita, mas são tantos estados possíveis que, para muitas perguntas, é mais útil fingir que ela não acaba.

## Para onde isso leva

As linguagens que algum autômato finito reconhece se chamam **linguagens regulares**. O nome vem dos "eventos regulares" de Kleene, que provou um teorema caracterizando o que essas máquinas conseguem distinguir. As palavras balanceadas mostram que há linguagens fora dessa família.

Quem quer reconhecer mais precisa dar mais memória à máquina. No extremo, está a de Turing, a mesma de 1936.

E o caminho contrário também interessa. Quando um problema cabe num autômato finito, você ganha muito: ele lê a entrada uma vez só, sem voltar, gasta um passo por símbolo e usa sempre a mesma memória. Na notação do [artigo de busca binária](/articles/como-achar-um-nome-entre-um-milhao-em-20-passos-busca-binaria), o tempo é $O(n)$ para uma palavra de $n$ símbolos.

## Resumo

| Ideia | O que quer dizer |
|---|---|
| Alfabeto $\Sigma$ | conjunto finito e não vazio de símbolos |
| Palavra | sequência finita de símbolos; a vazia é $\varepsilon$ |
| Estado | resumo do que a máquina já leu |
| Produto cartesiano $A \times B$ | todos os pares $(a, b)$ |
| Transição | função $\delta: Q \times \Sigma \to Q$ |
| Estado inicial $q_0$ | onde a máquina começa |
| Estados de aceitação $F$ | onde parar significa "sim" |
| Linguagem | conjunto das palavras aceitas |
| Divisível por $3$ | três estados, um para cada resto |
| Parênteses balanceados | nenhum autômato finito reconhece |

## Exercícios

1. A catraca começa trancada e lê a palavra $effeef$. Em que estado ela termina?

   ::: resposta
   Os estados, um por símbolo, são $T$, $D$, $D$, $T$, $T$, $D$. Ela termina destrancada: a última ficha foi paga e ninguém passou ainda.
   :::

2. Quantos pares tem $Q \times \Sigma$ se há $5$ estados e o alfabeto é $\{a, b, c\}$?

   ::: resposta
   $5 \cdot 3 = 15$ pares. É o número de casas da tabela de transição.
   :::

3. A máquina de divisibilidade por $3$ aceita $11011$? Passe pelos estados.

   ::: resposta
   Partindo de $r_0$: $r_1$, $r_0$, $r_0$, $r_1$, $r_0$. Aceita. De fato, $(11011)_2 = 27 = 3 \cdot 9$.
   :::

4. Desenhe (ou escreva a tabela de) um autômato sobre $\{0, 1\}$ que aceite os números pares escritos em binário.

   ::: resposta
   Um número é par quando termina em $0$, então basta lembrar o último bit. Dois estados: $X$ (inicial, aceita) e $Y$. De qualquer um deles, $0$ leva a $X$ e $1$ leva a $Y$. A palavra vazia, que vale $0$, também é aceita.
   :::

5. Quantos estados usa a mesma técnica para testar divisibilidade por $5$? Do estado do resto $3$, lendo $1$, para onde a máquina vai?

   ::: resposta
   Cinco, um para cada resto. A conta é $2 \cdot 3 + 1 = 7$, que deixa resto $2$: ela vai para o estado do resto $2$.
   :::

6. Faça um autômato que aceite as palavras de parênteses balanceadas que nunca têm mais de $2$ abertos ao mesmo tempo.

   ::: resposta
   Os estados contam os abertos: $0$, $1$ e $2$, mais um estado $X$, de erro. O inicial e único de aceitação é o $0$. Abrindo: $0 \to 1$, $1 \to 2$, $2 \to X$. Fechando: $2 \to 1$, $1 \to 0$, $0 \to X$. De $X$ não se sai. São quatro estados.
   :::

7. Para o autômato da paridade, o que acontece se você trocar $F = \{P\}$ por $F = \{I\}$?

   ::: resposta
   Passa a aceitar as palavras com quantidade ímpar de uns, exatamente as que antes eram rejeitadas. Trocar os estados de aceitação pelos outros sempre inverte a resposta de um autômato determinístico.
   :::

8. Um autômato com um único estado consegue reconhecer quais linguagens sobre $\{0, 1\}$?

   ::: resposta
   Só duas. Se o estado é de aceitação, aceita todas as palavras. Se não é, não aceita nenhuma. Sem pelo menos dois estados, não há como distinguir uma palavra de outra.
   :::

## Concluindo

A catraca do começo é um autômato: dois estados, dois símbolos e uma tabela de quatro casas. A mesma forma, com um estado a mais, decide se um número enorme é múltiplo de $3$, porque para isso só o resto precisa ser lembrado.

E a mesma forma, com quantos estados você quiser, não consegue conferir parênteses. Saber o que uma máquina não faz foi possível porque dissemos com exatidão o que a máquina é. Sem a definição, a prova não teria onde se apoiar.

No próximo artigo da trilha, sobre Pitágoras e trigonometria, voltamos à matemática e à geometria dos triângulos.

Até a próxima!

## Fontes

- [Jeff Erickson e outros, CS 374 (Illinois): DFAs](https://courses.grainger.illinois.edu/cs374al1/fa2026/lectures/dfas.html): a definição com cinco componentes, a função de transição em recorrência e a aceitação.
- [David Doty, ECS 120 (UC Davis): computação de um DFA](https://www.cs.ucdavis.edu/~doty/ecs120slides/01c_DFAComputation-deck.html): o autômato de três estados para os múltiplos de 3 em binário.
- [Rabin e Scott, *Finite Automata and Their Decision Problems* (1959)](https://www.cs.miami.edu/~burt/learning/csc427.222/docs/rabin-scott.pdf): o modelo de "sim ou não", a comparação com a máquina de Turing, o não determinismo e os eventos regulares de Kleene.
- [MacTutor, biografia de Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/): a máquina abstrata de 1936.
- [Stanford, projeto de alunos *Automata Theory*](https://cs.stanford.edu/people/eroberts/courses/soco/projects/2004-05/automata-theory/basics.html): McCulloch e Pitts em 1943.
- [Kleene, *Representation of Events in Nerve Nets and Finite Automata* (RAND, 1951)](https://www.rand.org/pubs/research_memoranda/RM704.html): o relatório e a pergunta que ele faz.
- [Universidade de Washington, CSE 311: linguagens não regulares](https://courses.cs.washington.edu/courses/cse311/25au/lecture/28-irregular.pdf): a prova para os parênteses balanceados.
- [LibreTexts, produtos cartesianos](https://math.libretexts.org/Courses/Monroe_Community_College/MTH_220_Discrete_Math/4%3A_Sets/4.4%3A_Cartesian_Products): os pares ordenados e a contagem.
- [Tutorial do Python: dicionários](https://docs.python.org/3/tutorial/datastructures.html#dictionaries): tuplas como chaves.
