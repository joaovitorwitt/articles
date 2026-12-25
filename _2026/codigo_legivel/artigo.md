---
titulo: "Código que se explica sozinho: nomes, comentários, commits e documentação"
slug: codigo-que-se-explica-sozinho-nomes-comentarios-commits-e-documentacao
descricao: "Como escrever para quem vai ler seu código depois: nomes, comentários que dizem o porquê, commits no padrão Conventional Commits, README e testes."
serie: computacao
ordem: 14
tags: [ciência da computação]
requisitos: []
data: "2026-12-25"
status: pronto
---

Abra um programa que você escreveu há seis meses e leia esta função:

```python
def f(l, p):
    r = 0
    for x in l:
        r += x[0] * x[1]
    return r * (1 - p / 100)
```

O computador entende tudo isso sem pensar. Já você precisa parar para descobrir o que `l`, `p`, `r` e `x[0]` guardam. E, se o código for de outra pessoa, nem a memória ajuda.

A função funciona. O problema é que ela só explica **como** calcula, e quase nada do **quê** nem do **porquê**. Neste artigo vamos ver quatro lugares onde o programador deixa recado para quem lê depois: os **nomes**, os **comentários**, as **mensagens de commit** e a **documentação** (com os testes, que também falam). Em todos vale a mesma pergunta: o que essa pessoa precisa saber, e onde ela vai procurar?

## Quem lê o seu código

O livro de introdução à programação *Structure and Interpretation of Computer Programs*, do MIT, traz no prefácio da primeira edição uma frase que virou lema: os programas devem ser escritos para as pessoas lerem, e só incidentalmente para as máquinas executarem.

Pense em quem são essas pessoas. Primeiro, quem corrige um erro no seu código. Depois, quem revisa a sua mudança antes de ela entrar no projeto. Por fim, você mesmo daqui a alguns meses, quando já esqueceu o que tinha na cabeça. Para a máquina, `f` e `total_do_pedido` são a mesma coisa. Para a pessoa, não.

Daí o título: código que **se explica sozinho** é o que dá ao leitor o essencial sem obrigá-lo a perguntar a quem escreveu. Nenhum código fica totalmente autoexplicativo (o porquê de uma decisão não cabe num nome), por isso o resto do artigo trata do que fica de fora do código: comentários, commits e documentação.

## Nomes

Comecemos pelo que mais pesa. Um programa tem nomes por todo lado: variáveis, funções, arquivos, pastas. Cada um é uma pequena explicação, e a regra de ouro é que o nome diga **o que a coisa é ou o que ela faz**, e não como ela está guardada por dentro. `lista_2` diz como o dado foi guardado; `itens_do_pedido` diz o que ele é.

Refaça a função do começo com isso em mente:

```python
>>> def total_do_pedido(itens, desconto_percentual):
...     total = 0
...     for preco, quantidade in itens:
...         total += preco * quantidade
...     return total * (1 - desconto_percentual / 100)
...
>>> total_do_pedido([(50, 2), (20, 1)], 10)
108.0
```

Nada mudou na conta. Mas agora `itens` é uma lista de pares (preço, quantidade), o `for` desempacota cada par em dois nomes e o último nome diz que o desconto é em porcentagem. Repare que o `x[0] * x[1]` virou `preco * quantidade`: a leitura passou de "primeiro vezes segundo" a "preço vezes quantidade", e ninguém precisa mais adivinhar o que há em cada posição.

Algumas regras práticas, que valem em qualquer linguagem:

- **O nome carrega a unidade.** `timeout` não diz se são segundos ou milissegundos; `timeout_segundos` diz. Num programa, a confusão entre unidades costuma ser silenciosa: o código roda e dá o número errado.
- **Nome de uma letra só em escopo curto.** Um `i` num laço de três linhas é claro. Um `r` que atravessa quarenta linhas não é. E o PEP 8 proíbe `l`, `O` e `I` como nomes de uma letra, porque em algumas fontes eles se confundem com os numerais um e zero.
- **Nome que responde a uma pergunta para os valores lógicos.** `usuario_ativo` e `pedido_pago` leem-se como frase dentro de um `if`.
- **Uma ideia, uma palavra.** Se o projeto chama de `cliente` num lugar e de `usuario` em outro, o leitor vai se perguntar se são coisas diferentes.
- **Seguir o padrão da linguagem.** No Python, as funções e variáveis ficam em minúsculas com palavras separadas por sublinhado, e as constantes, em maiúsculas (`MAX_OVERFLOW`), segundo o PEP 8. Em outra linguagem, outra convenção. O que importa é que o projeto inteiro siga a mesma, porque o padrão é parte da leitura.
- **Um idioma só.** Português ou inglês, a escolha é sua ou do time. Misturar `get_total_do_pedido` num mesmo arquivo é pedir para o leitor trocar de língua a cada linha.

Um nome comprido que explica vale mais que um curto que obriga a abrir outro arquivo. Mas há limite: `calcula_o_total_do_pedido_aplicando_o_desconto_percentual` já virou um comentário disfarçado, e é sinal de que a função faz coisa demais.

## Comentários que explicam o porquê

Se o nome é bom, o comentário não precisa repetir o código. O PEP 8 dá o exemplo mais claro: um comentário em linha é desnecessário, e até atrapalha, quando diz o óbvio.

```text
x = x + 1  # Incrementa x
```

O leitor vê que `x` aumenta de um. O que ele **não** vê é o motivo. O próprio PEP 8 mostra a diferença: um comentário como `# Compensate for border` ("compense a borda") é útil, porque conta uma razão que o código não conta sozinho.

Por isso a regra é: **comentário explica o porquê, não o quê**. Veja uma função em que o código sozinho deixa uma dúvida:

```python
>>> def frete(valor_do_pedido):
...     # O transportador cobra uma taxa fixa de 15 reais abaixo de 100 reais.
...     if valor_do_pedido < 100:
...         return 15
...     return 0
...
>>> frete(80)
15
>>> frete(100)
0
```

Sem o comentário, o `15` e o `100` parecem números tirados da cartola (os programadores chamam isso de **número mágico**). Com o comentário, o leitor sabe de onde vêm e onde olhar se a regra mudar. Uma alternativa, ainda melhor, é dar nome aos números:

```python
>>> FRETE_FIXO = 15
>>> LIMITE_FRETE_GRATIS = 100
>>> def frete(valor_do_pedido):
...     if valor_do_pedido < LIMITE_FRETE_GRATIS:
...         return FRETE_FIXO
...     return 0
...
>>> frete(80)
15
```

Quando um comentário só existe para explicar um trecho confuso, tente primeiro tornar o trecho claro: um nome melhor, uma função pequena com nome próprio. Sobrou algo que o código não diz, como uma regra de negócio, um limite imposto por outro sistema ou uma tentativa que não deu certo? Aí o comentário se justifica.

Há dois cuidados. O primeiro é com o comentário **desatualizado**: o PEP 8 avisa que um comentário que contradiz o código é pior que nenhum, e manda manter os comentários em dia sempre que o código muda. O segundo é com o excesso: o PEP 8 também pede que se use comentário em linha com moderação.

### Docstrings

Em Python existe um lugar próprio para o que a função **promete**: a **docstring**, um texto entre aspas triplas como primeira instrução da função. O PEP 257 define que ela fica guardada no atributo `__doc__` do objeto, e por isso dá para ler a docstring pelo próprio código. A convenção é uma linha-resumo, escrita como ordem ("Calcule o total...", e não "Esta função calcula..."). Quando há mais a dizer, vem uma linha em branco e a descrição.

```python
>>> def total_do_pedido(itens, desconto_percentual):
...     """Calcule o total do pedido, já com o desconto.
...
...     Cada item é um par (preço, quantidade). O desconto é dado em
...     porcentagem: 10 significa 10% abaixo da soma dos itens.
...     """
...     total = sum(preco * quantidade for preco, quantidade in itens)
...     return total * (1 - desconto_percentual / 100)
...
>>> total_do_pedido.__doc__.splitlines()[0]
'Calcule o total do pedido, já com o desconto.'
```

