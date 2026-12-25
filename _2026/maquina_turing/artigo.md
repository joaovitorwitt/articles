---
titulo: "Existe um programa que descobre se outro programa trava? A máquina de Turing e o que nenhum programa resolve"
slug: existe-um-programa-que-descobre-se-outro-programa-trava-a-maquina-de-turing-e-o-que-nenhum-programa-resolve
descricao: "Em 1936, Turing provou que nenhum programa decide se outro vai parar. Montamos uma máquina de Turing em Python e seguimos a prova, passo a passo."
serie: computacao
ordem: 11
tags: [ciência da computação]
requisitos: [o-que-uma-catraca-consegue-lembrar-automatos-finitos, quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade, como-o-site-sabe-que-isso-parece-um-email-linguagens-regulares-e-expressoes-regulares, o-que-uma-cpu-faz-quando-voce-escreve-a-b-c-instrucoes-e-o-ciclo-de-busca]
data: "2027-03-22"
status: pronto
---

Você roda o programa e a tela congela. A ventoinha acelera, o cursor não mexe, e você descobre, tarde demais, que escreveu um laço que nunca termina.

Seria ótimo ter um verificador para isso. Você entrega o código a ele, e ele responde "este programa para" ou "este programa fica rodando para sempre", sem rodar nada. Editores já avisam de variável sem uso e de parêntese aberto. Por que não avisariam disso?

A resposta é que esse verificador não existe, e não é questão de ninguém ter conseguido ainda. Em 1936, o inglês Alan Turing provou o primeiro resultado desse tipo, e dele sai que esse verificador **não pode** existir, qualquer que seja o computador e por mais tempo que se dê a ele. A prova cabe numa página, e vamos segui-la na forma que se ensina hoje (mais adiante, uma nota conta em que ela difere da original).

Para chegar lá, precisamos de duas coisas. A primeira é uma máquina simples o bastante para a gente raciocinar sobre ela, e poderosa o bastante para ser, a rigor, qualquer computador. A segunda é um truque de lógica, o de um programa que se pergunta sobre si mesmo. No fim, uma máquina de Turing escrita em Python vai rodar de verdade, e o mesmo Python vai nos mostrar onde o verificador desaba.

Então pegue papel e caneta, e vamos lá.

## Uma pergunta de Hilbert

A pergunta de Turing não nasceu da informática, que ainda nem existia. Nasceu da lógica.

Em 1928, David Hilbert e seu assistente Ackermann chamaram de "problema principal da lógica matemática" o *Entscheidungsproblem*, palavra alemã para "problema de decisão". A pergunta era: dá para escrever um método mecânico que, recebendo **qualquer** fórmula da lógica de primeira ordem (a lógica com "para todo" e "existe"), diga se ela é demonstrável ou não? Eles esperavam que sim. Escreveram que um tratamento sistemático e, por assim dizer, "computacional" das fórmulas era de se esperar.

Para provar que um método existe, basta mostrá-lo. Para provar que **nenhum** método existe, é preciso saber exatamente o que é um método, e naquela época ninguém sabia dizer isso com precisão matemática. A palavra "algoritmo" era só uma ideia intuitiva.

Em 1936, dois trabalhos independentes deram a definição que faltava. O americano Alonzo Church usou um sistema de notação chamado cálculo lambda. Turing, que estudava em Cambridge, imaginou uma máquina. Os dois chegaram à mesma conclusão: o método que Hilbert queria não existe.

O artigo de Turing, *On Computable Numbers, with an Application to the Entscheidungsproblem*, traz no alto as datas: recebido em 28 de maio de 1936, lido em 12 de novembro. Publicá-lo não foi simples. O resultado de Church já tinha saído, e Max Newman, de Cambridge, precisou defender que as duas abordagens eram diferentes o bastante para justificar um segundo artigo. Das conversas com Church, Turing acabou indo estudar em Princeton, sob a orientação dele, que, aliás, batizou a máquina: numa resenha de 1937, chamou-a de "máquina de Turing".

## A máquina

