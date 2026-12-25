---
titulo: "O mito do desenvolvedor 10x: de onde vem o número"
slug: o-mito-do-desenvolvedor-10x-de-onde-vem-o-numero
descricao: "De onde saiu o desenvolvedor 10x, o que os estudos medem de fato e por que comparar o melhor com o pior de um grupo exagera a diferença."
serie: computacao
ordem: 13
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Em 1975, o engenheiro Frederick Brooks escreveu no livro *The Mythical Man-Month* que o programador pago com 20 mil dólares por ano pode ser dez vezes mais produtivo que o pago com 10 mil. A frase pegou, e meio século depois o "desenvolvedor 10x" é uma expressão corrente entre programadores.

Mas de onde vem esse 10? Quem mediu, em quem e fazendo o quê? E, principalmente: dá para dizer que existe gente dez vezes mais produtiva que o resto?

A resposta é menos redonda que o mito. Diferenças grandes entre programadores existem, e as pesquisas mostram isso. O que não se sustenta é o número redondo, a maneira de calculá-lo e o que se conclui dele. Neste artigo vamos atrás da origem do 10, refazer a conta que o produz e ver o que ela esconde.

## Um estudo sobre outra coisa

O número nasceu de um acidente. Em 1968, H. Sackman, W. J. Erikson e E. E. Grant, da System Development Corporation, publicaram na revista *Communications of the ACM* um artigo com um título comprido: "Exploratory experimental studies comparing online and offline programming performance". A pergunta deles era prática para a época: programar com acesso direto ao computador (**online**) deixa o programador mais produtivo do que programar sem esse acesso (**offline**)?

Segundo Steve McConnell, autor de *Code Complete* e defensor do 10x, os autores acabaram encontrando outra coisa: a diferença entre online e offline foi engolida pela diferença entre as pessoas. Ele resume os números assim (uma razão de "20 para 1" é só uma divisão: um levou 20 vezes o tempo do outro): entre o melhor e o pior programador do grupo, cerca de 20 para 1 no tempo de escrever o código, cerca de 5 para 1 no tamanho do programa e cerca de 25 para 1 no tempo de depurar. O fator que os autores queriam estudar hoje seria irrelevante, e o resultado que eles descobriram sem querer é o que repetimos até hoje.

Brooks citou o estudo no capítulo sobre a "equipe cirúrgica" do livro, que virou um clássico da área, e fala em razões médias de cerca de 10 para 1 entre o melhor e o pior desempenho em produtividade, e de 5 para 1 em velocidade e uso de memória dos programas. Segundo o autor Gergely Orosz, esse capítulo pode conter uma das primeiras menções do que hoje chamamos de 10x.

Só que o próprio McConnell admite falhas no estudo de 1968, como misturar na mesma conta programadores de linguagens de baixo nível com os de linguagens de alto nível. E uma reanálise dos dados, citada por Magne Jørgensen, do centro de pesquisa Simula, na Noruega, encontra uma razão média de 4 para 1 entre o mais lento e o mais rápido quando se olham grupos de 4 ou 5 programadores resolvendo a mesma tarefa no mesmo ambiente.

Repare no que aconteceu: o mesmo estudo gerou 4, 5, 10, 20 e 25, dependendo de **o que** se mediu e de **quem** se comparou. Antes de confiar em qualquer um deles, precisamos entender de onde sai essa variação.

## O defeito de comparar o melhor com o pior

Comparar o melhor com o pior parece natural, mas essa medida tem um problema: ela depende do tamanho do grupo.

Pense numa turma. Se você sorteia 5 pessoas e compara a mais rápida com a mais lenta numa prova, a diferença costuma ser modesta. Se sorteia 500, a chance de aparecer alguém muito rápido e alguém muito lento cresce, e a razão entre os dois extremos cresce junto, sem que as pessoas tenham mudado em nada. Jørgensen resume isso dizendo que a diferença entre o mais e o menos produtivo num grupo de cinco desenvolvedores não se lê como a de um grupo de trinta. Ele acrescenta que um "10 para 1" pode ser fabricado à vontade: basta recrutar numa população muito variada, passar tarefas complexas e avaliar muita gente.

