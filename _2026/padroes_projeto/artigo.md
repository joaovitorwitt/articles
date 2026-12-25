---
titulo: "O verdadeiro motivo para aprender padrões de projeto"
slug: o-verdadeiro-motivo-para-aprender-padroes-de-projeto
descricao: "Padrões de projeto não são receitas para copiar. Veja Strategy e Observer em Python e por que o nome do padrão vale mais que o código dele."
serie: computacao
ordem: 15
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Alguém comenta na revisão do seu código: "isso aqui pede um Strategy".

Se você não conhece o termo, o comentário não ajuda em nada. Você abre um buscador, lê três explicações com diagramas de caixinhas e volta ao código sem saber o que mudar. Se conhece, a frase diz tudo: ela aponta o problema, sugere a forma da solução e ainda avisa o que você vai pagar por ela, tudo num só nome.

Essa diferença é o assunto do artigo. Os **padrões de projeto** costumam ser vendidos como um jeito de escrever código mais elegante, e o motivo de aprendê-los parece ser esse. Só que há outra razão, mais simples e mais útil no dia a dia, e vamos chegar a ela com a mão na massa: dois padrões, escritos em Python, e o que cada um custa.

## De onde vem a ideia

A ideia não nasceu na programação. Foi o arquiteto Christopher Alexander quem, no livro *A Pattern Language* (Oxford University Press, 1977), descreveu o projeto de cidades e edifícios como uma "linguagem" cujas unidades são **padrões**. Cada padrão descreve um problema que aparece de novo e de novo, e o núcleo da solução, de um jeito que dá para usá-la um milhão de vezes sem nunca fazê-la igual.

Dez anos depois, em 1987, Kent Beck e Ward Cunningham enviaram ao workshop do OOPSLA um relatório técnico que adaptava a ideia de Alexander à programação orientada a objetos. O exemplo deles eram cinco padrões para desenhar interfaces de janelas em Smalltalk, como "Uma janela por tarefa" e "Menus curtos" (no original, *Window Per Task* e *Short Menus*).

O passo seguinte veio em 1994, com o livro *Design Patterns: Elements of Reusable Object-Oriented Software*, de Erich Gamma, Richard Helm, Ralph Johnson e John Vlissides. Ele reuniu 23 padrões. Por causa dos quatro autores, o livro ganhou o apelido de "o livro da gangue dos quatro" (*Gang of Four*, ou **GoF**), e é assim que você vai ouvir falar dele.

## O que é um padrão (e o que não é)

O livro define um padrão de projeto como uma maneira sistemática de **nomear**, explicar e avaliar um projeto importante que se repete nos sistemas orientados a objetos. Cada padrão traz quatro elementos:

- o **nome**;
- o **problema**, a situação em que o padrão se aplica;
- a **solução**, o desenho que resolve o problema;
- as **consequências**, o que se ganha e o que se perde ao aplicá-lo (os livros e as aulas falam em *trade-offs*, trocas).

Repare no que não está na lista: código para copiar e colar. Material de aula sobre o livro chega a listar entre as desvantagens que os padrões não levam a reutilizar código direto. Um padrão é uma descrição de como organizar as peças, e a mesma descrição pode virar código diferente em linguagens diferentes. Você vai ver isso daqui a pouco.

Os 23 padrões do livro se dividem em três grupos: 5 de **criação** (como os objetos são criados), 7 **estruturais** (como os objetos são compostos) e 11 de **comportamento** (como os objetos se comportam). Vamos ver um exemplo do último grupo, e depois outro.

## Primeiro padrão: Strategy

Uma loja online calcula o frete de acordo com o tipo de entrega. Uma primeira versão, que qualquer um escreveria:

```python
>>> def frete(tipo, peso_kg):
...     if tipo == "comum":
...         return 10 + 2 * peso_kg
...     elif tipo == "expresso":
...         return 25 + 3 * peso_kg
...     elif tipo == "retirada":
...         return 0
...     raise ValueError(f"tipo desconhecido: {tipo}")
...
>>> frete("expresso", 2)
31
```