Você já conhece o ponto de partida: o [autômato finito](/articles/o-que-uma-catraca-consegue-lembrar-automatos-finitos). Ele lê a palavra uma vez, da esquerda para a direita, e a única coisa que lembra é o estado em que está. Por isso não reconhece $\{0^n 1^n \mid n \in \mathbb{N}\}$, a linguagem das palavras com $n$ zeros seguidos de $n$ uns, como vimos nas [linguagens regulares](/articles/como-o-site-sabe-que-isso-parece-um-email-linguagens-regulares-e-expressoes-regulares): contar sem limite exige uma memória que ele não tem.

Turing partiu de uma pessoa fazendo uma conta no papel. Segundo ele, a memória humana é limitada, então a pessoa só pode estar em um número finito de "condições", e para guardar mais do que isso ela escreve no papel. Troque a pessoa por uma máquina com um número finito de estados e o papel por uma fita, e está pronta a **máquina de Turing**. Ela difere do autômato finito em três pontos:

1. escreve na fita, e não só lê;
2. a **cabeça**, que lê e escreve, anda para a esquerda e para a direita;
3. a fita não tem fim, e a máquina pode ir e voltar quanto quiser.

A fita é uma fileira de casas, cada uma com um símbolo. O que a máquina não escreveu fica com o símbolo de **branco**, que vamos escrever `_`. No começo, só a entrada está na fita. A cabeça fica sobre a primeira casa, e a máquina, no estado inicial $q_0$.

![Fita com os símbolos X, 0, Y, 1 e brancos, e a cabeça sobre a segunda casa, no estado q0](imagens/fita.svg)

A figura mostra a fita no meio de um trabalho, o da próxima seção: a máquina já riscou um zero e um um, e voltou a $q_0$.

A cada passo, a máquina olha o estado $q$ e o símbolo $s$ da casa sob a cabeça e consulta a **tabela de transição**, que diz três coisas: qual símbolo $s'$ escrever no lugar de $s$, para onde a cabeça anda (para a esquerda, $E$, ou para a direita, $D$) e qual o novo estado $q'$. Em símbolos:

$$\delta(q, s) = (s',\ M,\ q')$$

onde $M$ é $E$ ou $D$. É o mesmo $\delta$ do autômato finito, agora com duas saídas a mais, o símbolo escrito e a direção. Dois estados são especiais: **aceita** e **rejeita**. Ao chegar a um deles, a máquina para. (Essa é a versão dos livros de hoje. A de Turing, de 1936, era um pouco diferente, mas equivalente.) Se nunca chegar, ela roda para sempre. E se a cabeça tentar sair pela esquerda da primeira casa, fica onde está.

## Contar zeros e uns

Vamos ver a máquina fazer o que o autômato não fazia: reconhecer $0^n 1^n$. A ideia é a que você usaria com lápis. Riscar o primeiro zero, ir até o primeiro um que não foi riscado, riscá-lo também, voltar, e repetir. Se os dois acabarem juntos, a palavra é da linguagem. As marcas são os símbolos `X` (zero riscado) e `Y` (um riscado).

| Estado | Lê | Escreve | Anda | Vai para | O que faz |
|---|---|---|---|---|---|
| $q_0$ | `0` | `X` | $D$ | $q_1$ | risca um zero e vai procurar o um |
| $q_0$ | `Y` | `Y` | $D$ | $q_3$ | acabaram os zeros: confere o resto |
| $q_0$ | `_` | `_` | $D$ | aceita | palavra vazia |
| $q_0$ | `1` | `1` | $D$ | rejeita | um sem zero antes |
| $q_1$ | `0` ou `Y` | o mesmo | $D$ | $q_1$ | passa por cima |
| $q_1$ | `1` | `Y` | $E$ | $q_2$ | risca o um e volta |
| $q_1$ | `_` | `_` | $D$ | rejeita | sobrou zero |
| $q_2$ | `0` ou `Y` | o mesmo | $E$ | $q_2$ | volta |
| $q_2$ | `X` | `X` | $D$ | $q_0$ | chegou ao último zero riscado: recomeça |
| $q_3$ | `Y` | `Y` | $D$ | $q_3$ | só pode haver `Y` |
| $q_3$ | `_` | `_` | $D$ | aceita | tudo emparelhou |
| $q_3$ | `0` ou `1` | o mesmo | $D$ | rejeita | sobrou algo |

Qualquer situação que a tabela não cobre, como `X` no estado $q_1$, não acontece com uma entrada feita só de zeros e uns.

