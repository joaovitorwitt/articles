---
titulo: "Os átomos da aritmética: divisibilidade e números primos"
slug: os-atomos-da-aritmetica-divisibilidade-e-numeros-primos
descricao: "Divisão com resto, critérios de divisibilidade, o crivo de Eratóstenes, a prova de Euclides de que os primos não acabam e o mdc sem fatorar nada."
serie: matematica-basica
ordem: 2
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica]
data: "2026-08-03"
status: pronto
---

Repare no cadeado ao lado do endereço do site, no seu navegador. Ele avisa que a conexão está protegida, e parte dessa proteção se apoia num fato que cabe numa frase: multiplicar dois números primos é fácil, mas, quando eles são enormes, descobrir quais eram os dois olhando só para o resultado é extremamente difícil.

Esse é o princípio do **RSA**, um sistema de criptografia apresentado em 1977 por três pesquisadores do MIT: Ron Rivest, Adi Shamir e Leonard Adleman (as iniciais dão o nome). Quase meio século depois, ele continua no jogo: a norma atual do TLS 1.3, o protocolo por trás do cadeado, exige que todo programa compatível saiba verificar assinaturas RSA.

No mesmo ano, o sistema apareceu na coluna de Martin Gardner na *Scientific American*, num texto que apresentava um novo tipo de cifra, que levaria milhões de anos para ser quebrada. Junto vinha um desafio: uma mensagem cifrada com um número de 129 algarismos, produto de dois primos, e 100 dólares para quem descobrisse os dois.

A resposta saiu em 1994, depois de um esforço coletivo de computadores espalhados pelo mundo, ligados pela internet. A mensagem dizia "*The Magic Words are Squeamish Ossifrage*" (algo como "as palavras mágicas são quebra-ossos melindroso"; não tente entender). Os números usados hoje são bem maiores: para uso no governo americano, o NIST exige mais de 600 algarismos.

Neste artigo vamos olhar para dentro dos inteiros: quem divide quem, o que é um primo e por que todo número é feito de primos de um jeito só. Muito disso já estava nos *Elementos* de Euclides, há mais de 2300 anos.

Então pegue papel e caneta, e vamos lá.

## A divisão com resto

No [artigo de axiomas](/articles/os-axiomas-por-tras-da-aritmetica), dividir era multiplicar pelo inverso, e $7 \div 2 = 3{,}5$. Mas existe a divisão que você fazia antes de aprender a vírgula: $7$ dividido por $2$ dá $3$ e sobra $1$. É essa que interessa quando só queremos inteiros (ninguém coloca três pessoas e meia em cada carro).

A ideia é escrever $7 = 2 \cdot 3 + 1$. O $3$ é o **quociente** e o $1$ é o **resto**, que precisa ser menor que o divisor. Se sobrassem $3$ pessoas, daria para colocar mais uma em cada carro.

Para enunciar isso com os negativos, precisamos de um símbolo novo. O **valor absoluto** (ou **módulo**) de $b$, indicado por $|b|$, é a distância de $b$ até o zero na reta numérica: $|5| = 5$ e $|-5| = 5$.

**Teorema (divisão euclidiana).** Para quaisquer $a, b \in \mathbb{Z}$ com $b \neq 0$, existem inteiros $q$ e $r$, **únicos**, tais que

$$a = b \cdot q + r \quad \text{e} \quad 0 \leq r < |b|$$

Por que funciona? A ideia, para $b$ positivo: os múltiplos de $b$ ($\dots, -b, 0, b, 2b, \dots$) cortam a reta em pedaços de comprimento $b$, e $a$ cai em exatamente um deles, entre $b \cdot q$ e $b \cdot (q + 1)$. O resto é quanto $a$ passou de $b \cdot q$, e por isso é menor que $b$. Com $b$ negativo, basta usar $|b|$, que tem os mesmos múltiplos.

**Exemplos:** $47 = 5 \cdot 9 + 2$ e $-7 = 3 \cdot (-3) + 2$.

O segundo derruba muita gente. A tentação é escrever $-7 = 3 \cdot (-2) + (-1)$, mas o resto não pode ser negativo. Na reta, o múltiplo de $3$ logo abaixo de $-7$ é $-9$, e de $-9$ até $-7$ sobram $2$.

