---
titulo: "A IA já congelou duas vezes: o que a história ensina sobre o hype de hoje"
slug: a-ia-ja-congelou-duas-vezes-o-que-a-historia-ensina-sobre-o-hype-de-hoje
descricao: "Os dois invernos da IA, o que mudou com dados, GPUs e transformers, o que os modelos de linguagem fazem bem e mal e como estudar com IA sem pular o aprender."
serie: computacao
ordem: 16
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Em agosto de 1955, quatro pesquisadores mandaram um pedido de verba à Fundação Rockefeller com uma proposta ousada: reunir dez pessoas, por dois meses, no verão seguinte, na faculdade de Dartmouth, em New Hampshire, para estudar "inteligência artificial".

O texto partia de uma conjectura: qualquer aspecto da aprendizagem, ou de qualquer outra característica da inteligência, poderia ser descrito com tanta precisão que uma máquina seria capaz de simulá-lo. E apostava no prazo: os autores achavam que um grupo bem escolhido faria um avanço significativo, em pelo menos um dos problemas da lista, trabalhando junto por um verão. A lista pedia máquinas que usassem a linguagem, formassem abstrações e conceitos, resolvessem problemas até então reservados aos humanos e melhorassem a si mesmas.

Mais de setenta anos depois, a lista ainda parece atual. O verão virou décadas, e no meio do caminho o dinheiro e o entusiasmo secaram duas vezes. Hoje as promessas voltaram a ser enormes. É o **hype**, a expectativa inflada que cerca uma tecnologia nova, e quem ouve falar de IA todo dia tende a cair num de dois papéis: o de quem acredita em tudo e o de quem acha que é só mais uma bolha.

Este artigo propõe um terceiro caminho, o de olhar para o que já aconteceu. Vamos ver os dois **invernos da IA**, o que mudou desde então, o que os modelos de linguagem de hoje fazem bem e mal e, por fim, o que isso quer dizer para quem estuda. Vai ter código no meio, e ele roda.

## A aposta de 1955

A ideia de Dartmouth levou a um jeito de construir IA que hoje chamamos de **IA simbólica**: o conhecimento vai dentro do programa, escrito por pessoas, na forma de símbolos e regras.

Um exemplo vem do Shakey, o robô do Stanford Research Institute (SRI). O mundo dele era descrito por enunciados lógicos, como `AT(ROBOT,7,5)` para dizer onde o robô estava e `PUSHABLE(BOX1)` para dizer que a caixa 1 podia ser empurrada. O modelo tinha cerca de duzentos enunciados desse tipo, e era a base do raciocínio e do planejamento do robô, segundo Nils Nilsson, pesquisador da área e autor de uma história dela.

A lógica é boa em mundos pequenos e bem comportados. O problema é que o mundo de verdade não é nenhum dos dois, e um dos testes mais duros foi a tradução automática.

## O primeiro inverno: o que a tradução ensinou

As primeiras tentativas de tradução automática se apoiavam em gramática e sintaxe. Nos Estados Unidos, o governo gastou cerca de 20 milhões de dólares em dez anos com tradução automática e assuntos próximos. Em 1964, a Academia Nacional de Ciências formou um comitê, o ALPAC, para avaliar o resultado.

O relatório saiu em 1966, e a conclusão é direta: não havia tradução automática útil, e não havia "perspectiva imediata ou previsível" de haver. Nas contas do comitê, a tradução assistida por máquina examinada custava 36 dólares por mil palavras de russo, mais que os 33 da tradução contratada a pessoas e bem mais que os 16 de um serviço de tradução do governo (o JPRS).

Seis anos depois, em julho de 1972, foi a vez do Reino Unido. O Science Research Council pediu a James Lighthill, professor de matemática aplicada em Cambridge, um parecer sobre a pesquisa em IA, e ele apontou uma causa geral para as decepções: a **explosão combinatória**, o crescimento explosivo do número de maneiras de combinar os elementos de uma base de conhecimento conforme ela cresce. O relatório também cita a revisão de 1966 sobre tradução automática e diz que, na demonstração automática de teoremas, a explosão combinatória anulava os ganhos de poder dos computadores. Segundo Nilsson, o relatório levou a um corte substancial da pesquisa em IA no Reino Unido. Nos Estados Unidos, uma emenda de 1969 já tinha obrigado o Departamento de Defesa a só apoiar pesquisa básica com relação direta com função militar.

