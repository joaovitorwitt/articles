---
titulo: "Pare de estudar programação (e comece a construir)"
slug: pare-de-estudar-programacao-e-comece-a-construir
descricao: "Por que assistir a um curso inteiro não ensina a programar, o que a pesquisa diz sobre aprender fazendo e como evitar o tutorial hell, agora com IA."
serie: computacao
ordem: 12
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Um amigo meu decidiu aprender programação. Escolheu um curso de JavaScript de 10 horas, assistiu a tudo com atenção, anotou, pausou nas partes difíceis. Quando terminou, abriu o editor para fazer o primeiro programa dele.

Ficou olhando a tela em branco. Não conseguiu escrever uma única linha.

Quando ele me contou, eu respondi: "Exatamente". Ele não entendeu a graça, e a graça é justamente o assunto deste artigo. Entre **entender** o que alguém escreve na tela e **conseguir escrever** a mesma coisa sozinho existe um abismo, e nenhum vídeo atravessa esse abismo por você.

Esse abismo tem apelido entre programadores: **tutorial hell**, o "inferno dos tutoriais". É o ciclo de terminar um curso, sentir que não aprendeu o bastante e começar outro. O apelido é informal, mas a sensação por trás dele, a de aprender sem de fato aprender, a pesquisa sobre aprendizagem já estudou, e hoje ela ganhou uma versão nova: copiar a resposta que uma IA entrega.

Vamos ver por que assistir parece aprender, o que muda quando você constrói, onde essa conversa precisa de cuidado e como é, na prática, um primeiro projeto. Ele é pequeno, mas já esconde um problema bem mais interessante do que parece.

## Por que assistir parece aprender

Em 2019, uma equipe da Universidade Harvard publicou um experimento com turmas de física do primeiro ano de faculdade. Os alunos foram sorteados entre dois tipos de aula, com o mesmo conteúdo e os mesmos materiais: uma **aula ativa**, em que eles resolviam problemas com os colegas, e uma **aula expositiva**, dada por professores experientes e bem avaliados.

Depois, todos fizeram uma prova e responderam a quanto sentiam ter aprendido. Quem teve a aula ativa foi melhor na prova, quase meio **desvio padrão** acima (o desvio padrão mede o quanto as notas costumam se espalhar em torno da média, então "meio desvio" é uma diferença que dá para notar). Mas essas mesmas pessoas disseram ter aprendido **menos** do que quem assistiu à aula expositiva.

Os autores explicam o motivo. Uma explicação limpa e fluente deixa a impressão de que tudo ficou claro, e essa impressão confirma uma ideia inflada do que o aluno sabe. Já na aula ativa o aluno trava, erra, se frustra, e o esforço extra é lido como sinal de que ele está aprendendo mal. Os autores lembram que essa dificuldade leva a um processamento mais profundo do assunto: o esforço desconfortável faz parte do aprender.

Agora reconheça o seu vídeo de 10 horas. Cada passo parece óbvio quando o instrutor faz. "Claro, é só criar a variável e usar no laço." A fluência dele vira a sua sensação de domínio. O teste de verdade só chega quando a tela está em branco.

Isso não vale só para vídeo. Num artigo de 2013 sobre estratégias de estudo, o psicólogo John Dunlosky e colegas revisaram dez delas. Duas saíram na frente: o **autoteste** (estudar respondendo a perguntas ou a provas de treino) e a **prática distribuída** (espalhar o estudo ao longo do tempo). Já reler e destacar o texto, que são os hábitos mais comuns, aparecem como os que muitos alunos usam e julgam eficazes, mas que ajudam pouco.

Em programação, escrever o código sem olhar a solução faz o mesmo papel de um autoteste. E reler o tutorial é o destaque em amarelo do nosso ofício.

## O que a pesquisa diz sobre aprender fazendo

Outro trabalho, de 2014, juntou 225 estudos que comparavam aula expositiva com **aprendizagem ativa** (resolver problemas, discutir, praticar durante a aula) em cursos de graduação de ciências, tecnologia, engenharia e matemática. Em média, as notas nas provas subiram $0{,}47$ desvio padrão com a aprendizagem ativa. A reprovação foi de $21{,}8\%$ nas turmas ativas contra $33{,}8\%$ nas expositivas.

Leia esses números com cuidado. São turmas de faculdade, e não de programação, e a "aprendizagem ativa" dos estudos variava muito: de problemas resolvidos em grupo de vez em quando a exercícios feitos durante a aula. O que eles mostram é um padrão forte e repetido: **fazer ao longo do aprendizado dá resultado melhor do que só ouvir**. Eles não provam que um projeto específico seja a melhor forma de aprender uma linguagem.

Mesmo assim o padrão bate com o que você sente quando constrói. Programar é uma habilidade, e habilidade se treina fazendo. Você não aprende a nadar assistindo a uma aula de natação.