Pelo nome e pela docstring, quem chama a função sabe o que passar e o que recebe, sem ler o corpo.

## Mensagens de commit

Um **commit** é o registro de uma mudança no projeto feito com o Git, e cada um carrega uma mensagem. Daqui a um ano, ninguém vai reler o código inteiro para entender uma mudança: vai ler o histórico. Compare:

```text
a1b2c3d update
e4f5a6b fix
c7d8e9f mudanças
```

```text
a1b2c3d fix(carrinho): impede total negativo com desconto acima de 100%
e4f5a6b feat(frete): cobra taxa fixa abaixo do limite de frete grátis
c7d8e9f docs: explica como rodar os testes no README
```

O primeiro histórico não ajuda ninguém. O segundo se lê como um sumário do projeto.

### O que a mensagem precisa dizer

O Git recomenda começar a mensagem com uma linha curta, de até 50 caracteres, seguida de uma linha em branco e de uma descrição mais completa. Não é obrigatório, mas o Git usa o texto até a primeira linha em branco como título em toda parte (por exemplo, no assunto do e-mail que o `git format-patch` gera a partir do commit). Chris Beams, num texto sobre o assunto, resume em sete regras, entre elas: assunto de até 50 caracteres (uma regra prática, não um limite rígido), sem ponto final, em modo imperativo (como uma ordem: "Corrija", e não "Corrigido") e, no corpo, explicar **o quê e o porquê**, e não o como.

O motivo está numa frase dele: o diff mostra o que mudou, mas só a mensagem pode dizer por quê. O código novo você já tem; o que se perde com o tempo é a razão da mudança. E, como Beams lembra, o futuro mantenedor que vai agradecer pode ser você.

Pergunte-se, antes de escrever: que problema esta mudança resolve? Por que a solução é esta? Veja uma mensagem completa, com assunto, linha em branco e corpo:

```text
fix(carrinho): impede total negativo com desconto acima de 100%

O formulário de cupom aceitava qualquer valor de desconto. Com 120%,
o total do pedido ficava negativo e o sistema de pagamento devolvia
dinheiro ao cliente. O desconto agora é limitado a 100%.
```

O assunto diz o que mudou, em poucas palavras. O corpo conta o problema que existia e o que foi decidido. Dois meses depois, quem rodar `git log` ou investigar uma linha estranha encontra a explicação onde procurou, sem precisar de quem escreveu o código.

### Conventional Commits

Muitos projetos adotam um formato comum para o assunto, o **Conventional Commits**, na versão 1.0.0 da especificação:

```text
<tipo>[escopo opcional]: <descrição>

[corpo opcional]

[rodapé(s) opcional(is)]
```

Pontos que a especificação fixa, e onde mais se erra:

- Nos exemplos da especificação, o tipo, o escopo entre parênteses e o dois-pontos vêm seguidos, sem espaço entre eles, e só depois do dois-pontos há um espaço: `feat(parser): ...`. Uma forma como `feat (auth) :` não é a do formato.
- O escopo é um substantivo que nomeia uma parte do código (`parser`, `carrinho`). Ele é opcional.
- Só dois tipos têm significado definido: `feat`, para uma nova funcionalidade, e `fix`, para a correção de um erro.
- O corpo começa uma linha em branco depois da descrição.
- Uma mudança que quebra quem usa o código se marca com `!` depois do tipo e do escopo (`feat(api)!: ...`) ou com o rodapé `BREAKING CHANGE:`, e pode ter qualquer tipo.