Para sentir a explosão combinatória, imagine um programa que, a cada passo, escolhe entre 10 jogadas e planeja alguns passos à frente. O número de planos possíveis é $10^d$, onde $d$ é o número de passos:

```python
>>> for passos in (2, 4, 8, 12):
...     print(passos, 10 ** passos)
2 100
4 10000
8 100000000
12 1000000000000
```

Com 12 passos já são mil bilhões de planos. Computador mil vezes mais rápido? Dá para olhar só 3 passos a mais, porque $10^3 = 1000$. É a mesma lógica da observação de Lighthill sobre a demonstração de teoremas: a explosão combinatória anulava o ganho de poder dos computadores. A saída que ele registra são os métodos heurísticos, que não olham para tudo.

Costuma-se chamar esse período, dos anos 1960 e 1970, de **primeiro inverno da IA**, e o dos anos 1980, de segundo: uma queda de verbas e de interesse depois de promessas grandes demais. A divisão é convenção de quem conta a história. O que as fontes registram são os cortes e os relatórios. Nilsson cita Lighthill dizendo que "em nenhuma parte do campo as descobertas feitas até agora produziram o impacto que foi então [por volta de 1960] prometido".

## O segundo inverno: as regras que ninguém conseguia manter

Nos anos 1980, a IA simbólica voltou com outra receita: em vez de querer inteligência geral, juntar o conhecimento de um especialista numa caixa de regras "se isto, então aquilo". Eram os **sistemas especialistas**.

O caso mais famoso é o XCON, também conhecido como R1. Em 1980, a Digital Equipment Corporation (DEC) começou a usar o sistema para configurar os computadores VAX que vendia: dado um pedido, ele montava a configuração. Em 1989, os sistemas de configuração da DEC somavam cerca de 17.500 regras, e a empresa estimava um retorno líquido de mais de 40 milhões de dólares por ano. Foi um sucesso real, e vale registrar isso, porque a história não é a de uma tecnologia que nunca funcionou.

O princípio é simples. O exemplo abaixo é inventado, só para mostrar a ideia (as regras do XCON eram outras):

```python
>>> regras = [
...     (lambda p: p["uso"] == "jogos", "placa de vídeo dedicada"),
...     (lambda p: p["uso"] == "escritório", "vídeo integrado"),
...     (lambda p: p["tela"] > 15, "fonte de 500 W"),
... ]
>>> def configurar(pedido):
...     return [peca for condicao, peca in regras if condicao(pedido)]
>>> configurar({"uso": "jogos", "tela": 27})
['placa de vídeo dedicada', 'fonte de 500 W']
>>> configurar({"uso": "edição de vídeo", "tela": 13})
[]
```

O sistema responde bem ao que as regras previram. O pedido que ninguém previu não gera erro nem aviso, só uma lista vazia. E quanto mais casos aparecem, mais regras alguém precisa escrever, e mais elas interagem umas com as outras.

Enquanto isso, a expectativa corria na frente. Na exposição da conferência da AAAI (a associação americana de IA), em 1984, os vendedores de sistemas especialistas soavam, nas palavras de Nilsson, "como apregoadores de feira, ou profetas anunciando uma nova era". No mesmo ano, um painel da própria conferência, chamado "A Idade das Trevas da IA", discutiu o "profundo mal-estar" de pesquisadores veteranos, que temiam que as expectativas estivessem altas demais e acabassem num desastre. O presidente do painel, Drew McDermott, abriu a sessão falando desse mal-estar e pedindo medidas para que o "inverno da IA" não acontecesse. A expressão pegou: é a imagem de uma temporada de frio depois de um verão de promessas.