Em Python, a máquina é um dicionário, e a simulação cabe numa função. A chave de cada transição é o par (estado, símbolo), e o valor é a tripla (símbolo novo, direção, estado novo). A fita também é um dicionário, de posição para símbolo: o que não está nele é branco, e assim ela é "infinita" sem gastar memória.

```python
>>> def rodar(tabela, entrada, max_passos=10_000, mostrar=False):
...     fita = dict(enumerate(entrada))
...     pos, estado, passos = 0, "q0", 0
...     while estado not in ("aceita", "rejeita"):
...         if mostrar:
...             n = max(max(fita, default=0), pos) + 1
...             casas = [fita.get(i, "_") for i in range(n)]
...             casas[pos] = "[" + casas[pos] + "]"
...             print(estado.ljust(7), "".join(casas))
...         if passos == max_passos:
...             return None
...         simbolo = fita.get(pos, "_")
...         novo, direcao, estado = tabela[(estado, simbolo)]
...         fita[pos] = novo
...         pos = pos + 1 if direcao == "D" else max(pos - 1, 0)
...         passos += 1
...     conteudo = "".join(fita.get(i, "_") for i in range(max(fita) + 1))
...     return estado, conteudo.strip("_"), passos
```

O parâmetro `max_passos` é um freio: sem ele, uma máquina que não para travaria o nosso Python. Voltaremos a ele. A tabela de cima, digitada, fica assim:

```python
>>> zeros_e_uns = {
...     ("q0", "0"): ("X", "D", "q1"), ("q0", "Y"): ("Y", "D", "q3"),
...     ("q0", "_"): ("_", "D", "aceita"), ("q0", "1"): ("1", "D", "rejeita"),
...     ("q1", "0"): ("0", "D", "q1"), ("q1", "Y"): ("Y", "D", "q1"),
...     ("q1", "1"): ("Y", "E", "q2"), ("q1", "_"): ("_", "D", "rejeita"),
...     ("q2", "0"): ("0", "E", "q2"), ("q2", "Y"): ("Y", "E", "q2"),
...     ("q2", "X"): ("X", "D", "q0"),
...     ("q3", "Y"): ("Y", "D", "q3"), ("q3", "_"): ("_", "D", "aceita"),
...     ("q3", "0"): ("0", "D", "rejeita"), ("q3", "1"): ("1", "D", "rejeita"),
... }
>>> rodar(zeros_e_uns, "0011")
('aceita', 'XXYY', 13)
>>> rodar(zeros_e_uns, "001")
('rejeita', 'XXY', 8)
```

O resultado é o estado em que a máquina parou, o que sobrou na fita e quantos passos deu. Com `mostrar=True`, dá para ver a cabeça (entre colchetes) andando na palavra `01`:

```python
>>> rodar(zeros_e_uns, "01", mostrar=True)
q0      [0]1
q1      X[1]
q2      [X]Y
q0      X[Y]
q3      XY[_]
('aceita', 'XY', 5)
```

Repare no vaivém: a cabeça vai até o um, volta ao último zero riscado e recomeça. Para $n = 1, 2, 3$, são $5$, $13$ e $25$ passos. O número de passos cresce com o quadrado de $n$, porque a cabeça faz $n$ viagens de ida e volta pela palavra. Um autômato gastaria um passo por símbolo, $2n$ no total, mas erraria alguma palavra, por maior que fosse.

Um segundo exemplo, mais curto, mostra a máquina **calculando**, e não só respondendo "sim" ou "não". Vamos somar em **unário**, em que o número $n$ se escreve com $n$ uns: $2$ é `11` e $3$ é `111`. Para somar `11+111`, a máquina troca o `+` por `1`, junta os dois blocos e apaga um `1` do fim, para compensar o que acabou de escrever.

```python
>>> soma = {
...     ("q0", "1"): ("1", "D", "q0"), ("q0", "+"): ("1", "D", "q1"),
...     ("q1", "1"): ("1", "D", "q1"), ("q1", "_"): ("_", "E", "q2"),
...     ("q2", "1"): ("_", "E", "aceita"),
... }
>>> rodar(soma, "11+111")
('aceita', '11111', 8)
```