Guarde esse teorema: ele volta no algoritmo de Euclides e no [artigo de bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario).

## Divisores e múltiplos

**Definição.** Sejam $a, b \in \mathbb{Z}$, com $a \neq 0$. Dizemos que $a$ **divide** $b$, e escrevemos $a \mid b$, quando existe um inteiro $k$ tal que $b = a \cdot k$. Nesse caso, $a$ é um **divisor** de $b$, e $b$ é um **múltiplo** de $a$.

**Exemplos:** $3 \mid 12$, porque $12 = 3 \cdot 4$. Já $5 \nmid 12$ (a barra cortada se lê "não divide"): nenhum inteiro vezes $5$ dá $12$.

Não confunda $3 \mid 12$ com $\frac{3}{12}$. O primeiro é uma **afirmação**, "$3$ divide $12$", que é verdadeira ou falsa. O segundo é um **número**, $0{,}25$.

**Teorema (das parcelas).** Se $d \mid a$ e $d \mid b$, então $d \mid (a + b)$ e $d \mid (a - b)$.

**Prova.** Existem inteiros $m$ e $n$ com $a = d \cdot m$ e $b = d \cdot n$. Pela distributividade,

$$a + b = d \cdot m + d \cdot n = d \cdot (m + n)$$

e $m + n$ é inteiro, então $d \mid (a + b)$. Com a subtração é igual: $a - b = d \cdot (m - n)$.

**Em palavras:** se um número divide duas parcelas, divide a soma e a diferença. E daí sai uma consequência: se $d \mid a$ e $d \mid (a + b)$, então $d \mid b$, porque $b = (a + b) - a$.

## Critérios de divisibilidade

Você provavelmente decorou essas regras na escola. Agora vamos ver de onde elas vêm.

### Por 2, por 5 e por 10

Qualquer número pode ser escrito como "tudo menos o último algarismo, vezes $10$, mais o último algarismo":

$$4738 = 473 \cdot 10 + 8$$

Como $2$, $5$ e $10$ dividem $10$, eles dividem a primeira parcela. Pelo teorema das parcelas, cada um divide o número **se e só se** divide o último algarismo. Por isso um número é divisível por $2$ quando termina em $0$, $2$, $4$, $6$ ou $8$ (são os **pares**; os outros são os **ímpares**), por $5$ quando termina em $0$ ou $5$, e por $10$ quando termina em $0$.

### Por 3 e por 9

Aqui a regra é bem mais curiosa: um número é divisível por $3$ (ou por $9$) quando a **soma dos seus algarismos** é divisível por $3$ (ou por $9$).

**Exemplo:** em $8721$, a soma é $8 + 7 + 2 + 1 = 18$, que é divisível por $9$. De fato, $8721 = 9 \cdot 969$.

Mas o que somar algarismos tem a ver com dividir? A resposta está no **sistema posicional**, a ideia dos babilônios que vimos no artigo de axiomas. Num número de três algarismos $a$, $b$ e $c$, o $a$ vale centenas, o $b$ dezenas e o $c$ unidades:

$$n = 100a + 10b + c$$

(Aqui $100a$ é $100 \cdot a$, a justaposição entre número e letra.) Agora o truque: $100 = 99 + 1$ e $10 = 9 + 1$. Então

$$n = (99a + 9b) + (a + b + c) = 9 \cdot (11a + b) + (a + b + c)$$

A primeira parcela é múltiplo de $9$, e portanto de $3$. Pelo teorema das parcelas, $9$ divide $n$ se e só se divide $a + b + c$, a soma dos algarismos. Com o $3$ é igual. Com mais algarismos o raciocínio se repete, porque $1000 = 999 + 1$, $10\,000 = 9999 + 1$, e todo número da forma $99\dots9$ é múltiplo de $9$.

Repare que a prova dependeu de escrevermos os números na base $10$. Os babilônios, que contavam em base $60$, teriam outras regras.

## Números primos

O $12$ tem seis divisores positivos: $1$, $2$, $3$, $4$, $6$ e $12$. O $7$ só tem dois: $1$ e ele mesmo.

**Definição.** Um número natural $p$ é **primo** quando $p > 1$ e os seus únicos divisores positivos são $1$ e $p$. Um natural $n > 1$ que não é primo é **composto**.