O frio veio. Segundo Nilsson, o fracasso em entregar o que se prometia, somado às críticas, derrubou o ânimo a partir de meados e fim dos anos 1980: sócios da AAAI saíram, várias empresas de IA fecharam, e o orçamento da DARPA, a agência de pesquisa do Departamento de Defesa dos Estados Unidos, para IA básica e computação estratégica caiu de 47 milhões para 31 milhões de dólares entre 1987 e 1989. Muitos clientes descobriram que podiam montar os próprios sistemas especialistas em estações de trabalho e computadores pessoais baratos, e as empresas do ramo fecharam, foram compradas ou mudaram de negócio. As máquinas especializadas em Lisp, a linguagem favorita da IA, tiveram sucesso no começo e foram perdendo terreno para as estações de trabalho comuns.

Nilsson registra que esse inverno foi curto: uma estação, que ele descreve como de esforços renovados, e não de hibernação.

## O que mudou: dados, GPUs e transformers

A virada veio de outra ideia: em vez de escrever o conhecimento, deixar o programa **aprender com exemplos**. É o **aprendizado de máquina**. A versão mais simples possível cabe em poucas linhas. Aqui o programa aprende, a partir de exemplos de horas de estudo e de aprovação, a partir de que valor a resposta vira "passou":

```python
>>> exemplos = [(1, False), (2, False), (3, False), (4, True), (5, True), (6, True)]
>>> def aprender_limite(exemplos):
...     melhor = None
...     for limite in sorted({x for x, _ in exemplos}):
...         erros = sum((x >= limite) != passou for x, passou in exemplos)
...         if melhor is None or erros < melhor[1]:
...             melhor = (limite, erros)
...     return melhor
>>> aprender_limite(exemplos)
(4, 0)
>>> aprender_limite([(1, False), (2, False), (3, True), (4, False), (5, True), (6, True)])
(3, 1)
```

Ninguém escreveu o número 4 no programa: ele saiu dos exemplos. Com outros exemplos, e com uma exceção no meio, o programa acha outro limite e conta um erro. É esse o espírito, em escala minúscula. Os modelos de hoje fazem o mesmo com milhões ou bilhões de números ajustáveis, chamados **parâmetros**.

Para isso funcionar em grande escala, três coisas precisaram existir ao mesmo tempo.

**Dados.** O ImageNet, uma base com mais de 15 milhões de imagens rotuladas em cerca de 22 mil categorias, deu material para um modelo aprender a reconhecer objetos.

**GPUs.** A GPU (unidade de processamento gráfico, a placa de vídeo) faz muitas contas ao mesmo tempo. Em 2012, Alex Krizhevsky, Ilya Sutskever e Geoffrey Hinton treinaram uma rede neural profunda, a AlexNet, durante cinco a seis dias em duas GPUs, com uma implementação muito otimizada das operações do treino. Na competição de reconhecimento de imagens do ImageNet em 2012 (ILSVRC-2012), uma variante dessa rede errou 15,3% das imagens (contando como acerto se o rótulo certo estava entre as cinco melhores respostas dela), contra 26,2% do segundo colocado. Os autores escreveram no artigo que os resultados poderiam melhorar "só esperando GPUs mais rápidas e bases maiores".

**Uma arquitetura que aproveita as GPUs.** Em 2017, uma equipe de pesquisadores propôs o **transformer**, uma rede baseada só em um mecanismo chamado atenção, sem as estruturas que vinham sendo usadas antes. Ela superou os melhores resultados da época em duas tarefas de tradução (inglês para alemão e inglês para francês), e o treino levava 3,5 dias em oito GPUs, uma fração do custo dos melhores modelos anteriores.

Note a ironia: o transformer, arquitetura dos modelos de linguagem como o GPT-3, nasceu de um artigo sobre tradução automática, o mesmo problema em que o ALPAC não via perspectiva em 1966. Só que era outro método, outra escala de dados e outro hardware.

O resto da história é a escala. Em 2020, o GPT-3 chegou a 175 bilhões de parâmetros, segundo os autores, dez vezes mais que qualquer modelo de linguagem anterior do tipo não esparso. E em 30 de novembro de 2022 a OpenAI abriu o ChatGPT ao público, gratuito, como uma prévia de pesquisa.

## O que um modelo de linguagem faz

Um **modelo de linguagem** é um programa treinado para prever o que vem a seguir num texto. O artigo do GPT-3 descreve o uso assim: o modelo recebe uma instrução, ou alguns exemplos, e completa o resto "simplesmente prevendo o que vem a seguir". Os autores de um estudo de Harvard, que veremos adiante, resumem: os modelos funcionam por previsão do próximo *token*, o pedaço de texto (uma palavra ou parte dela) que o modelo escolhe a cada passo.