Vamos ver isso acontecer com um modelo. Os dados reais de Jørgensen têm uma forma conhecida: poucos desenvolvedores muito produtivos e a maioria mais agrupada embaixo, o que ele chama de distribuição **assimétrica à direita**. Das distribuições que testou, as que melhor se ajustaram foram a **lognormal** e uma parente dela. Numa lognormal, o logaritmo da produtividade segue a curva normal (o "sino"), e o resultado é justamente essa cauda longa para a direita.

Esta conta é um modelo simples, não é dado de pesquisa. A dispersão da lognormal (o `sigma`) é escolhida para que a razão entre o desenvolvedor do percentil 90 e o do percentil 10 dê $3{,}98$, o valor médio que Jørgensen mediu, e a pergunta é: se o grupo tem $n$ pessoas, qual é a razão típica entre a melhor e a pior? O **percentil 90** é o valor que 90% do grupo não ultrapassa, e o percentil 10 é o que só 10% não ultrapassam. Quem não programa pode ir direto à lista de resultados.

```python
>>> from math import exp, log
>>> from statistics import NormalDist
>>> z = NormalDist().inv_cdf          # inverso da curva normal
>>> sigma = log(3.98) / (2 * z(0.9))  # faz o percentil 90 valer 3,98 vezes o 10
>>> round(sigma, 2)
0.54
>>> for n in (5, 20, 100, 1000):
...     melhor, pior = 1 - 0.5 / n, 0.5 / n   # posição típica dos extremos
...     print(n, round(exp(sigma * (z(melhor) - z(pior))), 1))
5 4.0
20 8.3
100 16.1
1000 34.7
```

Com **a mesma** dispersão, a razão entre o melhor e o pior vai de $4$ (cinco pessoas) a $35$ (mil pessoas). Ninguém ficou mais ou menos talentoso no caminho; o grupo é que ficou maior. A figura mostra a mesma coisa: a razão entre o percentil 90 e o 10 fica parada em $3{,}98$, e a razão entre os extremos sobe sem parar.

![Gráfico com o tamanho do grupo no eixo horizontal e a razão entre o melhor e o pior no eixo vertical, subindo de 4 para 35, e uma linha tracejada parada em 3,98](imagens/extremos.svg)

Um grupo de cerca de 30 pessoas já produz um "10 para 1" nesse modelo (o Exercício 2 pede a conta). É como comparar a pessoa mais alta com a mais baixa de uma cidade inteira: a razão é real, mas descreve os extremos, e não o morador comum.

## O que as medidas robustas mostram

Por isso Jørgensen trocou a razão entre extremos por medidas que não dependem do tamanho do grupo. Ele juntou quatro conjuntos de dados em que desenvolvedores resolveram individualmente as mesmas tarefas de programação: 20 profissionais com 5 tarefas, 494 participantes de um curso nos Estados Unidos com 10 tarefas, 100 profissionais de empresas do Leste Europeu com 5 tarefas e 16 profissionais num mesmo projeto pequeno. Produtividade, ali, é o que se produziu dividido pelo esforço gasto. Os resultados médios:

| Medida | Valor |
|---|---|
| Percentil 90 sobre percentil 10 | $3{,}98$ |
| Produtividade média da metade de cima sobre a da metade de baixo | $2{,}44$ |
| Coeficiente de variação | $0{,}55$ |

O **coeficiente de variação** é o desvio padrão (o quanto os valores costumam se afastar da média) dividido pela própria média, o que dá uma medida de dispersão que não depende da unidade. Todos os conjuntos saíram assimétricos à direita. Em outras palavras: quem está no 90 é, em média, quase 4 vezes mais produtivo que quem está no 10, e a metade de cima rende cerca de 2,4 vezes o da metade de baixo. Isso é uma diferença enorme (imagine um colega que faz em 1 dia o que outro faz em quase 4), mas não é 10x como regra do grupo.