## A ressalva: construir não é ser jogado na água funda

Aqui precisa de cuidado, porque "pare de estudar e comece a construir" pode virar mau conselho.

Em 2006, os pesquisadores Paul Kirschner, John Sweller e Richard Clark publicaram um artigo com um título direto: por que a orientação mínima durante o ensino não funciona. A tese deles é que quem está começando, sem conhecimento prévio, aprende pior quando é largado num problema aberto e mandado "descobrir". A vantagem da orientação só diminui quando o aluno já sabe o bastante para se guiar sozinho. Eles defendem ensino guiado, e o caso mais forte, segundo o texto, é o do **exemplo resolvido**: quem estuda problemas já resolvidos se sai melhor nos problemas seguintes do que quem passa o tempo tentando resolvê-los sozinho.

Isso parece contradizer tudo o que vimos até aqui, mas não contradiz. O que o vídeo faz bem é mostrar um exemplo resolvido. O que ele não faz é obrigar você a produzir. O jeito de sair do inferno é **alternar** os dois: ver como se resolve, fechar o vídeo e fazer você mesmo uma versão parecida, depois uma um pouco diferente.

Por isso o plano deste artigo não é "nunca mais assista a um tutorial". É: use o tutorial como exemplo resolvido, e use o tempo restante para construir.

## O inferno dos tutoriais, versão IA

Quem aprende hoje tem uma tentação nova. Em vez de assistir a um vídeo, pede a um assistente de IA o programa pronto, cola, roda, funciona, e segue em frente. É o mesmo ciclo do tutorial, só que mais rápido e personalizado: o resultado aparece, mas a habilidade não.

Há um experimento que mostra isso em números. Pesquisadores acompanharam cerca de mil alunos do ensino médio, na Turquia, resolvendo exercícios de matemática. Um grupo praticou com acesso ao GPT-4 como num chat comum, outro com um tutor de IA configurado para guiar sem entregar a resposta, e um terceiro sem IA nenhuma.

Durante a prática, as notas do grupo com o chat comum subiram $48\%$ em relação ao grupo sem IA, e as do grupo com o tutor subiram $127\%$. Parece ótimo. Só que, na prova seguinte, **sem** a IA, o grupo do chat comum tirou notas $17\%$ menores do que o grupo que nunca tivera acesso. Os autores descrevem que os alunos usaram a IA como uma **muleta**. O grupo do tutor, que guiava com pistas em vez de dar a resposta, tirou na prova praticamente a mesma nota de quem não tinha IA: sem o prejuízo, mas também sem ganho.

Repare no que isso quer dizer. A IA não é o problema, e o estudo também não diz que ela seja inútil. O problema é o **jeito** de usar: pedir a resposta no lugar de tentar. Se cada exercício termina em "copiar e colar", a prática que deveria ensinar nunca aconteceu, e a nota boa do treino é só a fluência do vídeo de novo.

Uma regra simples sai daqui: **tente antes de perguntar**. Escreva a sua versão, mesmo errada. Quando travar, peça uma pista, e não o código inteiro. Quando receber o código, feche a janela e reescreva de memória.

## Um primeiro projeto, do zero

Chega de teoria. Vamos construir uma coisa pequena e ver o que acontece. O projeto: um programa que, dado um valor de troco, diz **quais moedas** entregar, usando o mínimo de moedas possível.

Para isso bastam as quatro ideias do começo de qualquer curso: **variáveis**, **condições**, **laços** e **funções**. Vamos usar todas, em Python (as linhas com `>>>` são o que você digita no interpretador, e as outras são o que ele responde).

O plano é o que você faria no caixa. Pegue a maior moeda que cabe no troco, entregue, desconte o valor e repita. Quando a moeda não couber mais, passe para a próxima menor. Vamos medir o dinheiro em centavos, para trabalhar só com números inteiros, e começar por uma moeda só:

```python
>>> valor = 289
>>> moeda = 100
>>> usadas = []
>>> while valor >= moeda:
...     usadas.append(moeda)
...     valor = valor - moeda
...
>>> usadas
[100, 100]
>>> valor
89
```

A variável `valor` guarda o que falta entregar, e `usadas` é uma **lista** onde vamos guardando as moedas (`append` acrescenta um item ao fim dela). O `while` é o laço: ele repete o bloco **enquanto** a condição `valor >= moeda` for verdadeira. Depois de duas rodadas, sobraram $89$ centavos, e a condição fica falsa.

Agora falta repetir isso para cada moeda, da maior para a menor. Isso é um segundo laço, o `for`, por fora do primeiro, que passa por cada moeda da lista. Vale embrulhar tudo numa **função**, que recebe o valor e as moedas, devolve o resultado com `return` e pode ser usada quantas vezes você quiser:

```python
>>> def troco(valor, moedas):
...     usadas = []
...     for moeda in moedas:
...         while valor >= moeda:
...             usadas.append(moeda)
...             valor = valor - moeda
...     return usadas
...
>>> troco(289, [100, 50, 25, 10, 5, 1])
[100, 100, 50, 25, 10, 1, 1, 1, 1]
```

São nove moedas: duas de $100$, uma de $50$, uma de $25$, uma de $10$ e quatro de $1$. Confira a soma: $200 + 50 + 25 + 10 + 4 = 289$. Funcionou de primeira, o que na vida real não é o normal. Vamos mudar uma coisa para ver o erro mais comum desse programa. Se a lista de moedas vier **da menor para a maior**:

```python
>>> len(troco(289, [1, 5, 10, 25, 50, 100]))
289
```

Duzentas e oitenta e nove moedas de um centavo. O programa não deu erro nenhum, e o resultado está certo no sentido de que a soma fecha. Só que não é o mínimo. A ordem da lista era uma exigência escondida do plano ("pegue a **maior** moeda que cabe"), e o código não a conferia.

Esse é o tipo de coisa que um vídeo dificilmente ensina, porque só aparece quando você escreve, roda e olha o resultado com desconfiança. É o seu primeiro bug de verdade, e você o achou porque foi **testar**.

## O bug que é uma pergunta

Agora a parte que mais gosto. O plano "pegue a maior moeda que cabe" parece sempre certo. Será? Teste com um conjunto de moedas diferente, de $4$, $3$ e $1$ centavo, para o valor $6$:

```python
>>> troco(6, [4, 3, 1])
[4, 1, 1]
```

O programa entrega três moedas: uma de $4$ e duas de $1$. Só que duas moedas de $3$ também somam $6$, e são **duas** moedas, e não três. O jeito de escolher a maior moeda que cabe é rápido e muitas vezes funciona (com as moedas do primeiro exemplo, nos valores que testei, deu sempre o mínimo), mas não garante o mínimo em qualquer conjunto de moedas.

Veja o que aconteceu. Você começou com um exercício de iniciante e esbarrou numa pergunta de verdade: quando uma estratégia **gulosa**, que escolhe sempre o que parece melhor no momento, entrega o melhor resultado, e quando ela falha? Esse é o tipo de ideia que se estuda em algoritmos. Você chegou nela por conta própria, e é por isso que ela vai ficar na sua cabeça.

Se quiser ir além, o exercício 3 pede para você caçar outros valores em que isso acontece. Resolver o problema do jeito certo, para qualquer conjunto de moedas, é assunto para outro dia.

## Como escolher o que construir

Se o primeiro projeto parece pequeno demais, ele é pequeno de propósito. Algumas regras práticas:

- **Escolha algo que você queira usar.** Uma calculadora de gorjeta ou um sorteador de amigo secreto, por exemplo. Motivação ajuda a terminar.
- **Faça a versão mais simples primeiro.** O troco começou com uma moeda só.
- **Quando travar, siga um ciclo curto:** leia a mensagem de erro inteira, procure o erro na documentação ou numa busca, tente uma correção, rode de novo. Se depois de um tempo ainda não saiu, aí sim peça uma pista, e não o código pronto.
- **Use tutoriais como exemplo resolvido.** Assista, feche, e reproduza a ideia num projeto seu, com outro tema.
- **Mude uma coisa e veja o que acontece.** Foi trocando a ordem das moedas que a gente aprendeu mais, e não no código que funcionou de primeira.

E o que fazer com a sensação de "não estou aprendendo", que aparece quando você trava? Lembre do experimento de Harvard: o esforço desconfortável é parte do aprendizado, e não sinal de que algo deu errado.

## Resumo

| Ideia | O que fazer |
|---|---|
| Assistir passa a sensação de saber | Teste-se escrevendo sem olhar a solução |
| Aprender fazendo rende mais que só ouvir | Faça um projeto pequeno desde cedo |
| Iniciante precisa de exemplo resolvido | Use o tutorial como exemplo, depois feche e reproduza |
| IA pode virar muleta | Tente antes de perguntar, peça pista e reescreva sem olhar |
| O esforço incomoda | Ele é sinal de trabalho, e não de fracasso |

## Exercícios

1. Execute `troco(289, [100, 50, 25, 10, 5, 1])` à mão, sem rodar o código. Anote cada moeda que entra em `usadas`. Quantas são, ao todo?

   ::: resposta
   Para a moeda $100$: $289 \to 189 \to 89$, duas moedas. Para a $50$: $89 \to 39$, uma. Para a $25$: $39 \to 14$, uma. Para a $10$: $14 \to 4$, uma. A $5$ não cabe em $4$. A $1$ entra quatro vezes. Total: $2 + 1 + 1 + 1 + 4 = 9$ moedas.
   :::

