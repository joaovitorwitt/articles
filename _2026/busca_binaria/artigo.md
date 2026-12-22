---
titulo: "Como achar um nome entre um milhão em 20 passos? Busca binária"
slug: como-achar-um-nome-entre-um-milhao-em-20-passos-busca-binaria
descricao: "Busca linear e busca binária, contando passos com o log na base 2, a notação O como ideia de crescimento e um erro que ficou escondido por anos."
serie: computacao
ordem: 6
tags: [ciência da computação]
requisitos: [existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario, o-que-o-taximetro-calcula-funcoes-e-graficos, em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo]
data: "2026-11-23"
status: pronto
---

Quando você procura uma palavra num dicionário de papel, não começa na primeira página para ler uma por uma. Abre no meio, olha onde caiu e decide: a palavra está antes ou depois?

Com esse jogo, entre um milhão de nomes em ordem alfabética, $20$ comparações bastam para achar qualquer um deles. Ou para ter certeza de que ele não está lá. Se a lista tiver dois milhões de nomes, o trabalho sobe para $21$.

Parece pouco demais, não parece? Neste artigo vamos contar esses passos, provar de onde sai o $20$ e ver como um programa de poucas linhas conseguiu esconder um erro por anos.

Um **algoritmo** é uma receita de passos que resolve um problema e que termina. Procurar um nome é um problema, e há mais de uma receita para ele.

## Procurando um por um

A receita mais simples é olhar o primeiro item. Se é o que você procura, acabou. Se não é, passe para o próximo, e assim até o fim. Essa é a **busca linear** (ou sequencial).

Em Python, com uma lista, ela fica assim:

```python
>>> def busca_linear(lista, alvo):
...     for i, item in enumerate(lista):
...         if item == alvo:
...             return i
...     return None
...
>>> frutas = ["uva", "caju", "manga", "figo"]
>>> busca_linear(frutas, "manga")
2
>>> busca_linear(frutas, "kiwi") is None
True
```

A função devolve a **posição** do item, contada a partir do zero, ou `None` se ele não estiver na lista. (O `enumerate` entrega cada item junto com a sua posição.)

Quantas comparações ela faz? Depende da sorte. Se o alvo é o primeiro, uma. Se é o último, ou se nem está na lista, todos os itens são comparados.

Quando falamos do custo de um algoritmo, costumamos olhar o **pior caso**: a entrada que dá mais trabalho. É uma garantia, porque nenhuma outra vai custar mais que isso. Numa lista com $n$ itens, a busca linear faz $n$ comparações no pior caso. Com um milhão de nomes, um milhão.

E se o alvo está na lista, em qualquer posição com a mesma chance? Em média, você o encontra lá pelo meio do caminho, depois de cerca de $\frac{n}{2}$ comparações. É melhor que o pior caso, mas continua crescendo junto com a lista: dobre os nomes e a média dobra também.

Ela não exige nada da lista. Os itens podem estar em qualquer ordem, e nesse caso não há muito o que fazer: sem olhar um item, você não tem como saber o que ele é.

## Cortando ao meio

Agora suponha que a lista está **ordenada**, do menor para o maior. Isso muda o quanto uma única comparação nos conta.

Olhe o item do meio. Se ele é o alvo, acabou. Se o alvo é maior que ele, então o alvo também é maior que todos os que vêm antes, e a primeira metade inteira pode ser descartada sem ser olhada. Se o alvo é menor, descartamos a segunda metade. Depois repetimos a receita com o pedaço que sobrou, até achar o item ou não sobrar nada.

Essa é a **busca binária**. Vamos procurar o $40$ nesta lista de $11$ números:

![Quatro linhas com a mesma lista de 11 números ordenados. Em cada linha, o trecho que ainda pode conter o 40 fica em branco e o do meio é circulado: primeiro o 29, depois o 47, depois o 34 e por fim o 40. O trecho vai de 11 itens para 5, depois 2, depois 1.](imagens/busca.svg)

*Os números apagados já foram descartados. O círculo marca o meio de cada passo.*