E o 10x some do mapa? Não. A mesma pesquisa conclui que a cauda longa existe: gente muito acima do resto aparece, e quem recruta tem motivo para tentar encontrá-la. McConnell, por sua vez, junta estudos de várias décadas e diz que as diferenças entre indivíduos vão de cerca de 5 para 1 a cerca de 25 para 1, o que para ele sustenta a ideia geral de "ordem de grandeza". Um desses estudos, o de Tom DeMarco e Timothy Lister com 166 programadores no ambiente de trabalho deles, achou 5,6 para 1 entre o melhor e o pior entre os que terminaram a tarefa, e cerca de 10% nem terminaram.

Resumindo o que dá para dizer com as fontes na mão: diferenças de produtividade entre programadores são reais e têm cauda longa. Nas medidas por percentil, a razão entre o 90 e o 10 ficou em $3{,}98$ na média, indo de cerca de $1{,}3$ a $6{,}5$ conforme a tarefa. A razão entre extremos, por sua vez, depende do tamanho do grupo e do recorte, e é aí que o 10 e o 25 aparecem.

## O que o número não mede

Mesmo aceitando as medidas, resta saber o que elas deixam de fora. As fontes apontam várias coisas que esses números deixam de fora.

**A mesma tarefa, só programando.** Nos dados de Jørgensen, todo mundo resolve a mesma tarefa de programação, sozinho. Ele mesmo lista como limite que desenho, conversa com cliente e coordenação com os outros ficam de fora, e que não se sabe como cada pessoa se sairia num trabalho mais realista, em equipe.

**A pessoa muda de um dia para o outro.** Jørgensen estimou que cerca de 30% da variação de produtividade é não sistemática: é o quanto o mesmo desenvolvedor oscila de uma tarefa para outra, e não uma diferença fixa entre pessoas. Para quem rendeu muito acima da média numa tarefa, é provável que parte desse resultado seja sorte, e na tarefa seguinte ela tende a ficar mais perto da média (a chamada regressão à média, que Jørgensen cita). Chamar essa pessoa de "10x" como se fosse uma propriedade permanente é pedir mais do que os dados dão.

**O contexto pesa.** Na estimativa de custo de software COCOMO II, que McConnell cita, uma equipe de programadores de primeira linha e experientes na aplicação, na linguagem e na plataforma rende cerca de 5,3 vezes uma equipe de nível baixo e sem essa experiência. Repare que o fator é de **equipe** e que ele inclui conhecer o sistema: o fator junta a capacidade das pessoas e a experiência delas com aquele sistema, aquela linguagem e aquela plataforma.

**Linhas de código não são produção.** Edsger Dijkstra, numa palestra de 1988, criticou a prática de medir a "produtividade do programador" em linhas de código por mês: segundo ele, essa unidade estimula código insípido, e, se for para contar linhas, elas devem ser contadas como "linhas gastas", e não como "linhas produzidas".

**Atividade não é produtividade.** Um artigo de Nicole Forsgren e colegas, de 2021, lista como mito a ideia de que produtividade é só atividade do desenvolvedor: horas longas podem sinalizar sistemas ruins ou planejamento falho, e mais atividade também pode vir de ferramentas melhores. Outro mito da lista é que produtividade seja só desempenho individual; segundo o artigo, mentoria e compartilhar conhecimento também contam, e esse trabalho costuma ficar fora das métricas.

Vale um exemplo, de números inventados para ilustrar. Ana entrega uma tarefa em 4 horas, mas cada tarefa dela deixa 4 horas de correções para os colegas fazerem depois. Beto leva 8 horas por tarefa e não deixa nada pendente. Medida só pelo tempo da própria pessoa, Ana é duas vezes mais produtiva. Medida pelo tempo total do time por tarefa pronta, as duas dão 8 horas. O "2x" da Ana era uma conta mal fechada, não uma qualidade dela.

