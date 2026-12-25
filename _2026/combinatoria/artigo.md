---
titulo: "Quantas senhas existem? Análise combinatória e a arte de contar sem listar"
slug: quantas-senhas-existem-analise-combinatoria-e-a-arte-de-contar-sem-listar
descricao: "Princípios da soma e do produto, fatorial, arranjos, combinações e o triângulo de Pascal: como contar possibilidades sem listar uma por uma."
serie: matematica-basica
ordem: 13
tags: [matemática]
requisitos: [por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes, existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, como-achar-um-nome-entre-um-milhao-em-vinte-passos, como-somar-de-1-a-100-sem-somar-cem-vezes-progressoes-aritmeticas-e-geometricas]
data: "2027-02-15"
status: pronto
---

Uma senha de 4 dígitos tem 10 mil possibilidades. Um programa que teste uma por uma termina em uma fração de segundo.

Agora pense numa senha de 8 caracteres, com letras maiúsculas e minúsculas, dígitos e símbolos. Quantas possibilidades existem? E quanto tempo um programa levaria para testar todas?

Para responder, ninguém escreve a lista. Você vai ver que a resposta sai de uma multiplicação, e que quase todo problema do tipo "de quantas maneiras" cabe em duas ou três ideias simples. Essa área se chama **análise combinatória**. Ela prepara o próximo passo da série, a probabilidade, e também serve a quem programa, porque contar os casos é o primeiro passo para saber quanto trabalho um programa vai ter.

Você vai precisar de [potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes), do sistema [binário](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), da ideia de custo de um algoritmo, do artigo sobre [busca binária](/articles/como-achar-um-nome-entre-um-milhao-em-vinte-passos), e da soma de uma [progressão aritmética](/articles/como-somar-de-1-a-100-sem-somar-cem-vezes-progressoes-aritmeticas-e-geometricas). Então pegue papel e caneta, e vamos lá.

## Contar sem listar

### O princípio multiplicativo

Imagine que você tem 2 camisas, uma branca (B) e uma preta (P), e 3 bermudas, numeradas de 1 a 3. De quantas maneiras dá para se vestir?

Dá para listar tudo numa **árvore de possibilidades**: de cada escolha de camisa saem tantos ramos quantas são as bermudas.

![Árvore com 2 camisas e 3 bermudas, 6 caminhos](imagens/arvore.svg)

São 6 caminhos, de B1 até P3. E o 6 não precisava da árvore: são 2 camisas, e para cada uma há 3 bermudas, então $2 \cdot 3 = 6$.

Esse é o **princípio multiplicativo**: se uma escolha pode ser feita de $m$ maneiras e, depois dela, outra pode ser feita de $n$ maneiras, as duas juntas podem ser feitas de $m \cdot n$ maneiras. Com mais escolhas, o produto continua: 2 entradas, 3 pratos e 2 sobremesas dão $2 \cdot 3 \cdot 2 = 12$ jantares.

Agora a senha do começo. A de 4 dígitos tem 10 opções para cada posição:

$$10 \cdot 10 \cdot 10 \cdot 10 = 10^4 = 10\,000$$

É daí que vem o número que abriu o artigo, e é por isso que o expoente de uma [potência](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes) é o jeito natural de contar: **$k$ escolhas independentes, cada uma com $n$ opções, dão $n^k$ possibilidades.**

Uma placa imaginária com 3 letras e depois 4 dígitos tem $26^3 \cdot 10^4 = 175\,760\,000$ possibilidades. E a senha de 8 caracteres? Suponha um alfabeto de 94 símbolos (26 minúsculas, 26 maiúsculas, 10 dígitos e 32 símbolos de pontuação). Cada uma das 8 posições aceita qualquer um:

$$94^8 = 6\,095\,689\,385\,410\,816 \approx 6{,}1 \times 10^{15}$$

Se um programa testasse um bilhão de senhas por segundo (uma taxa suposta, só para ter uma ideia), levaria cerca de 70 dias para passar por todas. A de 4 dígitos, nessa mesma velocidade, acaba em 10 microssegundos. As duas contas têm o mesmo formato, uma potência. O que muda é a base (94 no lugar de 10) e o expoente (8 no lugar de 4), e isso basta para dar onze ordens de grandeza de diferença.

### O princípio aditivo