1. O meio é o $29$. Como $40 > 29$, o $29$ e tudo o que está à esquerda saem. Sobram $5$ números.
2. O meio do que sobrou é o $47$. Como $40 < 47$, saem o $47$ e os da direita. Sobram $34$ e $40$.
3. Com dois itens não há um meio exato, e ficamos com o da esquerda, o $34$. Como $40 > 34$, ele sai.
4. Sobrou o $40$. Achamos.

Foram quatro passos. A busca linear levaria oito.

Aqui cada **passo** é olhar um item do meio e decidir: é ele, está antes ou está depois.

### O programa

Para escrever a receita, basta guardar onde começa e onde termina o trecho que ainda interessa. Vou chamar essas duas posições de `baixo` e `alto`.

```python
>>> def busca_binaria(lista, alvo):
...     baixo, alto = 0, len(lista) - 1
...     while baixo <= alto:
...         meio = baixo + (alto - baixo) // 2
...         if lista[meio] == alvo:
...             return meio
...         if lista[meio] < alvo:
...             baixo = meio + 1
...         else:
...             alto = meio - 1
...     return None
...
>>> numeros = [3, 7, 12, 18, 21, 29, 34, 40, 47, 55, 61]
>>> busca_binaria(numeros, 40)
7
>>> busca_binaria(numeros, 41) is None
True
```

O `//` é a divisão que joga fora a parte fracionária, e `lista[meio]` é o item que está na posição `meio`.

Repare no $+1$ e no $-1$. O item do meio já foi conferido, então ele sai junto com a metade descartada. É isso que garante que o trecho sempre encolhe e que o laço termina.

A conta do `meio` também parece estranha. Por que não `(baixo + alto) // 2`? Guarde essa pergunta.

### Ordenada de verdade

A busca binária confia na ordem sem conferir. Se a lista estiver bagunçada, ela não avisa: apenas descarta a metade errada e pode responder que um item não existe quando ele está ali.

```python
>>> busca_binaria([40, 61, 3, 12, 7], 40) is None
True
```

Ordenar uma lista também dá trabalho, e os jeitos de fazer isso são assunto para outro artigo. Mas uma lista é ordenada uma vez e consultada muitas, e aí o esforço se paga.

## Contando os passos

Vamos ao $20$. No pior caso, o alvo sempre fica na parte maior, ou nem está na lista.

Quando o trecho tem $m$ itens, tiramos o do meio e sobram $m - 1$, divididos em dois lados. O lado maior tem $\lfloor \frac{m}{2} \rfloor$ itens. O símbolo $\lfloor x \rfloor$ é o **piso** de $x$: o maior inteiro que não passa de $x$. Assim, $\lfloor 5{,}5 \rfloor = 5$ e $\lfloor 4 \rfloor = 4$.

Confira com a figura: com $11$ itens sobraram $5$, e com $5$ sobraram $2$.

Ou seja, cada passo corta o trecho pelo menos pela metade. Começando com $n$ itens, depois de $k$ passos restam no máximo $\frac{n}{2^k}$. A busca precisa acabar quando esse número fica menor que $1$, porque não existe meio item:

$$\frac{n}{2^k} < 1 \quad \text{é o mesmo que} \quad 2^k > n$$

Então o número de passos no pior caso é o menor $k$ com $2^k > n$.

Para um milhão, $2^{19} = 524\,288$ ainda não passa, e $2^{20} = 1\,048\,576$ passa. São $20$ passos. Aí está o número do começo.

### O logaritmo

No [artigo de exponencial e logaritmo](/articles/em-quanto-tempo-uma-divida-dobra-exponencial-e-logaritmo), vimos que $\log_2 n$ é o expoente a que se eleva o $2$ para chegar em $n$. Lido de outro jeito, é quantas vezes dá para dividir $n$ por $2$ até chegar em $1$.

**Teorema.** No pior caso, a busca binária numa lista de $n \geq 1$ itens faz $\lfloor \log_2 n \rfloor + 1$ passos.

**Prova.** Queremos o menor $k$ com $2^k > n$. Como o logaritmo na base $2$ é crescente, $2^k > n$ quer dizer $k > \log_2 n$. O menor inteiro maior que $\log_2 n$ é $\lfloor \log_2 n \rfloor + 1$. E esse número de passos acontece mesmo: basta procurar um item maior que todos os da lista, porque o lado da direita é sempre o maior (ou um dos dois de mesmo tamanho).