Funciona. Mas imagine o que acontece com o tempo. Chega a entrega econômica, depois o frete por região, depois uma promoção. Toda novidade obriga a mexer nessa mesma função, que cresce, e cada mexida arrisca quebrar o que já funcionava. Os cálculos também ficam presos dentro dela: você não consegue testar o frete expresso sem passar pelos outros.

O problema, dito em geral, é este: **um mesmo objeto precisa de variantes de um algoritmo, e queremos trocar de variante sem reescrever o objeto.** O padrão que responde a isso é o **Strategy**, que define uma família de algoritmos, põe cada um numa classe separada e torna os objetos intercambiáveis. Aplicado ao frete:

```python
>>> class FreteComum:
...     def calcular(self, peso_kg):
...         return 10 + 2 * peso_kg
...
>>> class FreteExpresso:
...     def calcular(self, peso_kg):
...         return 25 + 3 * peso_kg
...
>>> class Retirada:
...     def calcular(self, peso_kg):
...         return 0
...
>>> class Pedido:
...     def __init__(self, peso_kg, frete):
...         self.peso_kg = peso_kg
...         self.frete = frete
...     def custo_frete(self):
...         return self.frete.calcular(self.peso_kg)
...
>>> pedido = Pedido(2, FreteExpresso())
>>> pedido.custo_frete()
31
>>> pedido.frete = Retirada()
>>> pedido.custo_frete()
0
```

O `Pedido` não sabe como o frete é calculado. Ele só sabe que o objeto que guarda em `frete` responde a `calcular`. Uma entrega nova vira uma classe nova, sem tocar no `Pedido` nem nas outras, e dá para trocar a estratégia no meio do caminho, como a última linha mostra.

Na linguagem do livro, os quatro elementos ficam assim. **Nome:** Strategy. **Problema:** variantes de um algoritmo dentro de um objeto, com troca em tempo de execução. **Solução:** uma classe por variante, todas com a mesma interface, e o objeto guardando uma delas. **Consequências:** o `if` grande some e cada cálculo vira testável sozinho, mas agora há uma classe por variante, e quem lê precisa saber que `frete` é uma peça trocável.

### O mesmo padrão, em outra forma

E aqui está a surpresa. Em Python, funções são valores como quaisquer outros: dá para guardá-las em variáveis, passá-las a outras funções, pôr numa lista. Então a "classe com um único método" é exagero. Vou reescrever a `Pedido` para guardar uma função, e não um objeto:

```python
>>> def frete_comum(peso_kg):
...     return 10 + 2 * peso_kg
...
>>> def frete_expresso(peso_kg):
...     return 25 + 3 * peso_kg
...
>>> def retirada(peso_kg):
...     return 0
...
>>> class Pedido:
...     def __init__(self, peso_kg, frete):
...         self.peso_kg = peso_kg
...         self.frete = frete
...     def custo_frete(self):
...         return self.frete(self.peso_kg)
...
>>> Pedido(2, frete_expresso).custo_frete()
31
```

A estrutura é a mesma: o `Pedido` guarda uma variante intercambiável e a usa sem saber qual é. Só que não sobrou classe de estratégia. Você provavelmente já usou essa ideia sem saber o nome: o `sorted` do Python recebe um parâmetro `key`, uma função que extrai a chave de comparação de cada elemento, e trocar essa função troca o critério de ordenação sem mexer no `sorted`.

```python
>>> sorted(["banana", "Abacate", "cereja"], key=str.lower)
['Abacate', 'banana', 'cereja']
```

Isso não é um acaso de Python. Em 1996, numa palestra sobre padrões em linguagens dinâmicas, Peter Norvig mostrou que, nas linguagens Lisp e Dylan, 16 dos 23 padrões do livro são invisíveis ou mais simples que em C++, e que as funções de primeira classe cobrem quatro deles, entre eles o Strategy: a estratégia vira uma variável cujo valor é uma função, e o padrão "desaparece". Guarde essa ideia, porque ela muda a resposta da pergunta "por que aprender padrões?".

## Segundo padrão: Observer