Para ver o princípio, vale construir uma versão de brinquedo, que só olha para a última palavra do texto e escolhe a que mais apareceu depois dela:

```python
>>> from collections import Counter, defaultdict
>>> texto = ("a capital da França é Paris . a capital da Itália é Roma . "
...          "a capital do Japão é Tóquio . a capital da França é Paris .")
>>> palavras = texto.split()
>>> seguintes = defaultdict(Counter)
>>> for atual, proxima in zip(palavras, palavras[1:]):
...     seguintes[atual][proxima] += 1
>>> def continuar(frase):
...     return frase + " " + seguintes[frase.split()[-1]].most_common(1)[0][0]
>>> continuar("a capital da França é")
'a capital da França é Paris'
>>> continuar("a capital da Itália é")
'a capital da Itália é Paris'
>>> continuar("a capital da Alemanha é")
'a capital da Alemanha é Paris'
```

O resultado parece uma frase correta, e sai sem hesitação, com a mesma confiança no acerto e nos dois erros. Nada no programa sabe o que é uma capital. Ele só conhece o que costuma vir depois de "é".

Os modelos reais são imensamente mais capazes e olham para o contexto inteiro, não só para a última palavra. Mas o que o brinquedo mostra tem a ver com o objetivo do treino. O modelo é treinado para produzir uma continuação plausível, e a plausibilidade e a verdade não são a mesma coisa. A própria OpenAI avisou, no dia do lançamento, que o ChatGPT "às vezes escreve respostas plausíveis, mas incorretas ou sem sentido", e que corrigir isso é difícil, entre outros motivos porque, no treino por reforço, "não há uma fonte de verdade".

## O que fazem bem e o que fazem mal

Os números abaixo são de estudos e de documentos que abri, e cada um vale para o que foi medido, não para "a IA" em geral.

**O que fazem bem.** Traduzir: o transformer superou os melhores resultados da época. Explicar, com apoio de soluções passo a passo já prontas: no estudo de Harvard que veremos adiante, 83% dos alunos acharam as explicações do tutor tão boas quanto as de professores humanos, ou melhores. E escrever código a partir de uma descrição, como mostra o próximo parágrafo.

**Escrever código a partir de uma descrição.** Em 2021, o artigo do Codex, um modelo de linguagem treinado em código, mediu o desempenho em problemas de programação descritos em *docstrings*, os comentários que explicam o que uma função deve fazer. Com uma tentativa por problema, o Codex resolveu 28,8% deles, e o GPT-3, 0%. Com 100 tentativas por problema, e sendo possível testar qual saída funcionava, chegou a 70,2%. A moral é prática: gerar várias respostas e testar funciona, e isso só é possível quando existe um teste. O mesmo artigo registra limitações, como a dificuldade com descrições de longas cadeias de operações.

**Texto longo.** O artigo do GPT-3 reconhece que o modelo, em textos compridos, às vezes se repete, perde a coerência e se contradiz.

**Inventar com aparência de verdade.** Em 2023, advogados de Nova York entregaram a um tribunal federal um documento que citava decisões judiciais que não existiam, criadas pelo ChatGPT, com citações e trechos falsos. O advogado chegou a perguntar ao próprio ChatGPT se um dos casos era real, e a resposta foi que sim: o modelo disse que a decisão podia ser achada em bases de dados jurídicos. Ao declarar, ele disse que operava sob a "falsa percepção" de que o site não poderia inventar casos. O juiz impôs uma multa de 5 mil dólares, em 22 de junho de 2023. A ferramenta não é inútil, mas perguntar à própria IA se ela está certa não verifica nada.

Também vale ver em código como uma resposta plausível pode passar no primeiro teste e falhar no segundo. Imagine que uma função de mediana, pedida a um assistente, tenha vindo assim:

```python
>>> def mediana(valores):
...     ordenados = sorted(valores)
...     return ordenados[len(ordenados) // 2]
>>> mediana([3, 1, 2])
2
>>> mediana([1, 2, 3, 4])
3
>>> import statistics
>>> statistics.median([1, 2, 3, 4])
2.5
```