Os primeiros primos são $2, 3, 5, 7, 11, 13, 17, 19, 23, 29, \dots$. O $2$ é o único primo par, porque todo par maior que $2$ também é divisível por $2$. E $0$ e $1$ não são nem primos nem compostos.

O $1$ ficou de fora de propósito, e o motivo aparece no Teorema Fundamental da Aritmética. Para Euclides, aliás, a dúvida nem existia: nos *Elementos*, um número é uma "multidão de unidades", e a unidade sozinha não contava como número. Os números, para ele, começavam no $2$.

## O crivo de Eratóstenes

Como achar todos os primos até $100$ sem testar um por um? Há mais de 2200 anos, o grego Eratóstenes teve uma ideia melhor: em vez de procurar os primos, eliminar os compostos.

Eratóstenes nasceu em Cirene, no norte da África, por volta de 276 a.C., e foi o terceiro bibliotecário de Alexandria. Estimou a circunferência da Terra e se destacou em tantas áreas que os contemporâneos o apelidaram de **Beta**: era muito bom em todas, mas, segundo eles, nunca o primeiro em nenhuma (um apelido que muita gente aceitaria de bom grado).

O método dele é o **crivo de Eratóstenes** ("crivo" é peneira: os compostos caem e os primos ficam). Escreva os números de $2$ a $100$. O primeiro, $2$, é primo: risque todos os múltiplos dele. O próximo não riscado, $3$, é primo: risque os múltiplos dele. Repita com o $5$ e com o $7$. O que sobra são os primos.

![Tabela com os números de 1 a 100 em dez linhas de dez, com os 25 primos destacados e os compostos riscados.](imagens/crivo.svg)

*O crivo de Eratóstenes de 1 a 100: sobram 25 primos.*

Por que dá para parar no $7$? Se $n \leq 100$ é composto, então $n = a \cdot b$, com $a$ e $b$ maiores que $1$. Se os dois fossem maiores que $10$, teríamos $n \geq 11 \cdot 11 = 121$. Então um deles está entre $2$ e $10$, e todo número entre $2$ e $10$ é múltiplo de $2$, $3$, $5$ ou $7$ (confira). Ou seja, $n$ é múltiplo de um deles e já foi riscado.

## Os primos não acabam

No crivo, os primos parecem ficar mais raros: são $4$ entre $1$ e $10$, mas só um entre $91$ e $100$, o $97$. Será que, a partir de algum ponto, eles acabam?

Não acabam, e a prova está nos *Elementos*, Livro IX, proposição 20. Euclides não diz "existem infinitos primos", e sim que **os primos são mais numerosos que qualquer quantidade de primos dada**. Dê a ele qualquer lista finita de primos, e ele acha um que não está nela.

Antes, um fato que o próprio Euclides provou: **todo número maior que $1$ tem algum divisor primo.** Se o número é primo, ele mesmo serve. Se é composto, tem um divisor menor; se esse for composto, tem outro ainda menor, e assim por diante. Como uma sequência de naturais não pode diminuir para sempre, em algum momento chegamos num primo.

**Teorema (Euclides).** Dada qualquer lista finita de primos, existe um primo fora dela.

**Prova.** Na linguagem de hoje: seja $p_1, p_2, \dots, p_k$ a lista (o número pequeno embaixo, o **índice**, só numera os primos: o primeiro, o segundo, até o $k$-ésimo). Multiplique todos e some $1$:

$$N = p_1 \cdot p_2 \cdot \ldots \cdot p_k + 1$$

O número $N$ é maior que $1$, então tem um divisor primo $p$. Se $p$ estivesse na lista, dividiria o produto $p_1 \cdot p_2 \cdot \ldots \cdot p_k$. Como também divide $N$, dividiria a diferença, que é $1$. Mas nenhum primo divide $1$. Então $p$ está fora da lista.

Um erro comum é achar que $N$ é sempre primo. Não é:

$$2 \cdot 3 \cdot 5 \cdot 7 \cdot 11 \cdot 13 + 1 = 30\,031 = 59 \cdot 509$$

Mas $59$ e $509$ não estão na lista, como a prova garante. Ela não diz que $N$ é primo, diz que $N$ tem um divisor primo novo.