Os tipos `fix` e `feat` e a marca de mudança que quebra combinam com o **versionamento semântico**, o sistema de numerar versões em três partes (`MAIOR.MENOR.CORREÇÃO`, como `2.4.1`). Segundo a especificação, `fix` corresponde ao número da correção, `feat` ao número do meio e a mudança que quebra, ao primeiro. Entre os usos que a especificação cita estão gerar o registro de mudanças (o *changelog*) sozinho, decidir o aumento da versão e comunicar a natureza das mudanças a quem lê.

E os outros tipos que aparecem nos projetos? A especificação os permite, mas não os define. Quem os sugere é a configuração do `commitlint` (baseada na convenção do projeto Angular), com `build`, `chore`, `ci`, `docs`, `style`, `refactor`, `perf` e `test`. O guia do Angular descreve os principais:

| Tipo | Quando usar |
|---|---|
| `feat` | uma funcionalidade nova |
| `fix` | a correção de um erro |
| `docs` | mudança só na documentação |
| `test` | acrescentar testes que faltavam ou corrigir os existentes |
| `refactor` | mudança que não corrige erro nem acrescenta funcionalidade |
| `perf` | mudança que melhora o desempenho |

Repare que `perf` e `refactor` são tipos diferentes: o primeiro é a mudança que melhora o desempenho, o segundo é a que não corrige erro nem acrescenta funcionalidade. Quem lê o histórico procurando a origem de uma lentidão agradece a diferença.

Nada disso obriga você a usar Conventional Commits. Muitos projetos têm regras próprias. O que vale em qualquer um é o princípio: assunto curto e específico, e um porquê para quem for ler depois. Em português, escolha a forma verbal ("corrige", "adiciona") e mantenha a mesma em todo o projeto.

## README e o mínimo de documentação

Os comentários e os commits falam de uma mudança ou de um trecho. Falta quem explique o **projeto** a quem chega pela primeira vez, e para isso existe o **README** (em inglês, "leia-me"), o arquivo de apresentação do projeto, geralmente na raiz do repositório. A documentação do GitHub diz que ele costuma ser o primeiro item que o visitante vê.

O que um README precisa ter? A documentação do GitHub lista cinco coisas que ele costuma trazer: o que o projeto faz, por que ele é útil, como começar, onde pedir ajuda e quem o mantém. Para um projeto pequeno, o mínimo é isto:

```text
# Calculadora de pedidos

Calcula o total de um pedido, com desconto e frete.

## Como usar

    pytest              (roda os testes)

## Decisões

- O frete é fixo abaixo de 100 reais (regra do transportador).

## Contato

Dúvidas: abra uma issue neste repositório.
```

Repare na seção de decisões: é onde moram os porquês que não cabem no código nem num commit isolado. Um README pequeno e correto vale mais que um grande e desatualizado. Se o projeto crescer, a documentação cresce por partes: guias, referência de funções, exemplos. Mas começar pelo README já resolve o primeiro problema de quem chega, que é saber por onde começar.

## Testes como documentação

Falta um tipo de documentação que não envelhece em silêncio: o **teste**. Um teste é um exemplo de uso com a resposta esperada, e o computador o confere sempre que você manda. Se o código mudar e o exemplo deixar de valer, o teste falha e avisa.

A biblioteca padrão do Python tem um módulo, o `doctest`, que leva essa ideia ao pé da letra: executa os exemplos escritos na docstring (aqueles com `>>>`) e confere se a saída é a mostrada. A documentação do módulo cita três usos: verificar que as docstrings estão em dia, fazer teste de regressão (garantir que o que funcionava continua funcionando) e escrever documentação com exemplos de entrada e saída, que ela chama de "documentação executável".

```text
def total_do_pedido(itens, desconto_percentual):
    """Calcule o total do pedido, já com o desconto.

    >>> total_do_pedido([(50, 2), (20, 1)], 0)
    120.0
    >>> total_do_pedido([(50, 2), (20, 1)], 10)
    108.0
    """
    total = sum(preco * quantidade for preco, quantidade in itens)
    return total * (1 - desconto_percentual / 100)
```