Agora outro problema. Uma entrega muda de estado ("preparando", "a caminho", "entregue") e, a cada mudança, várias coisas precisam acontecer: avisar o cliente, gravar um registro, atualizar o painel da loja. A tentação é pôr tudo dentro da própria entrega:

```text
def mudar_estado(self, novo):
    self.estado = novo
    enviar_email(self.cliente, novo)
    gravar_log(novo)
    atualizar_painel(novo)
```

Cada nova reação obriga a abrir a entrega de novo, e a entrega passa a conhecer o e-mail, o log e o painel, coisas que não têm nada a ver com entregar. O padrão **Observer** inverte a relação: define um mecanismo de assinatura, em que quem tem interesse se cadastra e o objeto observado avisa todos quando algo acontece. Também aparece com os nomes *Event-Subscriber* e *Listener*.

```python
>>> class Entrega:
...     def __init__(self):
...         self.estado = "preparando"
...         self.assinantes = []
...     def assinar(self, funcao):
...         self.assinantes.append(funcao)
...     def mudar_estado(self, novo):
...         self.estado = novo
...         for avisar in self.assinantes:
...             avisar(novo)
...
>>> def avisar_cliente(estado):
...     print(f"E-mail para o cliente: a entrega está {estado}.")
...
>>> def registrar_log(estado):
...     print(f"log: estado = {estado}")
...
>>> entrega = Entrega()
>>> entrega.assinar(avisar_cliente)
>>> entrega.assinar(registrar_log)
>>> entrega.mudar_estado("a caminho")
E-mail para o cliente: a entrega está a caminho.
log: estado = a caminho
```

A `Entrega` agora só conhece uma lista de funções. Para acrescentar o painel da loja, basta mais uma chamada a `assinar`, sem abrir a classe. Repare que usei funções como assinantes, pela mesma razão do Strategy: em Python, a função basta.

E as consequências? Tem uma que o código mostra sem esforço. Se um assinante falha, o laço para, e os seguintes nunca ficam sabendo:

```python
>>> def email_fora_do_ar(estado):
...     raise RuntimeError("servidor de e-mail fora do ar")
...
>>> outra = Entrega()
>>> outra.assinar(email_fora_do_ar)
>>> outra.assinar(registrar_log)
>>> outra.mudar_estado("a caminho")
Traceback (most recent call last):
  ...
RuntimeError: servidor de e-mail fora do ar
>>> outra.estado
'a caminho'
```

O estado mudou, mas o log nunca foi gravado. Para quem escreve a classe, isso é uma decisão: capturar o erro de cada assinante e seguir em frente? Avisar os outros e relançar no fim? Há outros custos de mesma natureza: a ordem em que os assinantes são chamados passa a importar, e quem lê o código da entrega não vê, só de olhar, o que acontece quando o estado muda. Nada disso aparece na frase "notifique os interessados". É esse tipo de coisa que a parte de **consequências** de um padrão existe para registrar.

Compare com o Strategy. Lá, a pergunta era "qual variante usar?", e o objeto guardava uma só. Aqui a pergunta é "quem precisa saber?", e o objeto guarda uma lista. As duas estruturas se parecem (um objeto que chama funções que não conhece), mas respondem a problemas diferentes, e é o problema que decide o nome.

## Então, por que aprender padrões?

Vamos voltar ao comentário da abertura. O que você ganhou ao ler as seções anteriores? Não ganhou um código para copiar: os dois exemplos cabem em poucas linhas, e o `sorted(key=...)` mostrou que, em Python, a ideia do Strategy já vem embutida na linguagem. O que você ganhou foi um **nome** e a história que o acompanha: o problema, a forma da solução e o custo.

O próprio livro põe o nome na definição de padrão, e os guias que o ensinam repetem o argumento: padrões formam uma linguagem comum para a equipe, e dá para dizer "use um Singleton para isso" sem explicar o que é um Singleton.

Daí saem três ganhos, nesta ordem de importância:

1. **Vocabulário.** O comentário do início passa a valer algo. Você consegue pedir, e entender, uma mudança de estrutura em uma frase, em vez de uma tarde de explicação.
2. **Reconhecimento.** Ao ver um `if` crescendo para cada variante, você lembra que alguém já nomeou aquele problema e já descreveu o que dá certo e o que dá errado nas soluções. Você deixa de reinventar a solução.
3. **Custo conhecido.** Cada padrão vem com consequências. Saber que o Observer custa a ordem e o tratamento de erros evita descobrir isso às duas da manhã.

Perceba o que isso diz sobre **quando** aprender. Num programa de vinte linhas, nenhum padrão faz falta, e aplicar um ali seria usar uma mangueira de incêndio para apagar um fósforo. E uma das críticas típicas aos padrões vai na mesma direção: quem acabou de conhecê-los tende a aplicá-los em todo lugar, até onde um código mais simples bastaria, ou a implementá-los "ao pé da letra", sem adaptar ao projeto. Outra diz que a necessidade de um padrão aparece quando a linguagem não tem o recurso certo, e cita o próprio Strategy, que numa linguagem moderna é uma função anônima. Você acabou de ver a segunda acontecer, com o Strategy.

O valor do padrão não está na classe `FreteExpresso`, e sim em saber **que o problema existe e que ele tem nome**. A linguagem decide a forma. O nome atravessa linguagens.

## Como achar o padrão que serve

Não existe fórmula que receba o problema e devolva o padrão. O caminho, na prática, vai no sentido contrário ao que a gente espera: em vez de perguntar "onde posso usar o Strategy?", pergunte qual é o problema e só depois vá ao catálogo.

Um roteiro curto, que serve para os dois padrões deste artigo:

1. **Diga o incômodo em uma frase, sem nome de padrão.** "Toda variante nova me obriga a mexer nesta função" é um bom começo. "Preciso de um Strategy" não é, porque você já pulou a pergunta.
2. **Procure no catálogo o problema que bate com a frase.** Cada padrão traz o contexto em que se aplica, e é isso que você compara, e não o desenho das classes.
3. **Leia as consequências antes de escrever.** Se o custo é maior que o incômodo, o padrão não compensa.
4. **Escreva a menor versão que resolve.** Em Python, muitas vezes é uma função ou uma lista de funções, como nos exemplos acima. A classe só entra quando a variante precisa guardar estado ou ter vários métodos que andam juntos.

Esse último passo explica por que a versão do Strategy com classes não está errada. Ela só é mais pesada do que o problema pedia. Numa linguagem sem funções como valores, ou num projeto que já tem uma hierarquia de classes, a versão com classes pode ser a certa.

## Resumo

| Padrão | Problema | Solução | Custo |
|--------|----------|---------|-------|
| Strategy | variantes de um algoritmo dentro de um objeto, trocáveis | cada variante num objeto (ou função) com a mesma interface | mais peças; o leitor precisa saber que a variante é trocável |
| Observer | vários objetos precisam reagir a uma mudança em outro | o observado guarda uma lista de assinantes e avisa todos | ordem das chamadas, erro de um assinante, fluxo menos visível |

Um padrão tem quatro elementos: nome, problema, solução e consequências. O motivo para aprendê-los é ter vocabulário, reconhecer o problema e conhecer o custo. Código para copiar não está na lista.

## Exercícios

1. Acrescente ao exemplo das funções um `frete_economico`, que cobra $5$ reais mais $1$ real por quilo. Quanto ele cobra por um pedido de $4\ \text{kg}$?

   ::: resposta
   Basta uma função nova, sem tocar no `Pedido`:

   ```python
   >>> def frete_economico(peso_kg):
   ...     return 5 + peso_kg
   ...
   >>> Pedido(4, frete_economico).custo_frete()
   9
   ```

   São $5 + 1 \cdot 4 = 9$ reais.
   :::

