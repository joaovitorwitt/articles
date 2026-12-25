---
titulo: "Um mapa da ciência da computação: teoria, sistemas e aplicações"
slug: um-mapa-da-ciencia-da-computacao-teoria-sistemas-e-aplicacoes
descricao: "Um mapa da ciência da computação em três partes, teoria, sistemas e aplicações, com um problema clássico por área e o caminho na trilha de computação."
serie: computacao
ordem: 17
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Você abre o aplicativo de transporte, digita um endereço e, poucos segundos depois, aparece um carro a quatro minutos de você. Parece simples, mas pense no que precisou acontecer. O celular desenhou a tela e entendeu o seu toque. A sua mensagem atravessou uma rede. Um servidor procurou, entre muitos motoristas, os que estavam por perto. Um programa escolheu o melhor caminho. E, com sorte, tudo isso passou por uma conexão cifrada, para que ninguém no meio do trajeto lesse a sua mensagem.

Cada um desses passos é um assunto inteiro da **ciência da computação**, o estudo do que dá para calcular, de como calcular bem e de como construir as máquinas e os programas que calculam. A área é tão grande que quem chega nela costuma ficar perdido: ouve falar de complexidade, de sistemas operacionais, de criptografia, de aprendizado de máquina, e não sabe como as peças se encaixam.

Este artigo é um mapa. Ele não ensina nenhuma área a fundo, e sim mostra onde cada uma fica, que pergunta ela tenta responder e onde, na nossa trilha, você já pode aprender um pedaço dela. Para cada área você vai encontrar um parágrafo, um **problema clássico** (uma pergunta que ficou famosa nela) e, quando houver, o artigo da trilha que trata do assunto.

## Como o mapa está dividido

A divisão é didática, e não oficial: outros mapas cortam a área em outros lugares, e as fronteiras são fluidas. O mesmo problema aparece em duas partes, com roupas diferentes. Mas um mapa precisa traçar linhas, então aqui vão três, uma para cada pergunta.

- **Teoria:** o que dá para calcular, e a que custo?
- **Sistemas:** como se constrói a máquina e o software que a faz trabalhar?
- **Aplicações:** o que se faz com tudo isso?

A teoria é a mais próxima da matemática, e é por onde começamos.

## Parte 1: teoria

### Computabilidade

A computabilidade separa o que um programa consegue resolver, mesmo com todo o tempo e toda a memória do mundo, do que nenhum programa vai resolver nunca. Em 1936, o inglês Alan Turing mostrou, no artigo "On Computable Numbers", que o *Entscheidungsproblem*, o problema de Hilbert de achar um método geral para decidir se uma fórmula da lógica é demonstrável (ou seja, derivável), não tem solução.

**Problema clássico:** o **problema da parada**, primo próximo do que Turing provou. Existe um programa que, recebendo qualquer outro programa e uma entrada, diga se ele um dia termina ou fica preso num laço para sempre? A resposta é que não existe, e a prova é por absurdo. Ela mora no artigo da série sobre a máquina de Turing, que ainda vai sair.

### Algoritmos e estruturas de dados

Um **algoritmo** é uma sequência finita de passos que resolve um problema. Uma **estrutura de dados** é o jeito de guardar a informação para que esses passos sejam rápidos. Os dois andam juntos: o mesmo problema pode levar um milhão de passos com uma organização dos dados e vinte com outra. Foi o que vimos em [Como achar um nome entre um milhão em vinte passos](/articles/como-achar-um-nome-entre-um-milhao-em-vinte-passos), com a busca binária.

**Problema clássico:** o caminho mais curto. Numa rede de pontos ligados por trechos com comprimentos conhecidos, achar o caminho de menor comprimento entre dois pontos dados. É a pergunta que você faz ao pedir uma rota no mapa. Edsger Dijkstra publicou um método para ela em 1959, num artigo de três páginas na revista *Numerische Mathematik*.

### Complexidade

