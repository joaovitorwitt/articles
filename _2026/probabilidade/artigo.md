---
titulo: "Por que 23 pessoas bastam para repetir um aniversário? Probabilidade"
slug: por-que-23-pessoas-bastam-para-repetir-um-aniversario-probabilidade
descricao: "Espaço amostral, eventos, probabilidade condicional, o paradoxo do aniversário e o problema dos três portões: como medir a chance com contas, e não com palpite."
serie: matematica-basica
ordem: 15
tags: [matemática]
requisitos: [os-axiomas-por-tras-da-aritmetica, subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem, quantas-senhas-existem-analise-combinatoria-e-a-arte-de-contar-sem-listar]
data: "2027-03-15"
status: pronto
---

Numa sala com 23 pessoas, qual é a chance de duas fazerem aniversário no mesmo dia?

Pense num número antes de continuar. Há 365 dias no ano e só 23 pessoas, então muita gente chuta algo pequeno. A resposta certa é um pouco mais de 50%. Num campo de futebol, com 23 pessoas (22 jogadores e o juiz), é mais provável que haja um aniversário repetido do que não.

Parece absurdo, e a conta mostra que não é. Esse é o assunto do artigo: **probabilidade**, a parte da matemática que troca o "acho que" por um número entre 0 e 1. Ela serve para entender um exame de saúde que dá positivo, um jogo de cartas, um sorteio, e é a base da estatística e de boa parte da computação.

Você vai precisar de [conjuntos](/articles/os-axiomas-por-tras-da-aritmetica), de [frações e porcentagem](/articles/subiu-10-e-caiu-10-voltou-ao-mesmo-preco-fracoes-razao-e-porcentagem) e de [análise combinatória](/articles/quantas-senhas-existem-analise-combinatoria-e-a-arte-de-contar-sem-listar), porque medir uma chance é, quase sempre, contar casos. Então pegue papel e caneta, e vamos lá.

## Uma história que começa em mesa de jogo

A probabilidade nasceu do jogo. Girolamo Cardano (1501-1576), médico e matemático italiano, sustentava parte das finanças com cartas, dados e xadrez, e levava vantagem porque entendia as chances melhor que os adversários. Ele escreveu um livro inteiro sobre isso, o *Liber de Ludo Aleae* ("Livro dos jogos de azar"), provavelmente concluído em 1563 ou antes e só publicado em 1663. Segundo o MacTutor, é o primeiro estudo de coisas como jogar dados, a partir da ideia de que há princípios científicos por trás da chance de tirar o "duplo seis".

O assunto virou teoria no verão de 1654. Blaise Pascal escreveu a Pierre de Fermat para discutir suas ideias sobre probabilidade, e as cinco cartas que trocaram são hoje consideradas as bases da teoria da probabilidade. Os dois consideraram o problema dos dados, já estudado por Cardano (quantas vezes é preciso jogar um par de dados para esperar um duplo seis), e o **problema dos pontos**: como dividir o dinheiro apostado quando um jogo é interrompido no meio. Para dois jogadores eles chegaram à solução. Para três ou mais, não tinham métodos fortes o bastante.

Daqui a pouco você vai resolver uma versão do problema dos pontos. Antes, precisamos de uma linguagem.

## Experimento, espaço amostral e evento

Jogar um dado é um **experimento**: uma atividade com resultado que dá para observar. Ele tem seis resultados possíveis, de 1 a 6, e o conjunto de todos eles é o **espaço amostral**, que vamos chamar de $S$:

$$S = \{1, 2, 3, 4, 5, 6\}$$

Um **evento** é qualquer subconjunto do espaço amostral. "Sair um número par" é o evento $E = \{2, 4, 6\}$. "Sair um número maior que 4" é $F = \{5, 6\}$. Como evento é conjunto, valem todas as operações que você já conhece:

- $E \cup F = \{2, 4, 5, 6\}$ é o evento "$E$ ou $F$" (ocorre se um deles ocorrer, ou os dois);
- $E \cap F = \{6\}$ é o evento "$E$ e $F$" (os dois ao mesmo tempo);
- o **complemento** $\overline{E} = \{1, 3, 5\}$ é o evento "$E$ não ocorre", formado pelos elementos de $S$ que não estão em $E$.