Para $n = 11$, $\log_2 11 \approx 3{,}46$, e a fórmula dá $4$. Para um milhão, $\log_2 1\,000\,000 \approx 19{,}93$, e dá $20$.

Essa conta tem um parente. No [artigo de bases numéricas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario), vimos que escrever um número em binário é dividi-lo por $2$ repetidas vezes, guardando os restos. Por isso o pior caso da busca binária é exatamente a quantidade de bits de $n$. Um milhão em binário tem $20$ algarismos.

E dobrar a lista custa um passo a mais. De um milhão para dois milhões, de $20$ para $21$. De um milhão para um bilhão (mil vezes mais itens), de $20$ para $30$.

## A notação O

Contar o número exato de passos é bom, mas muitas vezes o que interessa é outra coisa: o que acontece com o trabalho quando a entrada cresce?

Um computador mais rápido faz cada passo em menos tempo. Um programa mais caprichado gasta duas instruções onde outro gastava três. Nada disso muda o fato de que a busca linear, com o dobro de itens, faz o dobro de comparações, e a binária faz só uma a mais.

Para falar do crescimento sem se prender a esses detalhes, usa-se a **notação O** (lê-se "ó grande"). Dizer que um algoritmo é $O(n)$ significa que, para entradas grandes, o trabalho dele é no máximo um número fixo vezes $n$. Fazer $n$, $3n$ ou $n + 50$ passos é, nos três casos, $O(n)$.

A busca linear é $O(n)$. A binária é $O(\log n)$. Dentro do $O$ a base do logaritmo nem se escreve, porque pela mudança de base trocar uma pela outra é multiplicar por um número fixo.

Repare que $O$ é um teto. Uma definição mais precisa existe, e fica para quando formos analisar algoritmos a fundo. A letra é mais antiga que os computadores: apareceu num livro de teoria dos números do alemão Paul Bachmann, em 1894.

### Três velocidades

Falta um exemplo de crescimento pior que o linear. Para saber se uma lista tem nomes repetidos, você pode comparar cada nome com todos os outros. São $\frac{n \cdot (n - 1)}{2}$ pares, e o termo que manda nessa conta é o $n^2$: o algoritmo é $O(n^2)$.

| Itens | $\log_2 n$ (aprox.) | $n$ | $n^2$ |
|:---:|:---:|:---:|:---:|
| dez | $3$ | $10$ | $100$ |
| mil | $10$ | $1000$ | $10^6$ |
| um milhão | $20$ | $10^6$ | $10^{12}$ |
| um bilhão | $30$ | $10^9$ | $10^{18}$ |

Imagine um computador que faz um bilhão de operações por segundo. Com um bilhão de itens, $30$ operações somem num piscar de olhos, $10^9$ levam um segundo e $10^{18}$ levam $10^9$ segundos, o que dá mais de $31$ anos.

É por isso que trocar de algoritmo costuma valer mais que trocar de computador. Uma máquina mil vezes mais rápida ainda levaria mais de $11$ dias na última coluna.

(Com listas pequenas, nada disso importa muito. Entre dez itens, a diferença entre as buscas é de poucas comparações.)

> **Para programadores: `bisect`**
>
> Você não precisa escrever a busca binária em Python. O módulo `bisect`, da biblioteca padrão, já traz uma. A função `bisect_left` devolve a posição em que o alvo deveria ser inserido para a lista continuar ordenada:
>
> ```python
> >>> from bisect import bisect_left, insort
> >>> numeros = [3, 7, 12, 18, 21]
> >>> bisect_left(numeros, 12)
> 2
> >>> bisect_left(numeros, 13)
> 3
> ```
>
> Para saber se o item está lá, confira a posição devolvida: ela precisa existir e conter o alvo.
>
> ```python
> >>> def contem(lista, alvo):
> ...     i = bisect_left(lista, alvo)
> ...     return i < len(lista) and lista[i] == alvo
> ...
> >>> contem(numeros, 12), contem(numeros, 13)
> (True, False)
> ```
>
> O módulo também tem a `insort`, que insere um item mantendo a ordem:
>
> ```python
> >>> insort(numeros, 13)
> >>> numeros
> [3, 7, 12, 13, 18, 21]
> ```
>
> Só que ela é $O(n)$, e não $O(\log n)$. Achar o lugar é rápido, mas a lista do Python guarda os itens em sequência, e para abrir espaço todos os que vêm depois precisam andar uma casa. No pior caso, a inserção no começo, anda a lista inteira. A própria documentação avisa que a busca rápida é dominada pela inserção lenta.
>
> Se o seu programa insere muito e busca pouco, a lista ordenada talvez não seja a melhor escolha. E `x in lista` é sempre uma busca linear, mesmo que a lista esteja ordenada: o Python não tem como saber disso.

