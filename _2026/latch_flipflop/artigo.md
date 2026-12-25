---
titulo: "Como duas portas conseguem lembrar de um bit? Latch e flip-flop"
slug: como-duas-portas-conseguem-lembrar-de-um-bit-latch-e-flip-flop
descricao: "Duas portas NOR, cada uma ligada na saída da outra, guardam um bit. Do latch ao flip-flop e ao contador: como um circuito passa a lembrar."
serie: computacao
ordem: 8
tags: [ciência da computação]
requisitos: [existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade, como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma]
data: "2027-01-11"
status: pronto
---

Pegue o somador de 4 bits do [artigo sobre portas lógicas](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma), ligue nas entradas $3$ e $4$ e leia $7$ na saída. Agora troque as entradas por $1$ e $1$. A saída vira $2$, e o $7$ some, sem deixar rastro.

O somador não lembra de nada. A saída dele é só uma conta das entradas de agora, e quando elas mudam o resultado antigo desaparece. Isso é ótimo para somar, mas um computador assim não executa programa nenhum. Programa é uma sequência de passos, e cada passo usa o que o anterior deixou guardado.

Então fica a pergunta: de que é feita uma memória? Não de uma peça nova. A resposta que vamos ver é que **duas portas NOR, cada uma ligada na saída da outra, guardam um bit**. Do desenho mais simples dessa ideia vamos chegar ao flip-flop, o tijolo de que os registradores da CPU são feitos, e no fim a um contador que conta sozinho.

Então pegue papel e caneta, e vamos lá.

## Circuitos que lembram

Todos os circuitos que vimos até aqui são **combinacionais**: a saída depende só das entradas do momento. Um circuito **sequencial** é o que tem memória, e por isso a saída depende das entradas de agora **e** do que aconteceu antes. O que ficou guardado se chama **estado**, a mesma palavra do [artigo sobre autômatos](/articles/o-que-uma-catraca-consegue-lembrar-automatos-finitos). Lá a catraca "lembrava" se estava trancada ou destrancada, e a gente simplesmente supôs que isso era possível. Agora vamos construir essa lembrança.

Para guardar um bit, precisamos de algo que fique em $0$ ou em $1$ sozinho, sem ninguém segurando. A ideia é a **realimentação**: ligar a saída de volta na entrada.

O jeito mais simples de ver isso usa duas portas NOT. Ligue a saída da primeira na entrada da segunda, e a saída da segunda na entrada da primeira. Se a primeira estiver recebendo $0$, ela devolve $1$, a segunda recebe esse $1$ e devolve $0$, que é justamente o que a primeira estava recebendo. O laço se sustenta. Se a primeira estiver recebendo $1$, vale o mesmo com tudo trocado. O circuito tem dois estados estáveis, e fica em qualquer um deles para sempre: é um **elemento biestável**, e guarda um bit.

Só que esse circuito não tem nenhuma entrada. Ele guarda um bit, mas ninguém escolhe qual. Falta um jeito de escrever.

## Válvulas em 1918

A ideia de usar dois elementos que se seguram um ao outro é mais velha que o computador. Em 21 de junho de 1918, os físicos britânicos William Eccles e Frank Jordan, professores do City and Guilds Technical College, em Londres, pediram a patente de um aparelho chamado "Improvements in Ionic Relays", "melhorias em relés iônicos". A patente, de número 148.582, só foi publicada em 1920.

O aparelho era um relé, um amplificador de sinais para telegrafia e telefonia. Pelo resumo da patente, ele usa um par de válvulas (ou um número par delas) ligadas em sequência, com uma ligação de volta. As válvulas eram tubos de vidro sem ar que controlavam uma corrente com outra, o papel que mais tarde o transistor assumiu. Eccles e Jordan pensavam em telegrafia: não havia computador nenhum à vista.

Em setembro de 1919, eles descreveram o circuito numa nota de uma página na revista *The Electrician*, com o título "A trigger relay utilizing three-electrode thermionic vacuum tubes", "um relé de disparo com válvulas termiônicas de três eletrodos". O circuito ficou conhecido como **circuito de disparo** (*trigger*) de Eccles-Jordan: duas válvulas, e dois estados estáveis. Dois estados estáveis é exatamente o que se precisa para guardar um bit, e é essa a propriedade que vamos usar daqui em diante.