Salvo num arquivo `pedido.py`, o comando `python -m doctest pedido.py` executa os exemplos da docstring e confere cada saída com a que está escrita. Se tudo bate, ele não imprime nada, e esse silêncio é o bom sinal. Se você trocar o `108.0` por `100.0`, ele mostra o que esperava e o que recebeu.

Os testes comuns, em arquivos separados, cumprem papel parecido. O truque é o **nome do teste**, que serve de frase de documentação:

```python
def total_do_pedido(itens, desconto_percentual):
    total = sum(preco * quantidade for preco, quantidade in itens)
    return total * (1 - desconto_percentual / 100)


def test_desconto_de_100_por_cento_zera_o_total():
    assert total_do_pedido([(50, 2)], 100) == 0


def test_sem_desconto_o_total_e_a_soma_dos_itens():
    assert total_do_pedido([(50, 2), (20, 1)], 0) == 120


test_desconto_de_100_por_cento_zera_o_total()
test_sem_desconto_o_total_e_a_soma_dos_itens()
```

Lidos em sequência, os nomes contam o que o programa promete. Um alerta que o próprio manual do `doctest` faz vale aqui: encher a docstring de casos obscuros dá uma documentação ruim. Na docstring ficam os exemplos que ensinam; os casos de borda ficam nos testes.

## O checklist

Antes de dar o trabalho por terminado, passe por estas perguntas:

| Onde | Pergunta |
|---|---|
| Nomes | Alguém que não conhece o projeto entende o que cada nome guarda? Tem unidade onde precisa? |
| Comentários | Cada um diz um porquê? Algum só repete o código ou ficou desatualizado? |
| Docstrings | A linha-resumo diz o que a função faz, no imperativo? |
| Commits | O assunto é específico, em até uns 50 caracteres, e o corpo diz o porquê? |
| README | Diz o que o projeto faz, como rodar e a quem recorrer? |
| Testes | Os nomes dos testes se leem como promessas? |

## Resumo

| Lugar | Para quê | O que evitar |
|---|---|---|
| Nome | dizer o que a coisa é ou faz | letra solta em escopo longo, unidade escondida |
| Comentário | dizer o porquê | repetir o código, ficar desatualizado |
| Docstring | prometer o que a função faz | descrever o corpo linha a linha |
| Commit | contar o que mudou e por quê | `update`, `fix`, `mudanças` |
| README | apresentar o projeto | ficar para depois |
| Teste | mostrar um uso e conferir | casos obscuros na docstring |

## Exercícios

1. Renomeie as variáveis e a função deste trecho para que ele se explique sozinho. A função recebe uma lista de notas de uma turma e devolve a quantidade de alunos com média no mínimo $6$:

   ```python
   def g(a):
       c = 0
       for n in a:
           if n >= 6:
               c += 1
       return c
   ```

   ::: resposta
   ```python
   def quantidade_de_aprovados(notas):
       aprovados = 0
       for nota in notas:
           if nota >= 6:
               aprovados += 1
       return aprovados
   ```
   O nome da função diz o resultado, e `notas` e `nota` dizem o que a lista e cada elemento guardam. Ainda dá para dar nome ao $6$ (`MEDIA_MINIMA = 6`), que é um número mágico.
   :::

2. Qual destes comentários merece ficar? Justifique.

   a) `i = i + 1  # soma 1 em i`

   b) `timeout = 30  # o servidor de pagamentos derruba conexões paradas após 30 segundos`

   c) `# Calcula o total` (em cima de uma função chamada `calcula_total`)

   ::: resposta
   Só o item b. Ele diz um porquê (a razão do valor $30$) que o código não conta. O a diz o óbvio, e o c repete o nome da função. Melhor ainda seria trocar o `30` por `TIMEOUT_PAGAMENTO_SEGUNDOS`, o que também resolve o problema da unidade.
   :::