## O erro que se escondeu

Voltemos à pergunta sobre o meio. A conta que todo mundo escreveria é

```text
meio = (baixo + alto) / 2
```

Matematicamente, está certa. O problema é que em muitas linguagens um inteiro tem **largura fixa**. No [artigo sobre números negativos](/articles/o-numero-que-da-a-volta-como-o-computador-guarda-os-negativos), vimos que um inteiro de $32$ bits com sinal vai até $2^{31} - 1 = 2\,147\,483\,647$, e que passar disso é um **estouro**: a conta dá a volta.

Suponha que `baixo` seja $1\,200\,000\,000$ e `alto` seja $1\,500\,000\,000$. Os dois cabem. A soma, $2\,700\,000\,000$, não cabe. Numa linguagem que dá a volta, como o Java, o resultado vira

$$2\,700\,000\,000 - 2^{32} = -1\,594\,967\,296$$

A metade disso é um número negativo, e o programa tenta ler uma posição que não existe.

A correção é calcular o meio sem passar pela soma grande:

```text
meio = baixo + (alto - baixo) / 2
```

A distância entre `alto` e `baixo` é sempre menor que o tamanho da lista, então nada estoura. No exemplo, dá $1\,200\,000\,000 + 150\,000\,000 = 1\,350\,000\,000$. (No Python os inteiros crescem o quanto for preciso, e as duas formas funcionam. Usei a segunda no código porque é o hábito que vale levar para outras linguagens.)

Em 2006, Joshua Bloch, do Google, contou que a busca binária da biblioteca do Java, escrita por ele, tinha exatamente esse erro, e que o mesmo acontecia com a versão do livro *Programming Pearls*, de Jon Bentley, que o autor tinha provado correta e testado. A do livro, de 1986, passou duas décadas sem que ninguém notasse. O defeito só aparece em listas com cerca de um bilhão de itens ou mais, um tamanho que, segundo Bloch, era inconcebível nos anos 1980 e hoje é comum.

Bloch lembra ainda que a primeira busca binária foi publicada em 1946, mas a primeira que funcionava para qualquer tamanho de lista só apareceu em 1962. A ideia cabe numa frase. Os detalhes (o $+1$, o `<=`, a conta do meio) são outra história.

## Resumo

| Ideia | O que quer dizer |
|---|---|
| Algoritmo | receita de passos que resolve um problema e termina |
| Busca linear | olha item por item; $n$ comparações no pior caso |
| Busca binária | lista ordenada; descarta metade a cada passo |
| Pior caso da binária | $\lfloor \log_2 n \rfloor + 1$ passos |
| Piso $\lfloor x \rfloor$ | maior inteiro que não passa de $x$ |
| Notação $O$ | teto para o crescimento do trabalho |
| $O(\log n)$, $O(n)$, $O(n^2)$ | do que cresce mais devagar ao que cresce mais rápido |
| Meio sem estouro | `baixo + (alto - baixo) / 2` |

## Exercícios

1. Na lista $[2, 5, 8, 13, 21, 34, 55]$, quais itens a busca binária olha ao procurar o $5$?

   ::: resposta
   Primeiro o do meio, $13$. Como $5 < 13$, sobra $[2, 5, 8]$, e o meio é o $5$. São dois passos: $13$ e $5$.
   :::

2. Quantos passos, no pior caso, para uma lista de $1000$ itens? E de $5000$?

   ::: resposta
   $2^{9} = 512$ e $2^{10} = 1024 > 1000$: são $10$ passos. $2^{12} = 4096$ e $2^{13} = 8192 > 5000$: são $13$.
   :::