Hoje o mesmo desenho se faz com portas lógicas, e é ele que vamos montar.

## O latch SR

Lembra da porta NOR? Ela dá $1$ só quando as duas entradas são $0$. Vamos ligar duas, uma na saída da outra, e dar a cada uma uma entrada de fora:

![Duas portas NOR ligadas em cruz. A de cima recebe R e a saída da de baixo; a de baixo recebe S e a saída da de cima. As saídas são Q, em cima, e ¬Q, embaixo.](imagens/latch-sr.svg)

Esse circuito é o **latch SR**. A palavra *latch* quer dizer "trinco", e a ideia é essa: o circuito tranca um bit. As entradas são $S$ (de *set*, "pôr em $1$") e $R$ (de *reset*, "pôr em $0$"), e as saídas são $Q$, o bit guardado, e $\neg Q$, que deve ser sempre o contrário dele.

Para entender um circuito desconhecido, o melhor caminho é montar a tabela-verdade. Cada porta olha as suas duas entradas, e a saída de uma é entrada da outra. Vamos aos quatro casos de $(S, R)$.

- **$R = 1$ e $S = 0$.** A porta de cima recebe um $1$ em $R$, e uma NOR com algum $1$ na entrada dá $0$: então $Q = 0$. A de baixo recebe $S = 0$ e $Q = 0$, e dá $\neg Q = 1$. Resultado: $Q = 0$. O bit foi **zerado**.
- **$S = 1$ e $R = 0$.** O mesmo raciocínio, de baixo para cima: $\neg Q = 0$, e a de cima recebe $0$ e $0$, e dá $Q = 1$. O bit foi **posto em $1$**.
- **$S = 0$ e $R = 0$.** Aqui as duas entradas de fora não fazem nada, e o circuito vira o laço biestável de antes. Se $Q = 0$ e $\neg Q = 1$, a porta de cima vê $0$ e $1$ e dá $0$, a de baixo vê $0$ e $0$ e dá $1$: tudo continua como estava. Se $Q = 1$ e $\neg Q = 0$, acontece o mesmo com os papéis trocados. As duas situações se sustentam, e quem decide qual vale é o passado. O circuito **lembra**.
- **$S = 1$ e $R = 1$.** As duas portas recebem um $1$, e as duas dão $0$. Então $Q = 0$ e $\neg Q = 0$, e a promessa de que as saídas são contrárias foi quebrada.

Em forma de tabela, com $Q$ para o valor que a saída tinha antes e $Q'$ para o valor depois:

| $S$ | $R$ | $Q'$ | $\neg Q'$ |
|:-:|:-:|:-:|:-:|
| $0$ | $0$ | $Q$ | $\neg Q$ |
| $0$ | $1$ | $0$ | $1$ |
| $1$ | $0$ | $1$ | $0$ |
| $1$ | $1$ | $0$ | $0$ |

Veja a linha de cima. É a primeira vez, entre os circuitos da série, que a saída de um circuito não é função das entradas. Com $S = R = 0$, a saída pode ser $0$ ou $1$, e só sabemos qual olhando a história. E toda a história cabe num bit: não importa quantas vezes o latch foi posto em $1$ e zerado, o que decide o futuro é qual foi o último pulso, de $S$ ou de $R$.

### O estado proibido

A última linha da tabela tem um problema além das duas saídas iguais. Mandar $S = R = 1$ é pedir para pôr em $1$ e zerar ao mesmo tempo, o que não faz sentido. O problema aparece quando, depois disso, as duas entradas voltam a $0$ juntas.

Para ver o que acontece, vamos simular o circuito em Python. Cada passo recalcula as duas portas ao mesmo tempo, cada uma olhando para a saída que a outra tinha no passo anterior:

```python
>>> def nor(a, b):
...     return 1 - (a | b)
>>> def passo(s, r, q, nq):
...     return nor(r, nq), nor(s, q)
>>> def estabilizar(s, r, q, nq):
...     for _ in range(8):
...         novo = passo(s, r, q, nq)
...         if novo == (q, nq):
...             return novo
...         q, nq = novo
...     return None
```