2. Escreva uma função `quantas(valor, moedas)` que devolva **quantas** moedas o troco usa, e não a lista. Teste com `quantas(289, [100, 50, 25, 10, 5, 1])`.

   ::: resposta
   Basta contar o tamanho da lista que `troco` já devolve:

   ```python
   >>> def quantas(valor, moedas):
   ...     return len(troco(valor, moedas))
   ...
   >>> quantas(289, [100, 50, 25, 10, 5, 1])
   9
   ```
   :::

3. Com as moedas $4$, $3$ e $1$, o troco de $6$ sai errado (três moedas em vez de duas). Existe outro valor de $1$ a $9$ em que o programa também erra? Descubra testando, e depois diga em palavras o que a estratégia "maior moeda que cabe" deixa de fazer.

   ::: resposta
   Só o $6$. Os outros dão o mínimo: $5 = 4 + 1$ (duas moedas), $7 = 4 + 3$ e $8 = 4 + 4$ (duas), $9 = 4 + 4 + 1$ (três, empatando com $3 + 3 + 3$). Para um valor como o $6$, a moeda maior (a de $4$) deixa um resto, $2$, que só se paga com moedas pequenas. A estratégia escolhe pelo que parece melhor agora e nunca volta atrás para ver se uma moeda menor (a de $3$) teria dado um resto melhor.
   :::

4. No experimento com alunos do ensino médio, por que a nota do grupo com o chat comum subiu durante a prática e caiu na prova sem IA? Que hábito de estudo você mudaria por causa disso?

   ::: resposta
   Durante a prática a IA fazia o trabalho de resolver, então a nota subia. Mas quem não resolveu não treinou, e na prova, sem a IA, faltou a habilidade. Os autores descrevem o uso como muleta. O hábito a mudar é tentar antes de perguntar, e pedir uma pista no lugar da resposta.
   :::

## Concluindo

Começamos com um amigo diante de uma tela em branco depois de 10 horas de vídeo. Agora dá para dizer o que faltou: ele **assistiu** a muita programação e **fez** muito pouca. A pesquisa que vimos aponta, com cuidado, na mesma direção: o que parece aprendizado fluente pode não ser, aprender fazendo costuma render mais, e o esforço que incomoda é parte do preço.

Também vimos que a conversa não é "nunca mais assista a nada". Quem está começando se beneficia de exemplo resolvido, e uma IA que dá pistas, como o tutor do experimento, evitou o prejuízo. O erro é terminar o exemplo e não fechar a janela para tentar.

O seu próximo passo cabe numa tarde. Escolha um projeto do tamanho do troco, escreva a primeira versão sem olhar nada, e quando o programa der um resultado estranho, não corrija logo: pergunte por quê. Pode ser que, por trás dele, tenha uma ideia que vale um artigo inteiro.

Até a próxima!

## Fontes

- [Deslauriers et al., "Measuring actual learning versus feeling of learning in response to being actively engaged in the classroom" (PNAS, 2019)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6765278/): o experimento de física em Harvard, em que a aula ativa rendeu mais aprendizado e menos sensação de aprender.
- [Freeman et al., "Active learning increases student performance in science, engineering, and mathematics" (PNAS, 2014)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4060654/): a meta-análise de 225 estudos, com o efeito de $0{,}47$ desvio padrão e as taxas de reprovação.
- [Dunlosky, "Strengthening the Student Toolbox" (American Educator, 2013)](https://www.aft.org/ae/fall2013/dunlosky): o autoteste e a prática distribuída como estratégias mais eficazes, e a releitura e o destaque como hábitos comuns e pouco eficazes.
- [Kirschner, Sweller e Clark, "Why Minimal Guidance During Instruction Does Not Work" (2006), resumo](https://caseresources.hsph.harvard.edu/resource/why-minimal-guidance-during-instruction-does-not-work): a tese de que iniciantes aprendem melhor com orientação, e o efeito do exemplo resolvido (texto lido em [cópia da EUMETSAT](https://classroom.eumetsat.int/mod/resource/view.php?id=4547)).
- [Bastani et al., "Generative AI without guardrails can harm learning" (PNAS, 2025), resumo](https://ideas.repec.org/a/nas/journl/v122y2025pe2422633122.html): o experimento com alunos do ensino médio, os números de $48\%$, $127\%$ e $17\%$ e a ideia de muleta.
- [Knowledge at Wharton, "Without Guardrails, Generative AI Can Harm Education"](https://knowledge.wharton.upenn.edu/article/without-guardrails-generative-ai-can-harm-education/): a descrição do experimento, com cerca de mil alunos na Turquia, e dos três grupos.
- [Python, "The while statement"](https://docs.python.org/3/reference/compound_stmts.html): o laço `while` repete enquanto a condição for verdadeira.