3. Qual é a maior lista que a busca binária resolve em no máximo $8$ passos?

   ::: resposta
   Precisamos de $2^8 > n$, ou seja, $n < 256$. A maior lista tem $255$ itens.
   :::

4. Alguém pensa num número de $1$ a $100$ e, a cada palpite seu, responde "é esse", "é maior" ou "é menor". Quantos palpites bastam sempre?

   ::: resposta
   É uma busca binária numa lista de $100$ itens. Como $2^6 = 64$ e $2^7 = 128 > 100$, bastam $7$ palpites. O primeiro é $50$.
   :::

5. Um programa $O(n^2)$ leva $2$ segundos com $1000$ itens. Se o tempo for proporcional a $n^2$, quanto leva com $10\,000$?

   ::: resposta
   A entrada ficou $10$ vezes maior, e o trabalho, $10^2 = 100$ vezes. São $200$ segundos.
   :::

6. Uma lista tem um milhão de nomes fora de ordem, e você vai procurar um único nome, uma única vez. Vale a pena ordenar para usar a busca binária?

   ::: resposta
   Não. A busca linear resolve com um milhão de comparações no pior caso. Para ordenar, é preciso olhar cada item pelo menos uma vez, o que já custa o mesmo tanto.
   :::

7. No programa `busca_binaria`, o que acontece se você trocar `baixo = meio + 1` por `baixo = meio`?

   ::: resposta
   O trecho pode parar de encolher. Quando `baixo` e `alto` são vizinhos, `meio` é igual a `baixo`; se o item dali for menor que o alvo, `baixo` continua no mesmo lugar e o laço não termina.
   :::

8. Com inteiros de $8$ bits com sinal (de $-128$ a $127$), `baixo` é $60$ e `alto` é $100$. O que dá a soma? E qual é o meio calculado sem estouro?

   ::: resposta
   A soma verdadeira é $160$, que não cabe. Ela dá a volta: $160 - 256 = -96$. Sem a soma, $60 + \frac{100 - 60}{2} = 80$.
   :::

## Concluindo

No dicionário do começo, abrir no meio é mais que um bom palpite. Como as palavras estão em ordem, cada olhada elimina metade das possibilidades, e quantidades enormes acabam depressa quando são cortadas ao meio repetidas vezes. É o mesmo $\log_2$ que contava bits, agora contando trabalho.

Contar passos é o começo de uma área inteira, a análise de algoritmos. No próximo artigo da trilha, sobre autômatos finitos, mudamos de pergunta: em vez de quanto uma máquina trabalha, o que uma máquina com pouquíssima memória consegue reconhecer.

Até a próxima!

## Fontes

- [NIST, *Dictionary of Algorithms and Data Structures*: binary search](https://xlinux.nist.gov/dads/HTML/binarySearch.html): a definição em vetor ordenado e o estouro na conta do meio.
- [NIST, DADS: big-O notation](https://xlinux.nist.gov/dads/HTML/bigOnotation.html): o $O$ como limite superior do crescimento.
- [OpenStax, *Introduction to Computer Science*, seção 3.3](https://openstax.org/books/introduction-computer-science/pages/3-3-formal-properties-of-algorithms): o pior caso das duas buscas e o logaritmo como contagem de divisões por 2.
- [Cornell, CS 2110: Analyzing Complexity](https://www.cs.cornell.edu/courses/cs2110/2026fa/lectures/lec05): a contagem $\lfloor \log_2 n \rfloor + 1$ na busca binária.
- [Joshua Bloch, *Nearly All Binary Searches and Mergesorts are Broken*](https://research.google/blog/extra-extra-read-all-about-it-nearly-all-binary-searches-and-mergesorts-are-broken/): o erro no Java e no livro de Bentley, e as datas de 1946 e 1962.
- [Jeff Miller, *Earliest Uses of Symbols of Number Theory* (MacTutor)](https://mathshistory.st-andrews.ac.uk/Miller/mathsym/nth/): a primeira aparição do $O$, com Bachmann em 1894.
- [Documentação do Python, módulo `bisect`](https://docs.python.org/3/library/bisect.html): `bisect_left`, `insort` e o custo da inserção.
- [Documentação do Python, complexidade dos tipos embutidos](https://docs.python.org/3/builtins/time-complexity.html): o custo de `insert` e de `x in lista`.