O `passo` é o circuito da figura: a porta de cima recebe `r` e `nq`, a de baixo recebe `s` e `q`. A função `estabilizar` repete o passo até as saídas pararem de mudar, e devolve `None` se isso não acontecer em oito passos. Vamos testar a sequência $S, R$ igual a $(1, 0)$, $(0, 0)$, $(0, 1)$, $(0, 0)$:

```python
>>> q, nq = 0, 1
>>> for s, r in [(1, 0), (0, 0), (0, 1), (0, 0)]:
...     q, nq = estabilizar(s, r, q, nq)
...     print(s, r, "->", q)
1 0 -> 1
0 0 -> 1
0 1 -> 0
0 0 -> 0
```

O $1$ ficou guardado enquanto $S$ e $R$ eram $0$, o $R$ o apagou, e o $0$ também ficou guardado. É um bit de memória. Agora o estado proibido:

```python
>>> estabilizar(1, 1, 0, 1)
(0, 0)
>>> estabilizar(0, 0, 0, 0)
```

A primeira chamada devolve as duas saídas em $0$, como na tabela. A segunda parte desse estado e solta as duas entradas. Ela não imprime nada, porque devolve `None`: as saídas não se estabilizam. No modelo, as duas portas veem $0$ e $0$ no mesmo instante, as duas passam a $1$, depois as duas veem um $1$ e voltam a $0$, e assim para sempre. O que um circuito de verdade faria depende de pequenas diferenças entre as portas, que o modelo não tem. Por isso quem projeta nunca deixa o latch SR chegar nessa situação: $S = R = 1$ é **proibido**.

## O latch D: o quê e quando

O latch SR tem outro defeito, mais sutil: as entradas $S$ e $R$ misturam duas decisões. Um pulso em $S$ diz **o que** guardar (um $1$) e, ao mesmo tempo, **quando** guardar (agora). Fica mais fácil projetar um circuito se as duas decisões estiverem separadas, cada uma no seu fio.

A solução é o **latch D**. Ele tem uma entrada de dado, $D$, que diz o que guardar, e uma entrada de habilitação, $E$ (de *enable*), que diz quando. Por dentro, há um latch SR, duas portas AND e uma NOT:

![Latch D: uma porta AND recebe E e D e liga na entrada S de um latch SR; outra AND recebe E e o contrário de D, passado por uma NOT, e liga na entrada R.](imagens/latch-d.svg)

As duas portas AND fazem $S = D \land E$ e $R = \neg D \land E$. Veja o que isso dá:

- Com $E = 0$, as duas ficam em $0$, e o latch SR está no caso de memória, $S = R = 0$. Ele mantém o que tinha.
- Com $E = 1$, uma das duas vale $1$ e a outra vale $0$, dependendo de $D$. Se $D = 1$, então $S = 1$ e $R = 0$, e o latch põe $Q$ em $1$. Se $D = 0$, vale o contrário, e $Q$ vai a $0$. Em qualquer dos casos, $Q = D$.
- O estado proibido $S = R = 1$ nunca acontece, porque $D$ e $\neg D$ não valem $1$ ao mesmo tempo.

| $E$ | $D$ | $Q'$ |
|:-:|:-:|:-:|
| $0$ | $0$ | $Q$ |
| $0$ | $1$ | $Q$ |
| $1$ | $0$ | $0$ |
| $1$ | $1$ | $1$ |

Com $E = 1$, o latch deixa o dado passar como se não estivesse ali, e por isso se diz que ele está **transparente**. Com $E = 0$, ele está **opaco**: o dado novo bate na porta e não entra. No código:

```python
>>> def latch_d(e, d, q, nq):
...     return estabilizar(d & e, (1 - d) & e, q, nq)
>>> q, nq = 0, 1
>>> for e, d in [(1, 1), (0, 0), (0, 1), (1, 0), (0, 1)]:
...     q, nq = latch_d(e, d, q, nq)
...     print(e, d, "->", q)
1 1 -> 1
0 0 -> 1
0 1 -> 1
1 0 -> 0
0 1 -> 0
```

Com $E = 1$, o $Q$ acompanha o $D$. Com $E = 0$, o $D$ pode oscilar à vontade, que o $Q$ não se mexe.

Só que a transparência traz um problema, e dele vem o próximo passo. Suponha que queremos um bit que **vire** a cada vez: ligamos $\neg Q$ de volta em $D$. Enquanto $E$ vale $1$, o latch está transparente, o novo $Q$ chega em $D$ e atravessa o latch de novo. No modelo, cada avaliação inverte o bit:

```python
>>> q, nq = 0, 1
>>> for _ in range(4):
...     q, nq = latch_d(1, nq, q, nq)
...     print(q, end=" ")
1 0 1 0 
```

Quantas vezes o bit vira depende de quanto tempo o $E$ fica em $1$, e ninguém controla isso com precisão. O que queremos é guardar o dado em **um instante**, e não ao longo de um intervalo.

## O clock e a borda de subida

Para marcar esse instante, os circuitos sequenciais usam o **clock**, um sinal que alterna sem parar entre $0$ e $1$, em ritmo regular. O que interessa são os momentos em que ele muda. A passagem de $0$ para $1$ é a **borda de subida**.

O **flip-flop D** é o circuito que faz o que queremos: **copia $D$ para $Q$ na borda de subida do clock e guarda o valor em todos os outros momentos**. Vale reler essa frase, porque é a definição que usamos daqui em diante. O dado $D$ diz o que guardar, e a borda do clock diz quando.

Ele se faz com dois latches D em série, e o truque é que os dois nunca ficam abertos ao mesmo tempo:

![Flip-flop D: dois latches D em fila. O primeiro, o mestre, recebe o clock invertido por uma porta NOT; o segundo, o escravo, recebe o clock direto. A saída do mestre, N, é a entrada do escravo.](imagens/flip-flop.svg)

O primeiro latch é o **mestre**, e o segundo é o **escravo**. O mestre recebe o clock invertido, e o escravo recebe o clock como ele é.

- Com $\text{CLK} = 0$, o mestre está transparente e o escravo está opaco. O valor de $D$ atravessa o mestre e chega em $N$, mas para aí, porque o escravo está fechado. $Q$ não muda.
- Com $\text{CLK} = 1$, é o contrário: o mestre fecha e o escravo abre. O escravo passa para $Q$ o valor que estava em $N$, e $N$ não muda mais, porque o mestre está fechado. Mexer em $D$ não adianta.

O resultado é que $Q$ recebe o valor que $D$ tinha um instante antes de o clock subir. É como uma eclusa de canal, com duas comportas que nunca abrem juntas: o barco só passa de um lado para o outro quando uma fecha e a outra abre, e nunca existe um caminho aberto de ponta a ponta.

![Diagrama de tempo com três linhas: CLK, D e Q. O clock sobe três vezes. Q copia D em cada subida e ignora a mudança de D que acontece com o clock em 1.](imagens/tempo.svg)

O diagrama de tempo mostra isso. Nas três subidas do clock, $D$ vale $1$, $0$ e $1$, e $Q$ passa a valer o mesmo logo depois de cada uma. No meio do caminho, $D$ muda de $1$ para $0$ com o clock ainda em $1$, e $Q$ nem se mexe. O flip-flop só olha para $D$ nas bordas. No código:

```python
>>> def flip_flop(clk, d, estado):
...     mestre = latch_d(1 - clk, d, *estado[0])
...     escravo = latch_d(clk, mestre[0], *estado[1])
...     return mestre, escravo
>>> estado = ((0, 1), (0, 1))
>>> saidas = []
>>> for clk, d in [(0, 0), (0, 1), (1, 1), (1, 0), (0, 0), (0, 0), (1, 0), (0, 1), (0, 1), (1, 1)]:
...     estado = flip_flop(clk, d, estado)
...     saidas.append(estado[1][0])
>>> saidas
[0, 0, 1, 1, 1, 1, 0, 0, 0, 1]
```

Cada par `(clk, d)` é um instante. Os $Q$ só mudam nos instantes em que o clock passa de $0$ para $1$: o terceiro (com $D = 1$), o sétimo (com $D = 0$) e o último (com $D = 1$). Repare no quarto par, $\text{CLK} = 1$ e $D = 0$: o $D$ já mudou, e a saída continua em $1$.

## Registradores

Um flip-flop guarda um bit. Para guardar um número, usamos vários, todos com o mesmo clock. Um **registrador** de $n$ bits é um grupo de $n$ flip-flops que compartilham o $\text{CLK}$, de modo que todos os bits se atualizam no mesmo instante. Como vimos no [artigo de bases](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), $n$ bits guardam $2^n$ valores, de $0$ a $2^n - 1$. Um registrador de $4$ bits guarda um número de $0$ a $15$.