Quando um problema tem solução, ainda falta saber quanto ela custa. A **complexidade** classifica os problemas pelo tempo e pela memória que qualquer algoritmo vai precisar para resolvê-los, e uma pergunta aberta domina a área.

**Problema clássico:** o P versus NP. Se é fácil *conferir* que uma resposta está certa, é também fácil *encontrá-la*? O Instituto Clay, que lista a pergunta entre os Problemas do Milênio, dá este exemplo: dadas $N$ cidades para visitar, como passar por todas sem visitar nenhuma duas vezes? Se alguém me entregar um roteiro, conferir é rápido. Achar o roteiro é outra história. Stephen Cook e Leonid Levin formularam a pergunta de forma independente, em 1971, e ela continua sem resposta.

### Grafos e matemática discreta

Um **grafo** é um conjunto de pontos, os **vértices**, ligados por linhas, as **arestas**. Serve para descrever mapas, redes sociais e a própria internet. Perto dele ficam a lógica, que já apareceu em [Quais cartas você precisa virar?](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade), e a contagem, tema de um artigo da série que ainda vai sair.

**Problema clássico:** as pontes de Königsberg. A cidade tinha sete pontes ligando quatro regiões de terra, e a pergunta era se dava para cruzar todas, sem repetir nenhuma, voltando ao ponto de partida. Euler mostrou que não, por volta de 1735 (o texto só saiu em 1741), reduzindo o problema aos **graus** dos vértices, o número de arestas que chegam a cada um. Esse trabalho é tido como o começo da teoria dos grafos.

O critério cabe numa linha. Num grafo **conexo** (em que dá para ir de qualquer vértice a qualquer outro), existe um percurso que passa por todas as arestas e volta ao início exatamente quando nenhum vértice tem grau ímpar, e existe um percurso que passa por todas sem voltar quando há no máximo dois vértices de grau ímpar. Euler enunciou o caso do percurso fechado sem prova. Chame as quatro regiões de $A$, $B$, $C$ e $D$ e conte:

```python
>>> pontes = [("A", "B"), ("A", "B"), ("A", "C"), ("A", "C"),
...           ("A", "D"), ("B", "D"), ("C", "D")]
>>> grau = {}
>>> for x, y in pontes:
...     grau[x] = grau.get(x, 0) + 1
...     grau[y] = grau.get(y, 0) + 1
>>> grau
{'A': 5, 'B': 3, 'C': 3, 'D': 3}
>>> sum(g % 2 == 1 for g in grau.values())
4
```

Quatro vértices de grau ímpar: não há percurso nenhum. Note o contraste com o problema das cidades da seção sobre complexidade. Passar por todas as *pontes* e passar por todas as *cidades* parecem a mesma pergunta, mas a primeira se resolve contando graus, e a segunda é o exemplo que o Instituto Clay escolheu para o P versus NP.

### Linguagens formais e autômatos

Que tipo de máquina simples reconhece que tipo de texto? É a pergunta desta área. Um **autômato finito** é uma máquina com memória limitada, como a catraca que vimos em [O que uma catraca consegue lembrar?](/articles/o-que-uma-catraca-consegue-lembrar-automatos-finitos). As **expressões regulares**, que descrevem padrões de texto, nasceram como um modelo teórico simples, e foi Ken Thompson quem as levou aos programadores, no editor de texto QED.

**Problema clássico:** dado um texto, ele tem o formato de um e-mail? É o que o campo de um formulário pergunta toda vez que você digita. A série ainda vai tratar disso, no artigo sobre expressões regulares.

### Teoria da informação

Em 1948, Claude Shannon publicou "A Mathematical Theory of Communication". Ele abria dizendo qual era, para ele, o problema fundamental da comunicação: reproduzir num ponto, de maneira exata ou aproximada, uma mensagem escolhida em outro ponto. O artigo trata, entre outras coisas, do efeito do ruído no canal e da economia possível quando a mensagem tem estrutura estatística. É dele também a unidade de medida: o **bit**, palavra sugerida por John Tukey. Um dispositivo de duas posições estáveis, como um relé ou um flip-flop (circuitos que ficam em um de dois estados), guarda um bit, e $N$ deles guardam $N$ bits.