Dois eventos sem nenhum resultado em comum, como "sair 1" e "sair par", são **mutuamente exclusivos**: $E \cap F = \varnothing$.

A **probabilidade** de um evento $E$, escrita $P(E)$, é um número entre 0 e 1 que mede a chance de $E$ ocorrer. O 0 é o evento impossível e o 1 é o evento certo. Frações, decimais e porcentagens valem: $\frac{1}{2}$, $0{,}5$ e $50\%$ são a mesma probabilidade.

## A probabilidade clássica

Se todos os resultados do espaço amostral têm a mesma chance de sair, a probabilidade de um evento é a razão entre os casos favoráveis e os casos possíveis. Escrevendo $n(E)$ para o número de elementos de $E$:

$$P(E) = \frac{n(E)}{n(S)}$$

No dado, $P(\text{par}) = \frac{3}{6} = \frac{1}{2}$ e $P(\text{maior que 4}) = \frac{2}{6} = \frac{1}{3}$.

O trecho "todos com a mesma chance" é uma **hipótese**, e esquecê-la é a fonte de muito erro. Quem joga dois dados e soma os pontos pode pensar assim: a soma vai de 2 a 12, são 11 resultados, logo cada soma tem chance $\frac{1}{11}$. Está errado, porque as somas não são igualmente prováveis. O que é igualmente provável é cada **par** de resultados, e são $6 \cdot 6 = 36$ pares, pelo princípio multiplicativo.

![Tabela 6 por 6 com as somas de dois dados, com a diagonal da soma 7 destacada](imagens/soma_dois_dados.svg)

Na tabela, as linhas são o primeiro dado e as colunas o segundo. A soma 7 aparece seis vezes (a diagonal destacada) e a soma 2 aparece uma só, quando os dois dados mostram 1. Então:

$$P(\text{soma } 7) = \frac{6}{36} = \frac{1}{6} \qquad P(\text{soma } 2) = \frac{1}{36}$$

O Python faz essa contagem sem cansar. Com `product`, o mesmo do artigo de combinatória, listamos os 36 pares:

```python
>>> from itertools import product
>>> S = list(product(range(1, 7), repeat=2))
>>> len(S)
36
>>> sum(1 for a, b in S if a + b == 7)
6
>>> sum(1 for a, b in S if a + b == 2)
1
```

Outro espaço amostral clássico é o baralho: 52 cartas, em 4 naipes de 13 cartas cada, com 4 cartas de cada valor. Tirando uma carta ao acaso, a chance de sair copas é $\frac{13}{52} = \frac{1}{4}$ e a de sair um rei é $\frac{4}{52} = \frac{1}{13}$.

## Propriedades, com prova

Na probabilidade clássica, três propriedades saem direto da contagem. Em todas, $E$ e $F$ são eventos de um espaço amostral $S$ com resultados igualmente prováveis.

**1. A probabilidade fica entre 0 e 1.** Um evento é um subconjunto de $S$, então $0 \leq n(E) \leq n(S)$. Dividindo tudo por $n(S)$, que é positivo, sai $0 \leq P(E) \leq 1$. O evento certo é o próprio $S$, com $P(S) = 1$, e o impossível é o conjunto vazio, com $P(\varnothing) = 0$.

**2. O complemento.** Todo resultado de $S$ está em $E$ ou em $\overline{E}$, nunca nos dois. Então $n(E) + n(\overline{E}) = n(S)$. Dividindo por $n(S)$:

$$P(E) + P(\overline{E}) = 1 \qquad\text{ou}\qquad P(\overline{E}) = 1 - P(E)$$

Em palavras: a chance de acontecer mais a chance de não acontecer dá 1. Guarde essa regra, porque ela resolve o aniversário.

**3. A união.** Queremos $n(E \cup F)$. Se somarmos $n(E) + n(F)$, os resultados que estão nos dois eventos, ou seja, em $E \cap F$, entram duas vezes. Para contar cada resultado uma vez só, tiramos uma cópia deles:

$$n(E \cup F) = n(E) + n(F) - n(E \cap F)$$

É o cuidado de "não contar duas vezes" do artigo de combinatória. Dividindo por $n(S)$:

$$P(E \cup F) = P(E) + P(F) - P(E \cap F)$$

Se os eventos são mutuamente exclusivos, $E \cap F = \varnothing$ e a probabilidade do cruzamento é 0, então basta somar: $P(E \cup F) = P(E) + P(F)$.

Um exemplo no baralho: qual é a chance de tirar uma carta de copas **ou** um rei? Copas são 13 cartas, reis são 4, e o rei de copas está nos dois grupos:

$$P(\text{copas ou rei}) = \frac{13}{52} + \frac{4}{52} - \frac{1}{52} = \frac{16}{52} = \frac{4}{13}$$

Esse $\frac{1}{52}$ que se subtrai é o rei de copas. Sem ele, estaríamos contando a mesma carta duas vezes.

## O paradoxo do aniversário

Agora a pergunta da abertura. Para responder, vamos fazer duas suposições simples: o ano tem 365 dias (sem 29 de fevereiro) e todos os dias têm a mesma chance de ser o aniversário de uma pessoa.

Calcular "pelo menos duas pessoas no mesmo dia" direto dá trabalho, porque há muitas maneiras de repetir. Mas o complemento é fácil. O contrário de "pelo menos duas fazem aniversário no mesmo dia" é "todas fazem em dias diferentes", e isso se conta bem.

Com $n$ pessoas, o espaço amostral é a lista de $n$ aniversários, cada um com 365 opções: $365^n$ casos, pelo princípio multiplicativo. Os casos favoráveis a "todos diferentes" são os **arranjos** de 365 dias tomados $n$ a $n$, porque a primeira pessoa tem 365 dias, a segunda 364, a terceira 363, e assim por diante:

$$P(\text{todos diferentes}) = \frac{A(365, n)}{365^n} = \frac{365 \cdot 364 \cdot 363 \cdots (365 - n + 1)}{365^n}$$

E pela regra do complemento:

$$P(\text{alguma repetição}) = 1 - \frac{A(365, n)}{365^n}$$

```python
>>> from math import perm
>>> def p_repeticao(n):
...     return 1 - perm(365, n) / 365**n
...
>>> round(p_repeticao(22), 4)
0.4757
>>> round(p_repeticao(23), 4)
0.5073
>>> round(p_repeticao(50), 4)
0.9704
```

Com 22 pessoas a chance ainda está abaixo de 50%, e com 23 ela passa: cerca de $50{,}7\%$. Com 50 pessoas, quase $97\%$.

Por que a intuição falha? Porque ela olha para uma pessoa e pergunta "alguém faz aniversário no meu dia?", e isso é raro mesmo. Mas o problema pergunta sobre **qualquer par** de pessoas, e o número de pares cresce depressa. Com 23 pessoas, são $\binom{23}{2} = 253$ pares, cada um com uma chance pequena de coincidir, e 253 chances pequenas somam uma chance grande.

## Probabilidade condicional

Às vezes você recebe uma informação e a chance muda. Tiro uma carta do baralho: a chance de ser um rei é $\frac{4}{52}$. Mas se um amigo espiou e disse "é uma figura" (valete, dama ou rei, 12 cartas), a chance de ser um rei passa a $\frac{4}{12}$. A informação **reduziu o espaço amostral**.

A **probabilidade condicional** de $A$ dado $B$, escrita $P(A \mid B)$, é a chance de $A$ ocorrer sabendo que $B$ ocorreu. Aqui a barra se lê "dado que", e não tem relação com a barra de divisibilidade. Contando só dentro de $B$, os casos favoráveis são os de $A \cap B$:

$$P(A \mid B) = \frac{n(A \cap B)}{n(B)} = \frac{P(A \cap B)}{P(B)} \qquad (P(B) > 0)$$

Um exemplo com dois dados. Qual é a chance de a soma ser pelo menos 10 sabendo que o primeiro dado deu 6? Com o primeiro dado em 6, sobram 6 pares: $(6,1)$ até $(6,6)$. Desses, só $(6,4)$, $(6,5)$ e $(6,6)$ têm soma 10 ou mais, então a resposta é $\frac{3}{6} = \frac{1}{2}$. Sem a informação, a chance era $\frac{6}{36} = \frac{1}{6}$. Saber o primeiro dado triplicou a chance.