O resultado fica na fita: cinco uns, $2 + 3 = 5$. Aqui, `aceita` só quer dizer que a máquina terminou.

## A máquina que "é" o computador

Isso parece pouco para um computador. Sem memória de acesso aleatório, sem aritmética, só uma fita e vaivém. Mas a afirmação central da teoria é que **nada mais é preciso**. O que se consegue calcular por um método passo a passo, desses que se descrevem com exatidão, uma máquina de Turing também calcula. É a **tese de Church-Turing**.

A tese tem várias raízes. Turing mostrou que a máquina dele equivale ao cálculo lambda de Church: o que um dos modelos calcula, o outro também. Church e Kleene tinham mostrado que o cálculo lambda equivale às *funções recursivas*, um terceiro modelo, bastante associado a Kurt Gödel. (São dois nomes que aqui servem só como nomes: não vamos usá-los.) Três caminhos diferentes, a mesma classe de funções. E as variantes da própria máquina, como uma fita infinita dos dois lados ou só dois símbolos, também calculam nem mais nem menos que a original.

Repare que é uma **tese**, e não um teorema. "Algoritmo", no sentido intuitivo, não tem definição matemática, e sem ela não há o que provar. O que se pode provar são as equivalências entre os modelos precisos. A tese diz que o conceito intuitivo coincide com eles. Gödel não se convenceu com a proposta de Church e, segundo Kleene, só aceitou a tese depois de ver a formulação de Turing.

A tese não diz que o seu computador é uma máquina de Turing, e sim que uma máquina de Turing faz tudo que ele faz. Há uma diferença honesta a anotar. A fita de Turing é infinita, e a memória de um computador real é finita, de modo que, a rigor, o computador é um autômato finito gigantesco, como sugerimos no artigo de autômatos. A máquina de Turing é o modelo de "e se a memória pudesse crescer sempre que for preciso?".

## A máquina universal

Quantas máquinas de Turing existem? Uma para cada tabela, e cada tabela é uma lista finita de linhas de texto. Isso sugere uma ideia: a tabela também pode ser escrita **na fita**, como dado, e uma segunda máquina pode lê-la e imitar o que a primeira faria.

Foi o que Turing fez na seção 6 do artigo. Ele mostra, em tradução livre, que é possível inventar "uma única máquina que pode ser usada para calcular qualquer sequência calculável": basta escrever no início da fita a descrição da máquina que se quer imitar. A máquina universal então calcula o mesmo que ela. Para escrever uma tabela como dado, Turing a codificou em letras e depois em um número, o **número de descrição**.

Você já tem algo parecido em casa. A função `rodar` que escrevemos recebe a tabela como argumento, e faz o papel da máquina universal. (A de Turing é uma tabela que lê a descrição na fita; o `rodar` é um programa em Python, mas, pela tese de Church-Turing, o que ele faz também cabe numa tabela.) Basta uma função que converta o texto de uma tabela para o dicionário:

```python
>>> def carregar(descricao):
...     tabela = {}
...     for linha in descricao.strip().splitlines():
...         q, s, novo, direcao, proximo = linha.split()
...         tabela[(q, s)] = (novo, direcao, proximo)
...     return tabela
>>> texto = """
... q0 1 1 D q0
... q0 + 1 D q1
... q1 1 1 D q1
... q1 _ _ E q2
... q2 1 _ E aceita
... """
>>> rodar(carregar(texto), "111+1")
('aceita', '1111', 7)
```

O mesmo programa, `rodar`, soma, reconhece $0^n 1^n$ ou faz qualquer outra coisa, dependendo do texto que recebe. É a ideia do **programa armazenado**, do artigo sobre a [CPU](/articles/o-que-uma-cpu-faz-quando-voce-escreve-a-b-c-instrucoes-e-o-ciclo-de-busca): as instruções são dados, guardados na mesma memória que os números. A CPU de brinquedo daquele artigo faz, com instruções em ARM, o papel que o `rodar` faz com tabelas. O que Turing fez, em 1936, foi mostrar que uma máquina assim é possível, e usá-la como peça de uma demonstração.

Guarde essa ideia, porque é ela que torna a pergunta do começo precisa: se um programa pode receber outro programa como entrada, ele pode receber **a si mesmo**.

## O problema da parada