**Problema clássico:** o do próprio Shannon, em duas versões do dia a dia: mandar uma mensagem por um canal com ruído sem perder o que importa, e guardá-la ocupando o mínimo de espaço. Os bits em si estão em [Existem 10 tipos de pessoas](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario).

### Criptografia

Para trocar mensagens secretas, as duas pontas precisam de uma chave, e levar a chave de um lado a outro é um problema em si. Em 1976, Whitfield Diffie e Martin Hellman, em "New Directions in Cryptography", apontaram a necessidade de sistemas que reduzissem a exigência de canais seguros para distribuir chaves. Eles apresentaram o conceito, mas não uma implementação prática. Esta veio em 1977, com Ron Rivest, Adi Shamir e Leonard Adleman: um método em que revelar publicamente a chave de cifrar não revela a chave de decifrar. A segurança do método repousa, em parte, na dificuldade de fatorar um número que é o produto de dois primos muito grandes.

**Problema clássico:** dois desconhecidos combinarem um segredo conversando em público. A base matemática, os primos e a fatoração, está em [Os átomos da aritmética](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos).

## Parte 2: sistemas

Se a teoria diz o que é possível, os sistemas cuidam de transformar o possível em máquinas e programas que funcionam e que alguém consegue manter.

### Arquitetura de computadores

A arquitetura trata de como a máquina é montada, das portas lógicas até o processador. Na trilha, as portas se juntam num somador em [Como uma chave aprende a somar?](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma), e o computador guarda os negativos pelo truque de [O número que dá a volta](/articles/como-o-computador-guarda-os-negativos). Dois artigos que ainda vão sair seguem a subida: um mostra como duas portas lembram um bit (o latch e o flip-flop), e o outro, o que a CPU faz quando você escreve `a = b + c`.

**Problema clássico:** o gargalo de von Neumann. Na palestra do Prêmio Turing de 1977, John Backus descreveu o computador comum como uma CPU, uma memória e um "tubo" que leva uma palavra de cada vez entre as duas. Foi ele quem propôs chamar esse tubo de gargalo de von Neumann: todo o trabalho do programa, mudar o conteúdo da memória, tem de passar palavra por palavra por ali.

### Sistemas operacionais

O **sistema operacional** é o programa que reparte a máquina entre os outros programas: quem usa o processador, a memória e o disco, e quando. O difícil é que muitos programas disputam as mesmas coisas ao mesmo tempo.

**Problema clássico:** o jantar dos filósofos, de Dijkstra. Cinco filósofos vivem alternando entre pensar e comer, e o prato é um espaguete tão difícil que exige dois garfos. Cada prato tem um garfo de cada lado, e os garfos são divididos com os vizinhos, então dois vizinhos nunca comem ao mesmo tempo. Uma solução ingênua faz cada filósofo pegar o garfo da esquerda e depois o da direita. Funciona, até o dia em que os cinco ficam com fome ao mesmo tempo: cada um pega o da esquerda, e o grupo trava para sempre. Dijkstra chamou esse perigo de "abraço mortal" (*deadly embrace*), e o nome comum hoje é *deadlock*. Troque os filósofos por programas e os garfos por recursos, e é exatamente o que um sistema operacional precisa evitar.

### Linguagens de programação e compiladores

Programar em zeros e uns foi o jeito de início. John Backus, o principal autor do Fortran, chamou esse trabalho de "combate corpo a corpo com a máquina", e muitas vezes a máquina ganhava. Ele quis criar uma linguagem que expressasse a intenção do programa em algo parecido com a notação matemática, e um programa que a traduzisse para a linguagem da máquina. A versão comercial do Fortran saiu em 1957. Segundo a IBM, o que antes exigia digitar à mão até mil instruções passou a caber em 47 em Fortran.