E como sempre existe mais um, ninguém vai encontrar "o maior primo", só o **maior primo conhecido**. O recorde atual foi encontrado em outubro de 2024 por Luke Durant, do GIMPS, um projeto de voluntários. Escrito por extenso, o número tem $41\,024\,320$ algarismos.

## O Teorema Fundamental da Aritmética

Quebre o $60$ em fatores até não dar mais, por dois caminhos diferentes:

$$60 = 6 \cdot 10 = 2 \cdot 3 \cdot 2 \cdot 5$$

$$60 = 4 \cdot 15 = 2 \cdot 2 \cdot 3 \cdot 5$$

Os mesmos primos, só em outra ordem. Não é coincidência: os primos são os átomos da aritmética, e cada número tem a sua receita.

**Teorema Fundamental da Aritmética.** Todo natural maior que $1$ é primo ou um produto de primos, e essa decomposição é **única**, a menos da ordem dos fatores.

**Prova da existência.** Seja $n > 1$. Se $n$ é primo, acabou. Se é composto, $n = a \cdot b$, com $a$ e $b$ maiores que $1$ e menores que $n$. Repetimos com $a$ e com $b$. Os fatores ficam cada vez menores e nunca passam abaixo de $2$, então o processo termina, e quando termina só sobraram primos.

A **unicidade** é mais difícil, e aqui vamos só entender a ideia. A peça-chave está no Livro VII dos *Elementos*, proposição 30: **se um primo $p$ divide um produto $a \cdot b$, então $p$ divide $a$ ou $p$ divide $b$.**

Parece óbvio, mas só vale para primos. O $6$ divide $4 \cdot 9 = 36$ sem dividir o $4$ nem o $9$: o $2$ dele vem do $4$ e o $3$ vem do $9$. Um primo não tem como se repartir assim.

Agora suponha que um número tenha duas decomposições. Um primo da primeira divide o número, então divide o produto da segunda, e portanto (usando a propriedade várias vezes) divide algum fator dela. Esse fator é primo, então os dois são o mesmo primo. Cortamos esse primo dos dois lados e repetimos até acabar: as decomposições eram iguais.

Euclides tinha as peças, mas o teorema não aparece nos *Elementos* com esse enunciado. Quem o enunciou e provou nessa forma foi Carl Friedrich Gauss, no artigo 16 das *Disquisitiones Arithmeticae*, publicadas em 1801, quando ele tinha 24 anos.

E agora dá para responder por que o $1$ não é primo. Se fosse, a decomposição deixaria de ser única:

$$6 = 2 \cdot 3 = 1 \cdot 2 \cdot 3 = 1 \cdot 1 \cdot 2 \cdot 3 = \dots$$

Deixar o $1$ de fora é o que permite ao teorema dizer "de um jeito só".

## mdc e mmc

### O máximo divisor comum

O **máximo divisor comum** de dois inteiros $a$ e $b$, não ambos nulos, é o maior número que divide os dois. Escrevemos $\text{mdc}(a, b)$.

**Exemplo:** os divisores positivos de $12$ são $1, 2, 3, 4, 6, 12$; os de $18$ são $1, 2, 3, 6, 9, 18$. O maior comum é $6$, então $\text{mdc}(12, 18) = 6$.

Quando $\text{mdc}(a, b) = 1$, dizemos que $a$ e $b$ são **primos entre si**, como $8$ e $15$, mesmo nenhum dos dois sendo primo.

Para números grandes, listar divisores não dá. O jeito melhor está no Livro VII dos *Elementos*, proposição 2.

### O algoritmo de Euclides

Euclides subtraía repetidamente o menor número do maior. Hoje fazemos o mesmo, mais rápido, com a divisão euclidiana: dividimos o maior pelo menor, depois o menor pelo resto, e assim por diante, até a divisão dar exata. O último resto diferente de zero é o mdc.

**Exemplo:** $\text{mdc}(1071, 462)$.

$$1071 = 462 \cdot 2 + 147$$

$$462 = 147 \cdot 3 + 21$$

$$147 = 21 \cdot 7 + 0$$

Então $\text{mdc}(1071, 462) = 21$. Três divisões, e nenhuma fatoração.