Com quantidade ímpar de valores, a função acerta. Com quantidade par, a mediana é a média dos dois valores do meio, e a função devolve só um deles. Quem testou só com `[3, 1, 2]` não percebe. Quem comparou com a biblioteca padrão do Python, que implementa a média dos dois valores do meio, percebe na hora.

**O que os dados dizem sobre produtividade.** Um estudo da organização METR, de 2025, acompanhou 16 desenvolvedores experientes em 246 tarefas de projetos que eles já conheciam bem, com e sem ferramentas de IA do início de 2025. Antes, os desenvolvedores previram que a IA reduziria o tempo em 24%. Depois, estimaram que tinha reduzido 20%. Na medição, as tarefas com IA levaram 19% mais tempo. O resultado vale para esse grupo, esse tipo de projeto e essas ferramentas, e os autores não o estendem a todo mundo. Mas deixa uma pergunta incômoda: a sensação de estar rendendo mais pode não bater com o relógio.

## IA na educação: tutor ou atalho

Se a sensação engana na produtividade, engana também no estudo. Dois experimentos recentes mostram os dois lados, e a diferença entre eles é o desenho da ferramenta.

O primeiro, de Hamsa Bastani e colegas, foi feito com quase mil alunos de matemática do ensino médio, na Turquia. Um grupo praticou com um chat parecido com o ChatGPT, outro com um tutor que levava a contribuição dos professores e dava dicas em vez de respostas, e um terceiro, de controle, só com livro e caderno. Durante a prática, os alunos com o chat comum foram 48% melhores que o controle. Na prova, sem a IA, foram 17% piores. Os autores dizem que os alunos usaram a ferramenta como "muleta". Os alunos com o tutor foram 127% melhores na prática e, na prova, ficaram com nota parecida com a do controle: o dano ficou, em grande parte, neutralizado, mas o ganho de aprendizagem não apareceu. E os alunos que usaram IA ficaram otimistas demais sobre o quanto tinham aprendido. Isso lembra o que o artigo sobre [parar de estudar e começar a construir](/articles/pare-de-estudar-programacao-e-comece-a-construir) conta sobre o estudo de Deslauriers: o esforço que aprende costuma parecer pior do que o conforto que não aprende.

O segundo, de Greg Kestin e colegas, foi feito em Harvard, numa turma de física introdutória com 194 alunos elegíveis. Os mesmos alunos passaram por duas aulas em semanas seguidas, uma com tutor de IA em casa e outra com aula ativa em sala, com a ordem sorteada. O tutor tinha sido desenhado com as práticas da pedagogia, guiava o aluno parte por parte do problema e recebia as soluções passo a passo, para não depender só do modelo, porque os autores sabiam que ele pode "alucinar". O grupo do tutor teve mediana de nota maior (4,5 contra 3,5), ganho mediano mais que o dobro, e levou em mediana 49 minutos, contra cerca de 60 da aula. O estudo tem limites: foi um curso só, o teste veio logo depois de cada aula, e os próprios autores lembram que o assunto era visto pela primeira vez.

Os dois estudos não se contradizem. A mesma tecnologia produz muleta ou tutor conforme o que ela faz com o aluno: entregar a resposta, ou obrigar a pensar, uma parte de cada vez.

## Estudar com IA sem pular a parte de aprender

Com isso na mão, dá para montar um jeito de estudar. O que segue é uma sugestão, e não o resultado de um estudo: cada ponto tem uma pesquisa por trás, mas o pacote é opinião.

1. **Tente antes de perguntar.** Mesmo errando. É o esforço que fixa o conteúdo, e é ele que a IA, se for chamada cedo demais, tira do caminho.
2. **Peça dica, não resposta.** O tutor de Bastani, com dicas, evitou o dano do chat comum, e o de Kestin guiava passo a passo.
3. **Peça que ela te teste.** O autoteste, estudar respondendo a perguntas e provas de treino, está entre as duas estratégias mais eficazes na revisão de Dunlosky. Peça perguntas e responda sem olhar o material.
4. **Verifique o que importa.** Rode o código, refaça a conta, abra a fonte. A mediana errada e as decisões inventadas mostram por quê.
5. **Feche a IA e refaça sozinho.** Esse é o teste de Bastani: a prova sem a ferramenta. Se você não consegue refazer, ainda não aprendeu.