Vamos precisar dar nome à pergunta. O **problema da parada** é este: dado um programa $p$ e uma entrada $x$, decidir se $p$ **para** (termina em algum momento) quando rodado com $x$, ou se **trava** (fica num laço para sempre). Em Python, queremos uma função `para(p, x)` que sempre responda `True` ou `False`, sempre acerte e termine sempre, sem ficar pensando para sempre.

Há casos fáceis. Um programa que só imprime uma frase para. Um `while True: pass` trava. A pergunta é se existe **uma** função que acerte para **todo** programa e **toda** entrada, inclusive os programas esquisitos.

Vamos supor que existe, e chegar a um absurdo, numa prova por absurdo como as do [artigo de lógica](/articles/quais-cartas-voce-precisa-virar-logica-e-tabelas-verdade). Suponha que a função `para(p, x)` exista. Se existe, podemos usá-la para escrever outro programa:

```text
def contrario(p):
    if para(p, p):        # p para quando recebe a si mesmo como entrada?
        while True:       # então fique num laço para sempre
            pass
    else:
        return            # senão, termine na hora
```

O programa `contrario` recebe um programa $p$ e pergunta à `para` o que $p$ faria se recebesse o próprio texto como entrada. Depois faz o oposto: trava se $p$ vai parar, e para se $p$ vai travar. Passar um programa a si mesmo não tem nada de absurdo. Um compilador é um programa que recebe outros programas, e o compilador de uma linguagem pode ser escrito na própria linguagem, de modo que rodá-lo sobre ele mesmo faz sentido.

Agora a pergunta que derruba tudo: **o que acontece com `contrario(contrario)`?** Aqui $p$ é o próprio `contrario`.

- Se `contrario(contrario)` **para**, então `para(contrario, contrario)` devolveu `True`. Mas, pelo código, nesse caso `contrario` entra no laço e **trava**. Contradição.
- Se `contrario(contrario)` **trava**, então `para(contrario, contrario)` devolveu `False`. Mas, pelo código, nesse caso `contrario` termina na hora e **para**. Contradição.

Nos dois casos, a função `para` errou. Como ela foi escrita para nunca errar, o erro vem da suposição de que ela existe. **Nenhum programa resolve o problema da parada.**

Por que isso se chama diagonalização? Imagine uma tabela infinita. Cada linha é um programa, cada coluna é uma entrada (que também é um programa), e cada casa diz se o programa da linha para com a entrada da coluna. O programa `contrario` é construído para diferir de cada linha **na casa da diagonal**, justamente aquela em que o programa recebe o próprio texto. Por isso ele não pode ser nenhuma das linhas. Mas, se `para` existisse, ele seria uma delas.

![Tabela com os programas P1 a P4 e C nas linhas e nas colunas, com a diagonal destacada e a linha de C oposta à diagonal](imagens/diagonal.svg)

Na figura, a linha de $C$ tem o oposto da diagonal em cada coluna. Ela difere de $P_1$ na primeira casa, de $P_2$ na segunda, e assim por diante. Sobra a casa onde $C$ encontra $C$: ali o valor teria de ser o oposto dele mesmo, e não há tal valor.

A diagonalização é uma técnica descoberta por Georg Cantor, que a usou para comparar o tamanho de conjuntos infinitos. Turing a aplicou na seção 8 do artigo de 1936, à lista das sequências calculáveis. O problema que ele resolveu ali não é o da parada: é o de decidir se uma máquina escreve uma quantidade infinita de zeros e uns. A *Stanford Encyclopedia of Philosophy* observa que ele não é bem o da parada, mas que um problema aparentado, derivado dele, está muito próximo. A prova em forma de programa, como a de cima, é uma variante informal que Christopher Strachey publicou numa carta de 1965, "An Impossible Program".

## O que "não dá" quer dizer

É fácil entender isso errado, então vamos por partes.

**Não é falta de potência.** Nenhum computador mais rápido, nem com mais memória, nem com uma linguagem melhor resolve. A prova não olha para o hardware: vale para qualquer coisa que se comporte como uma máquina de Turing, e, pela tese de Church-Turing, é isso que um procedimento passo a passo é. O problema da parada é, nas palavras de Sipser, uma limitação de computadores "de uma maneira muito fundamental".