> **Para programadores**
>
> Se você precisa comparar desempenho em dados reais (tempo de resolução de tarefas, por exemplo), evite a razão entre o maior e o menor. Prefira a **mediana** (o valor do meio da lista em ordem) e os percentis, que não explodem quando o grupo cresce. O coeficiente de variação, sozinho, também se deixa levar por poucos valores extremos. E guarde o tamanho do grupo junto com qualquer razão entre extremos que você relatar.

## Então o 10x é um mito?

Depende do que se chama de 10x.

Se a afirmação é "existem diferenças grandes de produtividade entre programadores, com alguns bem acima da maioria", as fontes que vimos apoiam. É o que mostram os conjuntos de Jørgensen e o que McConnell defende com estudos de várias décadas.

Se a afirmação é "o desenvolvedor típico perde por 10 para 1 para o melhor", ela mistura extremos com tipo comum, e a conta com o tamanho do grupo mostra por quê. O valor médio entre o percentil 90 e o 10 ficou perto de 4.

E se a afirmação é "10x é uma característica fixa e portátil de certa pessoa, que ela leva para qualquer time e qualquer tarefa", aí falta evidência. Os dados vistos não provam o contrário, mas mostram uma oscilação do mesmo desenvolvedor de uma tarefa para outra, que responde por cerca de 30% da variação, o peso do contexto e a limitação de só se ter medido programação individual. É nessa terceira versão, a que vira rótulo de pessoa, que o mito pesa.

A origem do número também diz algo: foi um subproduto de um estudo que se apresentava como exploratório (está no título) e que tratava de outro assunto. Cada citação trouxe uma razão diferente, e é por isso que "dez vezes" soa mais como uma frase repetida do que como uma medição.

## Resumo

| Afirmação | O que as fontes mostram |
|---|---|
| "O estudo de 1968 prova o 10x" | Era um estudo sobre online contra offline; a diferença entre pessoas apareceu por acaso, e as razões variam de 4 para 1 a 25 para 1 conforme o recorte |
| "O melhor é 10 vezes melhor que o pior" | A razão entre extremos cresce com o tamanho do grupo; num modelo lognormal, de $4$ com 5 pessoas a $35$ com 1000 |
| "Há muita diferença entre pessoas" | Sim: percentil 90 sobre 10 em torno de $3{,}98$, com cauda longa |
| "O 10x é uma propriedade da pessoa" | Cerca de 30% da variação é oscilação da mesma pessoa, e o contexto pesa |
| "Mais linhas, mais produtividade" | Dijkstra: linhas são gasto; atividade não é produtividade |

## Exercícios

1. Cinco desenvolvedores resolveram a mesma tarefa em $3$, $4$, $4$, $6$ e $12$ horas (números inventados). Calcule a razão entre o maior e o menor tempo e a mediana dos tempos (o valor do meio da lista em ordem). Depois refaça as duas contas supondo que o desenvolvedor mais lento levou $24$ horas em vez de $12$. Qual das medidas mudou?

   ::: resposta
   A razão entre extremos é $\frac{12}{3} = 4$, e a mediana de $3, 4, 4, 6, 12$ é $4$. Com $24$ horas no lugar de $12$, a razão entre extremos vai para $\frac{24}{3} = 8$ e a mediana continua em $4$, porque o valor do meio não mudou. Um único caso extremo dobra a razão entre extremos e não mexe na mediana.
   :::

2. Use o modelo do artigo (`sigma` perto de $0{,}54$) para estimar a razão típica entre o melhor e o pior num grupo de $n = 30$ pessoas.

   ::: resposta
   As posições típicas dos extremos são $1 - \frac{0{,}5}{30}$ e $\frac{0{,}5}{30}$. No código, `exp(sigma * (z(1 - 0.5/30) - z(0.5/30)))` dá cerca de $9{,}9$. Com 30 pessoas, o modelo já produz um "10 para 1" entre o melhor e o pior, embora o percentil 90 sobre o 10 continue em $3{,}98$.
   :::