A palavra apareceu no [artigo sobre ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula), quando falamos dos registradores de $24$ bits do Patriot: as memórias de trabalho do processador, onde as contas são feitas. Agora você sabe de que elas são feitas.

Falta uma peça para fazer algo com um registrador: um circuito que calcule o novo valor, a partir do que está guardado.

## Um contador

Vamos fazer um circuito que conta. A ideia: pegar a saída do registrador, passar por um circuito que soma $1$ e ligar o resultado de volta na entrada do próprio registrador. A cada borda de subida, o registrador troca o que tinha por esse valor mais um.

O circuito que soma $1$ já está pronto: é uma fila de meios somadores, como no [artigo das portas](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma), com o "vai um" começando em $1$. Cada bit $b$ vira $b \oplus c$, e o "vai um" que segue adiante é $b \land c$. Aqui entra o motivo de termos feito o flip-flop em vez de usar o latch: o valor que sai do registrador passa pelo somador e volta para a entrada. Com um latch transparente, esse laço correria enquanto o clock estivesse em $1$, como no bit que virava sem parar. No flip-flop, o dado só entra na borda, e depois dela a entrada pode mudar à vontade.

```python
>>> def mais_um(bits):
...     """bits[0] é o bit menos significativo."""
...     vai_um, saida = 1, []
...     for b in bits:
...         saida.append(b ^ vai_um)
...         vai_um = b & vai_um
...     return saida
>>> def ciclo(estados):
...     """Um ciclo do clock: baixo, sobe, e a entrada muda logo depois."""
...     for clk in (0, 1, 1):
...         d = mais_um([e[1][0] for e in estados])
...         estados = [flip_flop(clk, x, e) for x, e in zip(d, estados)]
...     return estados
>>> estados = [((0, 1), (0, 1))] * 4
>>> valores = []
>>> for _ in range(18):
...     estados = ciclo(estados)
...     valores.append(sum(e[1][0] << i for i, e in enumerate(estados)))
>>> valores
[1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 0, 1, 2]
```

Cada elemento de `valores` é o número guardado nos quatro flip-flops depois de uma borda. O registrador conta de $1$ a $15$ e, no pulso seguinte, volta para $0$: o último bit de "vai um" não tem para onde ir, e o contador funciona como o odômetro de um carro, que passa de $99999$ para $00000$. Com $n$ bits, o contador completa uma volta a cada $2^n$ pulsos.

Esse circuito junta tudo o que vimos na série de computação. Os números em binário, a soma feita por portas, a lógica por trás de cada porta, e agora um fio de volta que faz o circuito depender do próprio passado.

## Resumo

| Circuito | Entradas | O que faz |
|:-:|:-:|---|
| Latch SR | $S$, $R$ | $S = 1$ põe $Q$ em $1$, $R = 1$ põe em $0$, $S = R = 0$ mantém, $S = R = 1$ é proibido |
| Latch D | $D$, $E$ | com $E = 1$, $Q = D$ (transparente); com $E = 0$, mantém (opaco) |
| Flip-flop D | $D$, $\text{CLK}$ | copia $D$ para $Q$ na borda de subida e mantém nos outros instantes |
| Registrador | $n$ flip-flops, um $\text{CLK}$ | guarda $n$ bits, de $0$ a $2^n - 1$ |
| Contador | registrador mais um somador de $1$ | a cada borda, o valor guardado aumenta em $1$ |

## Exercícios

1. Um latch SR começa com $Q = 0$. Aplicam-se, em ordem, os pares $(S, R)$ iguais a $(1, 0)$, $(0, 0)$, $(0, 1)$, $(0, 0)$ e $(1, 0)$. Qual é o $Q$ depois de cada um?

   ::: resposta
   $(1, 0)$ põe em $1$; $(0, 0)$ mantém, então $1$; $(0, 1)$ zera, então $0$; $(0, 0)$ mantém, então $0$; $(1, 0)$ põe em $1$. Os valores são $1$, $1$, $0$, $0$, $1$.
   :::