Por que funciona? De $a = b \cdot q + r$ vem $r = a - b \cdot q$. Se $d$ divide $a$ e $b$, divide $b \cdot q$, e pelo teorema das parcelas divide $r$. Do mesmo jeito, se $d$ divide $b$ e $r$, divide $a = b \cdot q + r$. Então os divisores comuns de $a$ e $b$ são **exatamente** os de $b$ e $r$, e

$$\text{mdc}(a, b) = \text{mdc}(b, r)$$

A cada passo o par fica menor e o mdc não muda. Quando a divisão dá exata, o divisor é o mdc.

### O mínimo múltiplo comum

O **mínimo múltiplo comum** de dois naturais $a$ e $b$, maiores que zero, é o menor número positivo que é múltiplo dos dois: $\text{mmc}(a, b)$.

O jeito mais direto é pela fatoração. Com $12 = 2 \cdot 2 \cdot 3$ e $18 = 2 \cdot 3 \cdot 3$, o mmc precisa conter os dois números, então leva cada primo o **maior** número de vezes que ele aparece: $\text{mmc}(12, 18) = 2 \cdot 2 \cdot 3 \cdot 3 = 36$. Já o mdc precisa caber dentro dos dois, então leva cada primo o **menor** número de vezes: $\text{mdc}(12, 18) = 2 \cdot 3 = 6$.

(Escrever $2 \cdot 2 \cdot 3 \cdot 3$ dá preguiça, não dá? Isso tem solução no próximo artigo, sobre as [potências](/articles/por-que-um-numero-elevado-a-zero-da-1-potencias-e-raizes).)

Repare que cada primo vai para o mdc com a menor quantidade e para o mmc com a maior. Juntando os dois, ele aparece tantas vezes quanto em $a$ e $b$ juntos. Por isso, para quaisquer naturais $a$ e $b$ maiores que zero,

$$\text{mdc}(a, b) \cdot \text{mmc}(a, b) = a \cdot b$$

**Exemplo:** $6 \cdot 36 = 216 = 12 \cdot 18$. Isso dá um atalho para números grandes: ache o mdc pelo algoritmo de Euclides e calcule $\text{mmc}(a, b) = \frac{a \cdot b}{\text{mdc}(a, b)}$.

## Frações irredutíveis

Onde isso aparece fora da teoria? Nas frações. Uma fração $\frac{a}{b}$ é **irredutível** quando $a$ e $b$ são primos entre si, ou seja, quando não dá mais para simplificar. Para chegar nela de uma vez, basta dividir os dois pelo mdc:

$$\frac{462}{1071} = \frac{462 \div 21}{1071 \div 21} = \frac{22}{51}$$

E $22 = 2 \cdot 11$ e $51 = 3 \cdot 17$ não têm primo em comum.

Lembra da prova de que $\sqrt{2}$ é irracional, no artigo de axiomas? Ela começava com uma fração "já simplificada ao máximo". Agora você sabe que isso sempre é possível: basta dividir pelo mdc.

## Resumo

| Conceito | O que é | Exemplo |
|---|---|---|
| Divisão euclidiana | $a = b \cdot q + r$, com $0 \leq r < \lvert b \rvert$ | $-7 = 3 \cdot (-3) + 2$ |
| $a \mid b$ | existe $k \in \mathbb{Z}$ com $b = a \cdot k$ | $3 \mid 12$ |
| Divisão por 3 e 9 | a soma dos algarismos é divisível por 3 ou 9 | $9 \mid 8721$ |
| Primo | natural maior que 1 com só dois divisores positivos | $2, 3, 5, 7, 11$ |
| Infinitude dos primos | sempre existe um primo fora de qualquer lista | Euclides, IX.20 |
| Teorema Fundamental | todo $n > 1$ é produto de primos, de um jeito só | $60 = 2 \cdot 2 \cdot 3 \cdot 5$ |
| mdc e mmc | $\text{mdc}(a, b) \cdot \text{mmc}(a, b) = a \cdot b$ | $6 \cdot 36 = 12 \cdot 18$ |

## Exercícios

1. Faça a divisão euclidiana de $47$ por $5$ e de $-47$ por $5$.
2. Sem dividir, diga quais destes números são divisíveis por $3$, por $9$ e por $10$: $4536$, $1234$ e $7290$.
3. Decomponha $360$ e $84$ em fatores primos.
4. Calcule $\text{mdc}(360, 84)$ pelo algoritmo de Euclides e use o resultado para achar o $\text{mmc}(360, 84)$. Confira pela fatoração do exercício 3.
5. Escreva $\frac{84}{360}$ como fração irredutível.
6. Mostre que $2 \cdot 3 \cdot 5 \cdot 7 + 1$ é primo (dica: use o argumento que deixou o crivo parar no $7$). Isso contradiz o exemplo do $30\,031$?