Multiplicando a definição por $P(B)$, sai a **regra do produto**, que é a mais usada na prática:

$$P(A \cap B) = P(B) \cdot P(A \mid B)$$

Aplicando: qual é a chance de tirar dois ases seguidos de um baralho, sem devolver a primeira carta? A primeira carta é ás com chance $\frac{4}{52}$. Dado que isso aconteceu, sobram 51 cartas e 3 ases, então a segunda é ás com chance $\frac{3}{51}$:

$$P(\text{dois ases}) = \frac{4}{52} \cdot \frac{3}{51} = \frac{12}{2652} = \frac{1}{221}$$

### Eventos independentes

Dois eventos são **independentes** quando saber que um ocorreu não muda a chance do outro: $P(A \mid B) = P(A)$. Pela regra do produto, isso equivale a

$$P(A \cap B) = P(A) \cdot P(B)$$

Dois lançamentos de um dado são independentes: o primeiro não muda o segundo. A chance de tirar 6 no primeiro e um número par no segundo é $\frac{1}{6} \cdot \frac{1}{2} = \frac{1}{12}$, e a contagem confere, com 3 pares favoráveis em 36. Já as cartas retiradas sem devolução, do exemplo acima, **não** são independentes: a primeira muda o que sobra no baralho.

Cuidado com uma confusão comum: **exclusivo não é independente**. Se $A$ e $B$ não podem ocorrer juntos (e ambos têm chance positiva), saber que $A$ ocorreu **diz muito** sobre $B$: ele não ocorreu. A chance de $B$ cai a zero, então os eventos são dependentes.

## O problema dos três portões

Você está num programa de prêmios, diante de três portas fechadas. Atrás de uma há um carro, e atrás das outras duas, cabras. Você escolhe a porta 1. O apresentador, que sabe onde está o carro, abre uma das outras duas e mostra uma cabra: digamos, a porta 3. Aí ele pergunta: "Quer trocar para a porta 2?"

Vale a pena trocar? Muita gente acha que tanto faz, porque sobraram duas portas e parece 50% para cada. É o problema dos três portões, também conhecido como problema de Monty Hall, e a resposta certa é **trocar**, que dá $\frac{2}{3}$ de chance de ganhar o carro.

A conta usa as regras do jogo: o apresentador sempre abre uma porta que você não escolheu e que esconde uma cabra, e sempre oferece a troca. Com você na porta 1, o espaço amostral é onde está o carro, com três casos igualmente prováveis:

| Carro atrás da | Apresentador abre | Se você ficar | Se você trocar |
|---|---|---|---|
| porta 1 | a 2 ou a 3 | ganha | perde |
| porta 2 | a 3 (obrigado) | perde | ganha |
| porta 3 | a 2 (obrigado) | perde | ganha |

Ficar só ganha em 1 dos 3 casos, e trocar ganha em 2. A chance da sua primeira escolha era $\frac{1}{3}$ e continua sendo, porque o apresentador abriu uma porta que ele **sabia** ser de cabra, o que não diz nada sobre a sua. Os outros $\frac{2}{3}$ ficam todos na porta que sobrou.

Se ainda parecer estranho, imagine 100 portas: você escolhe uma, e o apresentador abre 98 portas com cabras, deixando a sua e mais uma. Você trocaria? A sua tinha 1 chance em 100, e a outra concentra o resto.

Para quem desconfia de conta, dá para simular o jogo:

```python
>>> import random
>>> random.seed(7)
>>> def jogo(troca):
...     carro = random.randrange(3)
...     escolha = 0
...     aberta = next(p for p in range(3) if p != escolha and p != carro)
...     if troca:
...         escolha = next(p for p in range(3) if p != escolha and p != aberta)
...     return escolha == carro
...
>>> n = 100_000
>>> sum(jogo(False) for _ in range(n)) / n
0.33418
>>> sum(jogo(True) for _ in range(n)) / n
0.66522
```

Em 100 mil partidas, quem fica ganha cerca de $\frac{1}{3}$ das vezes, e quem troca, cerca de $\frac{2}{3}$.

## Frequência relativa e a lei dos grandes números