2. Um latch D começa com $Q = 0$. Aplicam-se, em ordem, os pares $(E, D)$ iguais a $(1, 1)$, $(0, 0)$, $(1, 0)$, $(0, 1)$ e $(1, 1)$. Qual é o $Q$ depois de cada um?

   ::: resposta
   Com $E = 1$, $Q$ copia $D$; com $E = 0$, mantém. Então: $(1, 1)$ dá $1$; $(0, 0)$ mantém $1$; $(1, 0)$ dá $0$; $(0, 1)$ mantém $0$; $(1, 1)$ dá $1$. Os valores são $1$, $1$, $0$, $0$, $1$.
   :::

3. Um flip-flop D começa com $Q = 0$. Nas três primeiras bordas de subida do clock, $D$ vale $1$, $1$ e $0$, nessa ordem. Entre a primeira e a segunda borda, $D$ passa um tempo em $0$. Qual é o $Q$ logo depois de cada borda? E o que ele vale entre as bordas?

   ::: resposta
   O flip-flop copia o $D$ que existe no instante da borda: $Q$ vale $1$, $1$ e $0$ depois das três bordas. Entre elas, $Q$ não muda, inclusive quando $D$ passa pelo $0$ entre a primeira e a segunda: o flip-flop só olha para $D$ nas bordas.
   :::

4. Um contador de $4$ bits guarda $(1011)_2$. Que valor ele guarda depois de $6$ pulsos de clock? Quantos pulsos um contador de $8$ bits leva para voltar ao valor de partida?

   ::: resposta
   $(1011)_2 = 11$, e $11 + 6 = 17$. Como o contador de $4$ bits tem $2^4 = 16$ valores, $17 - 16 = 1$, e ele guarda $(0001)_2$. Um contador de $8$ bits tem $2^8 = 256$ valores, então volta ao valor de partida depois de $256$ pulsos.
   :::

5. Quantos flip-flops são necessários para guardar qualquer número de $0$ a $1000$?

   ::: resposta
   Com $n$ flip-flops guardamos os valores de $0$ a $2^n - 1$, e queremos $2^n - 1 \geq 1000$, isto é, $2^n \geq 1001$. Como $2^9 = 512$ é pouco e $2^{10} = 1024$ basta, são necessários $10$ flip-flops.
   :::

## Concluindo

Começamos com um somador que esquecia tudo e uma pergunta: de que é feita uma memória? A resposta cabe numa figura de duas portas. Cada uma segura a outra no estado em que está, e um pulso de fora decide qual dos dois estados vale. Separar o **o quê** do **quando**, com o latch D, e depois marcar o quando com a borda do clock, com o flip-flop, foi o que transformou esse truque num componente que dá para empilhar em milhões, todos mudando no mesmo ritmo.

O latch é também um autômato, de dois estados, com entradas que escolhem entre eles. O contador é um autômato de $2^n$ estados, e o registrador junto com o circuito que calcula o próximo valor é a forma geral de uma máquina de estados de verdade.

O que falta para chegar a um computador é juntar essas peças: registradores, um circuito que calcula (o somador é só o começo) e um clock marcando o ritmo. Isso aparece mais adiante na série, no artigo sobre o que uma CPU faz.

Até a próxima!

## Fontes

- [MIT OpenCourseWare, 6.004 Computation Structures (primavera de 2017), unidade 5: lógica sequencial](https://ocw.mit.edu/courses/6-004-computation-structures-spring-2017/pages/c5/c5s1/): o nome de circuito sequencial, o latch D como memória com realimentação, o registrador com latches mestre e escravo, o clock invertido no mestre e a borda de subida.
- [Patente GB 148.582, "Improvements in Ionic Relays", de W. H. Eccles e F. W. Jordan (Google Patents)](https://patents.google.com/patent/GB148582A/en): o pedido de 21 de junho de 1918, a publicação em 1920 e a descrição de um relé com um par de válvulas e uma ligação de volta.
- [History of Information, "Eccles & Jordan Invent the Flip-Flop Circuit"](https://historyofinformation.com/detail.php?id=3606): a nota de 19 de setembro de 1919 em *The Electrician*, v. 83, p. 298, e o uso que os autores previam para o invento (telegrafia e telefonia).
- Harris e Harris, *Digital Design and Computer Architecture: ARM Edition*, Morgan Kaufmann, capítulo 3 (Sequential Logic Design), seção 3.2: o latch SR com duas portas NOR e sua tabela, o latch D, o flip-flop mestre-escravo e o registrador de $N$ bits.