Um modelo de pedido que junta os pontos 2 e 3:

```text
Estou estudando mediana. Não me dê a resposta.
Me faça uma pergunta de cada vez, comece fácil e aumente a dificuldade.
Quando eu errar, me dê uma dica, não a solução.
No fim, me diga em que tipo de pergunta eu mais errei.
```

E a redação? Pedir o texto pronto é o atalho clássico, o análogo do chat comum de Bastani. O análogo do tutor é pedir que a IA aponte o que está confuso no seu rascunho, sem reescrevê-lo. Isso é inferência minha: os estudos que abri são de matemática e de física, e não achei um estudo equivalente para redação.

## Resumo

| Tema | O que a história e os estudos mostram |
|---|---|
| Primeiro inverno | O ALPAC (1966) não viu perspectiva de tradução automática útil, e Lighthill (1972) apontou a explosão combinatória |
| Segundo inverno | Sistemas especialistas deram retorno real (XCON), mas as expectativas passaram do que se entregava, e o dinheiro e os sócios saíram na segunda metade dos anos 1980 |
| O que mudou | Aprender com exemplos, mais dados (ImageNet), GPUs (AlexNet, 2012) e o transformer (2017) |
| O que o modelo faz | Prevê o que vem a seguir; o texto sai plausível, e plausível não quer dizer verdadeiro |
| Uso com cuidado | Vale quando existe um teste ou uma fonte para conferir (Codex, caso Mata v. Avianca) |
| Estudo | Chat que dá a resposta fez mal na prova (Bastani); tutor com dicas neutralizou o dano (Bastani) e, com passos guiados, superou a aula ativa (Kestin) |

## Exercícios

1. Um programa escolhe entre 10 jogadas a cada passo e planeja $d$ passos à frente. Um computador 1000 vezes mais rápido consegue, no mesmo tempo, planejar quantos passos a mais?

   ::: resposta
   O número de planos é $10^d$. Um computador 1000 vezes mais rápido avalia $1000 \cdot 10^d = 10^{d+3}$ planos no mesmo tempo. Logo, só 3 passos a mais.
   :::

2. No concurso ILSVRC-2012, o segundo colocado teve erro de 26,2% e a AlexNet, de 15,3%. De quantos pontos percentuais foi a diferença, e de quantos por cento foi a redução do erro em relação ao segundo colocado?

   ::: resposta
   A diferença é $26{,}2 - 15{,}3 = 10{,}9$ pontos percentuais. Em relação ao segundo colocado, a redução é $\frac{10{,}9}{26{,}2} \approx 0{,}416$, ou cerca de $41{,}6\%$.
   :::

3. O que `aprender_limite([(1, False), (2, True), (3, False), (4, True), (5, True), (6, True)])` devolve, se, em caso de empate, ficamos com o limite menor? Confira à mão, contando os erros de cada limite.

   ::: resposta
   Com o limite 1, o programa prevê "passou" para todos e erra 2 exemplos (1 e 3). Com o 2, erra 1 (o 3). Com o 3, erra 2 (o 2 e o 3). Com o 4, erra 1 (o 2). Com o 5, erra 2 (o 2 e o 4). Com o 6, erra 3 (o 2, o 4 e o 5). O menor número de erros é 1, e o primeiro limite com esse número é o 2. Resposta: `(2, 1)`.
   :::

4. No estudo da METR, um desenvolvedor imagina que uma tarefa levaria 100 minutos sem IA. Quantos minutos ele previa antes de começar, quantos pensou ter levado e quantos a tarefa levou de fato, em média, com a IA?

   ::: resposta
   Antes: reduzir 24% dá $100 \cdot (1 - 0{,}24) = 76$ minutos. Depois, pela estimativa dele: $100 \cdot (1 - 0{,}20) = 80$ minutos. Na medição: $100 \cdot (1 + 0{,}19) = 119$ minutos. A diferença entre a percepção e o relógio é de 39 minutos.
   :::