2. Escreva um assinante para a `Entrega` que conte quantas vezes o estado mudou. Depois de três mudanças, qual deve ser o valor da contagem?

   ::: resposta
   Uma função que guarda a contagem numa lista (ou numa classe com `__call__`) serve:

   ```python
   >>> contagem = []
   >>> def contar(estado):
   ...     contagem.append(estado)
   ...
   >>> e = Entrega()
   >>> e.assinar(contar)
   >>> e.mudar_estado("a caminho")
   >>> e.mudar_estado("entregue")
   >>> e.mudar_estado("devolvida")
   >>> len(contagem)
   3
   ```

   A contagem é $3$, uma por mudança.
   :::

3. Para cada situação, diga se um padrão ajudaria e, se sim, qual dos dois deste artigo: (a) um script de vinte linhas que renomeia arquivos; (b) um sistema de impostos com uma regra de cálculo por país, e novos países entrando todo mês; (c) um sistema em que vários módulos precisam reagir quando um pagamento é aprovado.

   ::: resposta
   (a) Não: o script é pequeno, e um padrão só acrescentaria peças. (b) Strategy: cada país é uma variante do mesmo algoritmo, e as variantes entram e saem. (c) Observer: o módulo de pagamento avisa os assinantes sem conhecer cada um deles.
   :::

## Concluindo

Começamos com um comentário de poucas palavras e uma pergunta: por que aprender padrões de projeto? Depois de ver dois deles em Python, a resposta honesta não é "para escrever código mais bonito". É para ter um nome para o problema, uma ideia da forma da solução e uma lista do que ela custa, e poder conversar sobre isso com outras pessoas em uma frase.

O resto é consequência. Em Python, o Strategy às vezes some dentro de uma função, e o Observer cabe em uma lista, mas o problema que eles resolvem continua o mesmo. Se você quiser um primeiro passo, olhe o seu código atual e procure um `if` que cresce a cada variante nova, ou uma classe que precisa avisar meia dúzia de outras. Agora você sabe como essas situações se chamam e por onde começar a procurar.

Até a próxima!

## Fontes

- [InformIT, *Design Patterns: Elements of Reusable Object-Oriented Software*](https://www.informit.com/store/design-patterns-elements-of-reusable-object-oriented-9780201633610): os quatro autores, a publicação em 1994, os 23 padrões e os capítulos por grupo.
- [UBC, CPSC 310, "What is a Design Pattern?"](https://www.cs.ubc.ca/~murphy/cs310/tsld004.html): a definição de padrão do livro (p. 2) e os quatro elementos.
- [York University, EECS 3311, slides sobre padrões](https://www.eecs.yorku.ca/course_archive/2009-10/W/3311/slides/A4-DesignPatterns.pdf): a ideia de Alexander e o argumento do vocabulário comum.
- [Beck e Cunningham, *Using Pattern Languages for Object-Oriented Programs* (1987)](https://c2.com/doc/oopsla87.html): a adaptação de Alexander à programação e os cinco padrões para janelas em Smalltalk.
- [LMU, *Design Patterns* (notas de aula)](https://cs.lmu.edu/~ray/notes/designpatterns/) e [GMU, SWE 621, aula 8](https://people.cs.gmu.edu/~tlatoza/teaching/swe621s25/lecture8.pdf): a lista dos 23 padrões nos três grupos e o que cada grupo trata.
- [Refactoring.Guru, Strategy](https://refactoring.guru/design-patterns/strategy), [Observer](https://refactoring.guru/design-patterns/observer) e [história dos padrões](https://refactoring.guru/design-patterns/history): a intenção de cada padrão, os nomes alternativos do Observer, o apelido do livro e a origem em Alexander.
- [Peter Norvig, *Design Patterns in Dynamic Languages* (1996)](https://norvig.com/design-patterns/design-patterns.pdf): os 16 de 23 padrões simples ou invisíveis em linguagens dinâmicas e o Strategy como função.
- [Refactoring.Guru, por que aprender padrões](https://refactoring.guru/design-patterns/why-learn-patterns) e [críticas aos padrões](https://refactoring.guru/design-patterns/criticism): a linguagem comum da equipe, o uso sem necessidade e o Strategy como função anônima.
- [Python, funções embutidas (`sorted`)](https://docs.python.org/3/library/functions.html#sorted): o parâmetro `key` como uma função que extrai a chave de comparação.