**Problema clássico:** a tradução. Como transformar um texto escrito para pessoas em instruções de máquina, de forma correta e eficiente? Quem faz isso é o **compilador**.

### Redes e sistemas distribuídos

As redes levam as mensagens de um computador a outro. Quando muitos computadores precisam trabalhar juntos por elas, alguns vão falhar, e alguns podem até mentir.

**Problema clássico:** os generais bizantinos, descrito por Leslie Lamport, Robert Shostak e Marshall Pease em 1982. Vários generais cercam uma cidade, comunicam-se só por mensageiros e precisam combinar um plano de ataque, mas um ou mais deles podem ser traidores. Com mensagens simples, o problema tem solução se, e somente se, mais de dois terços dos generais forem leais. Em outras palavras, um único traidor basta para confundir dois leais, se forem só três ao todo.

### Bancos de dados

Um **banco de dados** guarda informação para muitos usuários e programas ao mesmo tempo. Em 1970, o pesquisador da IBM Edgar Codd abriu o artigo que propôs o modelo relacional com uma ideia: quem usa um banco de dados grande deve ser protegido de ter que saber como os dados estão organizados dentro da máquina.

**Problema clássico:** a independência dos dados. Mudar o jeito de guardar sem quebrar os programas e os terminais que dependem deles.

### Engenharia de software

A **engenharia de software** cuida de fazer programas grandes, que muita gente escreve e mantém por anos. O nome tem data: a conferência patrocinada pela OTAN em Garmisch, na Alemanha, em outubro de 1968. O relatório conta que a expressão "software engineering" foi escolhida de propósito para provocar, sugerindo que a fabricação de software precisava de fundamentos teóricos e de disciplinas práticas como as das engenharias tradicionais. Lá se debateu o que alguns participantes chamavam de "crise do software".

**Problema clássico:** entregar software de qualidade em escala. Três artigos da trilha tocam nele: o de [código que se explica sozinho](/articles/codigo-que-se-explica-sozinho-nomes-comentarios-commits-e-documentacao), o de [padrões de projeto](/articles/o-verdadeiro-motivo-para-aprender-padroes-de-projeto) e o de [onde nasceu o mito do desenvolvedor 10x](/articles/o-mito-do-desenvolvedor-10x-de-onde-vem-o-numero).

## Parte 3: aplicações

Aqui a teoria e os sistemas viram coisas que as pessoas usam. As fronteiras com as partes anteriores são as mais borradas do mapa.

### Inteligência artificial e aprendizado de máquina

Em 31 de agosto de 1955, McCarthy, Minsky, Rochester e Shannon propuseram um estudo de dois meses, com dez pessoas, sobre inteligência artificial, no verão de 1956, no Dartmouth College. A ideia era a conjectura de que qualquer aspecto da aprendizagem ou da inteligência pode ser descrito com tanta precisão que uma máquina o simule.

**Problema clássico:** a lista do próprio pedido, de fazer máquinas usarem a linguagem, formarem abstrações e conceitos, resolverem problemas até então reservados aos humanos e melhorarem a si mesmas. O que veio depois, com dois invernos pelo caminho, está em [A IA já congelou duas vezes](/articles/a-ia-ja-congelou-duas-vezes-o-que-a-historia-ensina-sobre-o-hype-de-hoje).

### Visão computacional

Como fazer uma máquina dizer o que há numa foto? Krizhevsky, Sutskever e Hinton treinaram uma rede neural profunda para classificar 1,2 milhão de imagens em mil classes, numa base chamada ImageNet. Uma variante dela entrou na competição ILSVRC de 2012, de reconhecimento de imagens, e venceu, com **erro top-5** de 15,3%, contra 26,2% do segundo colocado. O erro top-5 é a fração das imagens em que a classe certa não está entre os cinco palpites mais prováveis do modelo. Os autores esperavam resultados ainda melhores com GPUs mais rápidas e bases maiores.