3. Ana leva $4$ horas por tarefa e deixa $4$ horas de correção para os colegas. Beto leva $8$ horas e não deixa correção. Em tempo total do time por tarefa pronta, quem é mais produtivo?

   ::: resposta
   Ana consome $4 + 4 = 8$ horas do time por tarefa. Beto consome $8$. Empatam. Olhando só as horas da própria pessoa, Ana parece duas vezes mais rápida ($\frac{8}{4} = 2$), mas parte do trabalho dela só foi passada adiante.
   :::

4. Por que "dez para um entre o melhor e o pior" num grupo de cinco pessoas e num de trinta não querem dizer a mesma coisa?

   ::: resposta
   Porque a razão entre os extremos cresce com o tamanho do grupo, mesmo sem mudar a dispersão das pessoas. Com mais gente, é mais provável aparecer alguém muito rápido e alguém muito lento. No modelo do artigo, dez para um em cinco pessoas indicaria uma dispersão muito maior que a medida por Jørgensen; em trinta, é o esperado de uma dispersão comum.
   :::

## Concluindo

Começamos perguntando de onde vinha o 10. Ele vem de um estudo de 1968 que queria comparar programar online com programar offline, achou diferenças enormes entre pessoas e foi citado por décadas, com razões diferentes a cada citação. Quando se troca a razão entre extremos por medidas que não dependem do tamanho do grupo, a diferença continua grande, na casa de 4 para 1 entre o percentil 90 e o 10, com uma cauda longa de gente muito acima. Ao mesmo tempo, os dados mostram que parte da diferença é oscilação da mesma pessoa, e as fontes apontam que o contexto e o time contam e que linhas de código e horas trabalhadas medem pouco.

Então, da próxima vez que ouvir "dez vezes", pergunte três coisas: dez vezes o quê, comparando quem com quem e em qual tarefa. Muita frase de efeito não sobrevive às três perguntas.

Se você quer aprender a programar, e não só medir quem programa melhor, o artigo [Pare de estudar programação (e comece a construir)](/articles/pare-de-estudar-programacao-e-comece-a-construir) mostra o que a pesquisa diz sobre aprender fazendo.

Até a próxima!

## Fontes

- [Sackman, Erikson e Grant (1968), Communications of the ACM 11(1), p. 3-11](https://doi.org/10.1145/362851.362858): o artigo original do estudo, com título, revista e autores conferidos no registro da Crossref. O texto completo não foi consultado, então os números dele vêm das fontes secundárias abaixo.
- [Steve McConnell, "The Origins of 10x: How Valid is the Underlying Research?"](https://www.construx.com/blog/the-origins-of-10x-how-valid-is-the-underlying-research/): propósito do estudo de 1968, razões de 20, 5 e 25 para 1, falhas reconhecidas, DeMarco e Lister, COCOMO II e a defesa do 10x.
- [Magne Jørgensen, "Characteristics and generative mechanisms of software development productivity distributions" (texto publicado pelo centro Simula)](https://cms.simula.no/sites/default/files/publications/files/characteristicsproductivitydistributions2023.pdf): reanálise do estudo de 1968, os quatro conjuntos de dados, percentil 90 sobre 10, coeficiente de variação, distribuição lognormal, variação do mesmo desenvolvedor e limites.
- [Gergely Orosz, "The 10x engineer: 50 years ago and now"](https://blog.pragmaticengineer.com/the-10x-engineer-evolution/): reproduz o trecho do capítulo 3 de *The Mythical Man-Month* (1975) em que Brooks cita o estudo.
- [E. W. Dijkstra, "On the cruelty of really teaching computing science" (EWD 1036)](https://www.cs.utexas.edu/~EWD/transcriptions/EWD10xx/EWD1036.html): linhas de código como "linhas gastas" e não "produzidas".
- [Forsgren et al., "The SPACE of developer productivity", Communications of the ACM, jun. 2021](https://doi.org/10.1145/3453928): produtividade não cabe numa métrica só; os mitos sobre atividade e desempenho individual. O texto lido foi uma cópia hospedada por uma universidade.