O outro princípio é o da soma. Se há 2 pratos vegetarianos e 5 de carne, e você vai escolher **um** prato, são $2 + 5 = 7$ opções. Em geral: se um evento pode ocorrer de $m$ maneiras e outro, sem nenhum resultado em comum com o primeiro, de $n$ maneiras, "um ou outro" pode ocorrer de $m + n$ maneiras.

A condição "sem nenhum resultado em comum" é o ponto onde mais gente erra. Veja o exemplo: quantas senhas de 3 dígitos começam com 7 **ou** terminam com 7?

Contando as que começam com 7, são $1 \cdot 10 \cdot 10 = 100$. Contando as que terminam com 7, também $100$. Somar dá $200$, mas está errado: a senha $707$ começa e termina com 7, e foi contada duas vezes.

O jeito seguro é separar em casos que não se encontram. As que começam com 7 são 100. Das que **não** começam com 7, só entram as que terminam com 7: são 9 opções para o primeiro dígito (qualquer um menos o 7), 10 para o do meio e 1 para o último, $9 \cdot 10 \cdot 1 = 90$. No total, $100 + 90 = 190$.

Guarde essa regra, porque ela vale para o resto do artigo: **antes de somar, confira se os casos não se sobrepõem.** (Existe uma fórmula geral para corrigir a sobreposição, o princípio da inclusão e exclusão, mas ela fica para outra hora.)

## Fatorial e permutações

### Todas as ordens possíveis

Cinco amigos vão tirar uma foto, em fila. De quantas maneiras podem se posicionar?

Para o primeiro lugar, 5 opções. Escolhido o primeiro, sobram 4 para o segundo, depois 3, depois 2, e o último lugar fica com a única pessoa que sobrou:

$$5 \cdot 4 \cdot 3 \cdot 2 \cdot 1 = 120$$

Um produto de todos os naturais de $n$ até 1 aparece tanto que ganhou nome e símbolo. O **fatorial** de $n$ é

$$n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$$

Lê-se "$n$ fatorial". Então $5! = 120$, $4! = 24$ e $1! = 1$. Cada ordem possível dos $n$ objetos distintos é uma **permutação**, e o número delas é $n!$.

Repare que $n! = n \cdot (n-1)!$. Para $n = 5$: $5! = 5 \cdot 4!$, que é $5 \cdot 24 = 120$. Se quisermos que essa regra continue valendo até $n = 1$, temos $1! = 1 \cdot 0!$, e então $0!$ só pode valer $1$. É a mesma lógica que fez $a^0 = 1$ no artigo de potências: a definição se escolhe para a regra não quebrar.

Também há uma razão de contagem. De quantas maneiras dá para ordenar zero objetos? Uma só: não fazer nada, a fila vazia. Daí $0! = 1$.

### A explosão do fatorial

O fatorial cresce de um jeito que assusta:

| $n$ | $n!$ |
|---|---|
| 5 | $120$ |
| 10 | $3\,628\,800$ |
| 15 | $1\,307\,674\,368\,000$ |
| 20 | $2\,432\,902\,008\,176\,640\,000$ |

Com 20 itens, são mais de $2 \times 10^{18}$ ordens. A um bilhão de ordens testadas por segundo, seriam uns 77 anos.

Pense num entregador que quisesse testar todas as ordens de visita de 20 casas para achar a mais curta. Um algoritmo assim tem custo $O(n!)$, muito pior que o custo $O(n)$ da busca linear e que o $O(\log n)$ da [busca binária](/articles/como-achar-um-nome-entre-um-milhao-em-vinte-passos). Cada casa a mais multiplica o trabalho por $n + 1$, e não soma 1. Por isso, nesses problemas, "testar todas as possibilidades" só funciona até uns poucos itens.

## Arranjos: quando a ordem importa

E se não forem todos? Dez corredores disputam uma prova, e só o pódio (1º, 2º e 3º lugares) interessa. De quantas maneiras ele pode sair?

Para o ouro, 10 opções. Para a prata, sobram 9. Para o bronze, 8:

$$10 \cdot 9 \cdot 8 = 720$$

É um fatorial interrompido. Multiplicamos só os 3 primeiros fatores de $10!$. Para escrever isso com $10!$, dividimos pelo que sobrou:

$$10 \cdot 9 \cdot 8 = \frac{10 \cdot 9 \cdot 8 \cdot 7!}{7!} = \frac{10!}{7!}$$

De forma geral, o número de maneiras de escolher $k$ itens entre $n$, **em ordem e sem repetir**, é o **arranjo**:

$$A(n, k) = \frac{n!}{(n-k)!}$$

Quando $k = n$, sobra $\frac{n!}{0!} = n!$, o caso das permutações. Isso confirma, de outro ângulo, que $0! = 1$ é a escolha certa.

Repare na diferença entre dois casos que parecem iguais. Na senha, a mesma posição pode repetir o símbolo (o dígito 7 pode aparecer duas vezes), e a conta é $n^k$. No pódio, ninguém ganha duas medalhas, e a conta é o arranjo. A pergunta que decide é: **o item usado volta para o conjunto ou não?**

## Combinações: quando a ordem não importa

Agora uma comissão. Dos mesmos 10 corredores, vamos sortear 3 para uma entrevista, sem cargos. Quantas comissões existem?

Se a ordem importasse, seriam $A(10, 3) = 720$. Só que a comissão $\{$Ana, Beto, Caio$\}$ é a mesma, qualquer que seja a ordem em que os nomes são lidos. Cada comissão foi contada várias vezes dentro dos 720. Quantas? Os mesmos 3 nomes podem ser ordenados de $3! = 6$ maneiras. Então

$$\frac{720}{6} = 120$$

O número de maneiras de escolher $k$ itens entre $n$, **sem ordem**, é a **combinação**, e se escreve $\binom{n}{k}$ (lê-se "$n$ escolhe $k$"):

$$\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

Aqui entra uma ideia que se repete muito em combinatória, a **dupla contagem**: contar a mesma coisa de dois jeitos e igualar. Vamos contar os arranjos de $k$ itens entre $n$.

- **Primeiro jeito:** direto, $A(n, k) = \frac{n!}{(n-k)!}$.
- **Segundo jeito:** primeiro escolhemos *quais* $k$ itens entram, e isso pode ser feito de $\binom{n}{k}$ maneiras. Depois ordenamos esses $k$ itens, e isso pode ser feito de $k!$ maneiras. Pelo princípio multiplicativo, $\binom{n}{k} \cdot k!$.

Os dois jeitos contam o mesmo conjunto de arranjos. Logo

$$\binom{n}{k} \cdot k! = \frac{n!}{(n-k)!} \quad\Rightarrow\quad \binom{n}{k} = \frac{n!}{k!\,(n-k)!}$$

Pronto, a fórmula está provada, sem decorar nada.

Um sorteio de 6 números entre 60, sem importar a ordem, tem $\binom{60}{6} = 50\,063\,860$ resultados possíveis. Quem aposta num jogo só tem 1 chance em cinquenta milhões.

Há ainda uma simetria útil: escolher os $k$ que entram é o mesmo que escolher os $n - k$ que ficam de fora, então

$$\binom{n}{k} = \binom{n}{n-k}$$

Por exemplo, $\binom{10}{3} = \binom{10}{7} = 120$. Vale também que $\binom{n}{0} = 1$ (a comissão vazia, uma só) e $\binom{n}{n} = 1$.

## O triângulo de Pascal

Vamos organizar os valores de $\binom{n}{k}$ numa tabela, uma linha para cada $n$, começando em $n = 0$ no topo e com $k$ de $0$ até $n$ da esquerda para a direita:

![Triângulo de Pascal até a linha 6](imagens/pascal.svg)

Esse é o **triângulo de Pascal**. Olhe para ele um pouco: tirando os 1 das pontas, cada número é a soma dos dois que estão logo acima. Isso se chama **relação de Stifel** (vale para $1 \leq k \leq n-1$):

$$\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$$

Por que vale? Uma dupla contagem, de novo. Escolha $k$ pessoas entre $n$, e olhe só para a pessoa Ana. Ou Ana está no grupo, e faltam $k - 1$ para escolher entre as $n - 1$ pessoas restantes: $\binom{n-1}{k-1}$ maneiras. Ou Ana não está, e as $k$ pessoas saem das outras $n - 1$: $\binom{n-1}{k}$ maneiras. Os dois casos não se sobrepõem (Ana está no grupo ou não está) e cobrem tudo, então a soma dá o total.