A simulação acima usou uma ideia que merece nome. A **frequência relativa** de um evento é a fração das vezes em que ele ocorreu num experimento repetido: quantas vezes ocorreu dividido pelo total de repetições. Quando os casos são igualmente prováveis, a probabilidade é $\frac{n(E)}{n(S)}$. Quando não são (um dado viciado, uma máquina que falha), a frequência relativa é o que se tem para estimar.

A **lei dos grandes números** diz que, quanto mais vezes o experimento se repete, mais a frequência relativa tende a se aproximar da probabilidade teórica. Vamos ver isso com uma moeda, em que a probabilidade de cara é $\frac{1}{2}$:

```python
>>> random.seed(1)
>>> for n in (10, 100, 10_000, 1_000_000):
...     caras = sum(random.random() < 0.5 for _ in range(n))
...     print(n, caras / n)
...
10 0.6
100 0.46
10000 0.5029
1000000 0.499542
```

Com 10 lançamentos, saíram 60% de caras. Com um milhão, $49{,}9542\%$. A frequência não bate certinho em $50\%$, mas se aproxima, e é essa aproximação que a lei afirma. Provar a lei exige mais ferramentas do que temos aqui, então ficamos com a ideia.

> **Para programadores**
>
> O Python não sorteia de verdade: o módulo `random` usa o gerador Mersenne Twister, que é **determinístico**. Dada a mesma semente (`random.seed(1)`), ele repete a mesma sequência, e é por isso que os resultados acima são sempre os mesmos. Isso é ótimo para simulação, porque o experimento fica reprodutível, mas a documentação avisa que o gerador não serve para fins de segurança: para senhas e chaves, use o módulo `secrets`.

## Duas armadilhas

### A falácia do apostador

Uma moeda justa deu cara 5 vezes seguidas. A próxima vai ser coroa, "porque está na hora"? Não. Os lançamentos são independentes, então $P(\text{cara no 6º} \mid \text{5 caras antes}) = P(\text{cara}) = \frac{1}{2}$. A moeda não tem memória.

A lei dos grandes números não contradiz isso. Ela fala da **frequência relativa**, que se estabiliza porque os 5 primeiros lançamentos pesam cada vez menos no total, e não porque a moeda "compensa" a sequência de caras. Acreditar em compensação é a **falácia do apostador**.

### O falso positivo

Imagine uma doença que atinge 1% da população, e um exame que dá positivo em 90% dos doentes e, por engano, em 10% dos saudáveis. (Os números são inventados, para a conta ficar redonda.) Você faz o exame e dá positivo. Qual é a chance de estar doente?

A resposta que vem à cabeça é 90%. Para ver o que acontece, imagine 10 000 pessoas:

- 1% estão doentes: são 100 pessoas, e 90% delas, 90 pessoas, testam positivo;
- 99% estão saudáveis: são 9 900 pessoas, e 10% delas, 990 pessoas, testam positivo por engano.

Ao todo, $90 + 990 = 1\,080$ pessoas testam positivo, e só 90 estão doentes:

$$P(\text{doente} \mid \text{positivo}) = \frac{90}{1080} = \frac{1}{12} \approx 8{,}3\%$$

Um exame que acerta 90% dos doentes, e mesmo assim um positivo significa só 8% de chance de doença. Isso acontece porque os saudáveis são muitos, e 10% de uma multidão é mais gente do que 90% de um grupo pequeno. É a lição de porcentagem de sempre: 10% **de 9 900** e 90% **de 100** são de bases diferentes. Por isso, nesse cenário, um positivo sozinho está longe de ser uma confirmação.

Foi uma conta de condicional. O caso geral, que tem nome próprio (o teorema de Bayes), fica para outra hora.

## Resolvendo o problema dos pontos

Para fechar a história de 1654, vamos a uma versão simples do problema dos pontos, resolvida com as contas deste artigo (não é a solução de Pascal e Fermat, e sim o mesmo problema). Dois jogadores, $A$ e $B$, apostam 100 reais cada um num jogo de várias rodadas, e quem vencer 3 rodadas primeiro leva os 200 reais. Em cada rodada, os dois têm a mesma chance. O jogo é interrompido quando $A$ ganhou 2 rodadas e $B$ ganhou 1. Como dividir o dinheiro de forma justa?