**Seria poderoso demais para existir.** Há problemas em aberto, como a conjectura de Goldbach, que afirma que todo número par maior ou igual a $4$ é a soma de dois primos. Ninguém sabe se ela é verdadeira. Um programa de poucas linhas procura o primeiro contraexemplo, usando `eh_primo`, uma função que diz se um número é primo:

```text
def busca_goldbach(entrada):
    n = 4
    while True:
        if not any(eh_primo(p) and eh_primo(n - p) for p in range(2, n // 2 + 1)):
            return n      # achou um par que não é soma de dois primos
        n += 2
```

Esse programa **para** exatamente quando a conjectura é falsa. Logo, se `para` existisse, uma única chamada, `para(busca_goldbach, 0)`, resolveria a conjectura de uma vez. Já dá para desconfiar que `para` é pedir demais, e a prova de Turing confirma.

**Não é "nunca dá para saber de nenhum programa".** `print("oi")` para, e `while True: pass` trava, e saber isso é fácil. O que não existe é um método geral que acerte todos. Um verificador que responde "para", "trava" ou "não sei" é possível (o `max_passos` do nosso simulador é um, como vamos ver). O que não existe é um que nunca diga "não sei".

**Esperar não resolve.** Há uma assimetria aqui. Para saber se um programa para, basta rodá-lo: se parar, a resposta é "sim". O que não dá para fazer é responder "não". Você pode esperar mil passos, um milhão, e nada garante que o próximo não seria o último. No nosso simulador, é o que o `max_passos` faz: desiste depois de um tempo.

```python
>>> laco = {("q0", "_"): ("_", "D", "q0")}
>>> rodar(laco, "", max_passos=100) is None
True
```

A máquina `laco` anda para a direita sem parar. O `None` do simulador diz apenas que ela não parou nos primeiros $100$ passos. Dizer que ela **nunca** vai parar exige um argumento à parte, e para essa máquina específica ele existe (é o do exercício 5). Para todas as máquinas de uma vez, não existe.

A mesma limitação aparece em outros problemas, e vale a pena saber disso. Michael Sipser lembra que o problema geral de verificar um programa contra a especificação do que ele deveria fazer (por exemplo, ordenar uma lista) também não é solúvel por computador. E o décimo problema da lista que Hilbert apresentou em 1900, o de projetar um algoritmo que teste se um polinômio tem uma raiz inteira, escrito como se o algoritmo tivesse de existir, só ficou resolvido em 1970. Yuri Matijasevič, apoiado em trabalhos de Martin Davis, Hilary Putnam e Julia Robinson, mostrou que ele não existe.

## Resumo

| Modelo | Memória | Problema da parada |
|---|---|---|
| Autômato finito | só o estado | trivial: lê um símbolo por passo e sempre para |
| Máquina de Turing | fita infinita que se lê e escreve | nenhum programa resolve |

| Ideia | O que quer dizer |
|---|---|
| Máquina de Turing | estados, fita infinita e uma cabeça que lê, escreve e anda; a tabela $\delta(q, s) = (s', M, q')$ diz o que fazer |
| Tese de Church-Turing | o que um procedimento passo a passo calcula, uma máquina de Turing também calcula (é uma tese, não um teorema) |
| Máquina universal | uma máquina que lê a tabela de outra como dado e a imita; é a ideia do programa armazenado |
| Problema da parada | decidir se um programa para com uma entrada; Turing provou, em 1936, um resultado muito próximo; a prova que seguimos é a de hoje |
| Diagonalização | construir um objeto que difere de cada item da lista na casa da diagonal |

## Exercícios

1. Rode à mão a máquina `soma` com a entrada `1+1`. O que fica na fita e quantos passos ela dá?

   ::: resposta
   A cabeça passa pelo primeiro `1` (passo 1), troca `+` por `1` (passo 2), passa pelo segundo `1` (passo 3), chega ao branco e volta para a esquerda (passo 4) e apaga o último `1` (passo 5). Sobra `11`, em $5$ passos: $1 + 1 = 2$.
   :::