**Problema clássico:** o reconhecimento de objetos, o mesmo que a competição media.

### Linguagem natural

Em 1966, o relatório ALPAC sobre tradução automática dizia que não existia tradução automática útil e que não havia perspectiva imediata ou previsível de existir. Em 2017, Vaswani e colegas propuseram o *Transformer*, uma arquitetura de rede neural baseada só em mecanismos de atenção, e a testaram em dois problemas de tradução automática, o mesmo problema do relatório.

**Problema clássico:** traduzir. O arco inteiro, do pessimismo de 1966 aos modelos de linguagem de hoje, é parte do que o artigo sobre os invernos da IA conta.

### Computação científica

Aqui o computador faz contas com números reais para simular a natureza, e o desafio é controlar o erro. Quase toda fração decimal não cabe exatamente em binário, e o que o computador guarda é uma aproximação, como mostra [Como o computador guarda números com vírgula](/articles/como-o-computador-guarda-numeros-com-virgula).

**Problema clássico:** o erro que se acumula. O relógio interno do sistema antimíssil Patriot guardava o tempo com um erro pequeno, de cerca de $0{,}0001\%$ em termos relativos, que crescia com o tempo ligado: chegava a 0,3433 segundo depois de 100 horas. Em 25 de fevereiro de 1991, a bateria, ligada havia cerca de 100 horas, não interceptou um míssil Scud, que atingiu um alojamento do exército americano em Dhahran, na Arábia Saudita, e matou 28 soldados. A análise do caso está no mesmo artigo sobre ponto flutuante.

### Interação humano-computador

Como uma pessoa diz a uma máquina o que quer? Em 9 de dezembro de 1968, Douglas Engelbart apresentou, em San Francisco, uma demonstração pública de 90 minutos, na Fall Joint Computer Conference, com a equipe do SRI. Nela apareceram um mouse controlando um sistema em rede, ligações de hipertexto, edição de texto em tempo real, várias janelas e teleconferência com tela compartilhada.

**Problema clássico:** o de fazer a máquina caber na mão e na cabeça de quem a usa. Fecha o mapa por onde ele começou: a tela do aplicativo de transporte.

## Como usar o mapa

Ninguém lê o mapa inteiro e depois sai estudando a área toda. A saída é escolher uma pergunta de que você gostou e seguir o fio. Se o que te atraiu foi o problema da parada, vá para a teoria. Se o que falta é prática, comece por [Pare de estudar programação](/articles/pare-de-estudar-programacao-e-comece-a-construir). Se foi o travamento dos filósofos, para os sistemas. Se foi o reconhecimento de fotos, para as aplicações. Quando um assunto exigir outro, o caminho de volta passa quase sempre pela matemática, pelos números no computador e pelas portas lógicas, que é o chão sobre o qual a trilha de computação foi montada.

## Resumo