Dividir pela metade ignora que $A$ está na frente, e dar tudo a $A$ ignora que $B$ ainda tinha chance. Um jeito justo é dividir **segundo a chance de cada um de ganhar** se o jogo continuasse. Faltam no máximo 2 rodadas, e há 4 sequências igualmente prováveis: $AA$, $AB$, $BA$, $BB$. O jogador $B$ só vence se ganhar as duas rodadas que faltam, ou seja, em $BB$. Então:

$$P(B \text{ vence}) = \frac{1}{4} \qquad P(A \text{ vence}) = \frac{3}{4}$$

Justo é $A$ levar $\frac{3}{4}$ de 200, ou 150 reais, e $B$ levar os outros 50. (Se $A$ ganhar a próxima rodada o jogo acaba, mas dá para imaginar que as duas rodadas são jogadas de qualquer jeito, e o resultado é o mesmo.)

## Resumo

| Ideia | Fórmula ou regra |
|---|---|
| Espaço amostral $S$ | conjunto de todos os resultados do experimento |
| Evento | subconjunto de $S$ |
| Probabilidade clássica | $P(E) = \frac{n(E)}{n(S)}$, com resultados igualmente prováveis |
| Intervalo | $0 \leq P(E) \leq 1$ |
| Complemento | $P(\overline{E}) = 1 - P(E)$ |
| União | $P(E \cup F) = P(E) + P(F) - P(E \cap F)$ |
| Condicional | $P(A \mid B) = \frac{P(A \cap B)}{P(B)}$ |
| Regra do produto | $P(A \cap B) = P(B) \cdot P(A \mid B)$ |
| Independência | $P(A \cap B) = P(A) \cdot P(B)$ |
| Lei dos grandes números | a frequência relativa se aproxima da probabilidade |

## Exercícios

1. Jogando dois dados, qual é a probabilidade de a soma ser 9?

   ::: resposta
   Os pares com soma 9 são $(3,6)$, $(4,5)$, $(5,4)$ e $(6,3)$: 4 pares em 36. A probabilidade é $\frac{4}{36} = \frac{1}{9}$.
   :::

2. Tirando uma carta de um baralho de 52, qual é a probabilidade de ela ser vermelha ou ser um ás?

   ::: resposta
   Há 26 cartas vermelhas e 4 ases, e 2 ases são vermelhos (copas e ouros). Pela regra da união: $\frac{26}{52} + \frac{4}{52} - \frac{2}{52} = \frac{28}{52} = \frac{7}{13}$.
   :::

3. Num grupo de 5 pessoas, qual é a probabilidade de pelo menos duas terem nascido no mesmo dia da semana? (Suponha os 7 dias igualmente prováveis.)

   ::: resposta
   Pelo complemento: todas em dias diferentes tem probabilidade $\frac{7 \cdot 6 \cdot 5 \cdot 4 \cdot 3}{7^5} = \frac{2520}{16\,807}$. A resposta é $1 - \frac{2520}{16\,807} = \frac{14\,287}{16\,807} \approx 85\%$.
   :::

4. Uma urna tem 5 bolas vermelhas e 3 azuis. Tiram-se duas bolas, uma de cada vez, sem devolver a primeira. Qual é a probabilidade de as duas serem vermelhas?

   ::: resposta
   A primeira é vermelha com chance $\frac{5}{8}$. Dado isso, sobram 7 bolas, 4 delas vermelhas: $\frac{4}{7}$. Pela regra do produto, $\frac{5}{8} \cdot \frac{4}{7} = \frac{20}{56} = \frac{5}{14}$.
   :::

5. Uma moeda justa deu cara 10 vezes seguidas. Qual é a probabilidade de a próxima também ser cara? E a de uma moeda justa dar 11 caras seguidas em 11 lançamentos, sem saber nada antes?

   ::: resposta
   A próxima é cara com probabilidade $\frac{1}{2}$, porque os lançamentos são independentes. Já as 11 caras seguidas, desde o início, têm probabilidade $\left(\frac{1}{2}\right)^{11} = \frac{1}{2048}$. As duas perguntas são diferentes: a segunda inclui as 10 primeiras caras, a primeira já as conhece.
   :::