**Respostas.** 1: $47 = 5 \cdot 9 + 2$ e $-47 = 5 \cdot (-10) + 3$. 2: $4536$ é divisível por $3$ e por $9$; $1234$, por nenhum; $7290$, pelos três. 3: $360 = 2 \cdot 2 \cdot 2 \cdot 3 \cdot 3 \cdot 5$ e $84 = 2 \cdot 2 \cdot 3 \cdot 7$. 4: $360 = 84 \cdot 4 + 24$, $84 = 24 \cdot 3 + 12$ e $24 = 12 \cdot 2 + 0$, então $\text{mdc} = 12$ e $\text{mmc} = \frac{360 \cdot 84}{12} = 2520$. 5: $\frac{7}{30}$. 6: o número é $211$. Como $15 \cdot 15 = 225 > 211$, se $211$ fosse composto, pelo argumento do crivo algum fator dele estaria entre $2$ e $14$, e seria múltiplo de $2$, $3$, $5$, $7$, $11$ ou $13$. Nenhum deles divide $211$. Não há contradição: a prova não diz se $N$ é primo ou composto; às vezes é um, às vezes o outro.

## Concluindo

Começamos com o cadeado do navegador e um desafio que levou 17 anos para ser resolvido. Agora dá para ver o que está por trás dele: pelo Teorema Fundamental da Aritmética, o produto de dois primos tem **uma única** decomposição. A resposta existe e é só uma. O difícil é encontrá-la.

No artigo de potências, vamos dar um nome mais curto para $2 \cdot 2 \cdot 2$. Depois, a divisão euclidiana volta no artigo de bases numéricas, e as frações irredutíveis voltam no de [ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), numa pergunta curiosa: por que, para um computador, $0{,}1 + 0{,}2$ não dá $0{,}3$?

Até a próxima!

## Fontes

- [Euclides, *Elementos*, Livro VII, edição de D. E. Joyce (Clark University)](http://aleph0.clarku.edu/~djoyce/elements/bookVII/bookVII.html): as definições de primo, composto e primos entre si, o algoritmo de Euclides (VII.1 e VII.2) e todo composto ter divisor primo (VII.31). O site está com o certificado HTTPS vencido, por isso o link é HTTP.
- [Euclides, *Elementos*, proposição IX.20](http://aleph0.clarku.edu/~djoyce/elements/bookIX/propIX20.html): a infinitude dos primos.
- [MacTutor: Eratosthenes](https://mathshistory.st-andrews.ac.uk/Biographies/Eratosthenes/): a vida de Eratóstenes e o crivo.
- [Gauss, *Disquisitiones Arithmeticae*, seção 2 (tradução no Wikisource)](https://en.wikisource.org/wiki/Translation:Disquisitiones_Arithmeticae/Second_Section): o artigo 16, com o enunciado da unicidade da decomposição em primos.
- [GIMPS: M136279841](https://www.mersenne.org/primes/press/M136279841.html): o maior primo conhecido, descoberto em outubro de 2024 por Luke Durant, com 41\,024\,320 algarismos.
- [Rivest, Shamir e Adleman, *A Method for Obtaining Digital Signatures and Public-key Cryptosystems* (MIT, 1977)](https://dspace.mit.edu/handle/1721.1/148910): o RSA e a segurança apoiada na dificuldade de fatorar.
- [Weisstein, *CRC Concise Encyclopedia of Mathematics*: RSA Number](https://archive.lib.msu.edu/crcmath/math/math/r/r404.htm): o desafio de 129 algarismos da coluna de Gardner (1977) e a fatoração em 1994.
- [IETF, RFC 9846 (TLS 1.3)](https://www.rfc-editor.org/rfc/rfc9846): a exigência de suporte a assinaturas RSA, na seção 9.1.
- [NIST, SP 800-131A Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-131Ar2.pdf): o módulo RSA de pelo menos 2048 bits para o governo americano.