3. Reescreva estas mensagens de commit no formato do Conventional Commits, escolhendo o tipo certo:

   a) `Corrigido o bug do botão que não clicava no celular`

   b) `deixei o código mais organizado, sem mudar nada`

   c) `agora a busca usa índice e roda mais rápido`

   d) `README atualizado`

   ::: resposta
   a) `fix: corrige botão que não responde ao toque no celular`. É a correção de um erro, então `fix`.

   b) `refactor: reorganiza o módulo de pagamentos`. Mudou a estrutura sem corrigir erro nem acrescentar funcionalidade.

   c) `perf: usa índice na busca`. Melhora o desempenho, então é `perf`, e não `refactor`.

   d) `docs: atualiza o README`. Mudança só em documentação.

   Os escopos (`fix(mobile): ...`) são opcionais. O corpo, quando houver, deve dizer o porquê.
   :::

4. Algo está errado nesta mensagem. O quê, segundo a especificação do Conventional Commits?

   `feat (auth) : permite recuperar a senha por e-mail`

   ::: resposta
   Os espaços. O escopo vem colado ao tipo, e o dois-pontos, colado ao parêntese de fechamento e seguido de um espaço: `feat(auth): permite recuperar a senha por e-mail`.
   :::

5. Uma função `desconto(preco, percentual)` devolve o preço depois do desconto. Escreva uma docstring com dois exemplos (`>>>`) e confira o resultado de $\text{desconto}(200, 25)$ na mão.

   ::: resposta
   $200 \cdot (1 - \frac{25}{100}) = 200 \cdot 0{,}75 = 150$. Uma docstring possível:

   ```text
   def desconto(preco, percentual):
       """Devolva o preço depois do desconto.

       >>> desconto(200, 25)
       150.0
       >>> desconto(80, 0)
       80.0
       """
       return preco * (1 - percentual / 100)
   ```
   :::

## Concluindo

Começamos com uma função que funcionava e não se explicava. Bastou trocar `f`, `l` e `x[0]` por `total_do_pedido`, `itens` e `preco` para ela passar a contar o que faz. O comentário entrou onde o código não alcança, para dizer o porquê. O commit guardou o motivo da mudança. O README recebeu quem chegou de fora. E o teste ficou de guarda, para avisar quando alguma promessa quebrar.

Nada disso muda o que o programa calcula, e é exatamente por isso que costuma ficar para depois. Mas tudo isso muda o que acontece quando você, ou outra pessoa, voltar ao código. Se quiser um primeiro passo, olhe seu último commit: ele diz o que mudou e por quê? Se não, o próximo já pode dizer.

Até a próxima!

## Fontes

- [SICP, Preface to the First Edition (MIT Press)](https://mitp-content-server.mit.edu/books/content/sectbyfn/books_pres_0/6515/sicp.zip/full-text/book/book-Z-H-7.html): a frase de que programas devem ser escritos para as pessoas lerem.
- [PEP 8, Style Guide for Python Code](https://peps.python.org/pep-0008/): convenções de nomes e a orientação sobre comentários (o que evitar, mantê-los em dia).
- [PEP 257, Docstring Conventions](https://peps.python.org/pep-0257/): o que é uma docstring e a convenção da linha-resumo.
- [git-commit, documentação do Git](https://git-scm.com/docs/git-commit): a linha de até 50 caracteres seguida de uma linha em branco.
- [Chris Beams, How to Write a Git Commit Message](https://cbea.ms/git-commit/): as sete regras e a ideia de que a mensagem explica o quê e o porquê.
- [Conventional Commits 1.0.0](https://www.conventionalcommits.org/en/v1.0.0/): o formato da mensagem, os tipos `feat` e `fix`, o escopo e a marca de mudança que quebra.
- [Angular, commit message guidelines](https://github.com/angular/angular/blob/main/contributing-docs/commit-message-guidelines.md): a descrição dos tipos `perf`, `refactor`, `docs` e `test`.
- [GitHub Docs, About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes): o que um README costuma conter.
- [Python, módulo doctest](https://docs.python.org/3/library/doctest.html): os exemplos em docstring como documentação executável e teste de regressão.