6. Uma doença atinge 2% da população. O exame dá positivo em 95% dos doentes e, por engano, em 5% dos saudáveis. Dado um resultado positivo, qual é a probabilidade de a pessoa estar doente? (Use 10 000 pessoas.)

   ::: resposta
   Doentes: 200, dos quais $95\%$ testam positivo, 190. Saudáveis: 9 800, dos quais $5\%$ testam positivo, 490. Total de positivos: $190 + 490 = 680$. A probabilidade é $\frac{190}{680} = \frac{19}{68} \approx 27{,}9\%$.
   :::

7. Dois jogadores disputam o primeiro a ganhar 4 rodadas, com a mesma chance em cada uma. O jogo é interrompido com $A$ ganhando por 3 a 1. Qual é a fração do prêmio justa para $B$?

   ::: resposta
   $B$ precisa ganhar as 3 rodadas que faltam, e cada uma tem chance $\frac{1}{2}$: $\left(\frac{1}{2}\right)^3 = \frac{1}{8}$. A fração justa para $B$ é $\frac{1}{8}$, e para $A$, $\frac{7}{8}$.
   :::

## Concluindo

Começamos com uma sala de 23 pessoas e uma intuição que errava feio. A conta não usou nada além de contar: o espaço amostral de $365^{23}$ casos, o complemento para fugir da lista das repetições e o arranjo de 365 dias para os casos de aniversários todos diferentes. Probabilidade, no fim, é a razão entre o que nos interessa e tudo o que pode acontecer.

No caminho, a mesma ideia resolveu um jogo de cartas, um exame de saúde e um programa de prêmios: definir bem o espaço amostral, contar com cuidado e desconfiar de quando a informação muda a conta. Os dois enganos mais comuns, achar que a moeda "compensa" e ignorar a base do exame, vêm de esquecer isso.

Aqui entra o limite do que fizemos: só tratamos casos igualmente prováveis e contamos tudo na mão. O próximo passo é estudar como as medidas se espalham em torno de um valor típico, o que pede uma ferramenta nova, a estatística.

Até a próxima!

## Fontes

- [OpenStax, *Precalculus 2e*, 11.7 Probability](https://openstax.org/books/precalculus-2e/pages/11-7-probability): experimento, resultado, espaço amostral, evento, probabilidade entre 0 e 1, probabilidade de resultados igualmente prováveis, união, eventos mutuamente exclusivos e complemento.
- [OpenStax, *Introductory Statistics 2e*, 3.1 Terminology](https://openstax.org/books/introductory-statistics-2e/pages/3-1-terminology): frequência relativa, lei dos grandes números e probabilidade condicional.
- [OpenStax, *Introductory Statistics 2e*, 3.2 Independent and Mutually Exclusive Events](https://openstax.org/books/introductory-statistics-2e/pages/3-2-independent-and-mutually-exclusive-events): eventos independentes e eventos mutuamente exclusivos, que não são a mesma coisa.
- [OpenStax, *Introductory Statistics 2e*, 3.3 Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability): regra do produto e regra da adição.
- [MacTutor, Blaise Pascal](https://mathshistory.st-andrews.ac.uk/Biographies/Pascal/): as cinco cartas de 1654 com Fermat, o problema dos dados e o problema dos pontos.
- [MacTutor, Pierre de Fermat](https://mathshistory.st-andrews.ac.uk/Biographies/Fermat/): a correspondência de 1654 com Pascal e o papel dos dois na fundação da teoria da probabilidade.
- [MacTutor, Girolamo Cardano](https://mathshistory.st-andrews.ac.uk/Biographies/Cardan/): as datas de vida, o jogo como sustento e o *Liber de Ludo Aleae*, escrito por volta de 1563 e publicado em 1663.
- [Documentação do Python, módulo `random`](https://docs.python.org/3/library/random.html): o gerador Mersenne Twister, `random()`, `randrange()`, `seed()` e o aviso contra o uso em segurança.
- Iezzi e outros, *Fundamentos de Matemática Elementar*, volume 5 (Atual), capítulo III (Probabilidade): o tópico do artigo.