2. Quantos passos a máquina `zeros_e_uns` dá com a palavra `00001111`? Antes de rodar, tente adivinhar pela sequência $5$, $13$, $25$ de $n = 1, 2, 3$.

   ::: resposta
   Os saltos entre um valor e o seguinte são $8$ e $12$, e o próximo é $16$, de modo que para $n = 4$ a conta dá $25 + 16 = 41$ passos. É isso que o simulador devolve: `rodar(zeros_e_uns, "00001111")` termina em `('aceita', 'XXXXYYYY', 41)`. Uma fórmula que concorda com os quatro valores, e com o simulador até $n = 39$, é $2n^2 + 2n + 1$.
   :::

3. Escreva a tabela de uma máquina que, dada uma fila de `1`s, acrescenta mais um `1` no fim. Teste com `111`.

   ::: resposta
   Basta andar até o branco e escrever `1`:

   ```python
   >>> mais_um = {
   ...     ("q0", "1"): ("1", "D", "q0"),
   ...     ("q0", "_"): ("1", "D", "aceita"),
   ... }
   >>> rodar(mais_um, "111")
   ('aceita', '1111', 4)
   ```
   :::

4. Por que o problema da parada é fácil para autômatos finitos?

   ::: resposta
   Porque um autômato finito lê um símbolo por passo e para quando a palavra acaba. Com uma palavra de $n$ símbolos, para em $n$ passos, sempre. Não há laço possível, e a pergunta "para ou trava?" tem sempre a mesma resposta. A dificuldade só aparece quando a máquina pode escrever e voltar, ou seja, quando pode andar sem consumir a entrada.
   :::

5. A máquina `laco` não parou em $100$ passos. Dá para concluir que ela nunca para? E se tivesse rodado um milhão de passos?

   ::: resposta
   Não, nem com um milhão de passos: o simulador só sabe que ela não parou até ali. Para essa máquina específica, porém, dá para concluir olhando a tabela. Em $q_0$ lendo `_`, ela escreve `_`, anda para a direita e continua em $q_0$, lendo outro `_`, e isso se repete sem fim. É um argumento sobre a tabela, e não sobre quantos passos foram dados.
   :::

## Concluindo

A pergunta do começo era se existe um programa que diga se outro programa trava. Não existe, e a razão não está no hardware nem na pressa. Está em que um programa pode receber a si mesmo como entrada, e quem tentar prever o comportamento dele sempre pode ser contrariado por um programa que faz o oposto da previsão.

Do autômato finito à máquina de Turing, ganhamos fita infinita, e com ela a força de calcular tudo o que um computador calcula. Pagamos com a certeza: perdemos a garantia de que a máquina para, e ninguém consegue dizer de fora, para todas elas, se vão parar.

O que sobra a seguir é uma pergunta mais fina. Entre os problemas que um programa **resolve**, quais ele resolve em um tempo razoável? Essa pergunta, a da complexidade, fica para outra hora.

Até a próxima!

## Fontes

- [Turing, *On Computable Numbers, with an Application to the Entscheidungsproblem* (1936)](https://www.cs.virginia.edu/~robins/Turing_Paper_1936.pdf): as datas de recebimento e leitura, a máquina, a máquina universal, o uso da diagonalização e a relação com o resultado de Church.
- [MacTutor, biografia de Turing](https://mathshistory.st-andrews.ac.uk/Biographies/Turing/): o artigo de 1936, o artigo de Church, o papel de Newman e a ida a Princeton.
- [Stanford Encyclopedia of Philosophy, "Turing Machines"](https://plato.stanford.edu/entries/turing-machine/): a definição da máquina, o nome dado por Church, a formulação do problema da parada e a carta de Strachey.
- [Stanford Encyclopedia of Philosophy, "The Church-Turing Thesis"](https://plato.stanford.edu/entries/church-turing/): o *Entscheidungsproblem* e Hilbert e Ackermann (1928), a equivalência entre os modelos de Church e Turing e a reação de Gödel.
- [Wolfram MathWorld, "Goldbach Conjecture"](https://mathworld.wolfram.com/GoldbachConjecture.html): o enunciado da conjectura e o fato de que continua em aberto.
- Sipser, *Uma Introdução à Teoria da Computação*, tradução de Ruy J. G. B. de Queiroz, capítulos 3 (A Tese de Church-Turing) e 4 (Decidibilidade): máquinas de Turing, o décimo problema de Hilbert e a prova de que o problema da parada é indecidível.