### Quanto vale cada linha

Some os números de cada linha do triângulo:

| Linha $n$ | Soma |
|---|---|
| 0 | $1$ |
| 1 | $1 + 1 = 2$ |
| 2 | $1 + 2 + 1 = 4$ |
| 3 | $1 + 3 + 3 + 1 = 8$ |
| 4 | $1 + 4 + 6 + 4 + 1 = 16$ |

São as potências de 2, e a razão é uma contagem de subconjuntos. Um conjunto com $n$ elementos tem quantos subconjuntos? Para cada elemento, duas opções: entra ou fica de fora. Pelo princípio multiplicativo, $2 \cdot 2 \cdots 2 = 2^n$ subconjuntos, do vazio ao conjunto inteiro.

Mas também dá para contar por tamanho. Há $\binom{n}{0}$ subconjuntos sem elementos, $\binom{n}{1}$ com um, $\binom{n}{2}$ com dois, e assim por diante. Os dois jeitos contam a mesma coisa:

$$\binom{n}{0} + \binom{n}{1} + \binom{n}{2} + \dots + \binom{n}{n} = 2^n$$

Para quem programa, isso tem cara conhecida. Um subconjunto de $n$ elementos é uma sequência de $n$ **bits**, em que 1 diz "entra" e 0 diz "fica de fora", e há $2^n$ sequências desse tipo, as mesmas do sistema binário. A linha 4 do triângulo, por exemplo, diz que, entre as 16 sequências de 4 bits, 1 não tem nenhum bit ligado, 4 têm um, 6 têm dois, 4 têm três e 1 tem os quatro.

## Um pouco de história

O triângulo leva o nome de Blaise Pascal (1623-1662), mas ele não foi o primeiro a estudá-lo. O *Tratado do triângulo aritmético*, em que ele estudou o assunto, é considerado o trabalho mais importante sobre o tema, e, pelas mãos do matemático John Wallis, levou Newton ao binômio com expoentes fracionários e negativos.

Antes disso, o triângulo já aparecia em outros lugares. Na China, o matemático Yang Hui escreveu em 1261 uma obra que traz o triângulo até a sexta linha, e ele mesmo diz que o aprendeu no tratado de Jia Xian. Já na Índia, segundo o livro da OpenStax, o poeta e matemático Pingala desenvolveu as ideias por trás do triângulo no século II a.C. O nome de Pascal, portanto, não diz quem chegou primeiro.

Pascal também usou o triângulo para resolver problemas de probabilidade. Em 1654, ele trocou cinco cartas com Pierre de Fermat, entre elas sobre como dividir as apostas de um jogo de dados que ficou incompleto, e dali nasceram as bases da teoria da probabilidade. O artigo de probabilidade, mais adiante na série, retoma esse caminho.

## O binômio de Newton

Vamos olhar para uma coisa que parece não ter nada a ver. Expanda $(a + b)^n$ para os primeiros valores de $n$:

$$(a + b)^2 = a^2 + 2ab + b^2$$

$$(a + b)^3 = a^3 + 3a^2 b + 3ab^2 + b^3$$

Os coeficientes são 1, 2, 1 e 1, 3, 3, 1, as linhas 2 e 3 do triângulo. Por quê?

Pense em $(a + b)^3 = (a + b)(a + b)(a + b)$. Para formar cada termo da expansão, escolhemos, em cada um dos 3 fatores, o $a$ ou o $b$. O termo $a^2 b$ aparece quando o $b$ vem de exatamente um fator, e há $\binom{3}{1} = 3$ maneiras de escolher qual. O termo $a b^2$ aparece quando o $b$ vem de dois fatores, de $\binom{3}{2} = 3$ maneiras. Com $n$ fatores é igual: o termo com $b^k$ pede que o $b$ venha de $k$ deles, e há $\binom{n}{k}$ maneiras de escolher quais. Então, em geral:

$$(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$$

Isso é o **binômio de Newton**, e os $\binom{n}{k}$ são chamados **coeficientes binomiais**. Em vez de multiplicar $n$ fatores, basta ler a linha $n$ do triângulo. Por exemplo, a linha 4 dá

$$(a + b)^4 = a^4 + 4a^3 b + 6a^2 b^2 + 4ab^3 + b^4$$

E trocando $a = b = 1$, sai $2^n = \sum_{k=0}^{n} \binom{n}{k}$, a soma da linha que vimos antes, agora por outro caminho.

## Quadro para programadores

> **Para programadores**
>
> Em Python, o módulo `math` tem as três contas prontas: `math.factorial(n)` para $n!$, `math.perm(n, k)` para o arranjo $A(n, k)$ e `math.comb(n, k)` para a combinação $\binom{n}{k}$. O módulo `itertools` gera as próprias possibilidades: `product` para as senhas (com repetição), `permutations` para os arranjos e `combinations` para as combinações.
>
> ```python
> >>> import math
> >>> from itertools import combinations, permutations, product
> >>> math.factorial(5), math.perm(10, 3), math.comb(10, 3)
> (120, 720, 120)
> >>> list(combinations("ABCD", 2))
> [('A', 'B'), ('A', 'C'), ('A', 'D'), ('B', 'C'), ('B', 'D'), ('C', 'D')]
> >>> len(list(permutations("ABCD", 2)))
> 12
> >>> len(list(product(range(10), repeat=4)))
> 10000
> >>> math.comb(60, 6)
> 50063860
> ```
>
> A documentação do `itertools` avisa que o tamanho da saída é justamente `math.comb` ou `math.perm`. Se você só quer saber **quantos**, chame `math.comb`, que responde na hora. Gerar a lista só vale a pena se você precisa **olhar** cada caso, e aí o custo é o do tamanho da lista.
>
> Voltando à senha de 8 caracteres:
>
> ```python
> >>> 94**8
> 6095689385410816
> >>> round(94**8 / 10**9 / 86400, 1)
> 70.6
> ```
>
> São 70,6 dias a um bilhão de tentativas por segundo, e cada caractere a mais multiplica esse tempo por 94.

## Resumo

| Situação | Quando usar | Fórmula |
|---|---|---|
| Escolhas em sequência | uma escolha depois da outra | $m \cdot n$ (princípio multiplicativo) |
| Casos alternativos | um caso **ou** outro, sem sobreposição | $m + n$ (princípio aditivo) |
| $k$ escolhas, cada uma com $n$ opções | itens podem repetir | $n^k$ |
| Ordenar $n$ itens | todos entram, ordem importa | $n!$ |
| Escolher $k$ de $n$ em ordem | não repete, ordem importa | $A(n, k) = \frac{n!}{(n-k)!}$ |
| Escolher $k$ de $n$ sem ordem | não repete, ordem não importa | $\binom{n}{k} = \frac{n!}{k!\,(n-k)!}$ |
| Subconjuntos de um conjunto de $n$ elementos | cada elemento entra ou não | $2^n$ |

Também vale: $0! = 1$; $\binom{n}{k} = \binom{n}{n-k}$; $\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}$; e $(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k$.

## Exercícios

1. Um restaurante tem 4 entradas, 5 pratos e 3 sobremesas. De quantas maneiras dá para montar uma refeição com uma de cada?

   ::: resposta
   Pelo princípio multiplicativo, $4 \cdot 5 \cdot 3 = 60$.
   :::

2. Quantos números de 3 algarismos **distintos** existem?

   ::: resposta
   O primeiro algarismo não pode ser zero: 9 opções. O segundo pode ser qualquer um, menos o que já foi usado (e agora o zero entra): 9 opções. O terceiro, qualquer um menos os dois usados: 8 opções. Total: $9 \cdot 9 \cdot 8 = 648$.
   :::

3. Quantos números de 2 algarismos têm pelo menos um 5?

   ::: resposta
   Separando em casos sem sobreposição: os que começam com 5 são 10 ($50$ a $59$). Dos que não começam com 5, só entram os que terminam com 5: o primeiro algarismo tem 8 opções (de 1 a 9, menos o 5) e o último tem 1, ou seja, 8 números. Total: $10 + 8 = 18$. (Somar $10 + 9$ erraria, porque o $55$ seria contado duas vezes.)
   :::

4. Uma turma de 12 alunos precisa eleger um presidente, um vice e um tesoureiro, três pessoas diferentes. De quantas maneiras? E se for só para escolher uma comissão de 3 alunos, sem cargos?

   ::: resposta
   Com cargos, a ordem importa: $A(12, 3) = 12 \cdot 11 \cdot 10 = 1320$. Sem cargos, divide-se por $3! = 6$: $\binom{12}{3} = \frac{1320}{6} = 220$.
   :::

5. Num campeonato com 8 times, cada par joga uma vez (só o jogo de ida). Quantos jogos há? Mostre também que $\binom{n}{2} = 1 + 2 + \dots + (n-1)$.

   ::: resposta
   Cada jogo é um par de times, sem ordem: $\binom{8}{2} = \frac{8 \cdot 7}{2} = 28$.

   Para a segunda parte, some os jogos time a time: o 2º time joga com o 1º (1 jogo), o 3º com os dois anteriores (2 jogos), e assim por diante, até o $n$-ésimo, que joga com os $n - 1$ anteriores. Isso soma $1 + 2 + \dots + (n-1)$, uma progressão aritmética de soma $\frac{(n-1) \cdot n}{2}$, igual a $\binom{n}{2} = \frac{n(n-1)}{2}$.
   :::

6. Uma pizzaria oferece 6 ingredientes. Quantas pizzas diferentes se podem pedir, contando a pizza sem nenhum ingrediente? E quantas levam exatamente 2 ingredientes?

   ::: resposta
   Cada ingrediente entra ou não: $2^6 = 64$ pizzas. Com exatamente 2: $\binom{6}{2} = 15$.
   :::

7. Qual é o coeficiente de $x^2$ na expansão de $(x + 3)^5$?

   ::: resposta
   O termo com $x^2$ vem de escolher o $x$ em 2 dos 5 fatores e o $3$ nos outros 3: $\binom{5}{2} \cdot x^2 \cdot 3^3 = 10 \cdot 27 \cdot x^2 = 270x^2$. O coeficiente é $270$.
   :::

## Concluindo

Começamos com uma senha e uma pergunta: quanto tempo leva testar todas? A resposta saiu de uma potência, $94^8$, sem listar nenhuma. No caminho, apareceram duas ideias que sustentam o resto: multiplicar quando as escolhas vêm em sequência, somar quando os casos se separam, e conferir sempre se não estamos contando duas vezes a mesma coisa.

Depois veio a pergunta que separa os problemas: a ordem importa ou não? Com ordem, arranjo. Sem ordem, combinação, que é o arranjo dividido pelas $k!$ ordens que não nos interessam. E uma tabela que parecia curiosidade, o triângulo de Pascal, guardava tudo: os valores das combinações, os coeficientes do binômio e as potências de 2.

Contar os casos possíveis é o primeiro passo para medir a chance de cada um. No próximo artigo da série, sobre probabilidade, vamos dividir os casos que nos interessam por todos os casos possíveis, e o que você viu hoje vira a conta de cima e a de baixo da fração.

Até a próxima!

## Fontes

- [OpenStax, *Precalculus 2e*, 11.5 Counting Principles](https://openstax.org/books/precalculus-2e/pages/11-5-counting-principles): princípios aditivo e multiplicativo, permutações, combinações, simetria $C(n,r) = C(n,n-r)$ e número de subconjuntos $2^n$.
- [OpenStax, *Precalculus 2e*, 11.6 Binomial Theorem](https://openstax.org/books/precalculus-2e/pages/11-6-binomial-theorem): coeficiente binomial, triângulo de Pascal e a expansão de $(x+y)^n$; a menção a Pingala no século II a.C.
- [MacTutor, Blaise Pascal](https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/): datas de vida, o *Tratado do triângulo aritmético* e as cartas com Fermat em 1654.
- [MacTutor, Yang Hui](https://mathshistory.st-andrews.ac.uk/Biographies/Yang_Hui/): o triângulo até a sexta linha, aprendido no tratado de Jia Xian, na obra de 1261.
- [Documentação do Python, módulo `math`](https://docs.python.org/3/library/math.html): `math.comb`, `math.perm` e `math.factorial`.
- [Documentação do Python, módulo `itertools`](https://docs.python.org/3/library/itertools.html): `product`, `permutations` e `combinations`, e o tamanho da saída dado por `math.perm` e `math.comb`.
- Iezzi e outros, *Fundamentos de Matemática Elementar*, volume 5 (Atual), capítulos I e II (Análise combinatória; Binômio de Newton): os dois tópicos do artigo.