| Parte | Área | Problema clássico | Onde na trilha |
|---|---|---|---|
| Teoria | Computabilidade | Problema da parada | Máquina de Turing (a sair) |
| Teoria | Algoritmos e estruturas de dados | Caminho mais curto | [Busca binária](/articles/como-achar-um-nome-entre-um-milhao-em-vinte-passos) |
| Teoria | Complexidade | P versus NP | Busca binária, para o custo em passos |
| Teoria | Grafos e matemática discreta | Pontes de Königsberg | [Lógica](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade) |
| Teoria | Linguagens formais e autômatos | O texto tem o formato de um e-mail? | [Autômatos finitos](/articles/o-que-uma-catraca-consegue-lembrar-automatos-finitos) |
| Teoria | Teoria da informação | Comunicar com ruído e guardar em pouco espaço | [Bases e binário](/articles/existem-10-tipos-de-pessoas-bases-numericas-e-o-sistema-binario) |
| Teoria | Criptografia | Combinar um segredo em público | [Divisibilidade e primos](/articles/os-atomos-da-aritmetica-divisibilidade-e-numeros-primos) |
| Sistemas | Arquitetura | Gargalo de von Neumann | [Portas lógicas](/articles/como-uma-chave-aprende-a-somar-portas-logicas-e-o-circuito-que-soma) |
| Sistemas | Sistemas operacionais | Jantar dos filósofos | |
| Sistemas | Linguagens e compiladores | Traduzir texto em instruções | [Pare de estudar programação](/articles/pare-de-estudar-programacao-e-comece-a-construir) |
| Sistemas | Redes e distribuídos | Generais bizantinos | |
| Sistemas | Bancos de dados | Independência dos dados | |
| Sistemas | Engenharia de software | Software em escala | [Código legível](/articles/codigo-que-se-explica-sozinho-nomes-comentarios-commits-e-documentacao) |
| Aplicações | IA e aprendizado de máquina | A lista de Dartmouth | [Os invernos da IA](/articles/a-ia-ja-congelou-duas-vezes-o-que-a-historia-ensina-sobre-o-hype-de-hoje) |
| Aplicações | Visão computacional | Reconhecer objetos | Os invernos da IA |
| Aplicações | Linguagem natural | Traduzir | Os invernos da IA |
| Aplicações | Computação científica | O erro que se acumula | [Ponto flutuante](/articles/como-o-computador-guarda-numeros-com-virgula) |
| Aplicações | Interação humano-computador | Dizer à máquina o que se quer | |

## Exercícios

1. Em qual das três partes (teoria, sistemas ou aplicações) fica cada pergunta? (a) Existe um programa que diz se outro programa trava? (b) Como dois programas dividem uma impressora sem travar? (c) Como um aplicativo reconhece o rosto numa foto?

   ::: resposta
   (a) Teoria, na computabilidade: é o problema da parada. (b) Sistemas, nos sistemas operacionais: é a mesma família do jantar dos filósofos, programas disputando recursos. (c) Aplicações, na visão computacional.
   :::

2. Suponha que se construa uma oitava ponte de Königsberg, ligando as regiões $B$ e $C$. Conte os graus e diga se passa a ser possível cruzar todas as pontes sem repetir nenhuma. E se for possível, dá para voltar ao ponto de partida?

   ::: resposta
   Os graus passam a ser $A = 5$, $B = 4$, $C = 4$ e $D = 3$. Há dois vértices de grau ímpar ($A$ e $D$), então existe um percurso que passa por todas as pontes uma só vez. Como ainda sobram vértices de grau ímpar, não há ciclo fechado: não dá para voltar ao ponto de partida.
   :::

3. A busca binária acha um nome numa lista ordenada de um milhão em, no máximo, quantos passos? Confira com potências de $2$.

   ::: resposta
   Cada passo corta a lista pela metade. Como $2^{19} = 524\,288$ é menor que $1\,000\,000$ e $2^{20} = 1\,048\,576$ é maior, 20 passos bastam e 19 não bastam no pior caso.
   :::

4. No problema dos generais bizantinos com mensagens simples, a solução existe se, e somente se, mais de dois terços dos generais forem leais. Qual o menor número de generais para tolerar um traidor? E para tolerar dois?

   ::: resposta
   Com $n$ generais e $m$ traidores, os leais são $n - m$, e é preciso $n - m > \frac{2n}{3}$, ou seja, $n > 3m$. Com $m = 1$, o menor $n$ é $4$. Com $m = 2$, é $7$. Com $3$ generais e $1$ traidor não funciona: dois leais não são mais que dois terços de três.
   :::

## Concluindo