5. Para cada pedido, diga se você consegue conferir a resposta de uma IA com rapidez e como: (a) uma função que ordena uma lista; (b) as datas de uma guerra para um trabalho escolar; (c) a solução de uma equação do segundo grau.

   ::: resposta
   (a) Sim: rode a função com listas pequenas e compare com `sorted`. (b) Só abrindo uma fonte confiável (um livro didático, um museu, uma enciclopédia): a IA pode errar a data e dizer com a mesma segurança de quando acerta. (c) Sim: substitua as raízes na equação e veja se dão zero.
   :::

## Concluindo

Em 1955, a aposta era um verão. Veio o frio duas vezes, e o que trouxe a IA de volta foram três coisas ao mesmo tempo: aprender com exemplos, dados e GPUs, e o transformer, uma arquitetura que, segundo os autores, é mais paralelizável e leva menos tempo para treinar.

Ninguém sabe se haverá um terceiro inverno, e este artigo não tenta prever. A história sugere um teste simples, que vale para a próxima notícia que você ler: separe o que foi medido (um estudo, um relatório, um tribunal) do que foi prometido. O primeiro merece atenção, o segundo merece cautela.

Para quem estuda, a regra é a mesma: use a IA onde você consegue conferir o resultado, e deixe que ela te faça pensar mais, e não menos. A prova, no fim, é sem ela.

Até a próxima!

## Fontes

- [Proposta de Dartmouth, 1955 (www-formal.stanford.edu)](https://www-formal.stanford.edu/jmc/history/dartmouth/dartmouth.html): a conjectura, o prazo e a lista de problemas do projeto de 1956.
- [Nilsson, *The Quest for Artificial Intelligence* (Cambridge University Press, 2010; rascunho aberto no site do autor)](https://ai.stanford.edu/~nilsson/QAI/qai.pdf): Shakey, a emenda de 1969, o relatório de Lighthill e seus efeitos, o XCON, a exposição de 1984 e o inverno dos anos 1980.
- [ALPAC, *Language and Machines* (1966)](https://www.mt-archive.net/50/ALPAC-1966.pdf) e [Lighthill, *Artificial Intelligence: A General Survey* (1972)](https://www.chilton-computing.org.uk/inf/literature/reports/lighthill_report/p001.htm): os gastos, os custos e a conclusão sobre tradução automática; a explosão combinatória e as decepções na demonstração de teoremas.
- [Bachant e McDermott, *R1 Revisited* (AI Magazine, 1984)](https://ojs.aaai.org/index.php/aimagazine/article/view/445) e [McDermott et al., *The Dark Ages of AI* (AI Magazine, 1985)](https://ojs.aaai.org/aimagazine/index.php/aimagazine/article/view/494): o uso do R1 na DEC e o painel de 1984.
- [Krizhevsky, Sutskever e Hinton (NeurIPS 2012)](https://papers.nips.cc/paper_files/paper/2012/file/c399862d3b9d6b76c8436e924a68c45b-Paper.pdf), [Vaswani et al. (2017)](https://arxiv.org/pdf/1706.03762) e [Brown et al. (2020)](https://arxiv.org/pdf/2005.14165): AlexNet, o transformer e o GPT-3, com as limitações do último.
- [OpenAI, *Introducing ChatGPT* (2022)](https://openai.com/index/chatgpt/) e [Chen et al., Codex (2021)](https://arxiv.org/pdf/2107.03374): o lançamento, o aviso sobre respostas plausíveis e incorretas, e os números do Codex.
- [Mata v. Avianca, Opinion and Order (22/06/2023)](https://storage.courtlistener.com/recap/gov.uscourts.nysd.575368/gov.uscourts.nysd.575368.54.0_3.pdf): as decisões inventadas, a pergunta ao ChatGPT e a multa.
- [METR (2025)](https://arxiv.org/pdf/2507.09089): o experimento com 16 desenvolvedores experientes.
- [Dunlosky (American Educator, 2013)](https://www.aft.org/ae/fall2013/dunlosky) e a [documentação do módulo `statistics` do Python](https://docs.python.org/3/library/statistics.html): o autoteste como estratégia eficaz e o cálculo da mediana.
- [Wharton sobre Bastani et al. (PNAS, 2025)](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/) e [Kestin et al. (Scientific Reports, 2025)](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/): os dois experimentos de educação.