O aplicativo do começo agora tem endereço no mapa. A tela é interação humano-computador. O caminho mais curto vem dos algoritmos e dos grafos. A mensagem que atravessa a rede depende de sistemas distribuídos, e o segredo da conexão, da criptografia, que se apoia em números primos. O motorista guardado entre muitos outros está num banco de dados, e tudo roda em cima de um sistema operacional, numa máquina que alguém um dia projetou, porta lógica por porta lógica.

Nenhuma dessas peças é mágica, e todas começam em perguntas simples de enunciar: dá para resolver? Quanto custa? Como se constrói? A partir daqui, escolha uma. A trilha segue pelos artigos seguintes da série, e o mapa fica à mão para você saber onde está.

Até a próxima!

## Fontes

- [Turing, "On Computable Numbers" (1936)](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf) e a [*Stanford Encyclopedia of Philosophy*, "Turing machines"](https://plato.stanford.edu/entries/turing-machine/): o *Entscheidungsproblem* sem solução e o problema da parada.
- [Instituto Clay, "P vs NP"](https://www.claymath.org/millennium/p-vs-np/): o enunciado, o exemplo das cidades e Cook e Levin em 1971.
- [Dijkstra, "A Note on Two Problems in Connexion with Graphs" (1959)](https://ir.cwi.nl/pub/9256/9256D.pdf): o problema do caminho de menor comprimento.
- [Euler Archive, E53](https://scholarlycommons.pacific.edu/euler-works/53/), [MathWorld, "Königsberg Bridge Problem"](https://mathworld.wolfram.com/KoenigsbergBridgeProblem.html) e [MathWorld, "Eulerian Cycle"](https://mathworld.wolfram.com/EulerianCycle.html): as pontes, a solução de Euler e o critério dos graus.
- [Shannon, "A Mathematical Theory of Communication" (1948)](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf): o problema fundamental da comunicação e o bit.
- [Diffie e Hellman (1976)](https://www-ee.stanford.edu/~hellman/publications/24.pdf) e [Rivest, Shamir e Adleman (1977)](https://people.csail.mit.edu/rivest/Rsapaper.pdf): a chave pública e a fatoração.
- [Backus, palestra do Prêmio Turing (1977)](https://worrydream.com/refs/Backus_1978_-_Can_Programming_Be_Liberated_from_the_von_Neumann_Style.pdf), [Dijkstra, EWD310](https://www.cs.utexas.edu/~EWD/transcriptions/EWD03xx/EWD310.html) e [IBM, "Fortran"](https://www.ibm.com/history/fortran): o gargalo, o jantar dos filósofos e o Fortran.
- [Lamport, Shostak e Pease (1982)](https://lamport.azurewebsites.net/pubs/byz.pdf), [Codd (1970)](https://www.seas.upenn.edu/~zives/03f/cis550/codd.pdf) e [relatório da conferência da OTAN (1968)](http://homepages.cs.ncl.ac.uk/brian.randell/NATO/nato1968.PDF): os generais bizantinos, o modelo relacional e o nome "engenharia de software".
- [Proposta de Dartmouth (1955)](https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html), [Krizhevsky et al. (2012)](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf), [ALPAC (1966)](https://www.mt-archive.net/50/ALPAC-1966.pdf) e [Vaswani et al. (2017)](https://arxiv.org/pdf/1706.03762): a proposta de IA, a ImageNet e a tradução automática.
- [Skeel, "Roundoff Error and the Patriot Missile"](https://mate.uprh.edu/~pnegron/notas4061/patriot.htm), [Arnold, "The Patriot Missile Failure"](https://www-users.cse.umn.edu/~arnold/disasters/patriot.html), [Python, ponto flutuante](https://docs.python.org/3/tutorial/floatingpoint.html), [SRI, "The computer mouse and interactive computing"](https://www.sri.com/hoi/computer-mouse/) e [Cox, "Regular Expression Matching Can Be Simple And Fast"](https://swtch.com/~rsc/regexp/regexp1.html): o erro do Patriot, as frações em binário, a demonstração de 1968 e as expressões regulares.
